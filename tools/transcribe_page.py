#!/usr/bin/env python3
"""Draft a transcription of the Greek on Migne page scans with a local vision model.

Run from the repository root, with the model server running:
    python3 tools/transcribe_page.py IDENTIFIER PAGE [PAGE ...]

IDENTIFIER is an archive.org item, e.g. patrologicursus11migngoog. PAGE is the
archive.org page index, the number in .../page/n340. For each page the tool
fetches the item's OCR of that page, finds the Greek column from the positions
of the OCR's Greek words, fetches that column at full resolution through
archive.org's IIIF image service, and asks the model to correct the OCR against
the image. A page with no OCR is sent whole and transcribed from the image alone.

Files go to scans/IDENTIFIER/, which git ignores (CONVENTIONS.md section 11):
    nPAGE-ocr.html     the page's OCR, in hOCR
    nPAGE-greek.jpg    the image sent to the model
    nPAGE-greek.txt    the model's transcription

The transcription is a draft for the first pipeline stage and is read against
the page image before use. On PG 145 it had about 6 words in 100 wrong, most of
them in accents and breathings (phase-0-findings.md, 2026-12-07). The model
sometimes writes a stray character, Hangul or Arabic, in place of an accented
Greek letter. The tool retries once when that happens, reports any that remain
with their line, and then exits with status 1.

The server must accept the Anthropic Messages API with image input, as Splash
does. Requests use temperature 0 and no reasoning, which tested best.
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
import urllib.error
import urllib.request
from pathlib import Path

ARCHIVE = "https://archive.org/download"
IIIF = "https://iiif.archive.org/iiif"
USER_AGENT = "writings-of-the-greek-fathers transcribe_page.py"
GREEK_LETTER = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF]")
EXPECTED_CHARACTER = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u02B9\s.,;:·—–'’ʼ\-‐()\[\]«»\"“”!?]")
WORD_PATTERN = re.compile(r'class="ocrx_word"[^>]*title="bbox (\d+) (\d+) (\d+) (\d+)[^"]*"[^>]*>([^<]*)<')
PAGE_PATTERN = re.compile(r'class="ocr_page"[^>]*bbox 0 0 (\d+) (\d+)')
MARGIN = 40
MAXIMUM_OUTPUT_TOKENS = 16000
RETRY_TEMPERATURE = 0.3

INTRODUCTION = "This image is from a page of Migne's Patrologia Graeca. "
TYPEFACE = (
    "The typeface uses a cursive kappa (ϰ), which is κ, and a curled beta (ϐ), which is β; "
    "transcribe them as κ and β. "
)
RULES = (
    "Rules: transcribe exactly what is printed, with every accent, breathing, iota subscript and "
    "punctuation mark, in precomposed Unicode Greek. Do not correct, modernise, normalise or complete "
    "anything. Join a word hyphenated across a line break into one word. Leave out the marginal letters "
    "A B C D, column numbers, running heads, footnote reference numbers, footnotes and all Latin. "
    "Output only the Greek text as plain text, one printed paragraph per paragraph, with no commentary "
    "and no Markdown."
)
CORRECTION_PROMPT = (
    INTRODUCTION + "It shows the Greek column, and may take in Latin passages that run across the full "
    "width. Below the image is machine OCR of the same area. The OCR has many errors: κ read as χ or as "
    "Latin x, β read as δ, Latin letters inside Greek words, lost or wrong accents and breathings, words "
    "out of order, and stray Latin, footnote and margin text. " + TYPEFACE + "Using the image as the only "
    "authority, output the corrected text of all the Greek in the image, in reading order. " + RULES
    + "\n\nOCR:\n"
)
PAGE_PROMPT = (
    INTRODUCTION + "It is a full page, with a Greek column and a Latin translation column; some Latin "
    "passages and notes run across the full width. " + TYPEFACE + "Transcribe all the Greek text on the "
    "page, in reading order. " + RULES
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
    """The box (left, top, width, height) holding the Greek column, from the OCR's Greek words, and the
    OCR words inside it in reading order. None where the OCR has too few Greek words to place it."""
    page_width, page_height = map(int, PAGE_PATTERN.search(ocr).groups())
    words = [(int(x0), int(y0), int(x1), int(y1), html.unescape(text))
             for x0, y0, x1, y1, text in WORD_PATTERN.findall(ocr) if text.strip()]
    greek = [word for word in words if GREEK_LETTER.search(word[4])]
    if len(greek) < 20:
        return None
    centres = sorted((x0 + x1) / 2 for x0, y0, x1, y1, text in greek)
    greek_on_left = centres[len(centres) // 2] < page_width / 2
    column = [word for word in greek if ((word[0] + word[2]) / 2 < page_width / 2) == greek_on_left]
    lefts = sorted(word[0] for word in column)
    rights = sorted(word[2] for word in column)
    outlier = len(column) // 50
    left = max(0, lefts[outlier] - MARGIN)
    right = min(page_width, rights[-1 - outlier] + MARGIN)
    top = max(0, min(word[1] for word in column) - MARGIN)
    bottom = min(page_height, max(word[3] for word in column) + MARGIN)
    inside = [text for x0, y0, x1, y1, text in words
              if left <= (x0 + x1) / 2 <= right and top <= (y0 + y1) / 2 <= bottom]
    return (left, top, right - left, bottom - top), " ".join(inside)


def unexpected_characters(text):
    """Each character that is neither Greek nor punctuation, with its line number."""
    return [(number, character) for number, line in enumerate(text.splitlines(), 1)
            for character in line if not EXPECTED_CHARACTER.match(character)]


def ask(server, model, image, prompt, temperature):
    body = {
        "model": model,
        "max_tokens": MAXIMUM_OUTPUT_TOKENS,
        "temperature": temperature,
        "messages": [{"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg",
                                         "data": base64.standard_b64encode(image).decode("ascii")}},
            {"type": "text", "text": prompt},
        ]}],
    }
    request = urllib.request.Request(
        f"{server}/v1/messages", data=json.dumps(body).encode("utf-8"),
        headers={"content-type": "application/json", "anthropic-version": "2023-06-01",
                 "x-api-key": os.environ.get("ANTHROPIC_API_KEY", "local")})
    try:
        with urllib.request.urlopen(request, timeout=1800) as response:
            message = json.load(response)
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"the model server answered {error.code}: {error.read().decode('utf-8', 'replace')[:300]}")
    if message.get("stop_reason") == "max_tokens":
        raise RuntimeError("the model reached the output limit before finishing")
    text = "".join(block["text"] for block in message["content"] if block["type"] == "text").strip()
    # The model often keeps a line-end hyphen although told to join the word.
    return re.sub(r"(\w)[-‐]\s+(\w)", r"\1\2", text)


def default_model(server):
    with urllib.request.urlopen(f"{server}/v1/models", timeout=30) as response:
        return json.load(response)["data"][0]["id"]


def transcribe(identifier, page, directory, server, model):
    """Transcribe one page; return the number of unexpected characters left in the result."""
    ocr = page_ocr(identifier, page, directory)
    column = greek_column(ocr) if ocr else None
    image_path = directory / f"n{page}-greek.jpg"
    if column:
        (left, top, width, height), ocr_text = column
        image = cached(image_path, lambda: fetch(
            f"{IIIF}/{identifier}${page}/{left},{top},{width},{height}/full/0/default.jpg"))
        prompt = CORRECTION_PROMPT + ocr_text
        method = f"correcting the OCR against the Greek column ({width}x{height} pixels)"
    else:
        image = cached(image_path, lambda: fetch(f"{ARCHIVE}/{identifier}/page/n{page}.jpg"))
        prompt = PAGE_PROMPT
        method = "from the whole page image alone, the page has no usable OCR"
    if image is None:
        raise RuntimeError("archive.org has no image for this page")
    print(f"n{page}: {method} ...", flush=True)
    started = time.monotonic()
    text = ask(server, model, image, prompt, 0)
    if unexpected_characters(text):
        print(f"n{page}: unexpected characters, asking again at temperature {RETRY_TEMPERATURE} ...", flush=True)
        retry = ask(server, model, image, prompt, RETRY_TEMPERATURE)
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
    parser.add_argument("identifier", help="archive.org item, e.g. patrologicursus11migngoog")
    parser.add_argument("pages", nargs="+", type=int, help="archive.org page indexes, e.g. 340")
    parser.add_argument("--server", default="http://127.0.0.1:8000", help="model server (default: %(default)s)")
    parser.add_argument("--model", help="model name (default: the server's first model)")
    arguments = parser.parse_args()
    directory = Path("scans") / arguments.identifier
    directory.mkdir(parents=True, exist_ok=True)
    model = arguments.model or default_model(arguments.server)
    print(f"Model: {model}", flush=True)
    problems = 0
    for page in arguments.pages:
        try:
            problems += transcribe(arguments.identifier, page, directory, arguments.server, model)
        except (OSError, RuntimeError, ValueError) as error:
            print(f"n{page}: failed: {error}", flush=True)
            problems += 1
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
