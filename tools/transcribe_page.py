#!/usr/bin/env python3
"""Draft a transcription of the Greek on Migne page scans with local vision models.

Run from the repository root, in two stages, each with its own model server:

    python3 tools/transcribe_page.py read IDENTIFIER PAGE [PAGE ...]
    python3 tools/transcribe_page.py correct IDENTIFIER PAGE [PAGE ...]

IDENTIFIER is an archive.org item, e.g. patrologicursus11migngoog. PAGE is the
archive.org page index, the number in .../page/n340. For each page the tool
fetches the item's OCR of that page and finds the Greek column from the positions
of the OCR's Greek words, then fetches that column at full resolution through
archive.org's IIIF image service. A page whose OCR has too little Greek to place
the column is used whole.

The read stage has a model trained on printed Greek editions transcribe the
image: CLLG/Qwen3VL-8B-GGUF, served by llama.cpp with an OpenAI-compatible API:

    llama-server -hf CLLG/Qwen3VL-8B-GGUF:Q8_0 --port 8001 -c 16384 -np 1 -ngl 99 --image-max-tokens 4096 --jinja

On about one column in three the model repeats itself or leaves text out, often
all of it above a chapter heading. The tool counts the Greek letters of each
reading against the archive.org OCR's, and where too few or too many asks again
at a higher temperature, then in parts cut between lines. A page it cannot read
whole gets no reading, and the correct stage uses the second OCR alone. From a
whole page the model mixes in the Latin and leaves out Greek, so there its
reading only finds the second OCR.

The correct stage gives a general vision model, served through the Anthropic
Messages API as Splash does, the image and two independent OCRs of it: the
reading from the read stage and, where sources.md lists one for the volume, the
Open Greek and Latin OCR of another scan, fetched from GitHub. The model corrects
them against the image. The two models do not fit in memory together on a 48 GB
computer, so read every page first, stop llama-server, then correct them.

Files go to scans/IDENTIFIER/, which git ignores (CONVENTIONS.md section 11):
    nPAGE-ocr.html     the page's archive.org OCR, in hOCR
    nPAGE-greek.jpg    the image sent to the models
    nPAGE-part-N.jpg   its parts, where the read stage needed them
    nPAGE-read.txt     the read stage's transcription
    ogl/               Open Greek and Latin OCR pages, and the page each matched
    nPAGE-greek.txt    the corrected transcription

The transcription is a draft for the first pipeline stage and is read against
the page image before use. On PG 145 it had about 3.3 words in 100 wrong, most
of them in accents and breathings (phase-0-findings.md, 2026-12-07). On about
one page in seven the correcting model writes a letter of another script, or a
spacing accent, in place of an accented Greek letter. The tool retries once when
that happens, reports any that remain with their line, and then exits with
status 1.

Requests use temperature 0 and no reasoning, which tested best.
"""
import argparse
import base64
import gzip
import html
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

import update_page_table

ARCHIVE = "https://archive.org/download"
IIIF = "https://iiif.archive.org/iiif"
GITHUB = "https://raw.githubusercontent.com"
USER_AGENT = "writings-of-the-greek-fathers transcribe_page.py"
GREEK_LETTER = re.compile(r"[Ͱ-Ͽἀ-῿]")
GREEK_WORD = re.compile(r"[Ͱ-Ͽἀ-῿̀-ͯ]+")
EXPECTED_CHARACTER = re.compile(r"[Ͱ-Ͽἀ-῿̀-ͯʹ\s.,;:·—–'’ʼ\-‐()\[\]«»\"“”!?]")
WORD_PATTERN = re.compile(r'class="ocrx_word"[^>]*title="bbox (\d+) (\d+) (\d+) (\d+)[^"]*"[^>]*>([^<]*)<')
PAGE_PATTERN = re.compile(r'class="ocr_page"[^>]*bbox 0 0 (\d+) (\d+)')
LINE_PATTERN = re.compile(r'class="ocr_line"[^>]*title="bbox (\d+) (\d+) (\d+) (\d+)')
MARGIN = 40
MAXIMUM_PIXELS = 4194304  # llama.cpp and Splash shrink a larger image to this size before the model sees it
MAXIMUM_OUTPUT_TOKENS = 16000
READ_OUTPUT_TOKENS = 5000  # a full column needs under 3,000; more means the model is repeating itself
RETRY_TEMPERATURE = 0.3
COMPLETE = (0.85, 1.25)  # a whole reading has this share of the Greek letters the archive.org OCR finds in the column

