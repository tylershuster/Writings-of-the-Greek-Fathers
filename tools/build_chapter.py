#!/usr/bin/env python3
"""Build a chapter HTML file from a machine-draft JSON file.

Run from the repository root:
    python3 tools/build_chapter.py machine-drafts/NAME.json [--force]

The chapter HTML is the canonical text once it exists. This tool creates it, or
recreates it while it is still wholly a machine draft. It refuses to overwrite a
chapter in which any sentence has the status "revised" or "final", unless
--force is given, because that would discard a person's work.

Greek token syntax inside the "greek" field of each sentence:
    form                      a known word: its form must be in known-word-forms.tsv
                              and its lemma in known-lemmas.tsv; it carries its
                              lemma only
    form{lemma|parse|gloss}   an annotated word
    form{}                    repeat the annotation given earlier in the chapter
                              to the same form
Punctuation may touch a word on either side; it is placed outside the span.
"""
import html
import json
import os
import re
import sys
import unicodedata

import plates
from update_stylesheet_version import stamp

TOKEN_PATTERN = re.compile(r"([^\s{}]+)(\{[^}]*\})?([^\s{}]*)")
EDGE_PUNCTUATION_PATTERN = re.compile(r"([\[\(«]*)(.*?)([\]\),.;·:»]*)")
STATUSES_READ_BY_A_PERSON = ("revised", "final")
SCAN_IMAGE_WIDTHS = (1000, 2000)


def normalise_form(form):
    """Lower case, with a grave accent turned to acute, so one table row serves both."""
    decomposed = unicodedata.normalize("NFD", form.lower()).replace("\u0300", "\u0301")
    return unicodedata.normalize("NFC", decomposed)


def read_table(path):
    rows = [line.split("\t") for line in open(path, encoding="utf-8").read().strip().split("\n")[1:]]
    return {row[0]: row[1] for row in rows if len(row) >= 2}


def build_greek_paragraph(greek_source, earlier_annotations, sentence_number, known_forms, known_lemmas):
    pieces = []
    for word_with_punctuation, annotation, trailing in TOKEN_PATTERN.findall(greek_source):
        leading, form, closing = EDGE_PUNCTUATION_PATTERN.fullmatch(word_with_punctuation).groups()
        closing += trailing
        if not form:
            pieces.append(html.escape(leading + closing))
            continue
        if not annotation:
            lemma = known_forms.get(normalise_form(form))
            if lemma is None:
                raise SystemExit(f"sentence {sentence_number}: {form} is unannotated and not in known-word-forms.tsv")
            if lemma not in known_lemmas:
                raise SystemExit(f"sentence {sentence_number}: {form} has lemma {lemma}, which is not in known-lemmas.tsv")
            pieces.append(f'{leading}<span class="word known" data-lemma="{html.escape(lemma)}">{form}</span>{closing}')
            continue
        annotation_body = annotation[1:-1]
        if annotation_body == "":
            if form not in earlier_annotations:
                raise SystemExit(f"sentence {sentence_number}: no earlier annotation to repeat for {form}")
            annotation_body = earlier_annotations[form]
        lemma, parse, gloss = annotation_body.split("|")
        earlier_annotations[form] = annotation_body
        pieces.append(
            f'{leading}<span class="word" tabindex="0" data-lemma="{html.escape(lemma)}" '
            f'data-parse="{parse}" data-gloss="{html.escape(gloss)}">{form}</span>{closing}'
        )
    return " ".join(pieces)


def build_scan_column(draft):
    """The plates holding the chapter's Greek columns, for the scan column beside the text."""
    volume, first_column, _ = plates.parse_reference(draft["sentences"][0]["patrologia_graeca"])
    _, last_column, _ = plates.parse_reference(draft["sentences"][-1]["patrologia_graeca"])
    lines = ['<aside class="scans" aria-label="Page scans">', "<h2>Scan</h2>"]
    for column in plates.greek_columns(volume, first_column, last_column):
        plate = plates.find_plate(volume, column)
        if plate is None:
            continue
        identifier, page, side = plate
        source_set = ", ".join(f"{plates.image_address(identifier, page, width)} {width}w" for width in SCAN_IMAGE_WIDTHS)
        lines += [
            f'<figure class="scan" data-patrologia-graeca-column="{volume}:{column}" data-greek-side="{side}">',
            f'  <div class="plate"><a href="{plates.page_address(identifier, page)}">'
            f'<img src="{plates.image_address(identifier, page, SCAN_IMAGE_WIDTHS[0])}" srcset="{source_set}" '
            f'sizes="60vw" loading="lazy" alt="Page n{page} of the scan, Greek column {column} on the {side}"></a></div>',
            f'  <figcaption>Column {column}, page n{page} at archive.org</figcaption>',
            "</figure>",
        ]
    lines.append("</aside>")
    return lines


