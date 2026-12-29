# Conventions

Working rules for the English translation of the Patrologia Graeca, beginning with
Nikephoros Kallistos Xanthopoulos, *Ecclesiastical History* (PG 145-147).

Every working session, human or LLM, reads this file first. A rule changes only by
editing this file and adding a dated entry to `decisions.md`.

An item marked **OPEN** is undecided. One is open at present: the form of author
names in the survey of existing translations (section 13).

## 1. Scope and order

- Xanthopoulos's *Ecclesiastical History*, books 1-18, comes first, in book order.
- The dedicatory preface is translated after Book 1, not before it.
- Other authors and works printed in PG 145-147 follow once the History is done.
- The pilot is one narrative chapter of Book 1, taken through every pipeline stage.

## 2. Base text

- The Greek is Migne's, as printed. It reprints the 1630 Paris edition.
- A suspected error in Migne stays in the text. A `textual` note records the
  suspicion and the reading the translation follows.
- Later critical editions in copyright are not reproduced.
- The Greek is transcribed by reading the page image. The transcription is then
  compared with the scan's OCR where the OCR has the passage, and every reading
  that stays uncertain gets a `textual` note for the human translator to check
  against the scan.
- Local vision models draft the transcription with `tools/transcribe_page.py`.
  One trained on printed Greek reads the column; another corrects that reading
  and a second OCR of another scan, listed in `sources.md`, against the page
  image. The draft is then read against the image like any other transcription,
  starting with the words the tool lists in `nPAGE-flags.tsv`, each seen in its
  image at full resolution. Every row is settled, including a character from
  another script, which stands for the Greek the image shows.
- A word is recorded as printed so, against the expected form, only when its
  image at full resolution shows it.
- The second OCR is of another printing. Where it has an attested form and the
  draft an unattested one, the flag gives the other printing's form, and the
  draft takes it unless the word's image at full resolution clearly shows the
  draft's form. Only then does the draft keep its form, with a `textual` note
  citing the other printing's form.
- A note that says the plate shows a form names the flag or image it was read
  from. A reader that cannot make out accents, breathings and iota subscripts at
  full resolution does not keep an unattested form on its own reading.
- Migne's own practice is printed as it is, not noted as error: a grave on a
  final syllable before a comma as before a word, infinitives in -ᾷν, the acute
  of a word before an enclitic, the relative ὅς, ἥ, ὅ with its grave. The
  typeface's ι often prints as two dots; the Greek column has no colons.
- Migne's Latin column and editorial footnotes are consulted, not transcribed and
  not translated. Where either affects a translation decision, a `latin` or
  `textual` note says so.

## 3. Naming

- No abbreviations in code, paths, identifiers, class names, attribute names,
  attribute values, column headers, or variable names. Write the full word.
- Exceptions are names fixed by a standard outside the project: HTML language
  codes (`grc`, `en`), file extensions, and the licence name CC0.
- Prose in notes and documents may use the customary scholarly forms.

## 3a. Units and identifiers

- One chapter is one HTML file:
  `AUTHOR/WORK/book-BB/chapter-CC.html`, e.g.
  `nikephoros-kallistos-xanthopoulos/ecclesiastical-history/book-01/chapter-13.html`.
- One sentence is one `<section class="sentence">`. Long periods may be divided
  into clauses inside the section; the section remains the citable unit.
- Sentence identifier:
  `SURNAME-WORK-book-BB-chapter-CC-sentence-SSS`, e.g.
  `xanthopoulos-ecclesiastical-history-book-01-chapter-13-sentence-003`.
  Identifiers are permanent once a sentence has been revised by a person. A
  sentence later split keeps its identifier on the first part and takes letter
  suffixes (`-003a`, `-003b`); identifiers are never renumbered.
- Each section carries `data-patrologia-graeca="VOLUME:COLUMN+LETTER"`, e.g.
  `145:669B`, for the Greek column and marginal letter where the sentence
  begins. Greek and Latin swap sides from page to page, so the Greek column
  numbers run in pairs (669, 672, 673, 676); the Latin columns between them are
  never cited.
