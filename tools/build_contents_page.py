#!/usr/bin/env python3
"""Rebuild index.html, the contents page, from the chapter files, status.tsv and pages.tsv.

Run from the repository root:  python3 tools/build_contents_page.py

For each book with a chapter begun, the page shows how many of the book's pages
(its Greek columns, one to a plate) have a machine transcription in pages.tsv
and how many are translated whole or in part, page by page, and lists every
chapter of the book. A page is translated in part when the chapter files cover
some of its marginal-letter bands and not all of them.
"""
import collections
import csv
import glob
import html
import re

import plates
from update_stylesheet_version import stamp

# Each work: directory, the identifier prefix of its rows in status.tsv, title as HTML, where it stands
# in the Patrologia Graeca, and how many books it has.
WORKS = [
    (
        "nikephoros-kallistos-xanthopoulos/ecclesiastical-history",
        "xanthopoulos-ecclesiastical-history",
        "Nikephoros Kallistos Xanthopoulos, <cite>Ecclesiastical History</cite>",
        "Patrologia Graeca 145-147",
        18,
    ),
]

STATUSES_READ_BY_A_PERSON = ("revised", "final")
PAGE_STATES = {
    "translated": "translated",
    "partial": "translated in part",
    "transcribed": "transcribed, not translated",
    "untouched": "not yet transcribed",
}
SENTENCE_PATTERN = re.compile(r'<section class="sentence" id="([^"]+)" data-patrologia-graeca="([^"]+)"')


def read_tab_separated(path):
    with open(path, encoding="utf-8", newline="") as table_file:
        return list(csv.DictReader(table_file, delimiter="\t"))


def read_chapter(chapter_path):
    chapter_text = open(chapter_path, encoding="utf-8").read()
    sentences = [(identifier, plates.parse_reference(reference)) for identifier, reference in SENTENCE_PATTERN.findall(chapter_text)]
    return {
        "path": chapter_path,
        "sentences": sentences,
        "status_counts": collections.Counter(re.findall(r'data-status="([^"]+)"', chapter_text)),
        "is_incomplete": "This file is incomplete" in chapter_text,
    }


def band_index(column, band):
    """A position that orders bands across columns: four to a column."""
    return column * 4 + plates.BANDS.index(band)


def covered_bands(chapter):
    """Every band, as band_index values, from the chapter's first sentence to its last, inclusive."""
    if not chapter["sentences"]:
        return range(0)
    _, (_, first_column, first_band) = chapter["sentences"][0]
    _, (_, last_column, last_band) = chapter["sentences"][-1]
    return range(band_index(first_column, first_band), band_index(last_column, last_band) + 1)


