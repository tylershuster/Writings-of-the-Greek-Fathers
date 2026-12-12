#!/usr/bin/env python3
"""Check every chapter file against CONVENTIONS.md. Exit status 1 on any failure.

Run from the repository root:  python3 tools/check_chapters.py
"""
import glob
import re
import sys
import unicodedata
from html.parser import HTMLParser

STATUSES = {"transcribed", "segmented", "annotated", "drafted", "checked", "revised", "final"}
CONFIDENCES = {"secure", "probable", "doubtful"}
NOTE_TYPES = {"grammar", "lexical", "source", "scripture", "textual", "latin", "historical"}
TENSES = {"present", "imperfect", "future", "aorist", "perfect", "pluperfect", "future-perfect"}
VOICES = {"active", "middle", "passive", "middle-passive"}
MOODS = {"indicative", "subjunctive", "optative", "imperative"}
PERSONS = {"first-person", "second-person", "third-person"}
CASES = {"nominative", "genitive", "dative", "accusative", "vocative"}
GENDERS = {"masculine", "feminine", "neuter"}
NUMBERS = {"singular", "dual", "plural"}
INDECLINABLES = {"preposition", "conjunction", "adverb", "particle", "interjection"}
DECLINED = {"noun", "adjective", "pronoun", "article"}
VOID_ELEMENTS = {"meta", "link", "input", "br", "img"}
KNOWN_LEMMAS = {
    line.split("\t")[0] for line in open("known-lemmas.tsv", encoding="utf-8").read().strip().split("\n")[1:]
}


def alternatives(values):
    return "(?:" + "|".join(sorted(values, key=len, reverse=True)) + ")"


PARSE_PATTERN = re.compile(
    "(?:"
    + alternatives(INDECLINABLES)
    + f"|verb-{alternatives(TENSES)}-{alternatives(VOICES)}-{alternatives(MOODS)}-{alternatives(PERSONS)}-{alternatives(NUMBERS)}"
    + f"|participle-{alternatives(TENSES)}-{alternatives(VOICES)}-{alternatives(CASES)}-{alternatives(GENDERS)}-{alternatives(NUMBERS)}"
    + f"|infinitive-{alternatives(TENSES)}-{alternatives(VOICES)}"
    + f"|{alternatives(DECLINED)}-{alternatives(CASES)}-{alternatives(GENDERS)}-{alternatives(NUMBERS)}"
    + r")\??"
)


class BalanceChecker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.open_elements = []
        self.problems = []

    def handle_starttag(self, tag, attributes):
        if tag not in VOID_ELEMENTS:
            self.open_elements.append(tag)

    def handle_endtag(self, tag):
        if not self.open_elements or self.open_elements.pop() != tag:
            self.problems.append(f"unbalanced closing tag </{tag}>")


def check_chapter(chapter_path):
    problems = []
    chapter_text = open(chapter_path, encoding="utf-8").read()
    if unicodedata.normalize("NFC", chapter_text) != chapter_text:
        problems.append("text is not in Unicode normalization form C")
    balance_checker = BalanceChecker()
    balance_checker.feed(chapter_text)
    problems += balance_checker.problems
    if balance_checker.open_elements:
        problems.append(f"unclosed elements: {balance_checker.open_elements}")

    author_directory, work_directory, book, chapter = re.search(
        r"([^/]+)/([^/]+)/book-(\d\d)/chapter-(\d\d)\.html$", chapter_path
    ).groups()
    surname = author_directory.split("-")[-1]
    expected_stem = f"{surname}-{work_directory}-book-{book}-chapter-{chapter}-sentence-"

    sections = re.findall(r"<section\b([^>]*)>(.*?)</section>", chapter_text, flags=re.S)
    if not sections:
        problems.append("no sentences found")
    seen_identifiers = set()
    for section_attributes, section_body in sections:
        identifier_match = re.search(r'id="([^"]+)"', section_attributes)
        identifier = identifier_match.group(1) if identifier_match else "(no identifier)"
        if 'class="sentence"' not in section_attributes:
            problems.append(f"{identifier}: section lacks class sentence")
        if not re.fullmatch(re.escape(expected_stem) + r"\d\d\d[a-z]?", identifier):
            problems.append(f"{identifier}: identifier does not match the file path")
        if identifier in seen_identifiers:
            problems.append(f"{identifier}: duplicate identifier")
        seen_identifiers.add(identifier)
        if not re.search(r'data-patrologia-graeca="\d{1,3}:\d{1,4}[A-D]"', section_attributes):
            problems.append(f"{identifier}: missing or malformed data-patrologia-graeca")
        if len(re.findall(r'<p lang="grc">', section_body)) != 1:
            problems.append(f"{identifier}: expected exactly one Greek paragraph")
        english_paragraphs = re.findall(r'<p lang="en"([^>]*)>', section_body)
        if len(english_paragraphs) != 1:
            problems.append(f"{identifier}: expected exactly one English paragraph")
        for english_attributes in english_paragraphs:
            status = re.search(r'data-status="([^"]*)"', english_attributes)
            confidence = re.search(r'data-confidence="([^"]*)"', english_attributes)
            if not status or status.group(1) not in STATUSES:
                problems.append(f"{identifier}: missing or unknown data-status")
            if not confidence or confidence.group(1) not in CONFIDENCES:
                problems.append(f"{identifier}: missing or unknown data-confidence")
        for note_type in re.findall(r'<aside class="note" data-type="([^"]*)"', section_body):
            if note_type not in NOTE_TYPES:
                problems.append(f"{identifier}: unknown note type {note_type}")
        words = re.findall(r'<span class="word( known)?"([^>]*)>([^<]*)</span>', section_body)
        for known_marker, other_attributes, form in words:
            word_attributes = known_marker + other_attributes
            is_known = word_attributes.startswith(" known")
            has_annotation = "data-lemma=" in word_attributes
            if is_known:
                lemma = re.search(r'data-lemma="([^"]*)"', word_attributes)
                if not lemma or lemma.group(1) not in KNOWN_LEMMAS:
                    problems.append(f"{identifier}: known word {form} lacks a lemma from known-lemmas.tsv")
                if "data-parse=" in word_attributes or "data-gloss=" in word_attributes:
                    problems.append(f"{identifier}: known word {form} carries a parse or gloss")
            if not is_known:
                parse = re.search(r'data-parse="([^"]*)"', word_attributes)
                if not (has_annotation and parse and 'data-gloss="' in word_attributes):
                    problems.append(f"{identifier}: {form} lacks lemma, parse or gloss")
                elif not PARSE_PATTERN.fullmatch(parse.group(1)):
                    problems.append(f"{identifier}: {form} has a parse outside the vocabulary: {parse.group(1)}")
                if 'tabindex="0"' not in word_attributes:
                    problems.append(f"{identifier}: {form} lacks tabindex")
    return problems


def main():
    chapter_paths = sorted(glob.glob("*/*/book-[0-9][0-9]/chapter-[0-9][0-9].html"))
    failure_count = 0
    for chapter_path in chapter_paths:
        for problem in check_chapter(chapter_path):
            print(f"{chapter_path}: {problem}")
            failure_count += 1
    print(f"{len(chapter_paths)} chapter files checked, {failure_count} problems")
    sys.exit(1 if failure_count else 0)


if __name__ == "__main__":
    main()
