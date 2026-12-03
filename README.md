# Writings of the Greek Fathers

An annotated English translation of Migne's Patrologia Graeca, in plain HTML.

The work begins with Nikephoros Kallistos Xanthopoulos, *Ecclesiastical History*
(PG 145-147), for which no complete English translation is known to exist.

## Status

Phase 0 (setup). No text has been translated yet. See `status.tsv`.

## How it is made

A language model transcribes the Greek, annotates it word by word, and drafts a
close, literal translation with its reasoning recorded beside each sentence. A
human translator then revises every sentence against the Greek. A sentence's
`data-status` attribute says how far it has got; only `revised` and `final` have
been read by a person.

The translator is an amateur learning Byzantine Greek through the work. Errors are
expected. Corrections are welcome as issues or pull requests, citing the sentence ID.

## Files

- `PLAN.md`: phases and pipeline.
- `CONVENTIONS.md`: markup, identifiers, translation rules.
- `status.tsv`, `glossary.tsv`, `names.tsv`, `known-words.tsv`, `decisions.md`:
  working records.
- `he/`: the *Ecclesiastical History*, one HTML file per chapter.

## Licence

CC0 1.0. See `LICENSE`.
