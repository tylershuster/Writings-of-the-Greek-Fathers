#!/usr/bin/env python3
"""Rebuild index.html, the contents page, from the chapter files.

Run from the repository root:  python3 tools/build_contents_page.py
"""
import collections
import glob
import html
import re

# Each work: directory, title as HTML, and where it stands in the Patrologia Graeca.
WORKS = [
    (
        "nikephoros-kallistos-xanthopoulos/ecclesiastical-history",
        "Nikephoros Kallistos Xanthopoulos, <cite>Ecclesiastical History</cite>",
        "Patrologia Graeca 145-147",
    ),
]

STATUSES_READ_BY_A_PERSON = ("revised", "final")


def read_chapter(chapter_path):
    chapter_text = open(chapter_path, encoding="utf-8").read()
    sentences = re.findall(
        r'<section class="sentence" id="([^"]+)" data-patrologia-graeca="([^"]+)"',
        chapter_text,
    )
    status_counts = collections.Counter(re.findall(r'data-status="([^"]+)"', chapter_text))
    return {
        "sentence_count": len(sentences),
        "first_column": sentences[0][1] if sentences else "",
        "last_column": sentences[-1][1] if sentences else "",
        "status_counts": status_counts,
        "is_incomplete": "This file is incomplete" in chapter_text,
    }


def build_work_listing(work_directory, work_title, work_location):
    listing = [f'<h2>{work_title}</h2>\n<p class="metadata">{work_location}</p>']
    chapter_paths = sorted(glob.glob(f"{work_directory}/book-[0-9][0-9]/chapter-[0-9][0-9].html"))
    if not chapter_paths:
        listing.append("<p>Nothing yet.</p>")
        return listing
    listing.append(
        "<table>\n<thead><tr><th>Book</th><th>Chapter</th><th>Patrologia Graeca columns</th>"
        "<th>Sentences</th><th>Read by a person</th><th>Machine draft only</th><th>Note</th></tr></thead>\n<tbody>"
    )
    for chapter_path in chapter_paths:
        chapter = read_chapter(chapter_path)
        book_number, chapter_number = re.search(r"/book-(\d\d)/chapter-(\d\d)\.html", chapter_path).groups()
        read_by_a_person = sum(chapter["status_counts"][status] for status in STATUSES_READ_BY_A_PERSON)
        machine_draft_only = chapter["sentence_count"] - read_by_a_person
        note = "chapter not yet complete" if chapter["is_incomplete"] else ""
        listing.append(
            f'<tr><td>{int(book_number)}</td><td><a href="{html.escape(chapter_path)}">{int(chapter_number)}</a></td>'
            f'<td>{chapter["first_column"]} to {chapter["last_column"]}</td><td>{chapter["sentence_count"]}</td>'
            f"<td>{read_by_a_person}</td><td>{machine_draft_only}</td><td>{note}</td></tr>"
        )
    listing.append("</tbody>\n</table>")
    return listing


def main():
    listings = []
    for work_directory, work_title, work_location in WORKS:
        listings.extend(build_work_listing(work_directory, work_title, work_location))
    newline = "\n"
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Writings of the Greek Fathers</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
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
    open("index.html", "w", encoding="utf-8").write(page)
    print("index.html written")


if __name__ == "__main__":
    main()
