# Writings of the Greek Fathers

An annotated English translation of Migne's Patrologia Graeca, in plain HTML.

The work begins with Nikephoros Kallistos Xanthopoulos, *Ecclesiastical History*
(PG 145-147), for which no complete English translation is known to exist.

## Reading it

Published with GitHub Pages at
https://tylershuster.github.io/Writings-of-the-Greek-Fathers/

After adding or changing a chapter file, run `python3 tools/build_contents_page.py` and
commit the regenerated `index.html`.

## Status

Phase 0 (setup). One pilot chapter is partly drafted and unrevised. See `status.tsv`.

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
- `nikephoros-kallistos-xanthopoulos/ecclesiastical-history/`: the *Ecclesiastical History*, one HTML file per chapter.

## Licence

CC0 1.0. See `LICENSE`.
