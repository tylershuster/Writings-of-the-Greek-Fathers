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

## 2026-12-08: chapter 1, batch 2 (n308)

- Split rule refined: a raised point `·` splits into a new sentence only when
  the next member can stand on its own with its own finite verb; otherwise the
  member folds into the previous sentence with the `·` kept interior, per the
  011 precedent. A μὲν/δὲ pair straddling `·` stays split only if the second
  member has its own finite verb. Merge cases in this batch: 034, οἱ δὲ ...
  supplies its verb from ἀναγράφεται by zeugma; 035, the ὡς εἶναι member has no
  finite verb; 040, the ἕᾶσαι and προσεπιθεῖναι members are infinitives of the
  same thought as πειράσομαι.
- Source corrected: n308 idx 337, τὸν → τῶν, confirmed on the plate.
- Word order at n308: `μέχρι τῶν Ἰουστίνου δὴ χρόνων` — the plate decides
  against the earlier fragment's `τῶν δὴ χρόνων Ἰουστίνου`. The Justin
  annotation sits on the printed form Ἰουστίνου (lemma Ἰουστῖνος); χρόνων is
  bare, being in the known-word-forms table.
- δή (eta with tonos) had no earlier annotation to repeat, since the chapter
  annotations key on δὴ (eta with varia); 032 carries the full annotation and
  later δή repeats it.
- πᾶσιν in 032 parses neuter: it refers back to τῶν ἀναγκαίων, and Lang's
  `omnia` agrees.
- Textual note attached at 031 for Καισαρέως, printed so; Lang reads
  `Procopio Cesariensi`.
## 2026-12-08: chapter 1, n309 pass (040 extended, 041–051)