# Open Greek and Latin OCR of another scan of the same volume (sources.md): the repository, the path of a
# page's Greek-column hOCR with the page number as {}, and that scan's page number minus archive.org's at
# the start of the volume. Its scan has extra pages, so the difference grows; the tool searches near it.
SECOND_OCR = {
    "patrologicursus11migngoog": (
        "OGL-PatrologiaGraecaDev/Vol.-145/master",
        "2014-09-17-07-16_migne-njp-2014-09-03-08-28-00072100.pyrnn.gz_selected_hocr_output/"
        "njpPERIOD32101077773149_{:04d}.html",
        97,
    ),
}
SEARCH_RADIUS = 15
MINIMUM_MATCH = 0.25  # share of the reading's word pairs that a page of the second OCR must contain

READ_PROMPT = "Encode the following page in TEI XML."  # the prompt the reading model was trained with
INTRODUCTION = "This image is from a page of Migne's Patrologia Graeca. "
COLUMN = "It shows the Greek column, and may take in Latin passages that run across the full width. "
PAGE = (
    "It is a full page, with a Greek column and a Latin translation column; some Latin passages and notes "
    "run across the full width. "
)
ONE_OCR = "Below the image is machine OCR of the same Greek. "
TWO_OCRS = (
    "Below the image are two independent machine OCRs of the same Greek, made from different scans by "
    "different engines; they err in different places. "
)
OCR_ERRORS = (
    "Expect errors: κ read as χ or as Latin x, β read as δ, Latin letters inside Greek words, lost or wrong "
    "accents and breathings, words out of order, and stray Latin, footnote and margin text. "
)
TYPEFACE = (
    "The typeface uses a cursive kappa (ϰ), which is κ, and a curled beta (ϐ), which is β; "
    "transcribe them as κ and β. "
)
TASK = "Using the image as the only authority, output the corrected text of all the Greek in the image, in reading order. "
TRANSCRIBE = "Transcribe all the Greek in the image, in reading order. "
RULES = (
    "Rules: transcribe exactly what is printed, with every accent, breathing, iota subscript and "
    "punctuation mark, in precomposed Unicode Greek. Do not correct, modernise, normalise or complete "
    "anything. Join a word hyphenated across a line break into one word. Leave out the marginal letters "
    "A B C D, column numbers, running heads, footnote reference numbers, footnotes and all Latin. "
    "Output only the Greek text as plain text, one printed paragraph per paragraph, with no commentary "
    "and no Markdown."
)


def fetch(url, byte_range=None, attempts=3):
    """The body at url, or None if the server answers 404. archive.org is slow to serve ranges of large
    files, so a failed request is tried again."""
    headers = {"User-Agent": USER_AGENT}
    if byte_range:
        headers["Range"] = f"bytes={byte_range[0]}-{byte_range[1] - 1}"
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=300) as response:
                body = response.read()
                # A server may ignore the range and send the whole file.
                if byte_range and response.status == 200:
                    body = body[byte_range[0]:byte_range[1]]
                return body
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            if attempt == attempts:
                raise
        except OSError:
            if attempt == attempts:
                raise
        time.sleep(5 * attempt)


def cached(path, produce):
    """The bytes in path, produced and saved first if the file does not exist."""
    if not path.exists():
        content = produce()
        if content is None:
            return None
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    return path.read_bytes()