- A long period is divided at Migne's raised points into several sections, each
  with its own identifier. The reasoning of the first member says that the
  members form one period and where its main verb falls.
- Directory and identifier names for later authors are assigned in `status.tsv`
  when first needed.

## 4. Markup

```html
<section class="sentence"
         id="xanthopoulos-ecclesiastical-history-book-01-chapter-13-sentence-003"
         data-patrologia-graeca="145:669B">
  <p lang="grc">
    <span class="word" tabindex="0" data-lemma="..." data-parse="..." data-gloss="...">...</span>
    <span class="word known" data-lemma="...">...</span>
  </p>
  <p lang="en" data-status="drafted" data-confidence="probable">...</p>
  <details class="reasoning"><summary>Reasoning</summary><p>...</p></details>
  <details class="notes"><summary>Notes (1)</summary>
    <aside class="note" data-type="source">...</aside>
  </details>
</section>
```

- Every Greek word is a `span.word`. A known word (section 9) gets class `known`
  and `data-lemma` only. All other words carry `data-lemma`, `data-parse`,
  `data-gloss`.
- `data-lemma` is the dictionary headword, never the printed form; a misprint is
  lemmatised as the word it stands for. `data-gloss` gives the sense; doubts about
  the reading go in a `textual` note, not the gloss.
- Punctuation sits outside the spans.
- The stylesheet sets three columns: the page scans, the Greek, and the English,
  sentence beside sentence, and marks the pair under the pointer or holding
  focus. The scan column stays in view while the text scrolls. A window too
  narrow for the three scrolls sideways rather than stacking them.
- The scan column shows each plate holding the chapter's Greek columns, loaded
  from archive.org's IIIF image service and linked to the page there. No page
  image is committed (section 11). The builder finds the plate of a column
  with `tools/plates.py`.
- Reasoning and notes each sit in a `details` element, closed by default.
- A checkbox at the head of the chapter hides the English so the reader can
  attempt each sentence first. It uses the CSS `:has()` selector; no script runs.
- Every `span.word` that carries annotation has `tabindex="0"` so its gloss can be
  reached from the keyboard.
- A word repeated within a chapter is annotated every time it occurs.
- One stylesheet, `style.css`, with a dark scheme that follows the reader's
  system setting.
- No scripts are required to read a file. One optional script, `scans.js`,
  keeps the scan column on the place in the plate where the sentence being read
  begins; without it the scan column scrolls by hand.
- The pages published on Cloudflare have a study view, in which the translator, once
  signed in, writes a translation of each sentence before seeing the project's, and
  looks up and marks its words. `tools/build_site.py` adds its script and stylesheet
  to the published copies only; the chapter files here do not name them. What is
  written there is kept in a database under the sentence's identifier or the word's
  lemma. It is not part of the chapter file and does not change its status.
- Greek is Unicode NFC, polytonic, with Migne's accents and breathings.

### Note types (`data-type`)

| Type | Use |
|---|---|
| `grammar` | Syntax or morphology worth explaining |
| `lexical` | Word sense, especially Byzantine or ecclesiastical usage |
| `source` | Parallel passage in the author Xanthopoulos is drawing on |
| `scripture` | Biblical quotation or allusion, with reference |
| `textual` | Doubt about Migne's reading; OCR-versus-scan problems already resolved are not noted |
| `latin` | Lang's Latin differs from the English in a way that bears on the sense |
| `historical` | Person, place, date, institution |

### Status (`data-status`), in order

`transcribed`, `segmented`, `annotated`, `drafted`, `checked`, `revised`, `final`

- `drafted`: translated by the language model.
- `checked`: also compared with Lang's Latin, and, where the confidence was
  `doubtful`, given an independent second pass. Still a machine draft.
- `revised`: a person has read the sentence against the Greek.
- `final`: a person has settled it. Nothing is `final` without `revised`.
- The stage of a chapter in `status.tsv` is never ahead of the lowest status of
  its sentences. The checker tests this.

