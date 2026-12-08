# Writings of the Greek Fathers

An annotated English translation of Migne's Patrologia Graeca, in plain HTML.

The work begins with Nikephoros Kallistos Xanthopoulos, *Ecclesiastical History*
(PG 145-147), for which no complete English translation is known to exist.

## Reading it

Published with GitHub Pages at
https://tylershuster.github.io/Writings-of-the-Greek-Fathers/

A survey of which volumes of the Patrologia Graeca already exist in English is at
https://tylershuster.github.io/Writings-of-the-Greek-Fathers/existing-translations/

A workflow checks every chapter and rebuilds the contents page on each push.
To do the same by hand, run the three scripts in `tools/` named in `CONVENTIONS.md`.

## Status

One chapter (book 1, chapter 13) is drafted and checked, and unrevised. See `status.tsv`.

## How it is made

A language model transcribes the Greek, annotates it word by word, and drafts a
close, literal translation, then checks the draft against the Latin printed
beside the Greek. Its reasoning, the alternatives it rejected, and its doubts are
recorded beside each sentence, so that a later translator can verify or overturn
any rendering without redoing the groundwork.

The result is a usable working translation and is labelled as a machine draft.
Revision by a person follows when someone has time. A sentence's `data-status`
attribute says how far it has got; only `revised` and `final` have been read by
a person. Errors are expected. Corrections are welcome as issues or pull
requests, citing the sentence identifier.

## Files

- `PLAN.md`: phases and pipeline.
- `CONVENTIONS.md`: markup, identifiers, translation rules.
- `status.tsv`, `glossary.tsv`, `names.tsv`, `known-lemmas.tsv`, `known-word-forms.tsv`, `decisions.md`:
  working records.
- `nikephoros-kallistos-xanthopoulos/ecclesiastical-history/`: the *Ecclesiastical History*, one HTML file per chapter.
- `machine-drafts/`: the data each chapter was first built from.
- `tools/`: scripts that build and check the chapter files and the survey, and one that drafts transcriptions with a local model.
- `existing-translations/`: the survey of existing English translations; its rules are in `existing-translations/AGENTS.md` and its local research setup in `existing-translations/README.md`.

## Transcribing with a local model

`tools/transcribe_page.py` drafts the Greek of a page of an archive.org scan with
a vision model served locally through the Anthropic Messages API (for example by
Splash on port 8000). It corrects the scan's OCR against an image of the Greek
column and writes the result to `scans/`, which git ignores:

```sh
python3 tools/transcribe_page.py patrologicursus11migngoog 339 340 341
```

The draft has about six wrong words in 100, mostly accents and breathings, and is
read against the page image before use. See `phase-0-findings.md`, 2026-12-07.

## Licence

CC0 1.0. See `LICENSE`.
