"""Greek word forms that neither the Morpheus parser nor a body of Greek texts knows. In a transcription
most such forms are misread; the rest are names and late words, which a person passes over.

The parser and the texts are downloaded into references/, which git ignores (README.md):

    references/pymorpheus      Morpheus, the Perseus parser, ported to Python (MPL-2.0)
    references/First1KGreek    the Open Greek and Latin texts, among them Nikephoros's sources (CC-BY-SA-4.0)
    references/lexica          the Liddell-Scott-Jones lexicon, whose Greek counts as text (CC-BY-SA-4.0)

The forms of the texts are counted once, into references/attested-forms.tsv. Without the parser nothing
is reported.
"""
import functools
import re
import sys
import unicodedata
from pathlib import Path

import accentuation

REFERENCES = Path(__file__).resolve().parent.parent / "references"
PARSER = REFERENCES / "pymorpheus"
TEXTS = REFERENCES / "First1KGreek" / "data"
LEXICON = REFERENCES / "lexica" / "CTS_XML_TEI" / "perseus" / "pdllex" / "grc" / "lsj"
ATTESTED = REFERENCES / "attested-forms.tsv"
LEAST_OCCURRENCES = 2  # a form met once in the texts may be one of their own misreadings

GREEK_WORD = re.compile(f"[{accentuation.GREEK_LETTERS}][{accentuation.GREEK_LETTERS}{accentuation.COMBINING}]*"
                        f"[{accentuation.APOSTROPHES}]?")
BODY = re.compile(r"<body\b.*?</body>", re.S)
LEXICON_GREEK = re.compile(r'<(orth|foreign)\b[^>]*lang="greek"[^>]*>([^<]*)</\1>')
TAG = re.compile(r"<[^>]+>")
APOSTROPHE = "’"


def available():
    return PARSER.is_dir()


def citation(word):
    """The form as a dictionary lists it: lower case, the grave turned acute, the second accent an
    enclitic throws back dropped, and one kind of apostrophe."""
    elided = word[-1:] in accentuation.APOSTROPHES
    word = unicodedata.normalize("NFD", word.rstrip(accentuation.APOSTROPHES).lower())
    word = word.replace(accentuation.GRAVE, accentuation.ACUTE)
    accents = [position for position, character in enumerate(word) if character in accentuation.ACCENTS]
    if len(accents) == 2:
        word = word[:accents[1]] + word[accents[1] + 1:]
    return unicodedata.normalize("NFC", word) + (APOSTROPHE if elided else "")


def count_forms():
    """Count each form in the texts and the lexicon, and write the counts to ATTESTED."""
    parser = load_parser()
    counts = {}
    paths = sorted(TEXTS.glob("*/*/*grc*.xml")) if TEXTS.is_dir() else []
    lexicon_paths = sorted(LEXICON.glob("*.xml")) if LEXICON.is_dir() else []
    for number, path in enumerate(paths + lexicon_paths, 1):
        content = path.read_text(encoding="utf-8", errors="replace")
        if path.is_relative_to(LEXICON):
            text = " ".join(parser.beta_to_unicode(greek) for tag, greek in LEXICON_GREEK.findall(content))
        else:
            text = TAG.sub(" ", " ".join(BODY.findall(content)))
        text = accentuation.join_hyphens(unicodedata.normalize("NFC", text))
        for word in GREEK_WORD.findall(text):
            form = citation(word)
            counts[form] = counts.get(form, 0) + 1
        if number % 100 == 0 or number == len(paths) + len(lexicon_paths):
            print(f"counted the forms of {number} of {len(paths) + len(lexicon_paths)} files", file=sys.stderr,
                  flush=True)
    with ATTESTED.open("w", encoding="utf-8") as output:
        for form, count in sorted(counts.items()):
            output.write(f"{form}\t{count}\n")


@functools.cache
def load_parser():
    sys.path.insert(0, str(PARSER))
    import pymorpheus
    return pymorpheus


@functools.cache
def attested_forms():
    if not ATTESTED.exists():
        count_forms()
    forms = set()
    with ATTESTED.open(encoding="utf-8") as counts:
        for line in counts:
            form, count = line.rstrip("\n").split("\t")
            if int(count) >= LEAST_OCCURRENCES:
                forms.add(form)
    return forms


@functools.cache
def parses(word):
    parser = load_parser()
    form = citation(word)
    return bool(parser.lemmatize(form) or word[:1].isupper() and parser.lemmatize(form[:1].upper() + form[1:]))


def unknown(word):
    """Whether neither the texts nor the parser knows the word. False when the parser is not downloaded."""
    return available() and citation(word) not in attested_forms() and not parses(word)


if __name__ == "__main__":
    count_forms()
