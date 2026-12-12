#!/usr/bin/env python3
"""Write the generated part of each chapter digest, and the Greek word count of each chapter in status.tsv.

Run from the repository root:  python3 tools/update_chapter_tables.py

Chapters are taken in the order of the work, book by book. For each, the digest lists the lemmas met there
for the first time that are not in known-lemmas.tsv, and the forms met there for the first time of lemmas
met in an earlier chapter, each with the sentence where it first occurs. Everything in the digest from the
heading "## Constructions met" on is written by hand and kept as it is.
"""
import csv
import glob
import html
import re
from pathlib import Path

from build_chapter import normalise_form, read_table

CONSTRUCTIONS_HEADING = "## Constructions met"
CHAPTER_PATTERN = re.compile(r"([^/]+)/([^/]+)/book-(\d\d)/chapter-(\d\d)\.html$")
SECTION_PATTERN = re.compile(r'<section class="sentence" id="[^"]*-sentence-([0-9a-z]+)"[^>]*>(.*?)</section>', re.S)
WORD_PATTERN = re.compile(r'<span class="word[^"]*"[^>]*data-lemma="([^"]*)"[^>]*>([^<]*)</span>')
TITLE_PATTERN = re.compile(r"<title>([^<]*)</title>")


def chapter_words(chapter_text):
    """(sentence number, lemma, form) for each Greek word of the chapter, in order."""
    return [(number, html.unescape(lemma), html.unescape(form))
            for number, body in SECTION_PATTERN.findall(chapter_text)
            for lemma, form in WORD_PATTERN.findall(body)]


def generated_part(title, words, new_lemmas, new_forms):
    numbers = sorted({number for number, lemma, form in words})
    lines = [
        f"# Digest: {title}",
        "",
        f"Covers sentences {numbers[0]}-{numbers[-1]}, {len(words)} Greek words. This part is written by "
        "`tools/update_chapter_tables.py`.",
        "",
        "## New lemmas",
        "",
        f"{len(new_lemmas)} lemmas not in `known-lemmas.tsv` are met here for the first time in the work.",
        "",
        "| Lemma | First at |",
        "|---|---|",
        *(f"| {lemma} | {number} |" for lemma, number in new_lemmas),
        "",
        "## New forms",
        "",
        f"{len(new_forms)} forms of lemmas met in an earlier chapter are met here for the first time.",
        "",
        "| Form | Lemma | First at |",
        "|---|---|---|",
        *(f"| {form} | {lemma} | {number} |" for form, lemma, number in new_forms),
        "",
    ]
    return "\n".join(lines)


def main():
    known_lemmas = read_table("known-lemmas.tsv")
    chapter_paths = sorted(glob.glob("*/*/book-[0-9][0-9]/chapter-[0-9][0-9].html"),
                           key=lambda path: CHAPTER_PATTERN.search(path).groups())
    met_lemmas, met_forms, word_counts = set(), set(), {}
    for chapter_path in chapter_paths:
        author, work, book, chapter = CHAPTER_PATTERN.search(chapter_path).groups()
        identifier = f"{author.split('-')[-1]}-{work}-book-{book}-chapter-{chapter}"
        chapter_text = Path(chapter_path).read_text(encoding="utf-8")
        words = chapter_words(chapter_text)
        new_lemmas, new_forms, listed_lemmas, listed_forms = [], [], set(), set()
        for number, lemma, form in words:
            key = (lemma, normalise_form(form))
            if lemma not in met_lemmas and lemma not in known_lemmas and lemma not in listed_lemmas:
                new_lemmas.append((lemma, number))
                listed_lemmas.add(lemma)
            if lemma in met_lemmas and key not in met_forms and key not in listed_forms:
                new_forms.append((form, lemma, number))
                listed_forms.add(key)
        met_lemmas |= {lemma for number, lemma, form in words}
        met_forms |= {(lemma, normalise_form(form)) for number, lemma, form in words}
        word_counts[identifier] = len(words)

        digest_path = Path("digests") / f"{identifier}.md"
        title = html.unescape(TITLE_PATTERN.search(chapter_text).group(1))
        handwritten = CONSTRUCTIONS_HEADING + "\n"
        if digest_path.exists():
            existing = digest_path.read_text(encoding="utf-8")
            if CONSTRUCTIONS_HEADING in existing:
                handwritten = existing[existing.index(CONSTRUCTIONS_HEADING):]
        digest_path.parent.mkdir(exist_ok=True)
        digest_path.write_text(generated_part(title, words, new_lemmas, new_forms) + "\n" + handwritten,
                               encoding="utf-8")
        print(f"{digest_path}: {len(new_lemmas)} new lemmas, {len(new_forms)} new forms", flush=True)

    with open("status.tsv", encoding="utf-8", newline="") as table:
        rows = list(csv.reader(table, delimiter="\t"))
    column = rows[0].index("greek_words")
    for row in rows[1:]:
        if row and row[0] in word_counts:
            row[column] = str(word_counts[row[0]])
    with open("status.tsv", "w", encoding="utf-8", newline="") as table:
        csv.writer(table, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, escapechar="\\").writerows(rows)
    print(f"status.tsv: word counts of {len(word_counts)} chapters written")


if __name__ == "__main__":
    main()