def page_ocr(identifier, page, directory):
    """The page's hOCR as text, or None where the item has no OCR of that page."""
    compressed = cached(directory / "hocr_pageindex.json.gz",
                        lambda: fetch(f"{ARCHIVE}/{identifier}/{identifier}_hocr_pageindex.json.gz"))
    if compressed is None:
        return None
    index = json.loads(gzip.decompress(compressed))
    entry = index[page] if page < len(index) else None
    if not entry or entry[2] >= entry[3]:
        return None
    content = cached(directory / f"n{page}-ocr.html",
                     lambda: fetch(f"{ARCHIVE}/{identifier}/{identifier}_hocr.html", (entry[2], entry[3])))
    return content.decode("utf-8")


def greek_column(ocr):
    """The box (left, top, width, height) holding the Greek column, from the OCR's Greek words. None where
    the OCR has too few Greek words to place it."""
    page_width, page_height = map(int, PAGE_PATTERN.search(ocr).groups())
    greek = [(int(x0), int(y0), int(x1), int(y1)) for x0, y0, x1, y1, text in WORD_PATTERN.findall(ocr)
             if GREEK_LETTER.search(html.unescape(text))]
    if len(greek) < 20:
        return None
    centres = sorted((x0 + x1) / 2 for x0, y0, x1, y1 in greek)
    greek_on_left = centres[len(centres) // 2] < page_width / 2
    column = [word for word in greek if ((word[0] + word[2]) / 2 < page_width / 2) == greek_on_left]
    lefts = sorted(word[0] for word in column)
    rights = sorted(word[2] for word in column)
    outlier = len(column) // 50
    left = max(0, lefts[outlier] - MARGIN)
    right = min(page_width, rights[-1 - outlier] + MARGIN)
    top = max(0, min(word[1] for word in column) - MARGIN)
    bottom = min(page_height, max(word[3] for word in column) + MARGIN)
    return left, top, right - left, bottom - top


def column_url(identifier, page, box):
    left, top, width, height = box
    return f"{IIIF}/{identifier}${page}/{left},{top},{width},{height}/full/0/default.jpg"


def cuts(ocr, column):
    """Offsets from the top of the column at which to cut it into parts that each fit in MAXIMUM_PIXELS,
    at gaps between the OCR's lines where it has them, starting with 0 and ending with the height."""
    left, top, width, height = column
    limit = MAXIMUM_PIXELS // width
    target = height / -(-height // limit)
    lines = sorted((int(y0) - top, int(y1) - top) for x0, y0, x1, y1 in LINE_PATTERN.findall(ocr)
                   if int(x1) > left and int(x0) < left + width)
    gaps, reach = [], 0
    for line_top, line_bottom in lines:
        if line_top > reach:
            gaps.append((reach + line_top) // 2)
        reach = max(reach, line_bottom)
    offsets = [0]
    while height - offsets[-1] > limit:
        allowed = [gap for gap in gaps if offsets[-1] < gap <= offsets[-1] + limit]
        aim = offsets[-1] + target
        offsets.append(min(allowed, key=lambda gap: abs(gap - aim)) if allowed else int(aim))
    return offsets + [height]


def page_images(identifier, page, directory, parts=False):
    """The images to send: the Greek column, or the whole page where the OCR cannot place it. With parts, a
    column larger than MAXIMUM_PIXELS comes in parts cut between lines, each shrunk as the server would
    shrink the whole column. Returns the images and whether they show the column."""
    ocr = page_ocr(identifier, page, directory)
    column = greek_column(ocr) if ocr else None
    if column and parts and column[2] * column[3] > MAXIMUM_PIXELS:
        left, top, width, height = column
        offsets = cuts(ocr, column)
        size = round(width * (MAXIMUM_PIXELS / (width * height)) ** 0.5)
        urls = [column_url(identifier, page, (left, top + a, width, b - a)).replace("/full/0/", f"/{size},/0/")
                for a, b in zip(offsets, offsets[1:])]
        images = [cached(directory / f"n{page}-part-{number}.jpg", lambda: fetch(url))
                  for number, url in enumerate(urls, 1)]
    else:
        url = column_url(identifier, page, column) if column else f"{ARCHIVE}/{identifier}/page/n{page}.jpg"
        images = [cached(directory / f"n{page}-greek.jpg", lambda: fetch(url))]
    if None in images:
        raise RuntimeError("archive.org has no image for this page")
    return images, column is not None


def column_letters(ocr):
    """The number of Greek letters the OCR finds in the Greek column."""
    left, top, width, height = greek_column(ocr)
    return sum(len(GREEK_LETTER.findall(html.unescape(text))) for x0, y0, x1, y1, text in WORD_PATTERN.findall(ocr)
               if int(x0) >= left and int(x1) <= left + width)


def word_pairs(text):
    """Consecutive pairs of Greek words, without accents, breathings or case, for matching OCRs."""
    words = []
    for word in GREEK_WORD.findall(text):
        letters = "".join(c for c in unicodedata.normalize("NFD", word) if unicodedata.category(c) != "Mn")
        words.append(letters.lower().replace("ς", "σ"))
    return set(zip(words, words[1:]))


def hocr_text(content):
    """The recognised words of an hOCR file, given as bytes or text, without its head."""
    if isinstance(content, bytes):
        content = content.decode("utf-8", "replace")
    body = re.sub(r"<head>.*?</head>", " ", content, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", body)).split())


def second_ocr(identifier, page, text, directory):
    """The Open Greek and Latin OCR of the same page, found by matching it with another OCR of the page,
    text; None where the volume has none or no page of it matches."""
    wanted = word_pairs(text)
    if identifier not in SECOND_OCR or not wanted:
        return None
    repository, path, offset = SECOND_OCR[identifier]
    matches_path = directory / "ogl" / "matches.json"
    matches = json.loads(matches_path.read_text()) if matches_path.exists() else {}
    if str(page) in matches:
        number = matches[str(page)]
        return hocr_text((directory / "ogl" / f"{number:04d}.html").read_bytes()) if number else None
    if matches:
        nearest = min(matches, key=lambda known: abs(int(known) - page) if matches[known] else 10 ** 6)
        if matches[nearest]:
            offset = matches[nearest] - int(nearest)
    found = None
    for distance in range(SEARCH_RADIUS + 1):
        for number in sorted({page + offset - distance, page + offset + distance}):
            content = cached(directory / "ogl" / f"{number:04d}.html",
                             lambda: fetch(f"{GITHUB}/{repository}/{path.format(number)}"))
            if content and len(wanted & word_pairs(hocr_text(content))) / len(wanted) >= MINIMUM_MATCH:
                found = number
                break
        if found:
            break
    matches[str(page)] = found
    matches_path.parent.mkdir(parents=True, exist_ok=True)
    matches_path.write_text(json.dumps(matches, indent=1, sort_keys=True))
    return hocr_text((directory / "ogl" / f"{found:04d}.html").read_bytes()) if found else None


class Repetition(RuntimeError):
    pass


def post(url, body, headers, timeout):
    request = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
                                     headers={"content-type": "application/json", **headers})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"the model server answered {error.code}: {error.read().decode('utf-8', 'replace')[:300]}")


def read(reader, image, temperature=0):
    """The reading model's transcription of the image: the text of its TEI body, a line per element."""
    message = post(f"{reader}/v1/chat/completions", {
        "model": "local",
        "max_tokens": READ_OUTPUT_TOKENS,
        "temperature": temperature,
        "messages": [{"role": "user", "content": [
            {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64,"
                                                + base64.standard_b64encode(image).decode("ascii")}},
            {"type": "text", "text": READ_PROMPT},
        ]}],
    }, {}, 1800)
    choice = message["choices"][0]
    if choice.get("finish_reason") == "length":
        raise Repetition("the reading model repeated itself until the output limit")
    tei = choice["message"].get("content") or ""
    # The TEI header can repeat words of the text as a title; only the body is the reading.
    body = re.search(r"<text\b[^>]*>(.*)</text>", tei, re.S)
    lines = html.unescape(re.sub(r"<[^>]+>", "\n", body.group(1) if body else tei)).splitlines()
    return "\n".join(" ".join(line.split()) for line in lines if line.strip())


def ask(server, model, image, prompt, temperature):
    message = post(f"{server}/v1/messages", {
        "model": model,
        "max_tokens": MAXIMUM_OUTPUT_TOKENS,
        "temperature": temperature,
        "messages": [{"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg",
                                         "data": base64.standard_b64encode(image).decode("ascii")}},
            {"type": "text", "text": prompt},
        ]}],
    }, {"anthropic-version": "2023-06-01", "x-api-key": os.environ.get("ANTHROPIC_API_KEY", "local")}, 1800)
    if message.get("stop_reason") == "max_tokens":
        raise RuntimeError("the model reached the output limit before finishing")
    text = "".join(block["text"] for block in message["content"] if block["type"] == "text").strip()
    # The model often keeps a line-end hyphen although told to join the word.
    return re.sub(r"(\w)[-‐]\s+(\w)", r"\1\2", text)