### Confidence (`data-confidence`)

- `secure`: grammar and sense are clear.
- `probable`: one reading is preferred; the alternative is stated in the reasoning.
- `doubtful`: the sense is uncertain; gets a blind second pass and human attention.
- Each sentence is marked as it stands; none is `probable` by default.

### Parse tags (`data-parse`)

Hyphen-separated, lower case, fixed order, every term written in full.

- Finite verb: `verb-TENSE-VOICE-MOOD-PERSON-NUMBER`, e.g.
  `verb-aorist-active-indicative-third-person-plural`
- Participle: `participle-TENSE-VOICE-CASE-GENDER-NUMBER`, e.g.
  `participle-present-middle-genitive-masculine-plural`
- Infinitive: `infinitive-TENSE-VOICE`
- Noun, adjective, pronoun, article: `noun-CASE-GENDER-NUMBER`, and likewise
  `adjective-`, `pronoun-`, `article-`
- Indeclinables: `preposition`, `conjunction`, `adverb`, `particle`, `interjection`
- Numerals: `numeral`, for cardinals, ordinals, and numbers written as Greek
  letters (σξʹ for 260); the case a numeral takes in the sentence sits in the
  gloss, not in the tag
- Tense: `present imperfect future aorist perfect pluperfect future-perfect`
- Voice: `active middle passive middle-passive`
- Mood: `indicative subjunctive optative imperative`
- Person: `first-person second-person third-person`
- Case: `nominative genitive dative accusative vocative`
- Gender: `masculine feminine neuter`
- Number: `singular dual plural`
- An uncertain parse ends in `?` and is explained in a `grammar` note.

The parsing is produced by an LLM and will contain errors. A wrong parse found in
revision is corrected in the file and logged in `decisions.md` if it changed the
translation.

## 5. Translation register

- Close and literal. The working text serves checking and learning before it
  serves reading.
- Keep the Greek clause order where English allows it.
- Render a participle as a participle or a subordinate clause that shows its
  relation (time, cause, concession); the reasoning says which and why.
- One Greek term, one English rendering, as fixed in `glossary.tsv`. A departure
  needs a `lexical` note.
- Words supplied for English sense go in `<span class="supplied">`.
- Ambiguity in the Greek is kept ambiguous in the English where possible, and
  noted where it is not.
- An idiomatic reading version is a later, separate pass and a separate file.

## 6. Names

- Greek-leaning transliteration: Nikephoros, Eusebios, Sokrates, Theodoretos.
- Mapping: κ = k, χ = ch, υ = y (u in diphthongs), αι = ai, οι = oi, ου = ou,
  ει = ei, -ος = -os, -ον = -on; η and ω are written e and o without macrons;
  rough breathing = h.
- Biblical persons and places take the form used in the project's English Bible
  (Peter, Paul, Jerusalem). See section 7.
- Names whose English form is fixed in general use (e.g. Constantine, Athens,
  Rome) keep that form, following the practice of the *Oxford Dictionary of
  Byzantium*. Each exception is marked as such in `names.tsv`; a name not on the
  list is transliterated.
- Every name is entered in `names.tsv` at first occurrence with its Greek form,
  English form, and identification. A lemma is capitalised only when it is a
  name or a term in `glossary.tsv`, such as Λόγος; the checker refuses a
  capitalised lemma that is in neither table.

## 7. Scripture

- Biblical quotations are matched to an existing English Bible:
  - Old Testament, including the books found only in the Septuagint: Brenton's
    translation of the Septuagint (1851).
  - New Testament: King James Version.
- Both are in the public domain in the United States. The King James Version is
  under Crown rights in the United Kingdom.
- The matched wording is used only where he quotes verbatim. Where he
  paraphrases, abridges, or his text differs from the standard one, the Greek is
  translated literally and a `scripture` note gives the reference and the difference.
- Quoted scripture is wrapped in `<q class="scripture" data-reference="...">` so it can
  be told apart from the project's own translation.
- References use Septuagint numbering for the Old Testament, with the Hebrew
  numbering in parentheses where they differ.