def build_chapter(draft):
    identifier_stem = f'{draft["identifier_prefix"]}-book-{draft["book"]:02d}-chapter-{draft["chapter"]:02d}'
    lines = [
        "<!DOCTYPE html>",
        '<html lang="en">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f'<title>{html.escape(draft["plain_title"])}</title>',
        '<link rel="stylesheet" href="../../../style.css">',
        '<script src="../../../scans.js" defer></script>',
        "</head>",
        '<body class="chapter">',
        "<header>",
        '<nav><a href="../../../index.html">Contents</a></nav>',
        f'<h1>{draft["title"]}</h1>',
        f'<p class="metadata">{html.escape(draft["description"], quote=False)}</p>',
        '<p class="controls"><label><input type="checkbox" id="hide-english"> '
        "Hide the English, to attempt each sentence first</label></p>",
        "</header>",
        "<main>",
        *build_scan_column(draft),
        '<div class="sentences">',
        '<div class="column-headings"><h2>Greek</h2><h2>English</h2></div>',
    ]
    earlier_annotations = {}
    known_forms = read_table("known-word-forms.tsv")
    known_lemmas = read_table("known-lemmas.tsv")
    for sentence in draft["sentences"]:
        greek_paragraph = build_greek_paragraph(
            sentence["greek"], earlier_annotations, sentence["number"], known_forms, known_lemmas
        )
        lines.append(
            f'<section class="sentence" id="{identifier_stem}-sentence-{sentence["number"]}" '
            f'data-patrologia-graeca="{sentence["patrologia_graeca"]}">'
        )
        lines.append(f'  <p lang="grc">{greek_paragraph}</p>')
        lines.append(
            f'  <p lang="en" data-status="{sentence["status"]}" '
            f'data-confidence="{sentence["confidence"]}">{sentence["english"]}</p>'
        )
        lines.append(
            '  <details class="reasoning"><summary>Reasoning</summary>'
            f'<p>{html.escape(sentence["reasoning"], quote=False)}</p></details>'
        )
        if sentence["notes"]:
            lines.append(f'  <details class="notes"><summary>Notes ({len(sentence["notes"])})</summary>')
            for note_type, note_text in sentence["notes"]:
                lines.append(f'    <aside class="note" data-type="{note_type}">{html.escape(note_text, quote=False)}</aside>')
            lines.append("  </details>")
        lines.append("</section>")
    lines += ["</div>", "</main>", "</body>", "</html>", ""]
    return "\n".join(lines)


def main():
    arguments = [argument for argument in sys.argv[1:] if argument != "--force"]
    force = "--force" in sys.argv[1:]
    if len(arguments) != 1:
        raise SystemExit(__doc__)
    draft = json.load(open(arguments[0], encoding="utf-8"))
    chapter_path = f'{draft["directory"]}/book-{draft["book"]:02d}/chapter-{draft["chapter"]:02d}.html'
    if os.path.exists(chapter_path) and not force:
        existing_text = open(chapter_path, encoding="utf-8").read()
        if any(f'data-status="{status}"' in existing_text for status in STATUSES_READ_BY_A_PERSON):
            raise SystemExit(f"{chapter_path} holds sentences revised by a person; not overwriting without --force")
    # Build before opening the file: opening it for writing empties it, and a draft that fails to build
    # would leave the chapter empty.
    page = stamp(build_chapter(draft))
    os.makedirs(os.path.dirname(chapter_path), exist_ok=True)
    with open(chapter_path, "w", encoding="utf-8") as chapter:
        chapter.write(page)
    print(f"{chapter_path} written, {len(draft['sentences'])} sentences")


if __name__ == "__main__":
    main()
