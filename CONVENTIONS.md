# Conventions

Working rules for the English translation of the Patrologia Graeca, beginning with
Nikephoros Kallistos Xanthopoulos, *Ecclesiastical History* (PG 145-147).

Every working session, human or LLM, reads this file first. A rule changes only by
editing this file and adding a dated entry to `decisions.md`.

Items marked **OPEN** are undecided.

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
- Migne's Latin column and editorial footnotes are consulted, not transcribed and
  not translated. Where either affects a translation decision, a `latin` or
  `textual` note says so.

## 3. Units and identifiers

- One chapter is one HTML file: `he/BB/CC.html` (book, chapter, zero-padded).
- One sentence is one `<section class="s">`. Long periods may be divided into
  clauses inside the section; the section remains the citable unit.
- Sentence ID: `nkx-he-BB-CC-SSS`, e.g. `nkx-he-01-05-003`. IDs are permanent.
  A sentence later split keeps its ID on the first part and takes letter suffixes
  (`-003a`, `-003b`); IDs are never renumbered.
- Each section carries `data-pg="VOL:COLUMN+LETTER"`, e.g. `145:669B`, for the
  Greek column and marginal letter where the sentence begins. Greek and Latin
  swap sides from page to page, so the Greek column numbers run in pairs
  (669, 672, 673, 676); the Latin columns between them are never cited.
- **OPEN:** how to divide a long period. In the pilot, one period of eight members
  (1.13, 005-012) was split into eight sections at Migne's raised points, each
  with its own ID, against the one-sentence-one-section rule above. To be
  confirmed or reversed after the pilot is read.
- Work prefixes for later authors are assigned in `status.tsv` when first needed.

## 4. Markup

```html
<section class="s" id="nkx-he-01-05-003" data-pg="145:620B">
  <p lang="grc">
    <span class="w" data-lemma="..." data-parse="..." data-gloss="...">...</span>
    <span class="w known">...</span>
  </p>
  <p lang="en" data-status="drafted" data-confidence="probable">...</p>
  <details class="reasoning"><summary>Reasoning</summary><p>...</p></details>
  <details class="notes"><summary>Notes (1)</summary>
    <aside class="note" data-type="source">...</aside>
  </details>
</section>
```

- Every Greek word is a `span.w`. Words on the known-words list get class `known`
  and no data attributes. All other words carry `data-lemma`, `data-parse`,
  `data-gloss`.
- Punctuation sits outside the spans.
- The stylesheet sets Greek on the left and English on the right, sentence
  beside sentence, and marks the pair under the pointer or holding focus.
- Reasoning and notes each sit in a `details` element, closed by default.
- A checkbox at the head of the chapter hides the English so the reader can
  attempt each sentence first. It uses the CSS `:has()` selector; no script runs.
- Every `span.w` that carries annotation has `tabindex="0"` so its gloss can be
  reached from the keyboard.
- A word repeated within a chapter is annotated every time it occurs.
- One stylesheet, `style.css`, kept minimal. No scripts are required to read a file.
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

`revised` means the human translator has read the sentence against the Greek.
Nothing is `final` without that.

### Confidence (`data-confidence`)

- `secure`: grammar and sense are clear.
- `probable`: one reading is preferred; the alternative is stated in the reasoning.
- `doubtful`: the sense is uncertain; gets a blind second pass and human attention.

### Parse tags (`data-parse`)

Hyphen-separated, lower case, fixed order.

- Finite verb: `v-TENSE-VOICE-MOOD-PERSON-NUMBER`, e.g. `v-aor-act-ind-3-sg`
- Participle: `ptc-TENSE-VOICE-CASE-GENDER-NUMBER`, e.g. `ptc-pres-mid-gen-m-pl`
- Infinitive: `inf-TENSE-VOICE`
- Noun, adjective, pronoun, article: `n|adj|pron|art-CASE-GENDER-NUMBER`
- Indeclinables: `prep`, `conj`, `adv`, `ptcl`, `interj`
- Values: tense `pres impf fut aor perf plup futperf`; voice `act mid pass mp`;
  mood `ind subj opt impv`; case `nom gen dat acc voc`; gender `m f n`;
  number `sg du pl`.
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
  English form, and identification.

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
- Quoted scripture is wrapped in `<q class="scripture" data-ref="...">` so it can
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

## 9. Known-words list

- `known-words.tsv` holds lemmas (and, where marked, specific forms) that are not
  annotated.
- It starts from high-frequency New Testament vocabulary. **OPEN:** the frequency
  threshold, to be set after the pilot chapter.
- A lemma is added when the translator says he knows it and removed when he
  misses it. Irregular or rare forms of a known lemma are still annotated.

## 10. Project files

| File | Contents |
|---|---|
| `CONVENTIONS.md` | This file |
| `PLAN.md` | Phases and pipeline |
| `status.tsv` | Every chapter: PG columns, stage, word count, hours spent |
| `glossary.tsv` | Greek term, English rendering, alternatives, reason, first occurrence |
| `names.tsv` | Greek form, English form, identification, first occurrence |
| `known-words.tsv` | Lemmas and forms exempt from annotation |
| `decisions.md` | Dated log of contested readings, rule changes, and corrected errors |
| `digests/BB-CC.md` | Per-chapter list of new lemmas, new forms, constructions |
| `grammar/` | Short treatments of constructions, written when first frequent |

## 11. Licence

- Translation, annotations, markup, and project files: CC0 1.0.
- The Greek transcription derives from a public-domain printing.
- Nothing in copyright is committed to the repository, including page images
  whose host claims rights in the scan.

## 12. Commits

- One chapter per branch or commit series; one commit per pipeline stage.
- Commit subject: `he BB.CC: stage`, e.g. `he 01.05: drafted`.
- A commit that changes an already `revised` sentence says why in its body.
