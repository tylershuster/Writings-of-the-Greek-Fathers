#!/usr/bin/env python3
"""Check every chapter file against CONVENTIONS.md. Exit status 1 on any failure.

Besides the markup, it checks that every capitalised lemma is in names.tsv or glossary.tsv, that every
known word's form is in known-word-forms.tsv under its lemma, and that the stage in status.tsv is not
ahead of the lowest status of the chapter's sentences.

Also warn of an article, pronoun, preposition, conjunction or particle annotated in full although its
form is in known-word-forms.tsv under the same lemma: such a word is not hard for a reader of the New
Testament and is left unannotated (CONVENTIONS.md section 9).

Also warn of a colon in the Greek, which in this typeface is most often a broken iota; and of a lemma in
lower case that is neither parsed nor attested, which is most often misspelt.

Also warn of each Greek word that breaks a rule of accentuation or breathing (tools/accentuation.py),
or, where the downloads in references/ exist, whose form is neither parsed nor attested
(tools/morphology.py), unless a textual note of its sentence names it or its lemma is in names.tsv. Such a
word is most often misread, and is checked against the page image. Warnings do not change the exit status.

Run from the repository root:  python3 tools/check_chapters.py
"""
import glob
import html
import re
import sys
import unicodedata
from html.parser import HTMLParser

import accentuation
import morphology
from build_chapter import normalise_form, read_table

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
STANDALONE_TAGS = {"preposition", "conjunction", "adverb", "particle", "interjection", "numeral"}
DECLINED = {"noun", "adjective", "pronoun", "article"}
VOID_ELEMENTS = {"meta", "link", "input", "br", "img"}
KNOWN_LEMMAS = {
    line.split("\t")[0] for line in open("known-lemmas.tsv", encoding="utf-8").read().strip().split("\n")[1:]
}
NAMES = {line.split("\t")[0] for line in open("names.tsv", encoding="utf-8").read().strip().split("\n")[1:]}
GLOSSARY_TERMS = {
    line.split("\t")[0] for line in open("glossary.tsv", encoding="utf-8").read().strip().split("\n")[1:]
}
KNOWN_FORMS = read_table("known-word-forms.tsv")
SIMPLE_CLASSES = {"article", "pronoun", "preposition", "conjunction", "particle"}
STATUS_ORDER = ["transcribed", "segmented", "annotated", "drafted", "checked", "revised", "final"]


def alternatives(values):
    return "(?:" + "|".join(sorted(values, key=len, reverse=True)) + ")"


