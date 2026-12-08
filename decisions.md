# Decisions

Dated log of rule changes, contested readings, and corrected errors. Newest last.

## 2026-12-03: founding decisions

- Base text: Migne as printed. Later critical editions are not reproduced.
- Drafting: the LLM drafts; the human translator revises every sentence.
- Annotation density: pitched at a reader with basic Koine.
- Register: close and literal.
- Names: Greek-leaning transliteration. Biblical names follow the project's
  English Bible. Names fixed in English usage keep that form.
- Scripture: Brenton's Septuagint for the Old Testament, King James Version for
  the New; matched wording only where the quotation is verbatim.
- Migne's Latin and editorial footnotes: consulted only.
- Licence: CC0 1.0.
- Order: Xanthopoulos's *Ecclesiastical History* before the other contents of
  PG 145-147.

## 2026-12-03: after the PG 145 inventory

- Transcription: the LLM reads the Greek from the page image; the scan's OCR is a
  second witness only.
- The column citation on each sentence is the Greek column.
- Pilot chapter: book 1, chapter 13.

## 2026-12-03: naming

- No abbreviations in code, paths, identifiers, or attribute names and values.
  The chapter file moved from `he/01/13.html` to
  `nikephoros-kallistos-xanthopoulos/ecclesiastical-history/book-01/chapter-13.html`.
  Sentence identifiers, class names, the column attribute, parse tags, and the
  column headers of `status.tsv` were renamed to match. No sentence had been
  revised, so no permanent identifier was broken.

## 2026-12-03: purpose restated

- The translator does not intend to revise in step with the drafting. The aim is
  a usable translation that leaves enough of a trail for later translators,
  himself included, to produce a final version.
- Consequence: revision by a person no longer gates progress. The pipeline ends,
  for publication, at a checked machine draft; `PLAN.md` and `README.md` say so.
- Consequence: the chapter file stays canonical, and the machine draft it was
  built from is kept in `machine-drafts/` as part of the trail.

## 2026-12-03: after the pilot chapter

- A long period is split into sections at Migne's raised points. Confirmed.
- Known words are decided by a frequency rule, not by judgement: a lemma
  occurring 50 or more times in the Greek New Testament is known. The seed list
  chosen by eye is retired. One word left bare in the first draft, πρό (47
  occurrences), fell below the line and is now annotated.
- Every word now carries its lemma, known or not.

## 2026-12-07: survey of existing English translations

- A survey of how much of each volume of the Patrologia Graeca exists in English,
  compiled on 2026-12-03 outside the repository, moves into `existing-translations/`
  with a page linked from the contents page. Section 13 of `CONVENTIONS.md` and
  `existing-translations/AGENTS.md` hold its rules.
- Its field names, page identifiers and code follow section 3: no abbreviations.
- The page reads `volumes.json` as stored. Only the CSV download is generated, and
  the workflow regenerates it on every push.
- Research on the survey may continue with a local language model. `tools/searxng/`
  and `.mcp.json` give it web search, and every translation listed after
  2026-12-03 must cite a source.
- Open: whether the survey's author names follow section 6.

## 2026-12-07: transcription with a local model

- A local vision model drafts the transcription better by correcting the
  archive.org OCR against the page image than by reading the image alone: 6.3
  wrong words per 100 against 9.6 (`phase-0-findings.md`). This differs from the
  approach of 2026-12-03, where the OCR is a second witness only; the image
  remains the authority.
- `tools/transcribe_page.py` produces that draft for a page of an archive.org
  scan. Its output is read against the page image like any transcription.
- Page images, OCR and drafts it downloads or writes go to `scans/`, which git
  ignores, since the host of the scan may claim rights in the images.

## 2026-12-07: transcription from two OCRs

- Corrected against the column image, two independent OCRs make a better draft
  than one: 3.5 wrong words per 100 with both, against 5.7 with the Open Greek
  and Latin OCR alone and 6.0 with the reading alone (`phase-0-findings.md`).
  The image remains the authority.
- The two OCRs are a reading by CLLG's Qwen3VL-8B, a model trained on printed
  Greek, and the Open Greek and Latin OCR of another scan, listed in
  `sources.md`. Neither is committed.
- `tools/transcribe_page.py` now runs in two stages, read and correct, since the
  two models do not fit in memory together.
