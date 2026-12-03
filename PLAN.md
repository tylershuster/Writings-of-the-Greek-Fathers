# Plan

An English translation of Migne's Patrologia Graeca, beginning with Nikephoros
Kallistos Xanthopoulos, *Ecclesiastical History* (PG 145-147). The rules the work
follows are in `CONVENTIONS.md`.

## Roles

- An LLM transcribes, annotates, and drafts, and records its reasoning.
- The human translator revises every sentence against the Greek. Nothing is final
  without that reading.
- The annotations exist so that a reader with basic Koine can check the draft and
  learn the language while doing so.

## Scale

The Patrologia Graeca runs to 161 volumes. With human revision of every sentence,
the whole series is longer than one working lifetime at an amateur's pace. Volumes
145-147 are the pilot: the goal is a finished Xanthopoulos and a measured rate
(hours per 1,000 Greek words, human and LLM) from which the rest can be planned.

## Unknowns

- **Contents and size of PG 145-147.** The History does not fill all three volumes.
  No column-level inventory exists yet.
- **A usable digital Greek text.** The coverage and error rate of existing open OCR
  for these volumes is unverified. The fallback is OCR from public scans.
- **Morphological tooling.** Parsing is produced by an LLM. Whether an open parser
  handles atticizing Byzantine prose well enough to cross-check it is untested.

## Phase 0: setup

1. Inventory the three volumes: author, work, book, chapter, and column range.
   Result: `status.tsv`.
2. Collect scan locations for each volume (several copies where they exist).
   Result: `sources.md`.
3. Test OCR on ten columns, counting errors per 100 words against the page image.
   The figure decides how much transcription correction each chapter needs.
4. Take one narrative chapter of Book 1 through the full pipeline.
5. Revise `CONVENTIONS.md` from what the pilot showed, and set the known-words
   threshold.

## Pipeline per chapter

1. **Transcribe.** Correct the OCR Greek against the page image.
2. **Segment.** Split into sentences; assign permanent IDs and PG column references.
3. **Identify the source.** Name the parallel passage in the author Xanthopoulos
   is compiling from.
4. **Annotate.** Lemma, parse, and gloss for every word outside the known-words list.
5. **Draft.** Translate sentence by sentence, recording clause structure, how each
   participle is construed, alternatives rejected, and a confidence mark.
6. **Check against the Latin.** Flag disagreements between the draft and Lang's Latin.
7. **Blind check.** Retranslate the doubtful sentences without sight of the draft;
   record differences.
8. **Revise.** The human translator reads the Greek and marks each sentence
   accepted, changed, or queried. Changes go in `decisions.md`.
9. **Consistency pass.** Check terms and names against `glossary.tsv` and
   `names.tsv`; update `status.tsv`; write the chapter digest.

## Learning

- **Known-words list.** Annotation thins as the list grows; its size is a measure
  of progress.
- **Per-chapter digest.** New lemmas, forms seen for the first time, constructions.
- **Grammar by encounter.** Xanthopoulos writes atticizing Greek. The optative, the
  pluperfect, denser particles, and long periods each get a short treatment in
  `grammar/` when they first become frequent.
- **Attempt before reveal.** For a share of sentences per chapter the human
  translates first; both versions are compared in `decisions.md`.

## Order of work

1. Book 1, pilot chapter.
2. Book 1, remaining chapters.
3. Review: measured rates, error counts, review depth for the remaining books.
4. Dedicatory preface.
5. Books 2-18 in order.
6. Other authors and works in PG 145-147.
7. Decide the next volume.

## Later work, out of scope for now

- An idiomatic reading version.
- Print design.