def unexpected_characters(text):
    """Each character that is neither Greek nor punctuation, with its line number."""
    return [(number, character) for number, line in enumerate(text.splitlines(), 1)
            for character in line if not EXPECTED_CHARACTER.match(character)]


def default_model(server):
    with urllib.request.urlopen(f"{server}/v1/models", timeout=30) as response:
        return json.load(response)["data"][0]["id"]


def read_page(arguments, page, directory):
    """Read the page, and keep the reading only if it is whole. On some columns the model repeats itself,
    or leaves out text, often all of it above a chapter heading; the same request at temperature 0 fails
    the same way, so the tool asks at a higher temperature and then in parts."""
    output = directory / f"n{page}-read.txt"
    output.unlink(missing_ok=True)
    (image,), is_column = page_images(arguments.identifier, page, directory)
    started = time.monotonic()
    if not is_column:
        print(f"n{page}: reading the whole page ...", flush=True)
        text = read(arguments.reader, image)
    else:
        expected = column_letters(page_ocr(arguments.identifier, page, directory))
        attempts = [
            ("the Greek column", lambda: read(arguments.reader, image)),
            (f"the Greek column at temperature {RETRY_TEMPERATURE}", lambda: read(arguments.reader, image, RETRY_TEMPERATURE)),
            ("the Greek column in parts", lambda: "\n".join(
                read(arguments.reader, part)
                for part in page_images(arguments.identifier, page, directory, parts=True)[0])),
        ]
        for description, attempt in attempts:
            print(f"n{page}: reading {description} ...", flush=True)
            try:
                text = attempt()
            except Repetition:
                print(f"n{page}: the model repeated itself", flush=True)
                continue
            share = len(GREEK_LETTER.findall(text)) / expected
            if COMPLETE[0] <= share <= COMPLETE[1]:
                break
            print(f"n{page}: the reading has {share:.0%} of the Greek letters the archive.org OCR finds", flush=True)
        else:
            raise RuntimeError("no whole reading; the correct stage will use the second OCR alone")
    output = directory / f"n{page}-read.txt"
    output.write_text(text + "\n", encoding="utf-8")
    print(f"n{page}: {len(GREEK_LETTER.findall(text))} Greek letters in {time.monotonic() - started:.0f} s, "
          f"written to {output}", flush=True)
    return 0