## 8. Sources and other translations

- Each passage is checked for its source (Eusebios, Sokrates, Sozomenos,
  Theodoretos, Evagrios, Theodoros Anagnostes, and others) and the parallel is
  given in a `source` note.
- Existing English translations of those sources are used to check the sense.
- Public-domain translations may be quoted in notes, with attribution.
- Translations in copyright are cited by reference only and never reproduced.

## 9. Known words

- A word is known, and carries no parse or gloss, when its lemma occurs 50 or
  more times in the Greek New Testament. There are 309 such lemmas, listed with
  their counts in `known-lemmas.tsv`.
- Four particles common in Byzantine prose and rarer in the New Testament, δή,
  γε, μήν and οἷος, are listed with the count 0 and are known words all the same.
  No other lemma is added below the threshold.
- A known word still carries its lemma: `<span class="word known" data-lemma="...">`.
  Every Greek word in the project is therefore lemmatized.
- `known-word-forms.tsv` maps each unannotated form to its lemma. It is the
  project's own table and grows as new forms are met. Forms are stored in lower
  case with the acute accent; the builder matches a grave to an acute.
- A word with a known lemma is annotated in full all the same when its form is
  hard for a reader with basic Koine: a participle, an irregular stem, a rare
  tense. That is a judgement made sentence by sentence. An article, pronoun,
  preposition, conjunction or particle whose form is in the table is never such
  a word; the checker warns of one annotated in full.
- The builder refuses a word left unannotated whose form is missing from the
  table or whose lemma is below the threshold. The checker tests the same on
  every push.
- The counts were computed from the MorphGNT edition of the SBL Greek New
  Testament. Only lemmas and their totals are kept here. Lemma spellings follow
  that edition, except οὕτως, which it writes οὕτω(ς). The spelling holds for a word
  annotated in full as well: γίνομαι, not γίγνομαι.

## 10. Project files