PARSE_PATTERN = re.compile(
    "(?:"
    + alternatives(STANDALONE_TAGS)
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


def table_stages():
    """The stage recorded in status.tsv for each chapter identifier."""
    with open("status.tsv", encoding="utf-8") as table:
        rows = [line.rstrip("\n").split("\t") for line in table]
    stage = rows[0].index("stage")
    return {row[0]: row[stage] for row in rows[1:] if len(row) > stage}


STAGES = table_stages()


def check_chapter(chapter_path):
    """The chapter's problems, which fail the check, and its warnings."""
    problems, warnings = [], []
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
    statuses = [status for status in re.findall(r'<p lang="en" data-status="([^"]*)"', chapter_text)
                if status in STATUS_ORDER]
    chapter_identifier = f"{surname}-{work_directory}-book-{book}-chapter-{chapter}"
    recorded = STAGES.get(chapter_identifier)
    if statuses and recorded in STATUS_ORDER:
        lowest = min(statuses, key=STATUS_ORDER.index)
        if STATUS_ORDER.index(recorded) > STATUS_ORDER.index(lowest):
            problems.append(f"status.tsv gives the stage {recorded}, but a sentence is only {lowest}")
    elif statuses:
        problems.append(f"status.tsv has no stage for {chapter_identifier}")
    seen_identifiers = set()
    unparsed_lemmas = set()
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
        textual_notes = " ".join(
            re.findall(r'<aside class="note" data-type="textual">(.*?)</aside>', section_body, re.S))
        for greek in re.findall(r'<p lang="grc">(.*?)</p>', section_body, re.S):
            text = unicodedata.normalize("NFC", html.unescape(re.sub(r"<[^>]+>", "", greek)))
            names = {html.unescape(form) for lemma, form in re.findall(r'data-lemma="([^"]*)"[^>]*>([^<]*)<', greek)
                     if lemma in NAMES}
            if ":" in text:
                warnings.append(f"{identifier}: a colon in the Greek; in this typeface it is most often a broken iota")
            broken = set()
            for offset, word, problem in accentuation.problems(text, page=False):
                if word not in textual_notes:
                    warnings.append(f"{identifier}: {word}: {problem}")
                    broken.add(word)
            for word in morphology.GREEK_WORD.findall(text):
                bare = word.rstrip(accentuation.APOSTROPHES)
                if (bare not in broken | names and bare not in textual_notes and not word.isupper()
                        and morphology.unknown(word)):
                    warnings.append(f"{identifier}: {word}: neither parsed nor attested")
        words = re.findall(r'<span class="word( known)?"([^>]*)>([^<]*)</span>', section_body)
        for known_marker, other_attributes, form in words:
            word_attributes = known_marker + other_attributes
            is_known = word_attributes.startswith(" known")
            has_annotation = "data-lemma=" in word_attributes
            lemma_match = re.search(r'data-lemma="([^"]*)"', word_attributes)
            lemma = html.unescape(lemma_match.group(1)) if lemma_match else None
            if lemma and lemma[:1].isupper() and lemma not in NAMES and lemma not in GLOSSARY_TERMS:
                problems.append(f"{identifier}: capitalised lemma {lemma} is in neither names.tsv nor glossary.tsv")
            elif (lemma and lemma[:1].islower() and " " not in lemma and "ʹ" not in lemma
                  and lemma not in unparsed_lemmas
                  and morphology.unknown(lemma)):
                unparsed_lemmas.add(lemma)
                warnings.append(f"{identifier}: lemma {lemma} is neither parsed nor attested")
            if is_known:
                if not lemma or lemma not in KNOWN_LEMMAS:
                    problems.append(f"{identifier}: known word {form} lacks a lemma from known-lemmas.tsv")
                elif KNOWN_FORMS.get(normalise_form(html.unescape(form))) != lemma:
                    problems.append(f"{identifier}: known word {form} is not in known-word-forms.tsv under {lemma}")
                if "data-parse=" in word_attributes or "data-gloss=" in word_attributes:
                    problems.append(f"{identifier}: known word {form} carries a parse or gloss")
            if not is_known:
                parse = re.search(r'data-parse="([^"]*)"', word_attributes)
                if not (has_annotation and parse and 'data-gloss="' in word_attributes):
                    problems.append(f"{identifier}: {form} lacks lemma, parse or gloss")
                elif not PARSE_PATTERN.fullmatch(parse.group(1)):
                    problems.append(f"{identifier}: {form} has a parse outside the vocabulary: {parse.group(1)}")
                elif (parse.group(1).split("-")[0] in SIMPLE_CLASSES and lemma in KNOWN_LEMMAS
                      and KNOWN_FORMS.get(normalise_form(html.unescape(form))) == lemma):
                    warnings.append(f"{identifier}: {form} is annotated, but its form is in known-word-forms.tsv")
                if 'tabindex="0"' not in word_attributes:
                    problems.append(f"{identifier}: {form} lacks tabindex")
    return problems, warnings


def main():
    chapter_paths = sorted(glob.glob("*/*/book-[0-9][0-9]/chapter-[0-9][0-9].html"))
    failure_count = warning_count = 0
    for chapter_path in chapter_paths:
        problems, warnings = check_chapter(chapter_path)
        for problem in problems:
            print(f"{chapter_path}: {problem}")
        for warning in warnings:
            print(f"{chapter_path}: warning: {warning}")
        failure_count += len(problems)
        warning_count += len(warnings)
    unchecked = "" if morphology.available() else "; word forms not checked, as references/ lacks the downloads"
    print(f"{len(chapter_paths)} chapter files checked, {failure_count} problems, {warning_count} warnings{unchecked}")
    sys.exit(1 if failure_count else 0)


if __name__ == "__main__":
    main()
