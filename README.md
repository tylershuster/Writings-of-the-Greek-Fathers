# Writings of the Greek Fathers

An annotated English translation of Migne's Patrologia Graeca, in plain HTML.

The work begins with Nikephoros Kallistos Xanthopoulos, *Ecclesiastical History*
(PG 145-147), for which no complete English translation is known to exist.

## Reading it

Published with GitHub Pages at
https://tylershuster.github.io/Writings-of-the-Greek-Fathers/

A survey of which volumes of the Patrologia Graeca already exist in English is at
https://tylershuster.github.io/Writings-of-the-Greek-Fathers/existing-translations/

The same pages are at https://z.fust.us/writings-of-the-greek-fathers/, where the
translator can sign in, study the Greek and write a translation of each sentence;
see [Studying a chapter](#studying-a-chapter).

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
- `status.tsv`, `pages.tsv`, `glossary.tsv`, `names.tsv`, `known-lemmas.tsv`, `known-word-forms.tsv`, `decisions.md`:
  working records.
- `nikephoros-kallistos-xanthopoulos/ecclesiastical-history/`: the *Ecclesiastical History*, one HTML file per chapter.
- `machine-drafts/`: the data each chapter was first built from.
- `tools/`: scripts that build and check the chapter files and the survey, and one that drafts transcriptions with local models.
- `existing-translations/`: the survey of existing English translations; its rules are in `existing-translations/AGENTS.md` and its local research setup in `existing-translations/README.md`.

## Transcribing with local models

`tools/transcribe_page.py` drafts the Greek of a page of an archive.org scan in
two stages, each with a model served locally. In the read stage CLLG's
Qwen3VL-8B, a model trained on printed Greek, transcribes an image of the Greek
column; llama.cpp serves it on port 8001. In the correct stage a general vision
model served through the Anthropic Messages API, for example Qwen4 by Splash on
port 8000, corrects that reading and the Open Greek and Latin OCR of another scan
against the image. The two models do not fit together in 48 GB of memory, so read
every page first:

```sh
llama-server -hf CLLG/Qwen3VL-8B-GGUF:Q8_0 --port 8001 -c 16384 -np 1 -ngl 99 --image-max-tokens 4096 --jinja
```

```sh
python3 tools/transcribe_page.py read patrologicursus11migngoog 339 340 341
```

Then stop llama-server, start Splash, and correct them:

```sh
python3 tools/transcribe_page.py correct patrologicursus11migngoog 339 340 341
```

Everything goes to `scans/`, which git ignores. The draft has about 2.8 wrong
words in 100, mostly accents and breathings, and is read against the page image
before use, starting with the words listed in `nPAGE-flags.tsv`: about one in
six, where an OCR reads otherwise or a rule of accentuation breaks, each with the
address of an image of its line at full resolution. To list them again for
drafts that exist, with no model:

```sh
python3 tools/transcribe_page.py compare patrologicursus11migngoog 339 340 341
```

The list also takes in each form that the Morpheus parser cannot analyse and
that neither the Open Greek and Latin texts nor the Liddell-Scott-Jones lexicon
attests. Most such forms are misread. These need downloads, about 1.5 GB, into
`references/`, which git ignores because their licences differ from the
project's:

```sh
git clone --depth 1 https://github.com/jmyerston/pymorpheus.git references/pymorpheus
```

```sh
git clone --depth 1 https://github.com/OpenGreekAndLatin/First1KGreek.git references/First1KGreek
```

```sh
git clone --depth 1 https://github.com/PerseusDL/lexica.git references/lexica
```

The first use counts the forms of the texts into `references/attested-forms.tsv`,
in about half a minute.

`tools/check_chapters.py` warns of the same rule breaks and forms in committed
Greek; without the downloads, as in CI, it tests the rules only. See
`phase-0-findings.md`, 2026-12-08 and 2026-12-09.

## Studying a chapter

At z.fust.us/writings-of-the-greek-fathers a chapter becomes a study view once the
translator signs in:

- The project's English is covered. The translator writes their own beside the
  Greek, and it saves itself. "Compare" uncovers the project's translation under it
  and opens the reasoning.
- A Greek word opens in the panel under the scan. Its lemma, parse and gloss are
  uncovered one at a time, then the entries of `names.tsv` and `glossary.tsv` and
  every other place in the work where the word is annotated. Once the parse is
  uncovered, the words of the sentence that share its case, gender and number are
  marked.
- A word whose gloss was uncovered is underlined as one being learnt, in every
  chapter, until it is marked as known. The words the project counts as known
  (`known-lemmas.tsv`) are not marked.
- "Words of this chapter" lists the words not yet marked as known, the commonest in
  the work first.
- "Mark the verbs" colours the finite verbs, participles and infinitives.
- "Keys" in the page head lists the keys: a chapter can be worked through without
  the pointer.

## Publishing to Cloudflare

`tools/build_site.py` writes `site/`: the pages, with the script and stylesheet of
the study view added to each chapter, and `words.json`, the index of every annotated
word. With the Morpheus parser in `references/` (see above) the index also has the
parses of the known words; without it they are published with a lemma only.

A Worker serves the site at z.fust.us/writings-of-the-greek-fathers. The rest of
z.fust.us belongs to another Worker, `print`; this one's routes run before it.

The pages are public. The translations are not: Cloudflare Access protects
`own-translations/`, and the Worker (`cloudflare/worker.js`) checks Access's
signature again before it reads or writes the D1 database. Each translation is
kept under the sentence's identifier and the email address signed in, and each word
marked under its lemma and that address.

Wrangler must be signed in to the account that holds the zone fust.us. To publish:

```sh
npm install
```

```sh
npm run deploy
```

This also applies any new file of `cloudflare/migrations/` to the database, after
asking. Nothing is published by a push; run this again after chapters change. The
translations are in the database, so publishing does not touch them. To save a copy:

```sh
npx wrangler d1 export writings-of-the-greek-fathers --remote --output own-translations.sql
```

### Setting it up the first time

1. Create the database, and put the `database_id` it prints in `wrangler.jsonc`:
   `npx wrangler d1 create writings-of-the-greek-fathers`
2. Create its table: `npx wrangler d1 migrations apply DATABASE --remote`
3. In the Cloudflare dashboard, under Zero Trust, Access controls, Applications,
   create a self-hosted application with the public hostname `z.fust.us` and the
   path `writings-of-the-greek-fathers/own-translations`, and a policy that allows
   only the translator's email address.
4. Put the application's audience tag and the team domain
   (`https://TEAM.cloudflareaccess.com`) in `wrangler.jsonc` as `ACCESS_AUDIENCE`
   and `ACCESS_TEAM_DOMAIN`.
5. `npm run deploy`

## Licence

CC0 1.0. See `LICENSE`.