| File | Contents |
|---|---|
| `CONVENTIONS.md` | This file |
| `PLAN.md` | Phases and pipeline |
| `phase-0-findings.md` | What the setup work established |
| `machine-drafts/SURNAME-WORK-book-BB-chapter-CC.json` | The data a chapter was first built from; a record, not the canonical text |
| `tools/build_chapter.py` | Builds a chapter file from its machine draft; will not overwrite a person's revisions |
| `tools/check_chapters.py` | Checks every chapter file against these conventions, `names.tsv`, `known-word-forms.tsv` and the stage in `status.tsv`, and warns of Greek words that break a rule of accentuation or breathing or whose form is neither parsed nor attested, of a colon in the Greek, and of a lemma neither parsed nor attested |
| `tools/update_chapter_tables.py` | Writes the new lemmas and new forms of each digest and the Greek word count of each chapter in `status.tsv` |
| `tools/accentuation.py` | Finds Greek words that break a rule of accentuation or breathing, for the checker and the transcription tool |
| `tools/morphology.py` | Finds Greek forms that the Morpheus parser cannot analyse and the reference texts do not attest, for the checker and the transcription tool |
| `tools/build_contents_page.py` | Regenerates `index.html` from the chapter files, `status.tsv` and `pages.tsv`: for each book begun, pages transcribed, pages translated whole or in part, sentences translated, and every chapter |
| `tools/update_stylesheet_version.py` | Stamps each page's links to `style.css` and `scans.js` with a version; the page builders stamp the pages they write |
| `tools/plates.py` | Maps a Patrologia Graeca column to its page in each scan and its side of the page, and gives the addresses of the page and its image at archive.org |
| `tools/update_page_table.py` | Records in `pages.tsv` the pages with a machine transcription in `scans/`; run by `tools/transcribe_page.py` after each stage |
| `style.css` | The stylesheet |
| `scans.js` | The optional script that moves the scan column with the text |
| `tools/build_existing_translations.py` | Checks the survey of existing translations and regenerates its CSV |
| `tools/transcribe_page.py` | Drafts the transcription of a page with local vision models: one reads the Greek column, another corrects that reading and a second OCR against the page image; lists the words of the draft to check first |
| `scans/` | Page images, OCR, readings and transcription drafts downloaded or written by `tools/transcribe_page.py`; ignored by git |
| `references/` | The Morpheus parser, the Open Greek and Latin texts and the Liddell-Scott-Jones lexicon, downloaded as `README.md` says, and the forms counted from them; ignored by git, as their licences differ from the project's |
| `tools/build_site.py` | Writes `site/`, the files published on Cloudflare; ignored by git |
| `tools/build_word_index.py` | Builds the word index of the study view from the chapter files, `names.tsv`, `glossary.tsv` and the Morpheus parser; run by `tools/build_site.py` |
| `cloudflare/` | The Worker that keeps the translator's own translations and word list, its database tables, and the script and stylesheet of the study view |
| `wrangler.jsonc`, `package.json` | Publishing to Cloudflare; see `README.md` |
| `.github/workflows/check-and-build.yml` | Runs the checker, the digest and word-count writer, the contents page builder, the survey builder and the version stamp on every push to main and every pull request |
| `status.tsv` | Every chapter: PG columns, stage, word count, hours spent |
| `pages.tsv` | Every scan page with a machine transcription: scan, page, Greek column, and whether it has been read or also corrected; rows are only added or advanced |
| `glossary.tsv` | Greek term, English rendering, alternatives, reason, first occurrence |
| `names.tsv` | Greek form, English form, identification, first occurrence |
| `known-lemmas.tsv` | Lemmas occurring 50 or more times in the New Testament, with counts |
| `known-word-forms.tsv` | Each unannotated form and its lemma |
| `decisions.md` | Dated log of contested readings, rule changes, and corrected errors; a chapter's entry does not repeat the references, checker counts or syntax already in its reasoning and digest |
| `digests/SURNAME-WORK-book-BB-chapter-CC.md` | Per chapter: new lemmas and new forms, written by `tools/update_chapter_tables.py`, and constructions, written by hand |
| `grammar/` | Short treatments of constructions, written when first frequent |
| `existing-translations/volumes.json` | The survey of existing English translations, one record per volume |
| `existing-translations/AGENTS.md` | The survey's rating rules and research procedure |
| `existing-translations/index.html` | The survey's page |
| `existing-translations/existing-translations.csv` | Generated from `volumes.json` |
| `tools/searxng/` | Local search engine for research done with a local language model |
| `.mcp.json` | Connects language-model sessions to that search engine |
| `AGENTS.md`, `CLAUDE.md` | Point language-model sessions to this file |

After a chapter's machine draft changes, run `tools/build_chapter.py`, then
`tools/update_chapter_tables.py`, then `tools/build_contents_page.py`, then
`tools/check_chapters.py`.

## 11. Licence

- Translation, annotations, markup, and project files: CC0 1.0.
- The Greek transcription derives from a public-domain printing.
- Nothing in copyright is committed to the repository, including page images
  whose host claims rights in the scan.

## 12. Commits

- One chapter per branch or commit series; one commit per pipeline stage.
- Commit subject: `WORK BB.CC: stage`, e.g. `ecclesiastical-history 01.13: drafted`.
- A commit that changes an already `revised` sentence says why in its body.

## 13. Survey of existing translations

- `existing-translations/` records, volume by volume, how much of the Patrologia
  Graeca already exists in English. It serves step 7 of the order of work in
  `PLAN.md`, deciding the next volume.
- Its rating rules and research procedure are in `existing-translations/AGENTS.md`,
  which changes the same way as this file.
- Every translation listed in a record checked after 2026-12-03 cites a source.
  `tools/build_existing_translations.py` refuses a record that does not.
- Commit subject: `existing-translations VOLUME: what changed`, e.g.
  `existing-translations 141: researched, partial to little`.
- **OPEN**: the survey names authors by their English Wikipedia titles (John of
  Damascus, Photios I of Constantinople), not by section 6. Whether to convert
  them is undecided.