def correct_page(arguments, page, directory):
    reading_path = directory / f"n{page}-read.txt"
    reading = reading_path.read_text(encoding="utf-8").strip() if reading_path.exists() else None
    (image,), is_column = page_images(arguments.identifier, page, directory)
    # Without a reading, the archive.org OCR finds the matching page, less surely.
    ocr = page_ocr(arguments.identifier, page, directory)
    other = second_ocr(arguments.identifier, page, reading or hocr_text(ocr or ""), directory)
    # Read from a whole page, the reading model mixes the Latin in and leaves out Greek, so the reading
    # of a page whose column the OCR could not place serves only to find the second OCR.
    if not is_column:
        reading = None
    framing = INTRODUCTION + (COLUMN if is_column else PAGE)
    if reading and other:
        prompt = framing + TWO_OCRS + OCR_ERRORS + TYPEFACE + TASK + RULES \
            + f"\n\nOCR 1:\n{other}\n\nOCR 2:\n{reading}"
        source = "two OCRs"
    elif reading or other:
        prompt = framing + ONE_OCR + OCR_ERRORS + TYPEFACE + TASK + RULES + f"\n\nOCR:\n{reading or other}"
        source = "the reading alone" if reading else "the second OCR alone"
    else:
        prompt = framing + TYPEFACE + TRANSCRIBE + RULES
        source = "no OCR"
    print(f"n{page}: correcting with {source} against the {'Greek column' if is_column else 'whole page'} ...",
          flush=True)
    started = time.monotonic()
    text = ask(arguments.server, arguments.model, image, prompt, 0)
    if unexpected_characters(text):
        print(f"n{page}: unexpected characters, asking again at temperature {RETRY_TEMPERATURE} ...", flush=True)
        retry = ask(arguments.server, arguments.model, image, prompt, RETRY_TEMPERATURE)
        if len(unexpected_characters(retry)) < len(unexpected_characters(text)):
            text = retry
    output = directory / f"n{page}-greek.txt"
    output.write_text(text + "\n", encoding="utf-8")
    remaining = unexpected_characters(text)
    print(f"n{page}: {len(GREEK_LETTER.findall(text))} Greek letters in {time.monotonic() - started:.0f} s, "
          f"written to {output}", flush=True)
    for line, character in remaining:
        print(f"n{page}: line {line}: unexpected character {character!r} (U+{ord(character):04X})", flush=True)
    return len(remaining)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    stages = parser.add_subparsers(dest="stage", required=True)
    read_stage = stages.add_parser("read", help="transcribe pages with the reading model")
    read_stage.add_argument("--reader", default="http://127.0.0.1:8001",
                            help="llama.cpp server with the reading model (default: %(default)s)")
    correct_stage = stages.add_parser("correct", help="correct the OCRs of pages against the image")
    correct_stage.add_argument("--server", default="http://127.0.0.1:8000",
                               help="Anthropic Messages API server (default: %(default)s)")
    correct_stage.add_argument("--model", help="model name (default: the server's first model)")
    for stage in (read_stage, correct_stage):
        stage.add_argument("identifier", help="archive.org item, e.g. patrologicursus11migngoog")
        stage.add_argument("pages", nargs="+", type=int, help="archive.org page indexes, e.g. 340")
    arguments = parser.parse_args()
    directory = Path("scans") / arguments.identifier
    directory.mkdir(parents=True, exist_ok=True)
    if arguments.stage == "correct":
        arguments.model = arguments.model or default_model(arguments.server)
        print(f"Model: {arguments.model}", flush=True)
    work = read_page if arguments.stage == "read" else correct_page
    problems = 0
    for page in arguments.pages:
        try:
            problems += work(arguments, page, directory)
        except (OSError, RuntimeError, ValueError) as error:
            print(f"n{page}: failed: {error}", flush=True)
            problems += 1
    print(f"pages.tsv written, {update_page_table.update()} pages", flush=True)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