def sentence_links(chapter):
    """For each Greek column the chapter covers, the address of the sentence being read at its top."""
    links = {}
    volume = chapter["sentences"][0][1][0] if chapter["sentences"] else None
    covered = covered_bands(chapter)
    for column in plates.greek_columns(volume, covered.start // 4, (covered.stop - 1) // 4) if covered else []:
        reading = [identifier for identifier, (_, sentence_column, _) in chapter["sentences"] if sentence_column <= column]
        beginning = [identifier for identifier, (_, sentence_column, _) in chapter["sentences"] if sentence_column == column]
        identifier = beginning[0] if beginning else reading[-1]
        links[(volume, column)] = f"{chapter['path']}#{identifier}"
    return links


def page_state(volume, column, covered, transcriptions):
    bands = sum(1 for band in range(4) if (volume, column * 4 + band) in covered)
    if bands == 4:
        return "translated"
    if bands:
        return "partial"
    if (volume, column) in transcriptions:
        return "transcribed"
    return "untouched"


def figure(label, value, detail=""):
    detail_html = f'<span class="detail">{detail}</span>' if detail else ""
    return f'<div class="figure"><dt>{label}</dt><dd><span class="value">{value}</span>{detail_html}</dd></div>'


def build_page_strip(pages):
    cells = []
    for volume, column, state, address, transcription in pages:
        plate = plates.find_plate(volume, column)
        where = f"Column {column}" + (f", page n{plate[1]}" if plate else "")
        description = PAGE_STATES[state]
        if state == "transcribed" and transcription == "read":
            description = "read by the first model, not yet corrected"
        title = f"{where}: {description}"
        if address:
            cells.append(f'<li class="{state}"><a href="{html.escape(address)}" title="{title}" aria-label="{title}"></a></li>')
        else:
            cells.append(f'<li class="{state}" title="{title}" aria-label="{title}"></li>')
    legend = "".join(
        f'<li><span class="swatch {state}"></span>{description}</li>' for state, description in PAGE_STATES.items()
    )
    return [
        '<ol class="page-strip" aria-label="Pages of the book, one to a Greek column, in order">',
        *cells,
        "</ol>",
        f'<ul class="legend">{legend}</ul>',
    ]


def build_book(book_number, status_rows, chapters, covered, links, transcriptions):
    volume = int(status_rows[0]["volume"])
    first_column = min(int(row["patrologia_graeca_start"]) for row in status_rows if row["patrologia_graeca_start"])
    last_column = max(int(row["patrologia_graeca_end"] or row["patrologia_graeca_start"]) for row in status_rows if row["patrologia_graeca_start"])
    pages = []
    for column in plates.greek_columns(volume, first_column, last_column):
        state = page_state(volume, column, covered, transcriptions)
        address = links.get((volume, column))
        if address is None:
            plate = plates.find_plate(volume, column)
            address = plates.page_address(plate[0], plate[1]) if plate else ""
        pages.append((volume, column, state, address, transcriptions.get((volume, column), "")))
    state_counts = collections.Counter(state for _, _, state, _, _ in pages)
    transcribed_count = sum(1 for _, column, _, _, _ in pages if (volume, column) in transcriptions)
    book_chapters = [chapters[(book_number, int(row["chapter"]))] for row in status_rows if (book_number, int(row["chapter"])) in chapters]
    sentence_count = sum(len(chapter["sentences"]) for chapter in book_chapters)
    read_count = sum(chapter["status_counts"][status] for chapter in book_chapters for status in STATUSES_READ_BY_A_PERSON)
    page_count = len(pages)

    lines = [
        f'<section class="book" id="book-{book_number:02d}">',
        f"<h3>Book {book_number}</h3>",
        f'<p class="metadata">Patrologia Graeca {volume}, columns {first_column}-{last_column}: '
        f"{page_count} pages of Greek in {len(status_rows)} chapters, {len(book_chapters)} begun.</p>",
        '<dl class="figures">',
        figure("Pages transcribed", transcribed_count, f"of {page_count}"),
        figure("Pages translated", state_counts["translated"], f"and {state_counts['partial']} in part"),
        figure("Sentences translated", sentence_count, f"in {len(book_chapters)} chapters"),
        figure("Sentences read by a person", read_count, f"of {sentence_count}"),
        "</dl>",
        *build_page_strip(pages),
        '<table class="chapters">',
        "<thead><tr><th>Chapter</th><th>Columns</th><th>Pages transcribed</th><th>Sentences</th>"
        "<th>Read by a person</th><th>Stage</th></tr></thead>",
        "<tbody>",
    ]
    for row in status_rows:
        chapter_number = int(row["chapter"])
        chapter = chapters.get((book_number, chapter_number))
        start = int(row["patrologia_graeca_start"]) if row["patrologia_graeca_start"] else None
        end = int(row["patrologia_graeca_end"]) if row["patrologia_graeca_end"] else start
        chapter_pages = plates.greek_columns(volume, start, end) if start else []
        chapter_transcribed = sum(1 for column in chapter_pages if (volume, column) in transcriptions)
        stage = row["stage"] or "not begun"
        if chapter:
            _, (_, first_sentence_column, first_band) = chapter["sentences"][0]
            _, (_, last_sentence_column, last_band) = chapter["sentences"][-1]
            columns = f"{first_sentence_column}{first_band}-{last_sentence_column}{last_band}"
            name = f'<a href="{html.escape(chapter["path"])}">{chapter_number}</a>'
            sentences = str(len(chapter["sentences"]))
            read = str(sum(chapter["status_counts"][status] for status in STATUSES_READ_BY_A_PERSON))
            if chapter["is_incomplete"]:
                stage += ", file incomplete"
        else:
            columns = f"{start}-{end}" if start else ""
            name = str(chapter_number)
            sentences = read = ""
        row_class = "begun" if chapter else "not-begun"
        lines.append(
            f'<tr class="{row_class}"><td>{name}</td><td>{columns}</td>'
            f"<td>{chapter_transcribed} of {len(chapter_pages)}</td><td>{sentences}</td><td>{read}</td><td>{stage}</td></tr>"
        )
    lines += ["</tbody>", "</table>", "</section>"]
    return lines


def build_work(work_directory, status_prefix, work_title, work_location, book_count, status_rows, transcriptions):
    chapters = {}
    for chapter_path in sorted(glob.glob(f"{work_directory}/book-[0-9][0-9]/chapter-[0-9][0-9].html")):
        book_number, chapter_number = re.search(r"/book-(\d\d)/chapter-(\d\d)\.html", chapter_path).groups()
        chapters[(int(book_number), int(chapter_number))] = read_chapter(chapter_path)

    covered = set()
    links = {}
    for chapter in chapters.values():
        if chapter["sentences"]:
            volume = chapter["sentences"][0][1][0]
            covered.update((volume, band) for band in covered_bands(chapter))
            links.update(sentence_links(chapter))

    books = collections.defaultdict(list)
    for row in status_rows:
        if row["identifier"].startswith(f"{status_prefix}-book-") and row["chapter"]:
            books[int(row["book"])].append(row)

    lines = [
        '<section class="work">',
        f"<h2>{work_title}</h2>",
        f'<p class="metadata">{work_location}, in {book_count} books.</p>',
    ]
    books_not_begun = []
    for book_number in sorted(books):
        if any((book_number, int(row["chapter"])) in chapters for row in books[book_number]):
            lines += build_book(book_number, books[book_number], chapters, covered, links, transcriptions)
        else:
            books_not_begun.append(book_number)
    not_inventoried = [number for number in range(1, book_count + 1) if number not in books]
    if books_not_begun:
        lines.append(f'<p class="metadata">Not yet begun: books {describe_numbers(books_not_begun)}.</p>')
    if not_inventoried:
        lines.append(
            f'<p class="metadata">Chapters not yet listed in <code>status.tsv</code>: books {describe_numbers(not_inventoried)}.</p>'
        )
    lines.append("</section>")
    return lines


def describe_numbers(numbers):
    """[2, 3, 4, 7] -> '2-4, 7'."""
    runs = []
    for number in numbers:
        if runs and number == runs[-1][1] + 1:
            runs[-1][1] = number
        else:
            runs.append([number, number])
    return ", ".join(str(first) if first == last else f"{first}-{last}" for first, last in runs)


def main():
    status_rows = read_tab_separated("status.tsv")
    transcriptions = {
        (int(row["volume"]), int(row["greek_column"])): row["transcription"] for row in read_tab_separated("pages.tsv")
    }
    listings = []
    for work in WORKS:
        listings.extend(build_work(*work, status_rows, transcriptions))
    newline = "\n"
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Writings of the Greek Fathers</title>
<link rel="stylesheet" href="style.css">
</head>
<body class="contents">
<header>
<h1>Writings of the Greek Fathers</h1>
<p>An annotated English translation of Migne's Patrologia Graeca, in progress. A language model
transcribes, annotates and drafts; a human translator revises every sentence against the Greek.
A sentence counts as read by a person only when its status is <code>revised</code> or <code>final</code>.</p>
<p>A separate survey records <a href="existing-translations/">which volumes of the Patrologia Graeca already exist in English</a>.</p>
</header>
<main>
{newline.join(listings)}
</main>
<footer>
<p class="metadata">Dedicated to the public domain under CC0 1.0.
<a href="https://github.com/tylershuster/Writings-of-the-Greek-Fathers">Source, plan and conventions</a>.</p>
</footer>
</body>
</html>
"""
    open("index.html", "w", encoding="utf-8").write(stamp(page))
    print("index.html written")


if __name__ == "__main__":
    main()