- The deferred E-member question is answered: it merges. The split rule held
  at every raised point on n309 — a member splits only when it can stand on
  its own with its own finite main verb:
  - 040 extends across the page break (n308:391–430 + n309:0–45) as one
    period under πειράσομαι; the E-member's ἱστόρησε sits inside the ὅσα
    relative, and the rest of the page is infinitives and participles. Lang
    supplies finite verbs (intexemus, dabimus, dirigamus, accommodemus,
    repudiabimus, profitebimur) for the Greek infinitive members — further
    confirmation of the merge.
  - 046's second member after ἀνάγνωσιν· has only participles; Lang's single
    *exhibet* covers both members.
  - 049's tail after the semicolon at ἀκρόασις is participial and folds into
    the rhetorical question; Lang runs the whole question as one period.
  - 050/051 split at the raised point after προδιορίσαι: Lang makes them two
    sentences ("... praemittendum aliquid duximus. Sciendum etiam octo tomos
    esse divisum."), so 050 = 359–374 (δεῖ, impersonal) and 051 = 375–384.
    ἰστέον is a verbal adjective, not a finite verb, so 051 stands alone
    only because it is a complete assertion with its own ὡς clause.
- Letter bands: 045 is on 609B, corrected from an interpolated 609A. Letter
  boundaries interpolated from hOCR anchors can err by ~170px when an anchor
  gap spans a line break; any sentence start within ~200px of a letter marker
  gets plate-verified (048 confirmed B by crop likewise).
- Textual notes: ὡσανεῖ (049) and σαφήνειας (050, printed σαφνείας) have worn
  final letters; the readings are certain and Lang gives the sense. The colon
  and superscript eta-like mark after διῄρηται at n309:384 are read as Migne's
  apparatus (a marginal reference) and are not carried into the text; 051 ends
  at the period.
- First-person pronouns parse with masculine gender, per the chapter precedent
  (ἡμᾶς → accusative-masculine-plural, ἡμῶν → genitive-masculine-plural):
  ἡμῖν in 049 is `pronoun-dative-masculine-plural`.
- Colon lesson: EDGE_PUNCTUATION_PATTERN's trailing class is
  `[\]\),.;·]*` — no colon — so an annotated word before a colon registers
  under the form-with-colon (οἶμαι: at n309:70) and a later bare οἶμαι does
  not resolve it as a repeat; it needs its own annotation. The builder and
  checker accept the annotation after the colon in the source string.
- No new known-word-forms rows: every bare token in 040ext–051 was already in
  the table; the batch's new content words all carry annotations.

## 2026-12-08: chapter 1, n310 pass (052–057, volumes 1–6 table of contents)

- Split decision (locked): every raised point on n310 merges. Each volume
  description is one sentence — the author's own period falls at 54/94/155/
  205/268 — because every member after a `·` is an indirect question, relative
  clause, prepositional phrase, or zeugma noun-phrase depending on the volume's
  main verb (vol 1 περιέξει; vol 2 διαλήψεται; vol 3 περιέξει; vol 4 ἔσται;
  vol 5 ἔσται; vol 6 διεξέλθοι), so none stands alone per the split rule.
  Sentences: 052 = 0–54, 053 = 55–94, 054 = 95–155, 055 = 156–205,
  056 = 206–268, 057 = 269–290 (057 ends mid-member at `περὶ` and continues
  into n311).
- PG refs: 052/053 = 145:612A, 054/055 = 145:612B, 056/057 = 145:612C. The
  057 start (~5709 full-res) sits above the D marker (5729) — plate-verified
  with a crop of the marginal D: the sentence begins in quarter C.
- Vol 1's closing clause `πρὸς τὸν Πατρῶν αὐθις ἀνῆει θρόνων` (n310:42–47) is
  corrupt as Migne printed it: plate-verified twice (the word is Πατρῶν, rho +
  omega-perigomenē, no iota; `ἀνῆει` is not a standard form; τὸν ... θρόνων
  disagree). Stays in the text with a textual note; the translation follows
  Lang's `ad Paternum rursus ascenderit solium`. The parses of Πατρῶν and
  ἀνῆει carry `?`.
- Worn/odd glyphs kept with notes: οἴκτῳ (19, worn ι), διηνυκῶς (33, printed
  so for the expected διηνεκῶς), ἕῳ (236, fused ἕ for ἕως/ἠῶ), μοι printed for
  the expected μου at 60/100/287 (author's first-person interest, retained).
- Token 158 μὴν is ETA WITH VARIA — the confirming particle μήν (adverb), a
  repeat of the earlier μήν annotation; distinct from the table's particle μέν
  (EPSILON WITH TONOS). Codepoint-verified.
- Classification: 123 bare, 41 repeats (incl. intra-batch repeats resolving to
  the first occurrence's annotation), 127 annotations. No new
  known-word-forms rows: every bare token was already in the table with a
  known lemma (0 gaps at generation).
- Lang's Latin for n310 is OCR-garbled (Baoros for beatos, uffectionem,
  sacroBancta); used for sense only, never as split authority. His volume-5
  reading `Cypriano Africe episcopo` differs from the Greek Ἄφρων (noted in
  056).
- Statuses: 055 secure; 052/053/054/056/057 probable (corrupt vol-1 clause,
  worn glyphs, rare words). All six `checked`. Checker: 0 problems; chapter
  HTML rebuilt with 58 sentences.

## 2026-12-08: chapter 1, n311 pass (057 extended, 058–064, volumes 6–12)

- The split rule held at every raised point on n311 — all merge. The author's
  own periods fall at tokens 30/100/188/238/270/288/344. Sentence map:
  057 extended = n310:269–290 + n311:0–30 (vol 6's period falls at 30; the
  ὅσοι relative at members 4–16 folds into 057), 058 = 31–100 (vol 7),
  059 = 101–188 (vol 8), 060 = 189–238 (vol 9), 061 = 239–270 (vol 10,
  Julian), 062 = 271–288 (the Jovian tail, its own sentence), 063 = 289–344
  (vol 11), 064 = 345–373 (vol 12). 064 ends mid-word at μεῖ- (token 373)
  and continues into n312; its completion and the Ἔτι member (which becomes
  065) are the next pass.
- Word order at 058: `τὰ περὶ τῆς ἔριδος τῶν καθ' ἡμᾶς διαλήψεται ἐπισκόπων`
  — the plate confirms the printed hyperbaton (the verb stands between the
  two genitives); transcribed as printed, translated per Lang ('nostrorum
  episcoporum'), with a grammar note.
- Plate-verified readings with notes: πολιορκίας (clean cross for the κ),
  περιβοήτων (δ-shaped glyph for the β), ἀλιτηρίων (smooth breathing),
  Λικινίου (clean cross for the κ), and the μοῖραν tick; ἐσεῖται (347) shows
  seven glyphs, and the source transcription was corrected to ἐσεῖται.
- Lemma and parse decisions: 177 χρησαμένη parses
  participle-aorist-middle-nominative-feminine-singular under χράομαι — the
  firm precedent maps -άμενος to aorist middle, and χράομαι has no certain
  perfect. 156 → εὐσεβέω with infinitive-present-active; 187 → κατατίθημι;
  262 → ἀναῤῥιπίζω, glossed "he stirred up [Lang concitarit]"; 347 ἐσεῖται →
  εἰμί, verb-future-middle-indicative-third-person-singular. 185 ἐπωνύμῳ keeps
  lemma ἐπωνύμιος with a lexical note (variant of 96 ἐπώνυμος).
- Voice-slot alignment: 157 (ᾑρημένοις, αἱρέομαι) and 217 (διεστραμμένη,
  διαστρέφω) move from bare middle to middle-passive, matching the chapter's
  16 committed perfect participles; the 217 note typo "-μενῃ" is corrected to
  "-μένῃ" (acute on the epsilon).
- Six annotations removed (tokens 97, 100, 113, 136, 148, 343) — none is in
  the chapter's earlier map, so they resolve as bare via the new table rows;
  Διονυσίου (n311:3) repeats 056's annotation.
- 28 new rows in known-word-forms.tsv (195 rows with the header): every form
  confirmed absent beforehand, every lemma resolved to its exact
  known-lemmas.tsv string. Two lemma decisions: 342 πυρὸς → πῦρ (the
  nominative headword; πυρός is a genitive form and is not in the lemma
  list), and 84 δυναστείᾳ → δύναμις (δυναστεία is not in the lemma list; the
  context "θείᾳ δυναστείᾳ" is "by divine power"). 198 ἱεροῦ → ἱερός is
  confirmed in context ("τοῦ ἱεροῦ Κωνσταντίνου", "holy Constantine").
- Refs: 057 = 145:612C (start plate-verified into quarter C, above the D
  marker); 058 = 613A, 059/060 = 613B, 061/062 = 613C, 063/064 = 613D, all
  plate-verified against the letter bands (A=799 B=2176 C=3543 D=4908 full
  res).
- Lang is sense-check only; his n311 Latin is OCR-garbled ("Duodecimo tomo
  describentur Gratiani et Valen-"). In 059 he reads the burial in the
  singular ('una cum filio Constantino, in cognomine ei urbe sit sepulta');
  the Greek has a plural verb κατετέθησαν with the feminine singular
  participle χρησαμένη, so the grammar note explains and the English renders
  a singular subject.
- 057's notes are restored after the merge: the μοι note (minus the
  now-obsolete "ends mid-member" sentence) and the two halves of Lang's
  volume-6 description joined into one complete note, verified against the
  Lang column across the page break.
- Classification of the 374 n311 tokens: 201 bare, 48 repeats, 125
  annotations; zero gaps at generation. Statuses: 057–063 checked/probable;
  064 drafted/doubtful (the mid-word break resolves in the n312 pass).
  Builder and checker pass with 0 problems; the chapter now carries 65
  sentences.
