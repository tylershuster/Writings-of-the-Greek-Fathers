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

## 2026-12-08 — n312 (chapter 1, sentences 064–076)

- Scope: n312 completes 064 (the μεῖ- break closes as μεῖζον with the
  annotation moved onto the completed form) and appends 065–076; the chapter
  now carries 77 sentences. Periods fall at n312:11/27/57/123/172/234/276/356.
- Split rule applied as locked in n310: 065 the Ἔτι member stands alone (its
  own period, and Lang gives it its own sentence); 066/067 split at 36· because
  the next member has its own optative 48; 068/069 split at 74· (optative 85);
  070 has no interior point; 071 merges at 160· (noun phrase with a perfect
  participle); 072/073 split at 197· (future 221); 073 merges at 223· (ὅσα
  clause with 234); 074 merges at 263· (zeugma plus a ὅσοι clause with 276);
  075 splits at 319· (future 327); 076 closes the chapter at 356.
- Refs: 065–069 = 616A, 070–073 = 616B (071's ἔπειτα line sits above the C
  marker, plate-confirmed), 074/075 = 616C, 076 = 616D.
- Source correction: token 285 corrected to περιίξη: — the plate prints two
  iotas then ξη then a real colon (crop-verified); annotated under περιέχω
  with [printed περιίξη for περιέξει].
- Lemma and parse decisions: 43 Χρυσοῦν → Χρυσούς adjective-accusative-
  masculine-singular ("golden", epithet of Chrysostom) with a grammar note on
  the loose τὸν Χρυσοῦν τὴν γλῶτταν; 175 → ἑξκαιδέκατος (printed ξ for the
  usual κ) with a lexical note; 174 μέντοι conjunction; 196 ἐπισυμβάντα under
  base lemma συμβαίνω per the committed 57 precedent, 197 συνδιαλήψεται under
  the compound συνδιαλαμβάνω; 158/229 σύστασις/συστάσει → σύστασις dative;
  237/269 lemma corrected to Ἰουστῖνος (iota with oxia, U+1FD6) and glossed
  [I]/[II]; 127/242 μετ’ with the accusative; 244 μέγιστος nominative; 260
  Βελλισάριον accusative after κατά; 304 Ὁρμίσδα → Ὁρμίσδας genitive in the
  chain with Χοσρόου/Χαγάνου (expected Ὁρμίσδου) with a textual note; 312/349
  Μαυρίκιος nominative (subject of 319) and accusative after μετά (temporal,
  Lang "qui Mauricio succedens"), and 076's English moves from "under Maurice"
  to "after Maurice"; 315 εἰσπραττόμενος keeps active force with a grammar
  note citing Lang "poenas Deo persolvens"; 354 ἀπηλλάγη → ἀπαλλάττω
  verb-aorist-middle-indicative-third-person-singular? (the `?` is sanctioned
  by the checker's parse pattern) with a textual note on the anomalous -γη-
  stem (expected ἀπηλλάξατο or ἀπηλλάχθη).
- Plate verification this pass: αοίδιμον prints without the rho of ἀοίδιμος
  (textual note added); ῥίστως keeps the transcription's ῥ under the existing
  ῥ/η ambiguity note; Βελλισάριον double lambda as printed; Ὁρμίσδα ends -α;
  the colon after περιίξη is two dots.
- known-word-forms.tsv: the Πέτρου and Θεῷ keys lowercased to πέτρου/θεῷ
  (read_table does not normalise keys); ἁγίας and ἁγίᾳ added under ἅγιος
  (206 rows). tools/build_chapter.py: EDGE_PUNCTUATION_PATTERN gains `:` so a
  trailing colon decomposes outside the span (TOKEN_PATTERN splits it off
  first, so only generator decomposition needed it).
- Classification of the 357 n312 tokens: 59 repeats, 167 bare via table, 131
  annotations; zero gaps at generation. 064 upgraded to checked/probable;
  065–076 checked/probable. Builder and checker pass with 0 problems; the
  chapter now carries 77 sentences (75 checked, 2 drafted: 006 and 019;
  confidence 25 secure / 50 probable / 2 doubtful).

## 2026-12-08 — n313 (chapter 1, sentences 077–083)

- Scope: n313 appends 077–083; 083 breaks mid-word at `Νι-` (token 407) and
  continues onto n314. Periods fall at n313:115/183/242/327; the page ends
  mid-word.
- Split rule as locked in n310: 077 merges every interior raised point into
  `περιέξει·` (noun phrases, ὡς clauses, ἔτι members); 078 splits at 147·
  (next member has μεμνήσεται); 079 one member plus merged ὡς clause; 080 all
  members under συνδιαλήψεται, ὡς clause merged; 081 merges (the verbless
  `τίς ὁ ταύτης πατήρ` does not stand alone); 082 splits at 345· (next member
  has ἐγένετο); 083 merges (all noun phrases and subordinate ὡς clauses).
- Refs: 077 = 617A; 078–080 = 617B (the B marker sits at the line of Ἡ μέντοι
  περιοχή); 081 = 617C; 082–083 = 617D (the D marker sits at the line of Τ δὲ
  εἰκοστ δευτέρῳ). Plate-verified this pass.
- Plate confirmations: Κόνων prints as transcribed (Leo III's original name,
  per Gibbon and standard sources — no crux); Ἀμορέου prints -έου in a genitive
  chain (expected -έως/-ίου; textual note); δενόμενος prints without a lexicon
  entry (parse marked `?`, textual note); Ῥαγκαβὲ keeps its grave-like mark;
  γραπτῶν and ῥησίας and Χριστιανισμὸν are unambiguous line-end hyphen joins.
- Lemma and parse decisions: 38 ἀνεφάνη and 135 ἀνεφύη → verb-aorist-passive
  (the passive aorist stems ἀνεφαν-/ἀνεφυ-, cf. Perseus ἀνεφύησαν); 167
  μεμνήσεται → μιμνήσκω perfect with future force; 242 μετήλλαξαν → μεταλλάσσω
  per the committed 075 precedent; 164 θεομισῶν → θεομισής (LSJ active "hating
  God") agreeing with ἔργων; 27 ἀκαθίστου → the Akathist Hymn (grammar note);
  232 γενικῶν kept as printed with a lexical note (PBE: ἀπὸ ἀσηκρητῶν for
  Nikephoros I); 234 Σταυράκιος = Staurakios son of Nikephoros I; 407 Νι- gets
  a provisional lemma Νικηφόρος flagged in the gloss (n314 completes).
- Bare kf rows (15 added, 221 total): the four γίνομαι forms γενόμενα /
  γενομένων / γεγονότων / γέγονεν under γίνομαι, Παύλου→Παῦλος, βασιλείας and
  βασιλείᾳ→βασιλεία, ἀρχῆς→ἀρχή, λοιπῶν→λοιπός, Εἰρήνης→εἰρήνη, ἄλλα→λλος,
  τίς→τις, πατήρ→πατήρ, μητρὸς→μήτηρ, Ἐκκλησίᾳ→ἐκκλησία.
- Classification of the 408 n313 tokens: 63 repeats, 221 bare via table, 124
  annotations (including in-run repeats of Λέων, εὐσεβοῦς, βασιλείας,
  πραχθέντα, Μεθοδίου, Μιχαήλ, Φωτίου); zero gaps at generation. 077–083
  checked/probable. Builder and checker pass with 0 problems; the chapter now
  carries 84 sentences (82 checked, 2 drafted: 006 and 019; confidence 25
  secure / 57 probable / 2 doubtful).

## 2026-12-08 — n314 (chapter 1, sentences 083–090; chapter closed)

- Scope: n314 closes chapter 1. 083 is REPLACED in place (its broken word
  `Νι-` at n313:407 is completed here); 084–090 are new; the chapter ends at
  n314:262 (τὴν ἀλήθειαν.) and the chapter-2 head (ΚΕΦΑΛ. Β΄. / Περὶ τῆς…)
  is left for the next pass. 91 sentences (89 checked, 2 drafted: 006 and
  019; confidence 25 secure / 64 probable / 2 doubtful).
- The broken word: n313:407 `Νι-` + n314:0 `κολάου` = ΝΙΚΟΛΑΟΥ = Pope
  Nicholas I; the committed lemma Νικηφόρος was wrong and is replaced. The
  printed opening glyph is chi-like, but the same hand misreads the full
  Νικολάου at n314:105 as Νιχολάου, and the context (τοῦ πάπα here; 084's
  περὶ Νικολάου; Lang's *Nicolao*) demands ΝΙΚΟΛΑΟΥ; read as kappa. The
  continuation κολάου rides as trailing text on the annotated half, so the
  rendered word is one piece, Νι-κολάου; textual note records the glyph. The
  Latin translation's footnote spells the volume acrostics ΝΙΚΗΦΟΡΟΥ
  ΚΑΛΛΙΣΤΟΥ — the author's name, unrelated; historical notes on 083 and 087.
- Sentence map: 083 = n313:346–407 + n314:0–14; 084 = 15–122 (the volume-23
  summary, every interior raised point merged under ἔσται; the ὅπως and ὡς
  clauses subordinate); 085 = 123–150 (the ἵνα purpose clause merges at 142·;
  split at 150· for the finite εἰώθασι); 086 = 151–161 (split at 161· for the
  finite προησφαλισάμην); 087 = 162–178; 088 = 179–212 (the μὲν/δὲ pair is one
  request; the ὅς clause merges at 200·; split at 212· for the finite
  ἐκδεδώκαμεν/διηνύσαμεν member); 089 = 213–233; 090 = 234–262. The γάρ
  members (151, 213) are complete assertions and split; Lang treats 151–161 as
  a parenthesis, but the locked Greek-syntax rule governs.
- Refs plate-verified: the Greek column of n314 is printed page 620 (the Latin
  column 619); the B marker sits at the line of περὶ τε Νικολάου καὶ Εὐθυμίου,
  the C marker at the line of ἡμεῖς καὶ μήπω, the D marker at the chapter-2
  head Περὶ τῆς. 084 = 620A; 085–089 = 620B (089 begins one line above the C
  marker, at νέοι, and stays in B); 090 = 620C; 083 keeps 617D.
- Lemma and parse decisions: 13 ἀνῃρήται perfect passive; 51 λεγομένης
  middle-passive participle per the committed 018 λεγομένων; 146 τινὶ
  pronoun-dative-neuter-singular per the committed 032 τινι; 212 διορθωτέον →
  διορθωτέος adjective per the committed 051 ἰστέον; 151/200 εἰώθασι/εἴωθεν
  perfect with present force under ἔθω; 219–221 ἕκτου καὶ τριακοστοῦ together
  name the thirty-sixth year. Uncertain readings keep the printed form with a
  marked parse and textual note: 67 Ῥὼς (the expected genitive is Ῥῶν), 129
  ἠρημένοι, 147 ἐξῇ, 199 ἐπιφύεσθαι, 204 συνέπεσε, 233 διηνύσαμεν, 259 τιμῶν.
- Bare kf rows (5 added, 226 total): ἵνα→ἵνα, ὀνόματί→ὄνομα, ὅλην→ὅλος,
  καλοῖς→καλός, ἀλήθειαν→ἀλήθεια. Λέοντος stays a full annotation: λέων is
  below the known-lemma threshold. Full annotations on known-lemma forms
  follow §9's judgement and the committed precedent (86 such annotations in
  the chapter: participles, elided prepositions, irregular forms).
- Classification of the n314 tokens 0–262: 53 repeats, 122 bare via table, 88
  annotations (of which the two later Φώτιον at 61 and 76 are in-run repeats
  and κολάου at 0 is the trailing half of the broken word); zero gaps at
  generation. Builder and checker pass with 0 problems.

## 2026-12-08: words to check first in a transcription

- Committed Greek of chapter 1 kept misreadings that images of the words at full
  resolution show plainly: the plate prints Πατρῷον αὖθις ἀνῄει, committed as
  Πατρῶν αὐθις ἀνῆει and noted as corrupt, and παρανάλωμα, committed as
  παράλωμα after its να was lost at a line break; both OCRs had παρανάλωμα.
  Reading the page image after the draft does not catch such errors reliably.
- `tools/transcribe_page.py` now takes the OCRs' word where both agree against
  the correcting model, and lists in `nPAGE-flags.tsv` the words to check first,
  with an image of each line at full resolution (`phase-0-findings.md`).
- `tools/accentuation.py` tests the rules of accentuation and breathing.
  `tools/check_chapters.py` reports a broken rule as a warning, not a failure,
  since a misprint of Migne's stays in the text; a word named in a textual note
  of its sentence is not reported.
- A word is recorded as printed so only when its image at full resolution shows
  it (`CONVENTIONS.md` section 2).

## 2026-12-08: Lang comparison, book 1 chapter 1

- Lang's Latin was read against the English for all nine plates (n306-n314),
  checking the Greek wherever Lang diverges. Plate crops confirmed the worn
  glyphs of n307 (021 οὕτως and ἀξιόπιστον) and the garble ὃϊεντνέχθαι of 019;
  all three already carried notes. n306 (000-010) needed nothing.
- English fixes, each against the Greek:
  - 019 "not grounded" to "not sound": the plate shows ἐῤῥωμένον and the lemma
    gloss and English had followed Lang's 'minime sanas' loosely.
  - 030 "for the sake of writing" to "in the midst of writing": τῷ συγγράφειν
    is a dative of respect, not of purpose; Lang 'inter scribendum'.
  - 042 πλεῖστα is adverbial: "benefit greatly", not "benefit very many".
  - 049 the inserted ἴσον δ' εἰπεῖν, "to say the least", restored.
  - 054 subject and object swapped: οἱ διάδοχοι is the subject of καταλιπόντες
    and τίνας its object.
  - 056 the persecution is "under" Severus and Decius, not "against"; the
    martyrs stand "in the west and the east", not "in the evening and morning";
    and Cyprian is "the bishop of Africa" after Lang 'Cypriano Africe episcopo':
    the printed Ἄφρων is garbled and the English "of Antioch" had no basis.
  - 058 τούτων θείᾳ δυναστείᾳ περιγενόμενος: "having obtained the victory over
    them by divine power", not "having obtained divine power".
  - 063 "orthodox" removed from the luminaries: no Greek counterpart, imported
    from Lang.
  - 064 τὸν νέον restored: "Valentinian the younger".
  - 067 kept: the loose reading of τὸν Χρυσοῦν τὴν γλῶτταν is already documented
    in its lexical note.
  - 077 "the whole reign" (ἀρχή), not "the whole beginning"; Sergius, Pyrrhus,
    Paul, Peter and Maximus are those who arose concerning the heresy.
  - 078 "Constantine Copronymus", not "Copronymus Constans".
  - Epithet glosses corrected: Ῥινοτμήτος is Justinian II, Πωγωνάτος Constantine
    IV, Κοπρώνυμος Constantine V; the 079 grammar note now names Constantine V.
- Notes added or extended: 051 latin (Lang's 'octo' has no Greek counterpart);
  056 lexical (Ἄφρων garbled); 070 grammar (the corrupt member Εὐδοκίαν καὶ
  Παλαιστίνη with its repeated ἀλλαχοῦ); 081 latin (Lang 'in pictis imaginibus
  defendendis' against the Greek τῶν γραπτῶν μάλιστα).
- n314 (083-090) needed no fix: the English follows the Greek against Lang at
  088 (οἷς λόγου δύναμις καὶ πείρας) and 090 (τὸ ... τιμῶν ἀσφαλές).
- Tables: status.tsv chapter-1 row to checked with 3150 Greek tokens; 18 rows
  added to names.tsv and 6 to glossary.tsv; the chapter-1 digest regenerated
  for 000-090 (864 lemma annotations), its constructions list extended.

## 2026-12-09: forms neither parsed nor attested

- Three downloads go into `references/`, which git ignores, since their
  licences (MPL-2.0 and CC-BY-SA-4.0) differ from the project's CC0:
  - the Morpheus parser in its Python port, `jmyerston/pymorpheus`;
  - the Open Greek and Latin texts, `OpenGreekAndLatin/First1KGreek`, which
    include Eusebios, Sokrates, Sozomenos, Theodoretos and Evagrios;
  - the Liddell-Scott-Jones lexicon, `PerseusDL/lexica`.
  `PerseusDL/morpheus`, the C original, carries no licence.
- `tools/morphology.py` reports a form that the parser cannot analyse and that
  the texts and the lexicon have fewer than two times. A form met once may be
  one of their own OCR errors.
- The flag list of `tools/transcribe_page.py` and the warnings of
  `tools/check_chapters.py` include such forms. The checker passes over a word
  whose lemma is in `names.tsv`. CI has no downloads, so there the checker tests
  the rules of accentuation only.

## 2026-12-09 — n314–n316 (chapter 2, sentences 000–024)

- Scope: the title at n314 line 5 is sentence 000; the body runs from n314
  line 6 to `αὐτάρκως εἰρήσθω.` at n316:246, before ΚΕΦΑΛ. Γ΄. The stream is
  n314 lines idx 4–5, n315 idx 0–1 (the two file lines are one Greek column,
  printed page 621), and n316 idx 0. 25 sentences, 000–024.
- Plate geometry settled by pixel measurement. PG numbers the columns of these
  spreads individually — [Latin 619 | Greek 620], [Greek 621 | Latin 622],
  [Latin 623 | Greek 624] — and the band letters sit in the inner, gutter-side
  margin of the Greek column, not the outer one. Measured letter lines: on 621,
  A at line 1, B at the `ἐπαφήσομεν· μᾶλλον` line, C at the `μεθ᾽ ὧν` line, D
  at the `Περὶ μὲν δὴ` line; on 624, A at line 1, B at line 17 (`τῆς εἰς
  Χριστὸν`), C at line 32 (`τερος, κἂν`). References: 000–002 620D, 003–005
  621A, 006–010 621B, 011 621C, 012–014 621D, 015–019 624A, 020–024 624B. A
  sentence starting above a letter keeps the previous band (010, 024); 014 and
  024 run past a page or band edge and keep their starting band.
- Quotation region: 007 merges `ἡμν δ᾽ ἀπόχρη…` with John 1:1, the ὡς-clause
  being dependent apposition, and ends at the period after Λόγος; 008 is John
  1:3 alone, detached by that period and ending at the raised point after
  γέγονε where Nikephoros's discourse resumes. Raised points interior to a
  quotation do not split. Scripture notes for John 1:1 and 1:3.
- Split rulings under the n308/n310 rule: `Ὁ δ᾽ αὖ … προστιθεὶς ἦν·` ends a
  sentence; `καί γε λόγος ἀρχαῖος αἰρεῖ … κληρώσασθαι· εἴ γε … χρηματίζων τὰ
  κρείττονα.` is one sentence; verbless members merge (`Θεὸν καὶ αὐτὸ τέλειον …
  ταυτοδύναμον·`, `τὰ τρία ἕν·`, `μία φύσις … δύναμις·`, `καὶ τὸ ὁριώμενον
  σύμπαν·`, `τό τε ψυχῇ καὶ μὴ χρώμενον.`); members with a finite verb split
  (`σύναμα δὲ … ἐκπορευτῶς·`, `μεθ᾽ ὧν … ὄντα·`, `καὶ ὡς ὢν ἀεὶ Θεὸς …
  γεννᾷ … διάνοιαν·`).
- Readings kept as printed, with textual notes: `τῳ` (Migne's error for τῷ;
  the plate shows it without the circumflex), `κατονομάζουσα` (the letter after
  κατονομά- is X-like; the sense requires ζ; the second OCR read κυ), `αἰρεῖ`
  (accent and breathing illegible at the scan; the second OCR read αἱρεῖ),
  `προβάλλεδ᾽` (= προβάλλει δ᾽, δ elided; the note sits on 010), `ὁριώμενον` (011; probably a misprint for ὁρώμενον, kept as printed), `οἵ` (016; printed with a rough breathing and acute where a smooth breathing is required), and `ὡσανεῖ` (018; a varia on the final iota, the plate inconclusive). `παντί` keeps its acute,
  plate-confirmed; the grave-to-acute fix stands.
- Transcription fixes applied to the scan files, which git ignores, so they
  show in no diff: n315 `οἷονέι`→`οἱονεί` (the plate shows a bare rough breathing on the second iota and no circumflex; both OCRs read U+1F31, and the corpus attests οἱονεί 1759x against the circumflex variant οἷονει 3x), a stray U+18A0→`ἤ`, `ἐπεξίῳ`→
  `ἐπεξίοι`, `αὐτάρχης`→`αὐτάρκης`; n316 `Πατρικήν` confirmed against the
  plate. Each verified present on disk after the fix.
- Glossary cross-check before commit: every glossary term was stem-matched
  against the chapter's Greek. One departure, noted: γέννησις in 003 is rendered
  'generation' of the Son's beginningless and pre-eternal origin, where the
  glossary fixes 'birth' for the nativity at book 1 chapter 13 (lexical note, per
  CONVENTIONS §5). Λόγος keeps the glossary's 'Word': 009 'the true God, the
  Word' and 024 'the Word with us', correcting an earlier 'Logos'; lower-case
  λόγος in 004, 006, 013, 019 renders 'discourse' or 'word' by context, as the
  glossary's own reason column allows. Ἐν ἀρχῇ in 007 is 'in the beginning', the
  temporal sense the glossary allows for ἀρχή; the remaining ἀρχ- hits are
  compounds (ἀρχαιότητος, ἀρχηγός, ἄναρχος, ἀρχαῖος), different words. εὐσέβεια
  in 017 keeps 'piety'; τὰ καθ' ἡμᾶς and τὸ Θεῖον occur only adjectivally, not
  as the fixed substantives.

## 2026-12-10 — n316–n318 (chapter 3, sentences 000–024)

- Scope: the chapter title at n316 idx 4 is sentence 000, the question
  `Δι᾽ ἣν αἰτίαν μὴ ἄνωθεν ὁ Χριστὸς ἐνηνθρώπησεν…` (22 tokens); the body runs
  from n316 idx 6 through n317 and n318 idx 0, closing at `χρηματίσαντι;`. 25
  sentences, 000–024; 714 tokens, 692 in the body and 22 in the title, 349 BARE
  and 365 ANN, 78 bare rows and 312 annotated keys. Segmentation was locked
  before translation and not reopened: a raised point splits only where the next
  member stands alone with its own finite verb, and no section holds an interior
  period.
- Plate geometry, verified pixel by pixel and by cropping the IIIF plates. The
  chapter opens at 624C on n316, where chapter 2 closed at 624B, and closes at
  628B on n318; the Greek columns are 624, 625 and 628. References: 000–002
  624C, 003–007 624D, 008 625A, 009 625B, 010–015 625C, 016–018 625D, 019–022
  628A, 023–024 628B. Crops were cut from the archive's JP2 tiles and read with
  sips; every band boundary was confirmed on the image before its reference was
  set, and the closing band was rechecked against the built file's
  `data-patrologia-graeca` before commit.
- Transcription fixes, applied to the scan files git ignores: `'Οπηνίκα` →
  `Ὁπηνίκα` and `ἤλλαξατο` → `ἠλλάξατο` (breathing and accent); elision
  apostrophes normalised to U+1FBD; and `Ἐθειώρουν`/`Ἐθεωίρουν` → `Ἐθεώρουν`
  (n318 flag 113, a plate misprint). Morpheus returns numbered lemmas for some
  forms; the numbers were stripped before the lemma was kept, and the corrected
  lemmas are recorded here rather than in the tables, the checker not validating
  annotated lemmas, so each was checked by hand against the morphology.
- Readings kept as printed, with textual notes: `αὐτρῖς` (007, for αὐτοῖς),
  `Θεὸν` (008, accusative where the sense wants a nominative subject of
  ἀμύνεσθαι; Lang reads Deus … vindicare), `ἁρᾶς` (018, a rough breathing where
  the genitive of ἀρά takes a smooth ἀρᾶς, attested 67 times), and `οὐτοῦ`
  (021, for αὐτοῦ). Each is a Migne error; the second OCR or the sense confirms
  the reading, and the form is kept as printed.
- The Daniel quotation (021–023) follows Theodotion, not the King James version:
  θρόνοι ἐτέθησαν, 'thrones were set' (021, Daniel 7:9); Κριτήριον ἐκάθισε καὶ
  βίβλοι ἠνεῴχθησαν (022, Daniel 7:10); ὡς υἱὸς ἀνθρώπου … ἡ ἀρχὴ καὶ ἡ τιμὴ
  καὶ ἡ βασιλεία (023, Daniel 7:13–14). Nikephoros is not verbatim, so the Greek
  is translated literally and a scripture note gives the reference and the
  difference.
- Four corrections to the annotation this session, each confirmed against the
  morphology and the chapter-1 precedent: `Ἡκιστα` reaccented U+1F29 → U+1F2D
  (the accent on the capital, as in chapter 1's Ἄ, Ἔ, Ἴ, Ὅ, Ὑ; the old form is
  unknown to the morphology); `δηλαδή` U+03AE → U+1F74 (the hOCR read a grave,
  and the morphology knows the grave); `σφῶν` re-parsed as
  pronoun-genitive-masculine-plural (chapters 1 and 2 take ἑαυτοῦ masculine);
  and `ἐφαρμόσειεν` re-parsed as
  verb-aorist-active-optative-third-person-singular (the parse pattern requires
  a voice). The English of 002 was reassembled from its part file as 'and it was
  especially unfitting': μάλιστά γε falls under the negative οὐχ and strengthens
  it, a ruling locked earlier; the assembled english.py had carried a garbled
  outlier, and the parts hold the locked rendering. ἣν (000, token idx 1) is
  kept as printed with a rough breathing and a grave (U+1F23); the bare-row table
  lists ἥν (U+1F25), and normalise_form bridges the grave to the acute, so the
  build matches; both OCRs read the rough breathing, so no textual note is wanted.
- Kept bare as known words with easy forms: the comparatives μείζονα and
  μειζόνων, the numeral ἑνός, the crasis κἀκείνῳ, and common adverbs and
  relatives. Annotated in full: σαββάτου, the names ἀβραὰμ, Δανιὴλ and Μωσέως,
  the mi-verbs ἐδόθη, ἐτέθησαν and φησὶ, and μὴν taken as a particle.
- Glossary cross-check before commit: every glossary lemma was stem-matched
  against the chapter's Greek. Five terms occur, and γέννησις is the one
  departure: in 019, of the paradoxical beginning of Christ's economy, it is
  rendered 'generation' where the glossary fixes 'birth' for the nativity at book
  1 chapter 13, following Lang's *nativitatem mirificam* (lexical note, per
  CONVENTIONS §5). Λόγος keeps the glossary's 'Word': 009 'the bountiful Word of
  God himself' and 017 'the Word of God, who is without beginning and
  pre-existent' are both the theological Logos. ἀρχή keeps 'rule' (023, ἡ ἀρχὴ
  καὶ ἡ τιμὴ καὶ ἡ βασιλεία, Daniel 7:14), and βίβλος keeps 'book' (022, βίβλοι
  ἠνεῴχθησαν, Daniel 7:10). θεοσέβεια is registered below. No departure but
  γέννησις.
- Names and terms registered: Δανιήλ (Daniel) into names.tsv at 021, the text
  printing the patristic Δανιὴλ against the standard lemma, biblical like Μωσῆς
  and Ἀβραάμ. Ῥωμαῖος (Roman) into names.tsv at 019, the text printing the
  genitive plural Ῥωμαίων of τῆς Ῥωμαίων βασιλείας; marked english-usage as
  Πέρσης is, being the demonym of the §6 example Ῥώμη. θεοσέβεια (godliness)
  into glossary.tsv at its true first occurrence, chapter 2 sentence 016, where
  it is already annotated 'godliness' but chapter 2 never registered it; the
  chapter-3 gloss calls it a new term, and the registration backfills the gap.
  Σωτήρ is left for a chapter-1 pass: it first occurs at chapter 1 sentence 001
  (Σωτῆρος) and is unregistered there, and though chapter 3 sentence 024 prints
  Σωτῆρι glossed 'Savior', no chapter-3 note calls it new, so it is not a
  chapter-3 addition.
- Checker: 0 problems, 51 warnings, the chapter-2 baseline; chapter 3
  contributes none. The accent warnings predicted for Παλαιὸς, γέννησίν,
  βιοτὴν, ἄναρχός, Δανιὴλ and Ἐθεώρουν did not arise — the accentuation pass
  returns no flags on the chapter's Greek.

## 2026-12-11 — n318–n320 (chapter 4, sentences 000–027)

- Scope: the chapter heading ΚΕΦΑΛ. Δʹ. stands at the head of 628C on n318 and is
  plate-only, kept by the first OCR at idx 0 and dropped by the cleaned text
  layer; the chapter's proposition, Lang's title member `Quod nomina Dei …
  fuerint : propterea … sunt dicti`, is sentence 000 in Greek (`Ὅτι καὶ αἱ
  κλήσεις … Χριστοὶ σκιωδῶς ὠνομάζοντο.`), so unlike chapter 3, whose title
  question stood apart as sentence 000, heading and body share the column and no
  tokens are set aside for a title. 28 sentences, 000–027; 928 tokens, 462 ANN
  and 466 BARE, the 462 being 438 annotated keys and 24 `{}` repeats of earlier
  annotations, and the bare tokens resolving through known-word-forms.tsv, to
  which the chapter adds 48 rows. Segmentation was locked before translation and
  not reopened: a raised point splits only where the next member stands alone
  with its own finite verb, and the long period of 021 runs to its raised point
  at `Πνεύματι·`.
- Plate geometry, verified against the plates and the flags. The chapter opens
  at 628C on n318, where chapter 3 closed at 628B, and closes at 632D on n320;
  the Greek columns are 628, 629 and 632, the jump from 629D to 632A being real
  and locked (chapter 3 skipped 626–627 and chapter 4 skips 630–631). n318 is a
  Greek–Latin spread: the left page carries Lang's Latin 621 facing the Greek
  628, and the scan set `patrologicursus11migngoog` carries the Latin against
  the Greek. References: 000–003 628C, 004–005 628D, 006–009 629A, 010–015
  629B, 016–020 629C, 021 629D, 022 632A, 023–026 632B, 027 632C. Two sentences
  straddle a plate: 005 runs n318→n319 at `αὐτός | αὖθις` and 021 runs
  n319→n320 at `βασιλείαν | ἀχθεὶς`, the participle being a genuine aorist
  passive of ἄγω.
- Transcription fixes: part 4a's lemma for 013's ἐλαίῳ was corrected from λαίον
  to ἔλαιον before assembly; 021's lemma for παρὰ Ἰουδαίοις was set to the
  accented Ἰουδαῖος the tables carry, the unaccented spelling having been typed;
  and the note markup that had leaked into the glosses of 011 and 012 was removed
  and the chapter rebuilt. The χρισθείς of 026 was settled against the plate:
  the cleaned text layer and the flags' word column print χρισθείς (iota-tonos
  U+03AF), but the plate shows the iota-varia (U+1F76), confirmed on an enlarged
  IIIF crop whose stroke falls to the right, and both OCR passes (n320-read.txt
  and the flags' second_ocr column) read χρισθεὶς; the draft keeps the plate
  form at 021 and 026 alike, and n320 flag 176 records the split. The flags'
  columns read: word = the cleaned layer, reading = n3XX-read.txt (first OCR),
  second_ocr = the second engine.
- Readings kept as printed, with textual notes, fourteen in all: the Migne
  errors `συρβολικῶς` (000, for συμβολικῶς), `καινότερρα` and `νὸν` (003),
  `εεῖον` and `ἡγούμενοτ` (004), `τοσαύνη` and `κατα` (021), the corrupt clause
  `ὡς ἐκ τοῦ ῥήστου ἐκεῖναί τούτοις` (027, which Lang passes over) and `ἀγήρω`
  (027, the transcription reading ἀγήρῳ against the plate); the plate's own
  printing kept without correction: `προάναρχος` (002, the author's own
  compound, attested nowhere), `ἐπιτραυτό` (011, a condensation of ἐπὶ τὸ αὐτό
  as in the LXX), `άστου` (020, rough breathing and acute, a second reading
  having the circumflex ᾴστου, n319 flag 356), `παράσχών` and `ὤν` (021, n320
  flag 74 for the grave ῶν), and `ἀξιόπιστον` (022, against the sense, Lang's
  *certissimam fidem facit* confirming the citation).
- The citations are LXX throughout and are translated literally with a scripture
  note: Lamentations 4:20 (010, ὁ χριστὸς κυρίου … συνελήφθη, which the text
  attributes to Jeremiah though the words do not support the attribution),
  Psalm 2:2 (011), Psalm 2:7 (012), Isaiah 61:1 (022, ἔχρισέ με … καὶ τὰ ἑξῆς,
  cited again at Luke 4:18), Psalm 44:7 (023) and Psalm 110:4 (025, Σὺ εἶ
  ἱερεὺς εἰς τὸν αἰῶνα κατὰ τὴν τάξιν Μελχισεδέκ, CIX of Lang's numbering).
- Corrections to the annotation this session, each confirmed against the
  morphology and Lang: `σου` (023, token 15) re-parsed as the genitive of σύ,
  'of you, thy' (Lang tuus); `κρεῖττον` (024, token 6) as the comparative of
  ἀγαθός (Lang longissime praestat); and the gloss of καθυπογράφει (024) cites
  Lang 'indicat et describit', where the OCR line reads 'gatis subindioat et
  describit', subindioat being an OCR error for subindicat — the citation keeps
  the sense and is left as the draft has it, the OCR being uncertain.
- σκευαστός is annotated afresh at 013, 021 and 026, lemma σκευαστός, adjective
  dative neuter singular; at 021 it stands substantively for σκευαστῷ ἐλαίῳ.
  The rendering splits, 'fashioned' at 013 and 021 for the oil made according
  to the law (Lang factitio) and 'prepared' at 026 against the factitium of the
  rest (Lang *divino naturaliter unctus esset Spiritu* at 021); the departure is
  recorded here rather than as a lexical note, the two senses being the one
  word's.
- θείος and θεος: the chapter's θείῳ, Θείῳ and θείου (005, 014, 016, 023) take
  the lemma θεος, while the chapter's own comparative θειότεραι (002) takes
  θείος with the perispomenon iota, as chapter 1's θείου does; chapter 2's
  θείων takes the same lemma with the iota-tonos, a spelling the chapters do not
  agree on. The divergences are recorded and not corrected, the build resolving
  each form through its lemma.
- Particles: που carries two annotations, the adverb 'somewhere, at least' with
  πάντως at 015 and the particle 'anywhere, at least' in the negative clause at
  027; τοί (015, with γε, Lang *omnino in sense*) and μέντοι (027, adversative,
  as at chapter 3 sentence 014) follow the established formats. The earlier
  'que' label was a serialization artifact; no standalone que exists in the
  chapter.
- The capital-codepoints of mid-sentence capitals (Ἡ U+1F29, Ἰ U+1F38, and
  Θείῳ as printed at 014) are the established plate-transcription convention
  present in every committed chapter and are left as printed.
- Kept bare as known words: the title-names and proper names in their cases
  (Χριστός, Λόγος, Σωτήρ, Θεός, Μωσῆς and the plate's Μωϋσῆς and Μωσέα, Δαυΐδ,
  Ναυῆ, Ἡσαΐος, Μελχισεδέκ), the pronouns and relatives, and the common
  adverbs and particles. Annotated in full: κλῆσις, θεάνθρωπος, σεμνύνω,
  δηλονότι, σκευαστός, the citation verbs ἔχρισέ and εἶ, and the particles μὴν
  (repeating as {} at 016 and 021), τοί, που and μέντοι.
- Glossary cross-check before commit: no chapter-4 entries. Λόγος keeps the
  glossary's 'Word', fixed at chapter 13; κλῆσις, σεμνύνω and σκευαστός are new
  lemmas of the chapter's own and are registered in the tables, not the
  glossary; no departure from a fixed gloss arises.
- Names and terms registered: Ἡσαΐος (Isaiah) into names.tsv at 022 and
  Μελχισεδέκ (Melchizedek) at 025; the first occurrence of Ἰουδαῖος moves from
  chapter 13 sentence 016 to chapter 4 sentence 021, its true first in book
  order once 021's lemma was corrected.
- Checker: 0 problems, 51 warnings, the baseline; chapter 4 contributes none.
  The three warnings the chapter raised were resolved by the textual notes above
  (n319 flag 356, n320 flag 74, and the rough-breathing alignment ρ→ρ U+1FE5 in
  the glosses and reasoning, as in chapter 1). The chapter-1 sentence 046
  ῥάστου warning stays in the baseline: chapter 1's lexical note calls ῥάστου a
  rare noun 'framework, warp' where the lemma is unattested; reported, not
  fixed.

## 2026-12-11 — chapter 1 sentence 046: the ῥάστου note corrected

- The lexical note called ῥάστου a rare noun; the lemma ῥάστς parses nowhere and the
  form is in no table, and the gloss 'framework, warp' is drawn from Lang's contextu,
  not from a lexicon. The note is rewritten as a textual note: the plate at 609B prints
  ῥάστου on the full-resolution strip (n309 flag 161), the first OCR reads ῥήστου, the
  second engine and the cleaned layer ῥάστου; the phrase recurs at chapter 4 sentence
  020 (629C, n319 flag 356), whose plate shows the same word without any iota subscript.
  Kept as printed. The chapter-1 sentence 046 ῥάστου warning leaves the baseline with
  this; the διανρέχουσαν warning of the same sentence stays, its lemma διανρέχω parsing
  nowhere. The chapter-4 note's description of n319 flag 356 — 'a second reading has a
  circumflex' — is wrong: the flag's reading is an alpha with oxia and iota subscript
  (U+1FB4), and the plate shows no subscript; reported, not corrected.

## 2026-12-11: chapter layout and contents page

- The chapter file has three columns: the page scan, the Greek, and the
  English. The scan is the archive.org plate, hotlinked through its IIIF
  service at twice the column's width, so the Greek column fills the view and
  the Latin is a sideways scroll away. Nothing from the scan is committed.
- An optional script, `scans.js`, holds the scan column on the plate and
  marginal-letter band of the sentence being read, placing it within the band
  by its order among the sentences that begin there. The band positions were
  measured on n339 and are approximate on other plates. Section 4 no longer
  says that no script runs; it says no script is required to read a file.
- The stylesheet is no longer "kept minimal". It gains a dark scheme.
- `pages.tsv` records which pages have a machine transcription, since `scans/`
  is not committed. The contents page reads it to show, for each book begun,
  pages transcribed, pages translated whole or in part, and every chapter of
  the book from `status.tsv`. A page is translated in part when the chapter
  files cover some of its four bands and not all of them.

## 2026-12-12 — n321–n322 (chapter 5, sentences 000–018)

- Scope: the chapter heading ΚΕΦΑΛ. Εʹ. stands at the head of 633A on n321, kept
  by the first OCR (n321-read.txt) and dropped by the cleaned text layer, as in
  chapter 4; the chapter's proposition is sentence 000 in Greek (Ὡς καὶ ἡ τοῦ
  Χριστοῦ διδασκαλία ...), a Ὡς clause stating the theme in oratio obliqua, so
  heading and body share the column and no tokens are set aside for a title.
  19 sentences, 000–018; 709 tokens, 358 ANN and 351 BARE, the 358 being 238
  distinct annotated lemmas with every occurrence annotated in full — the chapter
  uses no {} repeats. Segmentation was locked before translation and not reopened.
- Plate geometry, verified against the plates and pages.tsv. The chapter opens
  at 633A on n321, where chapter 4 closed at 632D on n320, and closes at 636C on
  n322; the Greek columns are 633 and 636, the jump from 633D to 636A being real
  and locked — chapter 5 skips 634–635, the Latin columns, as chapter 4 skipped
  630–631. References: 000–002 633A, 003–005 633B, 006–010 633C, 011 633D,
  012–015 636A, 016–017 636B, 018 636C. One sentence straddles the plate: 011
  runs n321→n322 at `τροφῶν παραφυκα- | κῆς`, the word printed across the column
  join, the textual note recording it.
- Readings kept as printed, with textual notes, fourteen in all. The Migne
  errors: `πολιτεῖα` (000, a circumflex for the acute of πολιτεία), `ἄθρόον`
  (004, two accents for the one), `οἳ` (008, a grave for the acute), `ὁμολοδίᾳ`
  (010, a delta for the gamma of ὁμολογία, the plate showing the delta), and
  `πὴ` (018, a grave for the acute). The corrupt forms: `ἐκκλήξει` and `εἰπαῖν`
  (004), `ἀνογράφονται` (007), `κατωθεν` unaccented (009), `παραφυκα-κῆς` (011,
  across the column join), `πατρῷαν` unattested (017), `κπθεστάναι` (018,
  probably for καταστῆναι), and `πυῶ-σὸν` (018, for the accusative of the noun
  for 'torch'). And the plate's own printing kept without correction:
  `εἰκόνιστο` (003, the rare form, attested once in the corpus, 'was modeled').
- The πὴ of 018 is settled against the plates and the tables: the cleaned layer
  and the first OCR print π with the eta-varia U+1F74, the grave, both n322
  passes agreeing; the lemma πή (π with the eta-tonos U+03AE) stands in
  attested-forms.tsv with a count of 93, and the table carries no grave accents
  in any encoding. The grave is therefore kept as an error of the print, the
  form printed as it stands with a textual note, by parity with οἳ at 008.
- The citations are LXX throughout and are translated literally with a scripture
  note: Isaiah 66:8 (004, Εἰ ὤδινε γῆ ἐν μιᾷ ἡμέρᾳ, καὶ εἰ ἐτέχθη ἔθνος
  εἰσάπαξ), Psalm 105:15 (012–013, Μὴ ἅπτεσθε τῶν Χριστῶν μου, καὶ ἐν τοῖς
  προφήταις μου μὴ πονηρεύεσθε, the oracle running across the sentence break,
  013 being its second member), Genesis 15:6 (015, Ἐπίστευσε δὲ Ἀβραὰμ τῷ Θεῷ,
  καὶ ἐλογίσθη αὐτῷ εἰς δικαιοσύνην), and Genesis 28:14 (016, Καὶ
  ἐνευλογηθήσονται ἐν σοὶ πᾶσαι αἱ φυλαὶ τῆς γῆς, quoted also by Peter in Acts
  3:25).
- Syntax readings settled: Ἤδεσαν (012) the pluperfect of οἶδα with the present
  sense, 'They knew him utterly to be Christ God'; χρηματίζειν (012) 'receive a
  divine oracle' in the series of theophanic modes; χρεὼν (018) impersonal with
  φᾶναι; μετ' αὐτόν (012) the accusative of sequence; πλὴν adversative with μὲν
  (007); καί γε (016) 'and indeed, even'; κἂν (017) 'and, also'; τοί γε (011);
  ἀνδρῶς (001) the adverb 'manly, excellently' against Lang's rectissime; the
  syntax of οὐ γάρ τοι μέλλον ἢ ἐκείνοις (011) obscure, μέλλον the neuter
  substantive; and ὅσοι μεμαρτύρηται (009) constructio ad sensum.
- Names registered: Σήθ (Seth), Ἐνώς (Enoch) and Νῶε (Noah) at 007, Ἰσαάκ
  (Isaac) and Ἰακώβ (Jacob) at 012 into names.tsv, all biblical, the lemmas
  extracted from the chapter JSON and matched by their English gloss, first
  occurrences verified across the six machine-draft files; Μωσῆς was already
  registered at chapter 2. The printed names carry legitimate graves and
  circumflexes — correct Migne accentuation, not errors — each with a single
  accent, so the accentuation check does not fire.
- Checker: 0 problems, 50 warnings, the baseline; chapter 5 contributes none.
  The corrupt forms the parser cannot read are quoted in the textual notes, which
  suppress the warnings by design, and the five new names parse and are attested;
  the warnings the draft stage expected did not reach the checker. The
  chapter-1 διανρέχουσαν warning stays in the baseline.
- The status.tsv row carried the end column 638; the chapter's last sentence,
  018, closes at 636C on n322, and the row is corrected to 636, with the stage
  checked, 709 Greek words, and the note closing the chapter.

## 2026-12-12: process review after five chapters

- The unattested forms kept as printed were tested against the second OCR. In
  chapters 1-5, 23 of 58 unattested lower-case forms have a close attested form
  in the Open Greek and Latin OCR of the Princeton scan: ἐκκλήξει / ἐκπλήξει,
  κπθεστάναι / καθεστάναι, ὁμολοδίᾳ / ὁμολογίᾳ, ἡγούμενοτ / ἡγούμενοι, αὐτρῖς /
  αὐτοῖς and others; at 1.5 sentence 018 it reads μὴ for πὴ. The line images of
  the archive.org scan at full resolution show the forms as transcribed, so the
  transcription stands. They are misprints or broken type of the 1904 Garnier
  reprint, which the other printing does not share. `tools/transcribe_page.py`
  now flags such a word with the other printing's form and does not replace it;
  section 2 says the textual note cites that form. The existing notes do not yet
  cite it. Whether the base text is the Garnier reprint as scanned or Migne's
  printing where the two differ is not settled here.
- The checker now refuses a capitalised lemma in neither `names.tsv` nor
  `glossary.tsv`, a known word whose form is not in `known-word-forms.tsv` under
  its lemma, and a `status.tsv` stage ahead of the lowest sentence status. It
  warns of an article, pronoun, preposition, conjunction or particle annotated in
  full whose form is in the table. Sections 4, 6 and 9 say so.
- `names.tsv` lacked 127 names that the chapters lemmatize, 120 of them in
  chapter 1. They are entered. Ἐνώς is corrected from Enoch to Enos, after
  Brenton, in the table and in 1.5 sentence 007. Stephen, Leo, Michael,
  Nicholas, Alexander, Basil the Macedonian and Leo the Wise are marked
  english-usage.
- The chapter 1 English gave Latin forms where section 6 transliterates. 64
  name forms are brought to section 6, among them Eusebios, Sozomenos,
  Theodoretos, Sokrates, Evagrios, Theodosios, Prokopios, Herakleios, Photios,
  Tarasios, Kopronymos and Severos of Antioch; Basil of Cilicia is "Basil the
  Cilician". The notes and reasoning keep the forms they had.
- Lemmas corrected, none changing a translation: Σευῆρος (twice misaccented),
  Ταράσιος, Κύρρος (for Κυριστός), Φιλοστόργιος, Ἀγαθίας, Ζώσιμος, Ἱππόλυτος,
  Ἑρμείας, Ἄφρος (for Ἄφρων), Σαμοσατεύς, Οὐαλεντινιανός, Μονοφυσίτης,
  Τριθεΐτης, Ἀγνοήτης, Μονοθελήτης, Μάξιμος and Ῥινότμητος. Sixteen common nouns
  and adverbs lemmatized with a capital take the dictionary's lower case, among
  them σωτήρ, πνεῦμα, εὐαγγέλιον, σάββατον, ἐκκλησία, ἀρετή and ὁπηνίκα.
- 176 articles, pronouns, prepositions, conjunctions and particles whose forms
  were already in `known-word-forms.tsv` were annotated in full. They are left
  unannotated now.
- Chapter 1 was recorded as checked, but sentences 006 and 019 are drafted and
  await the blind second pass. Its stage is drafted. Its header said the file
  held only sentences 001-013; that sentence is removed.
- The digests listed every annotated lemma of their chapter, not the new ones,
  and listed no forms. `tools/update_chapter_tables.py` now writes their new
  lemmas and new forms in the order of the work, and the Greek word counts in
  `status.tsv`. The constructions stay hand-written. The workflow runs the tool,
  and it now checks pull requests as well as pushes to main.
- The page builders stamp the stylesheet version on the pages they write, so a
  local build no longer leaves `index.html` changed.

## 2026-12-12: the numeral parse tag

- A `numeral` parse tag is added for cardinals, ordinals, and numbers written as
  Greek letters (σξʹ for 260, οʹ for 70). A numeral takes no case, gender or
  number suffix; the case it plays in the sentence is stated in the gloss. Section
  4 of CONVENTIONS says so, and `tools/check_chapters.py` accepts the bare tag.
- This was forced by chapter 6. Numerals such as σξʹ and οʹ, and cardinals like
  ὀκτώ, εἴκοσι and τετρακόσιοι, had been given a bare `noun` or `noun-nominative`
  tag, which the parse vocabulary rejects; they are reparsed to `numeral`. The
  gloss keeps the sense, e.g. ἔτη οʹ with `numeral` and "seventy [ἔτη οʹ: seventy
  years]", the seventy years of the captivity in Babylon.

## 2026-12-13 — n323–n329 (chapter 6, sentences 000–098)

- Scope and geometry. The heading line ΚΕΦΑΛ. ϛʹ. stands at the head of 637A on
  n323 and is excluded from the joined text; sentence 000 is the argument line
  (Ἱστορία κεφαλαιώδης ἐν ἐπιτομῇ ...), heading and argument sharing the column
  as in chapter 5. 99 sentences, 000–098; 2653 Greek words by the word-span count
  of the built HTML. The chapter opens at 637A on n323, where chapter 5 closed at
  636C on n322, and closes at 649D on n329; the Greek columns are 637, 640, 641,
  644, 645, 648, 649, and the jumps from 637D to 640A, 641D to 644A, 645D to 648A
  and 648D to 649A are real and locked — chapter 6 skips the Latin columns, as
  chapters 4 and 5 skipped theirs. References: 000–016 637A–D, 017–028 640A–D,
  029–040 641A–D, 041–057 644A–D, 058–076 645A–D, 077–089 648A–D, 090–098
  649A–D.
- Confidence. 35 secure, 41 probable, 23 doubtful; all 99 sentences checked. The
  doubtful sentences were each resolved by plate verification or a textual note in
  the passes over n323–n329, so the stage stands at checked, as chapter 13 does
  with a doubtful sentence among them.
- Readings kept as printed, with textual notes citing the other printing's
  attested form, by the rule of 2026-12-12. The genuine misprints of the plate,
  confirmed by crops: `πχὸς` (092, χ for ρ in πρὸς), `ἀχίβδηλον` (096, χ for κ),
  `πλείστθν` (094, a genuine θ with the crossbar), and `Ἀντήνιον` (090, broken type
  for Ἀντώνιον, annotated with the lemma Ἀντώνιος). The corrupt or unattested
  forms: `ὀστάτῳ` (016, both OCRs ὑστάτῳ), `δυοσεβήματι` (027, the other printing
  δυσσεβήματι), `στίψει` (031, the other printing στίφει), `ἀδελφιῷ` (034, the
  other printing ἀδελφοῦ), `δηοῦν` (034, the other printing δῃοῦν), `μυριάριθμον`
  (035, unattested, no variant to cite), `ἐκτεῖνος` (037, the other printing
  ἐκείνος), `προῤῥυπτον`, `ἐκπιισθέντες` and `ᾐττήθησαν` (040, the archive OCR
  reading προῷπτον, ἐκριπισθέντες and ἥττηνται), `ἡρεμήσειν` (029, the archive OCR
  a smooth ἠ, the other printing ἡριμήσειν), `ἦτ` (055, the other printing ἦν),
  `ἐχείριζεν` (057, unattested, both OCRs agreeing), `ἀρχιληστὴν` (081, the other
  printing ἀρχιλῃστὴν), `φερολογοῦντι` (082, the other printing φρολογοῦντι),
  `θυγατριδὴν` (083, the other printing θυγατριδῆν), `ἡγάγετο` (083, unattested),
  `ἐσύτερον` (089, 092, the other printing ἐσύστερον), `πελέχει` (092, the other
  printing πελέκει), `πλειστάκαις` (089, both OCRs πλειστάκις), `διαδεγμένος`
  (086, unattested), `δίδωσιφ` (090, the other printing δίδωσιν), `Ἀντωνιός` (094,
  the other printing Ἀντώνιός), `ναῦτα` (096, the other printing ταῦτα) and
  `προσδοχία` (096, the other printing προσδοκία). And the name forms kept:
  `Βαχχίδης`/`Βαχχίδην` (027–028, the plate printing Βαχχ- where the other printing
  has Βακχ-, crops confirming; the transcription corrected from Βακχ- to the
  plate), `Ἀννίπατρος` (062, the other printing Ἀντίπατρος), `Κράσος` (069, the
  archive OCR Κράτος), `Δὐγούστου` (083, plate and other printing Δὐ- for the
  attested Αὔγουστος) and `Ἀραδίας` (094, the other printing Ἀραβίας).
- The accent complaints that stand, kept as printed: `ὅπηνίκα` (097), the plate
  showing two accents and an acute before the antepenult with proofing marks over
  the word, the other printing the attested ὀπηνίκα; `προΐών` (097), dialytika and
  acute on the iota and an acute on the omega, the second OCR reading προῖὼν, a
  suspected Migne misprint; `ἤρξεν` (097, the other printing ἦρξεν); `ἔνος` (097,
  the plate showing nu without the crossbar, the second OCR reading ἔτος, the
  attested form for 'year', a suspected Migne misprint); `Τίγράνην` (057, the
  plate showing two accents, the other printing Τιγράνην); and `πάσχειν` (095),
  which the plate genuinely prints with two accents: a fresh-eyes crop re-check
  confirms the slanted acute on the line-end alpha of πᾰ-|σχεῖν and the clear
  acute on the iota, the other printing has the attested πάσχειν, and the form is
  kept, the checker's two-accents warning accepted and not corrected.
- The remaining chapter-6 warnings are accepted as printed: `πρὶνὴ` with two
  accents at 003 and 051 (the digest registers it as a form of πρίν), the
  unaccented `σξ` at 015, `ἑτεροι` at 022, `Ἀντιγονος` at 085, `Αὐγουστος` and
  `αὐθις` at 094, the acutes before another word in `ὅς` at 025 and 082 and in
  `μητρί` at 037, and `Πομπήῖον` with two accents at 078; Ὡς and ὡς are annotated
  in full at 083 and 089 though their forms are in known-word-forms.tsv; and
  `μὲτά` at 056 keeps its plate printing, grave on the epsilon and acute on the
  final alpha, with a textual note.
- The contested reading corrected from the plate: `σῖτον` (068). The word is split
  at 8x, ambiguous between alpha-iota and sigma-iota; the context (χρήματα καὶ
  σῖτον, ὅπλα τε καὶ ἐπικούρους, money and grain, weapons and auxiliaries) demands
  grain, and the transcription is corrected to σῖτον, the other printing's
  attested form.
- The stem Ὑρκαν-: the plate prints Ὑρκαν- with kappa throughout; the
  transcription's χ is corrected to κ in all 26 tokens, five case forms, across 21
  sentences, and the acute is dropped from the upsilon. The lemma Ὑρκανός is
  registered, the older spelling Ὑρχαν- noted in the table.
- The seams kept as printed: at 084 the plate breaks the verb across the line,
  προσ- at the line end and έσιεν, the first OCR reading ἐσιεν as a separate
  token; the transcription had collapsed the seam to προσέσεν, dropping the iota,
  and the joined form is also no word; the printed broken form is kept and the
  translation follows the sense, 'he gave so much weight'. At 089 plate and other
  printing both divide `δια-φόρως` across the column break, the joined form a
  corruption; the printed form is kept and the translation follows Lang's sense,
  'variis certaminibus cum Antigono congressus'.
- The chronology of 042: μετὰ τετρακοσιοστὸν καὶ ἑβδομηκοστὸν πρῶτον ἔτος, 'after
  the four-hundred-and-seventieth first year'; 471 years before Aristobulus (c.
  104 BC) gives c. 575 BC, before the return from Babylon (c. 538 BC), so the
  reckoning or the text is uncertain; πρὸς δὲ μῆνας τρεῖς, 'and three months
  more', the exact force unclear. The translation follows the printed number; the
  ordinals parse as adjectives, following the committed πρῶτος precedent.
- The numerals: σξʹ (015) is 260, with πρὸς τρισίν, 263 years; ἔτη οʹ (012) is
  seventy years, the seventy years of the captivity in Babylon; χ᾽ (046) is 600,
  its syntactic role obscure, likely a marginal chronological marker. The cardinals
  ὀκτώ, εἴκοσι, τετρακόσια and the like take the numeral parse tag of the entry
  above; 32 tokens carry it in this chapter.
- The worn mark over ὃς (034, n325): the plate shows a raised hat-like mark over
  the omicron, a worn acute or circumflex-like, no clean grave visible; the
  transcription's rough and grave are kept, the other printing has the attested
  ὅς, and the mark's ambiguity is recorded here.
- Uncertainties kept without correction: `αἴσχιτα` (028), the plate reading seven
  clusters with the acute on the iota, the count uncertain at 6x, one read seeing
  eight, column 2 αἴσχιτα and column 3 αἰσχιτα; `ἐπιμᾶλλον` (034), the mark over
  the alpha looking flat, macron or acute unresolved, both OCRs reading the acute,
  the corrected form, from ἐπιμελλων, parsing; and `χρανθείς` (095) and `ὢν`
  (038, 054, 097), kept without note — the acute on the iota of χρανθείς clear at
  enlarged crop, the second OCR's grave an artifact, both being orthographic
  variants of the aorist passive participle, and the breathing and accent of ὢν
  unclear at print resolution, the draft's smooth and grave kept.
- The lexical notes of 050: `ἐπεκέκλητο`, anomalous in shape, taken as 'he was
  called' with the pluperfect middle tag, the alternative an imperfect middle
  (ἐπεκαλεῖτο); and `ἀνεῖπεν`, anomalous, the sense 'proclaimed himself king' kept
  with the lemma ἀναγορεύω used for the sense, the form left as printed.
- Scripture: the chapter opens with the prophecy of Genesis 49:10 (000, «Οὐκ
  ἐκλείψει ἄρχων ἐξ Ἰούδα ...»), quoted in guillemets as the plate prints it, the
  translation following the Greek; the guillemets are edge punctuation to the
  builder, so they stand apart from the quoted words.
- Names and glossary: 91 names registered with chapter-6 first occurrences,
  biblical (Ἰούδας, Σωτήρ, Μωυσῆς, Σαοῦλ, Σαμουήλ, Σολομών, Βαβυλών,
  Ναβουχοδονόσορ, Χαλδαῖος, Μῆδος, Ἀστυάγης, Κῦρος, Δαρείος) and the dynasts of
  the Maccabean age (Ὑρκανός, Ἀριστόβουλος, Ἀντίγονος, Βαχχίδης, Ματθίας,
  Ἀσσαμωναῖος, Ἰωνάθης, Τρύφων, Ἀντίπατρος, Ἀννίπατρος, Κράσος, Σκαῦρος,
  Γαβίνιος, Ἀρέτας, Πτολεμαῖος, Μινναῖος), with Καῖσαρ and Μακεδών entered at
  their chapter-1 first occurrences; Ῥωμαϊκός, Περσικός and γαμβρός into
  glossary.tsv. Six rows of names.tsv had their first_occurrence orphaned onto a
  continuation line and are rejoined, and the duplicate Πάρθος row is merged into
  the first, keeping the first occurrence at 016.
- The known tables: the seven new closed-class rows of known-word-forms.tsv come
  with eight new rows in known-lemmas.tsv — δή, οἷος, γέ, μὴν, ὕστερον,
  πρότερον, σφετέρος, ἡρεμέω — each with a New Testament occurrence count of 0,
  below the table's threshold of 50, and the table stands at 317 rows against the
  309 CONVENTIONS names. Four are required by the builder, which refuses an
  unannotated token whose lemma is not in the table, and the chapter leaves δὴ,
  οἷά, γε, μήν unannotated under the closed-class rule of 2026-12-12. The other
  four are registered without a pressing necessity — their forms in this chapter
  (ὕστερον, πρότερον, σφετέρου, ἡρεμήσειν) are annotated in full, and no form of
  them is in known-word-forms.tsv — and are kept. The new rows take δή, οἷος, γέ
  and μὴν off the "New lemmas" lists of the committed chapters 1–4 and 13 when
  their digests regenerate, and that regeneration is part of this commit.
- The status.tsv row carried the end column 652, the contents-list estimate that
  overlaps chapter 7's range (651–654); the chapter's last sentence, 098, closes
  at 649D on n329, and the row is corrected to 649, with the stage checked, 2653
  Greek words, and the note closing the chapter. The description's word count,
  first written as 2610 from the assembly's looser split, is brought to the
  authoritative 2653.
- Checker: 0 problems, 90 warnings. Chapter 6 contributes 22, all of them the
  kept-print forms and accepted annotations listed above. The seven new
  closed-class rows of known-word-forms.tsv (δή, τινος, οἷά, αὐτό, γε, μήν, οἵ)
  turn 35 full annotations in the committed chapters 1–5 and 13 into 'annotated,
  but its form is in known-word-forms.tsv' warnings; they are accepted as in the
  baseline, the committed chapters not reopened for them.

## 2026-12-14 — chapters 1–6 and 13: the committed Greek read again against the plates

- Every committed word was aligned with the archive OCR, the other printing and the
  page drafts; the 1,358 words where they disagree or a rule or the parser objects
  were each seen in a full-resolution crop of the column. 130 words are corrected
  and 10 stray colons removed. No sentence was above `checked`, so the chapters are
  rebuilt from their drafts.
- Breathing and accent misread: ἐνὸν, ἐᾶσαι, ἐξέτι, ἐνόν, οὕτω, αὖθις (5),
  ἀοίδιμον, Ζωσίμου, ὅ γε, ὦφθαι, ἀρᾶς, ἠρεμήσειν, ἠγάγετο, ὑστάτῳ, ἕτεροι,
  Ἀντίγονος, Αὔγουστος, ἦρξεν, ὁπηνίκα, προϊὼν, ἀστράσι, Πομπήϊον, εὐσεβέστατον,
  δυσσεβῆ, διαῤῥήδην, Σολομῶν, ἐκεῖναι, πρινὴ (2), μετὰ, ὃς (3, chapter 1 sentence 088, chapter 6
  sentences 025 and 082, where the merged breathing and grave was read as an acute).
- The grave Migne prints before a comma or other stop had been normalised to an
  acute in these words (ἀρχηγὸς, δεινὴ, ψυχὰς, ἀναλαβὼν, κατιδὼν, λαοὶ, φυλαὶ,
  ἀπολιπὼν, Θεὸν, τελευτὴν, ὢν, λοιποὶ, παραδιδοὺς, ἐμπνευσθεὶς, ἀριθμὸν (2), μητρὶ, ἱερὸν, ἀπολυθεὶς, ἀνειπὼν, ἐπαγαγὼν, χρανθεὶς, Μαρκιανὸν,
  ἀρχηγοὶ); the grave is restored. The acute before an enclitic is restored in τήν τε
  (3), ἄν τις, παρά του, μή τινι, Ἐπεί τοι.
- Iota subscript dropped where the plate has it and the syntax needs it: ῥᾴστου (3),
  ἀνῄει, ἀνῄρηται, Πατρῷον, διεστραμμένῃ, ἱερωσύνῃ, ἀρχιερωσύνῃ, πιεζομένῃ, τέχνῃ,
  περιβαλομένῳ, and the infinitives in -ᾷν (ἐντρυφᾷν, ἀφορᾷν, τιμᾷν, παριστᾷν);
  added where the plate has none: ἐλαχίστη, ἢ and ἣ for ᾗ (chapter 1 sentences 042
  and 049), ὃ for ὁ (chapter 5 sentences 004 and 010).
- The cursive kappa read as chi: Βακχίδης, Βακχίδην, πελέκει, ἀκίβδηλον, προσδοκία.
- Other misreadings, each replaced by what the plate prints: διενηνέχθαι, Κυριστῶν,
  σαφηνείας, διηνυκὼς, παρανάλωμα, περιέξει, ὀφηγήσεται, ἐκκλησίας, μεμαρτύρηνται
  (2), τετίμηνται, ἥττηνται, προὖπτον, ἐκριπισθέντες, ἀδελφοῦ, δυσσεβήματι, ἁλοὺς,
  θυγατριδῆν, ἀποσείσωνται, ἐσύστερον (chapter 6 sentence 092), Δαβὶδ (3), λέγονται
  (chapter 2 sentence 016), σζʹ.
- Corrected to the misprint the plate actually carries, each with a textual note:
  καινότρρα, δίδωσιψ, μαρτυρηθοὶς, οἵμασι, ἔμπλεω, ὀφηγήσεται (for ὑφηγήσεται).
- The colons after ῥυθμίσαι, βιάσομαι, οἶμαι, ὠφελῆσαι, Ἐξέσται, εἶναι,
  διεξέρχεσθαι, ἅπασι, παρέχεται and περιέξει are the broken iota of this typeface,
  read once as ι and again as a colon. At chapter 2 sentence 016 the same glyph is
  the only iota of λέγονται, which had been transcribed λέγοντα:.
- Claims withdrawn. The 2026-12-13 entry and commit bc300ce say a crop confirmed a
  two-accented πάσχειν; the plate prints πάσχειν. The plate prints χρανθεὶς with a
  grave, not an acute. The numeral at chapter 6 sentence 015 is σζʹ, 207, so 210
  years with πρὸς τρισίν, not 263. The 2026-12-11 entry on ῥάστου is withdrawn:
  the plate prints ῥᾴστου, and ἐκ τοῦ ῥᾴστου is 'very easily'; the gloss
  'framework, warp' goes from chapter 1 sentence 046 and chapter 4 sentences 020
  and 027. The textual notes calling the grave of οἳ (chapter 5 sentence 008) and
  the rough breathing of οἵ τε (chapter 2 sentence 016) Migne's errors are
  withdrawn; both are regular.
- Kept as printed after the crop, the notes standing: μεμεῖσθαι, φρανῆσαι,
  διανρέχουσαν, Βασίλῦιος, πραγματεύασθαι, ὑπερφοῦς, κατασραφέντων, δενόμενος,
  εὐσύνοπτου, ὁριώμενον, αὐτρῖς, συρβολικῶς, εεῖον, ἡγούμενοτ, τοσαύνη, παράσχών,
  εἰκόνιστο, ἄθρόον, ἐκκλήξει, εἰπαῖν, ἀνογράφονται, κατωθεν, ὁμολοδίᾳ, κπθεστάναι,
  πολιτεῖα, διέμεινάν, ἐκτεῖνος, αἴσχιτα, διαδεγμένος, πλειστάκαις, ἐσύτερον
  (chapter 6 sentence 089), πχὸς, πλείστθν, ἦτ, Ἀντήνιον, Ἀραδίας, Κυρίας,
  ἐκδειόμενον, οὐτοῦ, Γῆ, κεινὸς, ναῦτα, and the repeated words at chapter 1
  sentence 070.
- Notes that recorded resolved OCR doubts, or called a now-corrected word a
  misprint, are removed; glosses no longer carry textual claims. The English is
  revised where the reading changed it: chapter 1 sentences 019, 025, 042, 046,
  049, 052, 063; chapter 2 sentence 016; chapter 4 sentences 020, 027; chapter 5
  sentences 004, 008, 009, 010; chapter 6 sentences 015, 040, 062, 076 (confidence
  to probable, Philippion the subject), 078, 082, 083, 095, 097.
- names.tsv: Κύρρος becomes Κυρρηστής, the lemma of Κυριστῶν; Βαχχίδης becomes
  Βακχίδης; the Ἀννίπατρος row goes, the printed form annotated under Ἀντίπατρος.
- Not changed: the eight known-lemmas.tsv rows of 2026-12-13 with count 0 stand
  against the threshold of 50.
- Checker: 0 problems, 56 warnings, from 90.

## 2026-12-14: rules from the review of chapters 1–6 and 13

- The review of the committed Greek (entry above) found the drafts wrong far more
  often than the plate: of 126 corrected words, the page draft had the wrong form
  in 121, and the other printing had the right one in 81. Section 2 now has the
  draft take the other printing's attested form unless the full-resolution image
  clearly shows the draft's, and a note that says the plate shows a form names the
  flag or image it was read from. The rule of 2026-12-12 that the draft keeps what
  the scan shows, and that the flag text echoed, is replaced.
- Section 2 now names the printing practices that had been taken for errors: the
  grave before a comma, the -ᾷν infinitive, the acute before an enclitic, the
  relative with its grave, and the broken ι printed as two dots.
- Section 4: a lemma is the dictionary headword and a gloss gives the sense only.
  72 misspelt or printed-form lemmas were found by the checker's new warning and
  corrected (tools commit of this date).
- Section 9: δή, γε, μήν and οἷος stay in known-lemmas.tsv with the count 0 as
  named exceptions, spelled γε and μήν as in MorphGNT; ὕστερον, πρότερον,
  σφετέρος and ἡρεμέω, which no unannotated form needed, are removed. The 53
  annotations of known particles the 2026-12-13 rows had left as warnings, and
  25 repeat markers that pointed at them, are removed.
- Checker: 0 problems, 40 warnings.

## 2026-12-14: the session hand-off moves into the conventions

- Sessions had been started with a pasted hand-off of seven rules that lived
  outside the repository, and its first rule (keep what the scan shows) was
  replaced the same day. The rules it held that this file did not are added:
  section 2, every row of `nPAGE-flags.tsv` is settled, a character from another
  script included; section 4, no sentence is `probable` by default; section 10,
  the order of the build tools, and what a chapter's decisions entry leaves out.
  A session is now started with one line that points here.
- The chapter 7–12 page drafts (n330–n338) were read against the plates: about 60
  words corrected, and the stray `ᢂ` and `ᣞ` the correcting model wrote for ἢ and
  ἣ replaced. `tools/transcribe_page.py` now lists such characters in the flags.

## 2026-12-14 — n378–n379 (chapter 40, sentences 000–014)

- Book 1 is taken from both ends: chapter 7 onward in the main checkout, chapter 40 backward on the branch `ecclesiastical-history-book-01-chapter-40`. Each session adds its own rows to the shared tables.
- The n379 draft is cut at the right edge of the column, and the chapter's last Greek line runs past it: the plate prints κόσμου μὲν ἔτος ͵εφλθʹ, ἀπὸ δὲ τῆς θείας τοῦ Κυρίου γεννήσεως τρίτον πρὸς τοῖς τριάκοντα, and the draft stopped at τοῦ. The words were read at archive.org's IIIF service and stand in the chapter. A page whose last line is set wider than the column will lose words the same way, so the end of each column draft should be checked against the archive OCR.
- Readings corrected from the plates: σπιθαμῶν (002, the draft σπιθμῶν, the plate σπιθα-|μῶν), ἡλικίαν (002, the draft a smooth breathing), ͵εφλθʹ and λʹ (012, 014, the draft ρφλθ᾽ and λ᾽). Attested forms taken where the plate does not clearly show otherwise: οὖλον (002) and ἥμερον (009). ἐπίῤῥιν (004) is kept as printed, with a textual note.
- Accepted warnings: θεανδρικός and πανάσπιλος (000, 010) are real Byzantine words that neither Morpheus nor the reference texts attest (πανάσπιλος is in LSJ); ͵εφλθʹ is a numeral and has no accent.
- Known forms added for lemmas above the threshold: ἰησοῦ, εἶχε, ἤδη, κεφαλῆς, ὀφθαλμούς, ὅσον, μητρί, σαρκός, κόσμου, χείρ, τριῶν, μηδέ, ἑπτά, τρίτον. θεανδρικός is entered in glossary.tsv; the row for Τιβέριος now names both emperors.
- The source note at 001 does not settle the source of the portrait. Comparing it with the letter to Theophilos and with Epiphanios the Monk is left for revision.

## 2026-12-14 — n378 (chapter 39, sentences 000–010)

- The heading ΚΕΦΑΛ. ΛΘʹ is at the head of 748A on n378. The n378 draft starts at the argument line below it, so nothing is missing; chapter 38 ends on n377. The chapter fills 748A–B, and chapter 40 opens at 748C.
- Misprints kept as printed, each with a textual note: Σωτῆροι (000), σοντεμόντα (001) and θαυμάαια (009, the draft having had the attested θαυμάσια). The full stop the plate prints after ἀναγέγραπται (001) is kept, and the translation reads through it.
- Names: Ἰώσηπος gets a second row for the historian, Josephus, beside Joseph the brother of Herod; the table keys on the Greek form, so the two rows share it. Πιλᾶτος is entered.
- The source notes give Xanthopoulos's departures from the received Testimonium (ἀνὴρ σοφός, τοῦ Ἑλληνισμοῦ, ἄλλα without μυρία, ὠνομασμένων) from memory. They are marked as not yet checked against Eusebios or Josephus.
- Known forms added: οἷα, αὐταῖς, εὐαγγελίων, πρώτων, πρώτῃ, πρῶτον, ἀνήρ, ἄνδρα, οὗτος, ταῦτά, λέγειν, φησί, πιλάτου, μέσον, ἰωάννου, διδάσκαλος, γίνεται, ἡμέραν, εἴ.

## 2026-12-14 — n377 (chapter 38, sentences 000–012)

- The whole chapter is in column 745 on n377, from the heading ΚΕΦΑΛ. ΛΗʹ at 745A to 745D. Margin letters: B at «καθισταμένου, δηλούντων», C at «οὐ μόνον διὰ τὴν τῆς θεαρχίας», D at «Εἰ δέ τι καὶ ἄλλο». Sentence 008 begins in B and runs into C; sentence 009 begins at C with Εἴρηται.
- Plate readings that correct the draft: ἡμέρᾳ in the heading, the relative ᾗ (001; the draft had ἢ), ἑκάστη τάξις in the nominative (009; the draft had ἑκάστῃ). The grave before the comma in τριττὺν (008) is kept as printed.
- Attested forms taken where the plate does not clearly show otherwise: διελάβομεν (008; the draft had two accents) and εἰκῇ (011; both OCRs lack the subscript). Both carry textual notes.
- Lang's Latin renders τριταῖος ὁ Λόγος (008) as «quod tertium in Trinitate est Verbum», which does not translate τριταῖος; a latin note records it and the English follows the Greek.
- ἐπιδημία enters the glossary as "sojourn", the verb ἐπιδημέω as "come to sojourn"; οὐσιωδῶς and οὐσιώδης are "in essence".
- The source note on Gregory of Nazianzus, Oration 41, is from memory and marked as not compared word for word.
- Known forms added: ἡμέρᾳ, ἡμέρας, ἡμέρα, ἔχει, ἐκείνης, ἐκείνη, ἄλλος, ἄλλο, ἀποστόλοις, πνεῦμα, πνεύματος, ἐστιν, οὐδέν, ζωῆς, ἔργον, ἑαυτήν, νυκτός, ὀφθαλμοῖς, τρίτη.

## 2026-12-14 — n376 (chapter 37, sentences 000–007)

- The heading ΚΕΦΑΛ. ΛΖʹ stands at 744A on n376, below the last lines of chapter 36; the chapter closes at 744D and chapter 38 opens at 745A on n377. Margin letters: B at «τοῖς ἀποστόλοις ἐπιδημεῖ», C at «μέρει τῆς πρὸς τὸν ᾅδην», D at «τὸ ἅγιον ἐχαρίζετο εἴσοδον. Διά τοι τοῦτο», read from the IIIF image since the column crop cuts the margin.
- τοιούτοι with a comma (001) is kept as the plate clearly prints it, with a textual note; the second OCR's τοιούτοις and Lang's Latin give the sense translated.
- Taken where the plate is not clear: ἁρμονίᾳ (002; draft ἀρμονίᾳ), οἳ (003; draft οἵ), ἑλόμενον (003; draft ἐλόμενον), εἰκῇ (002), and τριήμερος and λόγῳ in the title. Migne's grave before a comma is kept in εἰκὸς (002) and Χριστὸς (007); the acute before an enclitic in ἐπεί τοί γε and Διά τοι.
- The letter numeral μʹ replaces the draft's μ᾽ (006).
- Lang's Latin for 005 has more terms than the Greek; a latin note records it. His footnote at 007 quotes Irenaeus and was not checked against an edition. The OCR dropped most of the Latin of 006-007, which was read from the IIIF image.
- Names: Λάζαρος is entered.
- Known forms added: οὐρανούς, οὐρανόν, τίνος, νόμου, νόμον, νόμος, χάριτι, κόσμῳ, θάνατον, νεκρῶν, δοκεῖ, θρόνον, ἀρχαῖς, ἄγειν, ἅγιον, ἡμέραις, τρισί, οἷον, ἀφ᾽, μηδ᾽.

## 2026-12-14 — n375–n376 (chapter 36, sentences 000–013)

- The heading ΚΕΦΑΛ. ΛϚ stands in column 741 on n375, below the close of chapter 35; the chapter runs to the first lines of 744A on n376. Margin letters on n375, from the OCR's positions and the fragments at the edge of the column crop: A at the first line, B at «Γαλιλαίας ὄρει τούτοις ὀπτάνεται», C at «λήμματος θεωθέντος», D at «μαδὸν τῇ προσευχῇ». The IIIF server returned 404 for every n375 region in this session.
- Taken from the OCRs where the draft's form was neither parsed nor attested: προὐτρέπετο, Πατρὸς, ὑπισχνεῖται, ἐπάγει; and ἁπάσας, ἐπανῄεσαν, ὑπερῴῳ where the plate is not clear. εἴς τε keeps the acute of a proclitic before an enclitic; δηλαδὴ, μεταδοὺς, διατριβὴ and Πατρὸς keep Migne's grave before a comma.
- Kept as the plate clearly prints them, with textual notes: σύν with the acute and Ἰήσοῦ with two accents in the quotation of Acts 1:14 (012), μυοῦν for μυεῖν (003), and the full stop after θεῖον at the head of 744A (013). A mark after ἐκδεχόμενοι (010) is not clear and is not transcribed.
- The quotation of Acts 1:14 takes the King James wording, with the author's opening Καί rendered inside it; the author's ἕως οὗ clause after it is its own sentence (013).
- Lang's footnotes at 002 and 007 (Philippians 2:7; Rufinus) are recorded in latin notes; the Rufinus quotation was not checked against an edition.
- Names: Ματθαῖος, Βηθανία, Λουκᾶς and Μαρία are entered. The Mount of Olives is lemmatised under lowercase ἐλαία.
- Known forms added: ἔθνη, πάσας, υἱοῦ, ἁγίου, ἐντολάς, αἰῶνος, ὄρος, καλῷ, ἀγγέλους, ἀδελφοῖς, γυναιξί, οὗ, δεξιῶν, ἐξουσίας, διδασκάλου.

## 2026-12-14 — n373–n375 (chapter 35, sentences 000–026)

- The heading ΚΕΦΑΛ. ΛΕʹ stands at 737D on n373, after margin letter D; the chapter fills column 740 on n374 and ends in the first lines of 741A on n375. Margin letters on n374, from the OCR and the fragments at the edge of the column crop: B at «καὶ τὸν ποθούμενον», C at «ρᾶτο τοῦ Σίμωνος», D at «θητὴν, καὶ περὶ τῆς τελευτῆς».
- Kept as the plate clearly prints them, with textual notes, and translated as the other printing reads: πεπονηκότι for πεπονηκόσι (002) and the three-letter word read as εἷς for εἴη (004), the reading Lang renders. Also kept: ἐσεῖται (018), ποιμάνοι (016) and ἐφημένῃ (019), which both OCRs or the second OCR read; ἐφημένῃ is lemmatised under ἐφίημι, after Lang.
- Corrected from the plate or the OCRs: Μετὰ δὲ (001), ἕῳ (003), ἐδάφους (008), διεπέραινον (012), ἐρῴη (015), ζώννυσθαι (019), μαθητὴν (020), ἀναδιφᾷν, παρούσῃ, δευτέρᾳ (021), θάνατον (022), θανεῖται and οἱονεὶ (026). The letter numerals νʹ and ρʹ replace ν᾽ and ρ᾽.
- John 21:23 at 025 is quoted verbatim and takes the King James wording; the expanded John 21:22 at 021 is translated literally.
- Names: Θωμᾶς, Ναθαναήλ, Τιβεριάς and Ζεβεδαῖος are entered; the identifications of Πέτρος, Σίμων and Ἰωάννης are widened to the apostles.
- Known forms added: θαλάσσης, ὅλη, ἄρτον, χερσίν, χεῖρας, πολλῶν, ἔργῳ, μαθητήν, θέλω, ἐάν, ζωῇ, ἔρχομαι, τί, σέ, σοί, ἐμοί, καθώς, εἶπεν, φησίν, σώματι, ἵν᾽, ὅπου, δεξιοῖς, ἄλλοις, ἔχουσιν, κύριον, τούτῳ, γ᾽.

## 2026-12-14 — n330–n331 (chapter 7, sentences 000–012)

- The heading ΚΕΦΑΛ. Ζ΄. stands at 652A at the head of the right column of n330, and the chapter fills column 652 on n330 and the first lines of 653A on n331, where the heading of chapter 8 follows εἰληφώς in the same column; chapter 6 closed at 649D on n329. The word καταδουλώσωσι (009) is printed across the page break, κατα- at the foot of n330 and δουλώσωσι at the head of n331, and is written here as one token.
- Kept as the plate clearly prints them, with textual notes: σκαῦος (001, the other printing has the attested σκεῦος), ἀχώρῆσον (001, the attested ἀχώρητον lies behind it, which the draft and the second OCR read), Ἰωὰκεὶμ (002, two accents and a grave before the last syllable), δυναμιωθεῖσα (005, the other printing has the attested δυναμωθεῖσα), and ἀμαρτεῖν (008, both OCRs agree and no attested form lies behind it). Corrected from the plate in the transcription: ὄξιον for ἄξιον and ἀχώρῆσον for ἀχώρητον (001); the first OCR's τιῆς at τοῖς (002) was the outlier, the transcription and the plate agreeing on τοῖς. On n331, in chapter 8's text which is not yet translated, the transcription now reads ἀνδρώας, which the plate clearly shows against the draft's ἀνδρῴας, and φὑράματι, keeping the plate's rough breathing over the υ against both OCRs' unbreathed φυράματι; the plate carries a second mark over the υ that is not settled, and chapter 8, when it is translated, owes the word a note.
- Compound verbs are lemmatised under the bare base: προὐβέβλητο under βάλλω (004), προέθορεν under θρῴσκω and κατωνόμασε under ὀνομάζω and προσανέχειν under ἀνέχω (005); the adjective of θεῖος under θεος (005, 007); the printed impersonal δεῖν under δεῖ, with a gloss (006, 010); γειναμένη under τίκτω (005). ὑπεράγιος (000) keeps the unknown-lemma warning, after πανάσπιλος in chapter 40.
- Lang's Latin at 011 has ren-salis, confirmed by four crops of the plate as a misprint split across the lines of his text; it is no part of the Greek and takes no note.
- Source notes: the parallel of Hannah, mother of Samuel, for Anna (004); the plate's footnote (2), that the chronicle writers record the Virgin born ten years before Christ, for 001.
- Names: Ἰωακείμ and Ἄννα are entered; the first occurrence of Μαρία moves to 7-001, the Semitic form Μαριάμ in 005 being annotated under it, chapter 6's Μαριάμμη being a different person. Glossary: Θεοτόκος is entered, and the note on Θεομήτωρ updated to say Θεοτόκος is met from chapter 7.

## 2026-12-15 — n331–n332 (chapter 8, sentences 000–016)

- The heading ΚΕΦΑΛ. Η΄. stands on n331, in column 653, following the closing word εἰληφώς of chapter 7 at 653A; the chapter fills column 653 of n331 (653B–653C) and the first line of column 656 of n332 (656A–656B), where the heading of chapter 9 follows, so that chapter 9 opens at 656C. The plate headers give the columns: n331 is 653, n332 is 656; the marginal letters divide each column into the lettered bands the sentences cite.
- Kept as printed, with textual notes (§2): προεφήτευς (006; the other printing has the attested form, the plate clearly shows the -εις), ἀνδρώας (006; the plate clearly shows it against the draft's ἀνδρῴας, and the transcription was corrected to it in the chapter 7 session), ἀριδηλότατα (007; the plate misprints it ἀριδτλότατα, the text keeps the attested form), φῦράματι (002; the plate prints the dasia without the oxia, φ + U+1F51 + ράματι, against both OCRs — the note chapter 7's entry left for this chapter), ἀπαγγέλλειν (005; the plate marks it with two accents, the text keeps the single-accent form known to the corpus), ἄγκον (009, n332; the other printing has the attested ὄγκον, the plate prints ἄγκον with the accented alpha, attested once in the corpus beside ὄγκον), πριελθεῖν (011, n332; the other printing has the attested προελθεῖν, the plate clearly prints the iota form), and προσηκον (015, n332; the plate prints it without an accent, annotated to προσήκω). ἔθιμον (008) needed no note: the transcription and the second OCR agree against the first OCR's ἔθεμον.
- εὐλογημένην (006) is not in the reference lexicon; it is annotated inline as the perfect middle participle of εὐλογέω after Luke 1:28, with a textual note, and the tables take no addition. εἴτουν (012) the plate clearly prints; it is annotated after the chapter-06 precedent, lemma εἴτε, conjunction, and glossary.tsv takes the entry (εἴτουν = εἴτε οὖν).
- Two unknown-lemma warnings are accepted: ὑπεράγιος (000, after chapter 7's ὑπεράγιος and chapter 40's πανάσπιλος) and ἀνδρῶος (006, the rare lemma the parser gives for ἀνδρώας).
- The two indeclinable names take the case of the context at each occurrence: Ἐλισάβετ genitive at 000 and accusative at 005; Ἰωσὴφ genitive in apposition at 000, dative at 001, nominative at 009. names.tsv takes Ἐλισάβετ and Γαβριήλ, the first occurrences 8-000 and 8-001.
- γεγονὸς (005) and γεγονός (009) are annotated as the perfect active participle from γέγονα, not aorist middle; one annotation covers both printed forms, the grave and the acute. σοῦ (001) is annotated masculine after the corpus precedent, the person carried in the gloss; Δεσπότῃ takes the lower-case lemma δεσπότης; μῆνα's lemma is corrected from the mistyped μν to μήν; twelve infinitives are reshaped to the infinitive-TENSE-VOICE vocabulary.
- Eight simple-class annotations are dropped after §9 (Ὡς, Ἀλλ᾽, Μή, τίς, σε, Μὴ, Τὸ, ἐκ, their forms confirmed in known-word-forms.tsv); the simple-class annotations stay where the form is not in the table (ἔξω, κἀκείνη, Ἐπεί, εἴτουν, ὥστε, τοίνυν, τοι).
- Translation decisions follow Lang where the Greek is ambiguous, and the notes say so: κἀκείνη (007) follows the reflexive ἑαυτόν and Lang's ipsa, leaving the referent open; οἶκον ταύτης (008) keeps the Greek, the house of this woman Elizabeth, against Lang's domum suam.

## 2026-12-15 — n332–n334 (chapter 9, sentences 000–028)

- The heading ΚΕΦΑΛ. Θ΄. stands on n332, in column 656, following the closing words of chapter 8 at 656B; the chapter fills the rest of column 656 (656C–656D), all of column 657 on n333, and the first lines of column 660 on n334 (660A–660B), where the heading of chapter 10 follows; columns 658 and 659 are Lang's Latin. The letter bands, from the positions on the IIIF full images: n332 A at y=848, B at about 2300, C at 3515, D at 4715; n333 A at 675, B at 2016, C at 3440, D at 4758; n334 A at 692, B at about 2070, C at 3215, D at 4579. Sentence 007 spans the leaf break between n332 and n333, and 022 the break between n333 and n334; each sentence takes the reference of the band in which it begins.
- The 140 flag rows covering the chapter's text were triaged under the §2 rule: the plate at full resolution settles each disputed word; where it clearly prints the draft's form the draft is kept, where it clearly prints a different form the plate's form is transcribed even when unattested, annotated and noted, and where it is unclear the other printing's attested form is taken. Kept as printed with textual notes: Τηνικάδε (002; the plate prints the kappa, the second OCR reads Τηνιχάδε, the plate verified at full resolution), Ζεύγλη (003; the plate prints the eta against the draft's and both OCRs' Ζεύγλῃ, and Lang drops the word, rendering tributum illis sunt), ὀισπονουμένων (009), γενόμετος, Ἀωμαίοις and ἐσ᾽ (012), προσεαγαῖς (014), θυμήρᾳ (017), Ἱεροσολύμων (019; the rough breathing on the iota), ποιεῖγαι (021), and ἐβδομάδες (026). τοῖς κατ᾽ Αἴγυπτον σκηπτοῦ δίκην (015) was verified at full resolution and kept, the dative harsh with ἐπελθόντος, Lang reading impetum in AEgyptum faceret; it takes a grammar note. The transcription was corrected to the plate's forms at Ζεύγλῃ→Ζεύγλη (n332), θυμήρη→θυμήρᾳ, Ῥωμαίοις→Ἀωμαίοις (n333), and ἑβδομάδες→ἐβδομάδες (n334). Kept without notes where the plate confirms the draft: ἤγοντο (007), αὐτῷ (012), ἐπετείαις (023), and ὃ at 028 against the second OCR's ὁ.
- Lang's Latin matches every disputed reading of the chapter; where the Greek is ambiguous the translation follows Lang, and the notes say so: ἑαλωκότα (017) takes Ἀντώνιον as its noun, after Lang's ipsum Antonium illecebris ejus detentum; the Ὡς clause of 009 keeps the annotation's reading of the datives, Lang reading Ut autem Africano videtur.
- The lemma choices follow the parser where it is attested and the corpus precedent where it is not: προερέω for προείρηται (not προλέγω), οἰκεῖος for οἰκείοις, φυσόομαι for φυσώμενοι, ἀσφαλίζομαι for ἀσφαλιζόμενος, χράομαι for χρώμενος, ἐπιτρέπω for ἐπιτραπέντας, λέγω for εἰρῆσθαι, βασιλεύω for βασιλευόμενοι, χρή for Ἐχῆν (the imperfect impersonal, Lang's Oportebat), and ὑποκλίνω for καθυποκλίναντες, the parser's compound κατά-ὑποκλίννομαι being unattested. The parser gives ἀνειπεῖν for ἀνεῖπεν. πλείστος for πλείστην (009) keeps the unknown-lemma warning, after chapter 8's ὑπεράγιος and ἀνδρῶος.
- The declined numerals δυσὶ, δέκα and τεττάρων (008, 018) take the standalone numeral parse, after the precedent of δυοκαίδεκα and ὀκτώ; εἷς (008) takes the adjective parse, after the corpus precedent for that word.
- Names: Ἔσδρας, Ἀράβιος, Ἀφρικανός, Ἀσκαλωνίτης, Ἀπόλλων, Ἀρχέλαος, Μακεδονικός, Ζεύγλη and Μαλίχος are entered, the first occurrences 9-000, 9-008, 9-009, 9-009, 9-009, 9-024, 9-016, 9-003 and 9-013. Ζεύγλη's identification is left unread: the plate prints Ζεύγλη, the second OCR reads Ζεύγλῃ, and Lang drops the word; Ῥωμαϊκός is already in the glossary.
- The chapter's 381 annotated tokens are gathered in two files, sentences 000–013 and 014–028; the guillemets of the Antipater quotation (009, 010) stay bare, as the builder's edge punctuation handles them. The worksheet predates the Ζεύγλη correction and lists Ζεύγλῃ at 105; the annotation key is Ζεύγλη, the disk form.

## 2026-12-15 — n334–n335 (chapter 10, sentences 000–008)

- The heading ΚΕΦΑΛ. Ι΄. stands on n334, following the closing words of chapter 9 at 660B in column 660; the chapter fills the rest of column 660 on n334 (660C–660D) and the first lines of column 661 on n335 (661A–661B). The leaf break between n334 and n335 falls inside sentence 002, between πρὸς and τὴν ἰδίαν, no word split across the leaves. Column 659 on n334 is Lang's Latin, as the chapter 9 entry noted. The heading line is excluded from the body and the chapter's first sentence is the Περὶ ... summary line, as the preceding chapters' are.
- The 83 flag rows covering the chapter's text were triaged under the §2 rule: the plate at full resolution settled each disputed word. Kept as printed with textual notes: ἀπυγραφῆς (000, #174, the plate's υ for the attested ο), Κυρηνίου (001, the genitive unaccented), Συνήλαυνέ (003, two accents, a Migne misprint), ἄντικρις (006, #155; the χ/κ ambiguity settled from the plate, the form kept as printed against the attested ἄντικρυς, Lang's meram ... servitutem confirming the sense, sheer slavery), ταις (008, #207, the only accentuation flag in the body), and ἔσοι (008, #233, corrupt for ὅσοι in the citation of Acts 5:37; the form is attested, so it takes a note only, no unknown-form warning). The plate confirmed the draft at #173 Κυρήνιον, #137 Γαλαυνίτης, #142 Γαμάλας, #143 Σάδδοχον, and #11 ἠριθμημένην. The rows over grave-accented finals — Σωτὴρ (001), Ἰωσὴφ (002, 003), Βηθλεὲμ (002, 004), Ναζαρὲτ (002) — are kept as the plate prints them, the annotations giving the citation forms.
- The lemma choices follow the parser where it is attested and the corpus precedent where it is not: συνώθει (002) the aorist active of συνωθέω, "he compelled"; ἐνῆγε (007) the imperfect of ἐνάγω; ᾧ (008) the dative neuter of ὅς, the saying of Josephus the antecedent; the ordinals take the adjective forms χιλιοστός (001) and ὀκτωκαιδεκάτος (005), the latter the chapter's single unknown-lemma warning, after πλείστος in chapter 9; περίχωρος (002) the noun and σφέτερος (002) the adjective; Γαμάλα (006) the alpha form, the city's name in apposition with ὄνομα; ἀπέστησεν (008) under ἀφίστημι; Πράξεις (008) the capitalised title of Acts; and παρῆν (005) under the eta form of πάρεμι. Σωτήρ (001) is annotated with the capitalised lemma already in names.tsv from chapter 6.
- The translations of the quotations follow the sources: the two Josephus passages of 005 and 006 against Whiston, Antiquities 18.1.1 (the Judas-the-Gaulanite material standing in the same section), and the passage of 007 against Whiston, Jewish War 2.8.1; 008 follows the TR and KJV of Acts 5:37, Nikephoros's ἔσοι the corruption of ὅσοι and κἀκεῖνος ἀπώλετο the TR reading. 004 is Micah 5:2 in the form Origen quotes it in the Philocalia, the match exact, with Eusebius, Dem. Ev., agreeing σὺ Βηθλεὲμ ... οὐδαμῶς ἐλαχίστη εἶ; it is translated directly rather than from the KJV, Nikephoros's θεσπίζουσα being his own addition. The parallel at tlg2733 is Evagrius's scholia and is left uncited. The chronology of 001 is settled literally: 5505 AM, the 42nd of Caesar Augustus, and the 28th after the dissolution of the Macedonian dynasty, the additive ordinals read πρὸς τῷ as "in addition to," after the additive numerals of chapter 9.
- Names: Κυρήνιος, Γαλαυνίτης, Σάδδοχος, Γαμάλα and Πράξεις are entered, the first occurrences 10-000, 10-006, 10-006, 10-006 and 10-008. Glossary: Γαλιλαῖος, Φαρισαῖος and Ἰουδαϊκός are entered, the first occurrences 10-000, 10-006 and 10-007. Γαλαυνίτης is translated "Gaulanite" and Σάδδοχος "Sadoc."
- The chapter's 179 annotated tokens are gathered in two files, sentences 000–004 (83 keys) and 005–008 (77 keys); the seven tokens carrying guillemets take their annotation after the builder strips the edge punctuation, and the bare ἔθνος.» and «Ἐπὶ stay in known-word-forms.tsv. The transcription of the Acts citation of 008 carries the closing guillemet after διεσκορπίσθησαν without an opening one; the disk form is kept and the builder's edge punctuation emits it as text. The same surface form reads differently at different places and takes an override: Ἰούδα genitive at 000 is the person Judas, Ἰωσὴφ at 003 the accusative of Συνήλαυνέ, Βηθλεὲμ at 004 the vocative; the region "Judah" at 004 keeps the default annotation. Καίσαρος, Ἰώσηπος, ἀπογραφῆς and Συρίας are neutralised in the annotation files to one entry each, the shared forms of the chapter.

## 2026-12-17 — n335–n337 (chapter 11, sentences 000–024)

- The heading ΚΕΦΑΛ. ΙΑʹ. stands at 661C on n335, following the closing words of chapter 10 at 661B; the chapter's Greek fills the rest of column 661 on n335 (661C–661D), column 664 on n336 (664A–664D), and column 665 on n337 (665A–665C), closing at 665C where chapter 12 follows at once (its first flag row, θεοδόχου #338, belongs to chapter 12). The end column is set at 665, the last reference being 665C and chapter 12 starting within the same column. The leaf break between n335 and n336 falls inside sentence 002: n335 ends ἀνέκλει- and n336 opens πτον, the two halves joined as ἀνέκλειπτον, the neuter of ἀνέκλειπτος (LSJ "unfailing"; cf. Luke 12:33). The break between n336 and n337 falls at the boundary of 013 and 014: n337 opens Ἐπὶ τούτοις. The marginal letters on n337 (A after ἔφεξῆς, B after ἐξ ἀντιγράφων, C at the Νάθαν line, D at the φυλὴν μὴ ἄλλαις line) give the section letters of the references 665A–665C, and the running head on n337 reads 668. Lang's Latin (CAPUT XI. Epistola Julii Africani historici ad Aristidem ...) faces the Greek on the opposite column. The heading line is excluded from the body and the first sentence is the superscription Ἐπιστολὴ ...; the segmentation is locked at 25 sentences (000–024), 856 Greek words.
- The flag rows covering the chapter's text were settled plate by plate, the plate being the authority (full-resolution line images; for n337, manual crops of the whole-page jpg). All were kept except two changes: n336 #1 πτου → πτον, the page-break half-joined as ἀνέκλειπτον; and n336 #387 ο → ἅ — the plate's line ends "ἐπισημότε, α" and the next line reads "οὐκ ἦν ἐξειπεῖν," so the relative is read ἅ: Τὰ γὰρ κατὰ νόμου γένεσιν ἐπισημότε, ἅ οὐκ ἦν ἐξειπεῖν. Kept as printed with textual notes: δευτερογαμίαις (003, #69, attested in attested-forms.tsv but its lemma not carried by the standard lexica — the chapter's single unknown-lemma warning, after πλείστος in chapter 9 and ὀκτωκαιδεκάτος in chapter 10), εὐρήσομεν (009, #289, attested, printed εὐρήσο-/μεν), ἐπισημότε (012, #386, a short comparative, "neither parsed nor attested"), and Ἀφρικανάς (023, #263, an inflected form 'neither parsed nor attested'; the plate confirms the body's printing of the closing formula Ταῦτα μὲν ὁ Ἀφρικανάς, and the form is kept as printed, the lemma Ἀφρικανός standing in names.tsv). The plate confirmed the draft at the heading (237–240), Χριστοῦ (251), δοκούσης (252, the OCR's δοχαύσης garbage), εὐαγγελιστῶν (256, a blot over the στῶ but sense and draft agree), τἄλλα (291), τἀληθοῦς (304), Εὐαγγελίων (318), ἠρίθμητο (339), διαδοχῇ (348, the dative -ῃ, the plate's mark faint), δέδυτο (361), ἀναστάσει (369, the OCR's ἀναστάτει wrong), Ἐσθὰ (235, = Latin Estha), Ἠλεῖ (195), Μετθὰν (216), Ἀμανίτου (36), and Ναζαρῶν and Χωχαβᾶ (130, 132). The variant spellings across columns are kept as each plate prints them, sliced verbatim and never normalized: Σολομῶνος (n336) against Σαλομῶνος (n337), Ἰκὼβ (n336) against Ἰακώβ (n337), and Ματθὰν (007–008, the first occurrence) against Μετθὰν (020).
- Names: 14 new rows — Ἀριστείδης (000), Νάθαν (003), Ματθάν (005), Μελχί (006), Ἡλεί (006), Ἐσθά (007), Ἀδάμ (013), Ἀχιώρ (014), Ἀμανίτης (014), Ῥούθ (014), Μωαβῖτις (014), Ἰσραηλίτης (014), Ναζαρῶν (014), and Χωχαβᾶ (014); Ἰουδαϊκός is skipped, already carried in glossary.tsv from chapter 10. The lemma Ματθάν covers both the ancestor of Matthew's list (005) and Africanus's husband of Estha (007–009), the note naming the Africanus figure. The builder's AFRICANUS variable resolves the lemma Ἀφρικανός from names.tsv at run time, so that it is never hand-typed in the builder; the printed Ἀφρικανάς of 023 takes that lemma.
- The voice tags follow the chapter's policy: perfect and pluperfect middle forms of active-lexicon verbs take the plain middle (ἠρίθμητο and δέδυτο pluperfect middle; γέγραπται, παραδέδοται, ὥρισται perfect middle), the passive sense carried by the translation ("had been counted," "was not yet established," "it is written," "is handed down," "has been fixed"); other passive-sense middles take middle-passive (Συνάγεται, ἱστορεῖται, εὐρίσκεται present middle-passive; κειμένου and παρειλημμένα perfect middle-passive participles); deponent and middle-lexicon verbs with active sense take the plain middle — the four conversions χράομαι (001, future middle), μιμέομαι (002, imperfect middle), διαδέχομαι (002, aorist middle), and διηγέομαι (004, future middle) — while ἱστορέω, συνάγω, and ἐκτίθημι keep middle-passive where their forms are middle-passive, and εὐρήσομεν (009) takes the plain future active as the contracted future of εὑρίσκω. REASONING is free text and not validated: the shorthand "perfect passive" for γέγραπται, παρειλημμένα, and ὥρισται follows the precedent of chapters 9 and 13, where προείρηται reads "perfect middle-passive" at 9-007 and "perfect passive" at 13-016, and is not treated as an error. A full audit of the 25 REASONING entries against the parse strings corrected four: 000's δοκούσης "present middle participle" to "present active participle"; 002's ἠρίθμητο "imperfect, 'were counted'" to "pluperfect middle, 'had been counted'," with the ENGLISH and the range translation following (Lang's numerabantur being a translation choice); 007's ἀποδεικτέον "verbal adjective in -tos" to "in -τεος"; and 024's περιστρέφοιτο "aorist passive subjunctive" to "present middle-passive optative," the stale aorist reading. The ANN audit corrected three parse strings that contradicted analyses.txt: κειμένου (007) nominative to genitive, κατάγοντες (007) present middle to present active, and ἐξαριθμούμενος (010) present active to present middle.
- Text and quotations: the chapter carries two quotation blocks, the body showing exactly two « and two »: the first opens at 002 (Λέγει δὲ αὐταῖς λέξεσιν οὕτως·) and closes at 013 (κατ᾽ ἀνάλυσιν.»), the second opens at 014 (παρειλημμένα οὑτωσί πως διέξεισι·) and closes at 022 (ὁ Ἰωσήφ.»). The unclosed "[" in 014 (οἰόμενος [εὐγενὴς ἀναφανεῖσθαι) is as Migne printed it and is kept verbatim. ἀναγράπτων (014) is read as the present active participle of ἀναγράφω, "being registered," against the parser's noun ἀνάγραπτος. The divine epithet of 017 takes the lemma θεῖος with the precomposed iota-with-perispomeni U+1FD6, byte-identical with the precedent chapters 2, 36, 37, and 38, and never typed decomposed. The chapter's 434 annotated tokens are carried inline in the builder and merged with the ENGLISH, REASONING and NOTES tail; the builder emits the 25 sentences and 856 words, and the checker ends at 0 problems, 111 warnings, the sole chapter-11 line being the accepted δευτερογαμία lemma warning at 003.

## 2026-12-18 — n337–n339 (chapter 12, sentences 000–019)

- The heading ΚΕΦΑΛ. ΙΒʹ. stands at 665D on n337, following the closing words of chapter 11 at 665C (the D marginal letter of column 665 sits at the φυλὴν μὴ ἄλλαις line, as the chapter 11 entry records); the chapter's Greek fills the rest of column 665 on n337 (the Περὶ argumentum and 001), column 668 on n338 (668A–668D), and the first lines of column 669 on n339 (669A), closing at 669A where the heading of chapter 13 follows at 669B. Columns 666 and 667 — the facing column of n337 and the first column of n338 — are Lang's Latin and are never cited. The marginal letters of n338 give the section letters of column 668: A at the column's first line (Μήπω δὲ, the opening of 002), B at σφετέρας, the second line of the shepherds sentence (009), C at λέμνετας, the second line of the Οὕτω sentence (011), and D at μέγαν, the first word of the line in the middle of the Cherubim sentence (015). Sections B, C and D therefore begin mid-sentence — 009, 011 and 015 each run over a section boundary — and each sentence takes the reference of the section in which it begins. The leaf break between n337 and n338 falls at the boundary of 001 and 002, n337 closing ἀπογραψόμενος and n338 opening Μήπω δὲ; the break between n338 and n339 falls inside 017, between Ἡσαΐαν and χρησμῷ, the first two rows of n339 being 017's last two words; no word is split across the leaves. The heading line is excluded from the body and the first sentence is the Περὶ ... argumentum; the segmentation is locked at 20 sentences (000–019), 514 Greek words.
- The 54 flag rows covering the chapter's text (1 on n337, 39 on n338, 14 on n339) were triaged under the §2 rule, the plate at full resolution settling each disputed word. Kept as printed with textual notes: περιλέμνετας (011, #224, Migne's misprint for περιτέμνεται, λ for τ and -τας for -ται, the Latin circumciditur and the second OCR requiring the attested form; the body keeps the printed form, the lemma περιτέμνω), προσηγυρίαν (011, #237, for προσηγορία, the plate's γυ against the draft's γο), λεγόντων (010, the plate's genitive where sense and Lang's dicentes require the nominative λεγόντες, the doxology of Luke 2:14), and ἐπῆει (018, #15, the irregular form from ἔπειμι, kept as printed with the dative τῷ θεσπίσματι). The note of 011 carries three forms, θεάνθρωπος among them, the rare compound title of the Word, and the note of 000 carries θεοδόχος, the epithet of Simeon. The plate confirmed the draft at the argumentum's θεοδόχου (#338, the inflected form) and at the n339 rows ὃς (#3, the plate's grave before the stop, Migne's practice as in chapter 1's ἀριθμὸν and Χριστὸν, the OCR's ὅς wrong), ἕξει, λήψεται, υἱὸν (#13, the plate's grave before the comma verified in zoom, the OCR blank), τοῦ, ἤδη, οἰκείαις, πιστώσαιτο (#47, the plate's -σαιτο against -σατο), ἐληλακὼς and ὀφθαλμοῖς. Migne's grave before a comma is kept as printed, per the rule of 2026-12-14 and the precedents of chapters 37 and 38. The unflagged restoration: the n339 transcription had omitted "Χριστὸν Κυρίου ἰδὼν ὀφθαλμοῖς," after ἐληλακὼς in 019; the plate shows it (the g339-09 crop) and the djvu Greek confirms; restored in the body. Ἡσαΐαν (#401) is kept with the upsilon as printed, the OCR's Ἡσαῖαν lacking it.
- The lemma choices follow the parser where it is attested and the corpus precedent where it is not. A full audit of the chapter's 262 annotation keys against analyses.txt corrected two lemmas: ἐσομένην (009) takes εἰμί, the parser's analysis of the form, the draft's ἔρχομαι being the lemma of a different verb whose future is ἐλευσόμενος, while τὸ ἐσόμενον of 015 keeps εἰμί consistently; and περιστερῶν (013) takes περιστερά, the parser's first analysis of the form, the draft's περιστερόν standing among none of its three (περιστερά, περιστερεών, περιστερός). The audit confirmed the rest benign: the parser's numbered variants (θεῖος, ἄπειμι, λέγω, πάρειμι, χράω), the suppletive ἰδὼν under ὁράω, and the plate-kept lemmas περιτέμνω and προσηγορία. The perfect participle πεφθακότες (002) keeps φθάνω over the parser's φθάζω, the correct perfect stem. The divine epithets take the lemma θεῖος with the precomposed iota-with-perispomeni U+1FD6, byte-identical with the precedent chapters and never typed decomposed. Five rare lemmas keep the chapter's unknown-lemma warnings: ὑπαπαντή and θεοδόχος (000), θεάνθρωπος and κατά-ὑποδείκνυμι (011), and ἐπί-σκαίρω (015).
- Names: five new rows — Συμεών (000), Σαλώμη (002), Δεκέμβριος (003), Χερουβίμ (015) and Ἡσαΐας (017), the last with the upsilon the plate prints. Ἄννα (014) is already carried in names.tsv from chapter 7, where it is the mother of the Theotokos, wife of Joachim; the chapter's ἡ πρεσβύτις Ἄννα is the prophetess of Luke 2:36, Lang's grandeva Anna, one lemma covering two figures as with Ματθάν in chapter 11; the line stands unchanged and the annotation's gloss names the prophetess. Γαβριήλ, Μαρία and Μωσῆς are re-meetings already carried from earlier chapters, and Λόγος stands in the glossary as the title of Christ.
- The voice tags follow the chapter's policy: the middle-passive forms take middle-passive — βαρουμένη (001), τελεῖται (004), γεννωμένῳ (005) and γεννωμένου (009), ἀνακλίνεται (006), διαπορούμενον (008), the plate's περιλέμνετας (011), ἄγεται and εἰθισμένον (013), ἐποχούμενον, κεῖται and ἀντιλεγόμενον (015), ἀπελύοντο (016) and διαπιστούμενον (019); the plain middle carries the deponent and middle-lexicon verbs with active sense — ἀπῄει (001), ἐδέχετο (008, imperfect), παρέπετο (010), καταδέχεται (011), ὑποδέχεται and αἰνιξάμενοι (015) — and the perfect middle of an active-lexicon verb, ἀπολέλυται (019), the passive sense carried by the translation, "he has been loosed". κυκλουμένης (013) is a present middle, middle form with active sense, the audit correcting the draft REASONING's "middle-passive" to match the parse string. The genitive absolute is the chapter's characteristic construction, often two or three in one sentence.
- Text and translation: the body carries no guillemets, the plate printing the chapter's quotations bare, the doxology of Luke 2:14 at 010 and the LXX of Isa 7:14 at 018 among them. 018 is the chapter's single doubtful sentence, the syntax of διαπιστεῖν ἐπῆει τῷ θεσπίσματι and the irregular ἐπῆει not being fully settled; it carries the doubtful flag and the textual note. The translation follows Lang where the Greek is loose: 013's "or two young pigeons", 015 folding ἐν βραχεῖ βρέφει into "the little infant" after Lang's parvulum, and 016 dropping ἐξ αὐτῆς, which Lang also drops. 019's χρῶντα takes a latin note, its syntax unclear and Lang omitting it. The builder emits the 20 sentences and 514 words, and the checker ends at 0 problems, 116 warnings, the chapter-12 lines being the five tolerated rare-lemma warnings.

## 2026-12-19 — n341–n342 (chapter 14, sentences 000–016)

- The heading ΚΕΦΑΛ. ΙΔʹ. stands at 673C on n341, following the closing words of chapter 13 at 673B (the A and B marginal letters of column 673 fall in the chapter 13 tail, out of scope); the chapter's Greek fills the rest of column 673 on n341 (673C–D, the Περὶ argumentum and 001–004 down to the column's end ἵν᾽) and all of column 676 on n342 (676A–D, from the continuation ἐκεῖνος φόβου λυθῇ to the closing formula Ἀλλὰ περὶ μὲν τούτων οὕτως.), closing at 676D, the last section of the column; chapter 15 opens at 677 on n343. The facing columns — 674 on n341 and 675 on n342 — are Lang's Latin, the CAPUT XIV summary and translation with the Macrobius and Eusebius footnotes on 674, and are never cited. The marginal letters of 676 give the section letters: A at the column's head (the continuation ἐκεῖνος φόβου λυθῇ), B at ἀποῤῥήτοις Θεοῦ εἴργειν μὲν δυναμένου, C at ἑορτὴν τοῦ Πάσχα (the line after the split σύνα-), and D at ξενηκώς (the second half of προὐξενηκώς); sections B, C and D therefore begin mid-sentence, and each sentence takes the reference of the section in which it begins. The leaf break between n341 and n342 falls inside 004, between the column's last word ἵν᾽ (with the coronis) and the next column's first word ἐκεῖνος; no word is split across the leaves. The heading line is excluded from the body and the first sentence is the Περὶ ... argumentum; the segmentation is locked at 17 sentences (000–016), 578 Greek words.
- The 110 flag rows covering the chapter's text (40 on n341 and 70 on n342) were triaged under the §2 rule, the plate at full resolution settling each disputed word. Changed to the plate's reading: κατ᾽ for καθ᾽ (174, the plate's tau with the coronis against the draft's rounded delta), ἀλλά with the acute (179), Βηθλεὲμ with the grave on the second ε (293, the ch10/12/13 precedent), ἐθέσπιζεν (300, the plate's ζ with the descending loop), ὦ (316, the accented omega), τις unaccented (33), ἄν (44), ἥκιστά (69), τινί and θριξί with the acute (128, 160), σύναμα (209, the plate's line-end σύνα- joined), προὐξενηκώς (305, the word splitting across the leaf break, the line ending προὐ- and the next beginning ξενηκώς), and εἰχόνα (357, the plate's χ against both OCRs' κ, read as τὰ εἰκότα). Kept as printed with textual notes: the corrupt clause καὶ οἱ ποδῶν ἔχειν (188, no emendation settled, Lang carrying the sense), ἀπερεύξηται (217), Πατρὸς with the engraver's grave (329), and χρεῖττον (342, the plate's χ against both OCRs' κ, the lemma κρεῖττον). The plate confirmed the draft at the argumentum's Βηθλεὲμ (145) and at the n342 rows ὦφθαι (16), ἀνῄρει (25), Ἡρώδου (136), ὃν (291), διατεθεῖσα (295), and εὑρετής (289). Migne's grave before a word is kept as printed, per the rule of 2026-12-14.
- The lemma choices follow the parser where it is attested and the corpus precedent where it is not. The compound προὐξενηκώς (305) takes the bare base προξενέω (the ch7 precedent), the perfect stem προὐξένηκα of LSJ. The corrupt εἰχόνα (357) is read as the neuter plural εἰκότα under εἰκός, the sense per Lang's parentibus, qua decebat, tribuens. The corrupt ἐρῇ (005) is kept as printed with the lemma as printed and the parse marked uncertain (the ch1 019 precedent), the sense per Lang's que comprehendi non possent. καμοῦσιν (012) takes κάμνω, the aorist active participle with the gender mixed to the masculine of αὐτοῖς, the Lang sense (admodum fatigatis et dolentibus) in the gloss. ὦφθαι (004) is the perfect middle-passive infinitive of ὁράω. The adverbial adjectives take the adjective as lemma (αἰσχρῶς, ἀνοήτως, ὑπερφυῶς, πρώτως, περιπαθέστερον), the pure adverbs their own (αὖθις, ἥκιστα, ὕστερον, ὁμοῦ, ἠρέμα, ἑξῆς, ὥσπερ, σύναμα), and the fused κἀκεῖσε and κἀντεῦθεν the base adverb. Two lemmas keep the chapter's unknown-lemma warnings: ἀπερεύξηται (001) and ἐρήμος (007, from ἐρήμοις).
- Names: two new rows — Ῥαχήλ (006, the mother of Benjamin, Herod's slaughter of her children cited from Matthew 2:18) and Ζαχαρίας (007, the father of John the Baptist, Luke 1, his speech loosed at the child's naming). Ἰωάννης and Ἰωσήφ are re-meetings already carried from chapter 1, the identifications extended to name John the Baptist (chapters 8 and 14) and Joseph the foster-father of the Lord (chapter 14); Ἐλισάβετ (007) is already carried from chapter 8 as the mother of John the Baptist. The indeclinable names of the chapter — Ἱεροσόλυμα, Ἰσραήλ, Βηθλεέμ and Περσίς — take the case of the context at each occurrence, the lemma resolved from names.tsv or the glossary at run time.
- The voice tags follow the chapter's policy: the perfect and pluperfect middle forms of active-lexicon verbs take the plain middle (ἐμέμνητο pluperfect middle of μιμνήσκω, πεφυγάδευτο, the passive sense carried by the translation); other passive-sense middles take middle-passive (διεσώζετο, συνετελεῖτο, ἐχρηματίζετο, παραδείκνυσθαι); deponent and middle-lexicon verbs with active sense take the plain middle (ἵεντο imperfect middle of ἵημι, χρώμενος, γινομένη, διαλεγόμενος, πυνθάνομαι, γίγνομαι, αἱρεῖσθαι, ἐνδεικνύμενος, Lang exhibens); and the aorist -θ- passive forms of active-lexicon verbs take the plain passive (διαλυθείσης, ἐγχαραχθείσης, χρηματισθείς, διατεθεῖσα). ἀνεδείκνυτο (007) is reflexive here, Lang's se exhibuit, the plain middle. The substantivised adjectives all parse as the adjective, the gloss carrying the syntax — subsumed only where truly substantive, attributive or predicate elsewhere (μιαιφόνον with χεῖρα, καινῶν with ζητημάτων, and φανερὸς, ἄδηλος, θαῦμα and εὑρετής as predicates with γίγνομαι or ἦν).
- Text and translation: the chapter carries the Matthew 2:18 citation of 006 (Ῥαχὴλ εἰσῆγε κλαίουσαν τὰ τέκνα αὐτῆς) and the Baptist material of 007 against Lang. 001 and 005 are the chapter's two doubtful sentences: 001's clause-chain καὶ οἱ ποδῶν ἔχειν is corrupt with no emendation settled, and 005 is corrupt in both Greek and Lang; both carry the doubtful flag and the translation follows Lang, 005 with a latin note. The chapter's closing formula Ἀλλὰ περὶ μὲν τούτων οὕτως. (016) matches Lang's Et de his quidem satis. The builder emits the 17 sentences and 578 words, and the checker ends at 0 problems, 118 warnings, the chapter-14 lines being the two tolerated rare-lemma warnings at 001 (ἀπερεύξηται) and 007 (ἐρήμος).

## 2026-12-20 — n343–n344 (chapter 15, sentences 000–018)

- The heading ΚΕΦΑΛ. ΙΕʹ. stands at the head of column 677 on n343, the marginal letter A at the chapter's first line; the chapter's Greek fills the rest of column 677 on n343 (677A–D, from the Ὡς ... argumentum to the column's foot at Πυρετὸς) and column 680 on n344 (680A–C, from μὲν γὰρ ἦν οὐ λάβρος to the closing τῶν ἀλγηδόνων), closing at 680C where chapter 16 opens on n345. The facing columns — 678 on n343 and 679 on n344 — are Lang's Latin, the CAPUT XV summary and translation, and are never cited. The marginal letters were read at full resolution in the inner margin: 677 A at the chapter's head, B at line 15, C at line 30, D at line 44; 680 A at line 1, B at line 14, C at line 29, D at line 42. Sentence starts fall on the recorded lines, giving 145:677A for 000–002, 145:677B for 003–004, 145:677C for 005–006, 145:677D for 007, 145:680A for 008–010, 145:680B for 011–014 and 145:680C for 015–018. The leaf break between n343 and n344 falls inside 007: n343 ends Πυρετὸς and n344 opens μὲν γὰρ ἦν οὐ λάβρος; no word is split across the leaves. The heading line is excluded from the body and the first sentence is the Ὡς ... argumentum; the segmentation is locked at 19 sentences (000–018), 664 Greek words. Sentences split only at periods and question marks, never at the middle dot; 003 and 006 fuse Nikephoros's introduction with the first sentence of the Josephus quotation they open, after the chapter 10 precedent.
- The 83 flag rows covering the chapter's text (68 on n343, 15 on n344) were triaged under the §2 rule, the plate at full resolution settling each disputed word. Changed to the plate's reading: ἐξέρρηξε for ἐξερρήξε (row 9; at 6x zoom the acute sits on the epsilon after the xi, and the OCR layers' ἐξέῤῥηξε and ἐδέῥῥηξε are at the resolution floor), and ἡγημένος for ἡγούμενος (row 159; at 4x zoom the line opens μένος with the perfect-middle ending, the preceding line ending ἡγη-). Kept as printed with textual notes: διεξιόνοος (185, Migne's misprint for διεξιόντος, both OCR layers reading διεξιόντος), ὑδροπιῶντος (n344 21), σηπεδῶν (29), ἠγρήτο (73, the first letter at the resolution floor), ὑποχρηῖσαι (217, the chi on the plate against the OCR's ὑποκργῆσαι), τοος (219, unaccented and unparseable, both OCR layers agreeing; it stands probably for the article τοὺς with the demonstrative τούσδε), and προανηρεμένοις (305, spanning the line break). The plate confirmed the draft at δρεπόμενος (24, the delta against the OCR's ὀρεπόμενος), τῆς (51), Ἀβιληνὴ (74), ἐσομένων (96), δραματουργίαν (131), Πυρετὸς (347), ἤτρον (n344 25), Καλλιῤόην (71), Αὐθις (243, the alpha against the djvu's ΔΥΟις) and πλήξων (282, the xi against the OCR's πλήρων).
- The lemma choices follow the parser where it is attested and the corpus precedent where it is not. The divine epithet of 002 takes the lemma θεῖος with the precomposed iota-with-perispomeni U+1FD6, byte-identical with the precedent chapters 12 and 14; the draft's θείος drew the lemma warning, the bare form θείος being neither attested nor parsed while θεῖος is attested 881 times. Personal pronouns take the masculine gender in the parse — ὑμεῖς pronoun-nominative-masculine-plural, the addressees being Salome and Alexas — after the precedents of ἐγώ and σύ; the predicate adjective πότιμα parses adjective-nominative-neuter-plural in the corpus field order. Corrupt and unattested forms keep the lemma as printed, the parse marked uncertain where the syntax is unsettled: ἐξέρρηξε (000), ὑποχρηῖσαι (014), τοος (015, article-accusative-masculine-plural?) and περιαθμήσας (017). Attested irregular forms take their lexicon lemma: διανεῖμαι (011) under διανέμω, the infinitive-aorist-passive with the passive sense, the form attested 32 times; οἶδα (014) perfect active with present force; ἔφη under φημί; σχεῖν under ἔχω; θελήσητε under ἐθέλω; αἰσθηθείς (016) under αἰσθάνομαι, the aorist passive participle with the active sense; περιστήσαντες (015) under περιίστημι, agreeing with the second-person plural subject of κτείνατε; and εἰώθει (017) under ἔθω. The compounds lemmatise under the full compound without hyphen (προσκυρόω 001, ἀναθάλπτω 010, συγκλείω 013, διανέμω 011); the ordinals take the adjective (δεύτερος 003, τρίτος 018) and the cardinals the numeral (τέσσαρες 001, πεντήκοντα 011).
- Names: nine new rows — Ἰορδάνης, Καλλιῤῥόη, Ἱεριχώ, Ἱππόδρομος, Φίλιππος, Ἰτουραία, Τραχωνίτις, Ἀβιληνή and Ἀλέξας, the first occurrences 009, 009, 012, 013, 001, 001, 001, 001 and 014. Ἀλέξας is confirmed a proper noun by Lang's "Alexa viro ejus". Ἀρχέλαος (001) and Λυσανίας (001) are re-meetings already carried from chapters 9 and 6. Glossary: Θεομάχος (002), Herod's epithet kept as a common noun and not a separate person, Lang: Herodem hunc bellum Deo moventem; and Ἀρχαιολογία (000), the title of Josephus's Antiquities.
- The voice tags follow the chapter's policy: the middle-passive carries the passive-sense middles (πλήττεται and διαφθείρεται 001, ἐμερίζετο 006, διετείνετο 016, καθίστατο and προσεκυροῦτο 001); the plain middle the deponent and middle-lexicon verbs with active sense (ἀντείχετο 008, παραγίνεται 012, διεξέρχεται 006, ἡγημένος 003, ἐπεβάλετο 016, προσκαλεσάμενος 014, and ἠγρήτο 009 with the parse marked uncertain); the aorist -θ- passive forms of active-lexicon verbs the plain passive (πληγεὶς 000 and 003, διαιρεθείσης 001, χαλασθέν 010); and the perfect middle of an active-lexicon verb the plain middle, the passive sense carried by the translation and the gloss (ἡγημένος 003, "having reckoned", and προανηρεμένοις 018, "two having already been killed before").
- Text and translation: the chapter carries the two Josephus quotations of 003 (Antiquities 17, the sickness passage) and 006 (the second book of the histories of the surrender), both translated against Lang's Latin; the Josephus parallels were consulted in Whiston for the sense of the quoted passages and of the baths and the oil vessel (Antiquities 17.171–194; the bath parallel at BJ 1.657), the Greek of Antiquities 17 not being verifiable online. 015 is the chapter's single doubtful sentence: τοος is unparseable as printed and the clause's syntax is genuinely unsettled, Lang having no counterpart. The chapter's 359 annotated tokens are carried inline in the builder; the builder emits the 19 sentences and 664 words, and the checker ends at 0 problems, 133 warnings, the chapter-15 lines being the eleven tolerated rare-lemma warnings (ἀποφυρά 004, ὑδροπιῶντος and ἤτρον 007, ἠγρήτο and ἀσφαλτῖτις 009, ἀναθάλπτω and πυελός 010, ὑποχρηῖσαι 014, τοος 015, περιαθμήσας 017, προανηρεμένοις 018) and the four tolerated accentuation warnings on the plate's own orthography (τάς 003, χαλασθέν 010, Αὐθις 016 unaccented as the attested form 98 times, αἰσθηθείς 016). The status.tsv chapter 15 row is corrected from the placeholder end column 682 to 680.

## 2026-12-20 — n345 (chapter 16, sentences 000-007)

- The heading ΚΕΦΑΛ. ΙϚʹ. stands at the head of column 681 on n345 and is excluded from the body; the chapter's Greek fills the rest of column 681 only (681A-C), closing at 681C, and chapter 17 opens at 681D on the same column. The facing column 682 on the same leaf n345 is Lang's Latin, the CAPUT XVI summary and translation with the three footnotes, and is never cited. (Corrected from 680 in the chapter 17 session: 680 is the closing Greek column of chapter 15 on n344, while foot345.jpg reads 681 at the foot of n345's left column and 682 at the foot of its right, the right column opening with the printed folio 682 over the CAPUT XVI heading.) The marginal letters of 681 were read at full resolution in the inner margin: A at the column's head (the chapter's first line), B at the line "γραφεύς· Ἐκ διαθηκῶν Ἡρώδου τοῦ παρός, κρίσει" (mid-004), C at the line "ϋστερά που πολλῷ τ τῷ χρόνῳ γεγεντμένα· καὶ ὁ" (mid-006); B and C therefore begin mid-sentence and each sentence takes the reference of the section in which it begins, giving 145:681A for 000-004, 145:681B for 005-006 and 145:681C for 007. There is no leaf break inside the chapter. The heading line is excluded and the first sentence is the Περὶ ... argumentum; the segmentation is locked at 8 sentences (000-007), 275 Greek words, with 004, 005 and 006 fusing Nikephoros's introduction with the first sentence of the Josephus quotation they open, after the chapter 10 precedent. The guillemets span the sentence boundary: « opens mid-005 after ὑποδηλοῖ συγγραφεύς, and » closes mid-006 after τὴν τελευτήν·, the » falling in the span regex's closing-punctuation class and so never a token.
- The 62 flag rows covering the chapter's text (numbers 1-265; rows 276-349 are chapter 17 and out of scope) were triaged under the §2 rule, the plate at full resolution settling each disputed word, the draft body having been transcribed from the first OCR layer. Changed to the plate's reading: εὐαγγελιστής for εὐαγγελιστὴς (66, the plate's acute against layer 1's grave), διήρητο for διῃρητο (92, the plate's acute on the eta, the corrected form parsing and attested 7 times), προῥῥηθείς for προρρήθεις (99, at 650% zoom the prefix rho plain, both stem rhos rough and the acute on the iota, against layer 1's all-plain form and layer 2's smooth-then-rough form), κρίσει for κρίνει (106, the plate's epsilon, the dative of means against Lang's judicio), Δὐγούστου for Αὐγούστου (108, the plate's delta misprint kept), γεγεντμένα for γεγενημένα (221, the plate's tau misprint kept), and περί for the draft's unaccented peri (233). Kept as printed with textual notes: τετραχίας (12, the plate's chi for ρ against the second OCR's τετραρχίας; the lemma τετραρχία; the chapter's other two occurrences, rows 3 and 30, print the ρ), Ἀρχέλαο (58, the dative form for the nominative subject, lemma Ἀρχέλαος), Ἰωσὴφ (72, the grave before the final consonant, lemma Ἰωσήφ), Ἀρχέλιος (74, the Matthew 2:22 variant, scripture note), Δὐγούστου and γεγεντμένα (above, lemmas Αὔγουστος and γεγενημένα), and ἔνναετῆ (142, the Ionic rough breathing and acute against layer 2's smooth form, lemma ἐνναετής). Kept against the disagreeing layers: Συνάδει with the acute (93, against layer 2's circumflex; lemma συνᾴδω, attested in Aristotle), πατρός with the acute on the omega (105, against both OCRs' πατρὸς), ἀποσφαιρισθείς with the acute on the iota (146), ὃν with the smooth plus varia (250), and οὕπω with the dasia on the upsilon (252, attested 90 times). The remaining 45 rows are the second OCR or the djvu misreading a printed letter (Ἡρώδου, Βηθλεὲμ, 62 ὁ against ὃ with the dasia, τριτημόριά, δωδέκατον, ὢν, τῇ, ψεύδους, ἐπιστῆναι among them).
- The lemma choices follow the parser where it is attested and the corpus precedent where it is not. The misprints lemmatise as the word they stand for (τετραρχία 000, Αὔγουστος 004, γεγενημένα 006) and the corrupt compound προῥῥηθείς takes προερέω, the rho convention of the repository being the plain ρ in the prefix and U+1FE5 for a rough stem rho; the exact body string προῥῥηθείς is carried in the 004 textual note so the morphology-unknown warning is suppressed, as for τετραχίας, Ἀρχέλαο, Ἀρχέλιος, Δὐγούστου, ἔνναετῆ and γεγεντμένα. The adverbial forms take the adjective or adverb as lemma (ἀπηνῶς under ἀπηνής 001, ὕστερά under ὕστερος and σαφῶς under σαφής 006); the compounds lemmatise under the full compound without hyphen (ἀπελαύνω 000, ἀποσφαιρίζομαι 005, ὑποδηλόω 005, παραμένω 006, καθίστημι 005 and 006, ἐφίστημι 006, συνάγω 006); the ordinals take the adjective (δωδέκατος 000, 005, 006; ἕβδομος 006) and the cardinal the numeral (δέκα 006); the genitive absolute participles take the verb's lemma (ἀπελαθέντος under ἀπελαύνω, γενομένης under γίγνομαι). The reflexive σφῶν takes σφός with the pronoun parse.
- Names: one new row, Πόντιος (000, the praenomen of Pilate). Re-meetings already carried: Ἡρώδης, Ἀρχέλαος, Ἰωσήφ (the foster-father of the Lord, the chapter-01 row against the body's grave-printed Ἰωσὴφ), Ἱεροσόλυμα (the neuter plural row, the body's Ἱεροσολύμων taking its case), Βηθλεέμ, Καῖσαρ, Πιλᾶτος, Τιβέριος, Ἰουδαία and Σωτήρ (the body's Σωτῆρος), plus Ἰώσηπος from the chapter-39 row for the body's Ἰώσηπος; Δὐγούστου takes the lemma Αὔγουστος from names.tsv. No glossary rows: evangelist, tetrarch, governor, procurator, saviour and testament stay inline free glosses, the glossary.tsv carrying no row for them.
- The voice tags follow the chapter's policy: the middle-passive carries the passive-sense middles (διήρητο 003 imperfect, συνάγεσθαι 006 present); the aorist -θ- passive forms of active-lexicon verbs take the plain passive (ἀπελαθέντος 000, ἀποσφαιρισθείς 005, τολμηθέντα and γεγεντμένα 006, προῥῥηθείς 004 under προερέω, and the body's δηλωθεὶς 006 under δηλόω); the deponent and middle-lexicon verbs with active sense take the plain middle (διαδέχεται 002 present middle, γίγνομαι in γενομένης 003); and the perfect and pluperfect middle forms of active-lexicon verbs take the plain middle where they occur. κληρώσασθαι (004) is read as the aorist with the active sense, Lang's consecutum esse, the middle of advantage not counted as passive.
- Text and translation: the chapter carries the Matthew 2:22 citation of 002 (Ἀκούσας δὲ, λέγων, ὁ Ἰωσὴφ ὅτι Ἀρχέλιος βασιλεύει ἀντὶ Ἡρώδου τοῦ πατρὸς αὐτοῦ), the body's Ἀρχέλιος being the variant against KJV's "Archelaus", so the quotation is not verbatim KJV and is translated literally with a scripture note; and the two Josephus passages of 004 and 005 (the wills of Herod and the prefecture of Pilate), with Lang's third footnote — the acts under Pilate against Christ being fictitious — glossing 006's πλάσμα in the reasoning. The compressed τὰ κατὰ σωτήριον τολμηθέντα of 006 is translated per Lang's salutarem passionem et necem, the gloss carrying the sense. The builder emits the 8 sentences and 275 words and the 19 new lemmas of the chapter digest; the side-effect digests of chapters 37, 39 and 40 lose πλάσμα and its sibling lemmas to the chapter 16 first-occurrence table; the checker ends at 0 problems, 136 warnings, the three chapter-16 lines being the tolerated accentuation warnings on the plate's own orthography (πατρός 004, ἀποσφαιρισθείς and συγγραφεύς 005, acute on the last syllable before a comma) over the 133-warning baseline. The status.tsv chapter 16 row reads 681-681, page image, 275 words, checked.

## 2026-12-21 — n372–n373 (chapter 34, sentences 000–037)

- Chapter 34 fills the Greek column of n372, 736A–D, and ends at 737D on n373. Margin letters, from the gutter fragments of the column crops and, on n373, the first OCR: on n372, B at «Λουκᾶς, μʹ, ἐκ διαλειμμάτων», C at «ἐκεῖνο δὴ τοῦ καιροῦ», D at «λάθῃ παρεισδὺς»; on n373, B at «προκειμένων ἁψάμενος», C at «τὴν χεῖρα, τάσφαλὲς», D at the last line, «Κύριον καὶ Θεὸν».
- Kept as the plate clearly prints them, each with a textual note: ζέοντα for ζέοντι (006), ἄμφιβόλῳ (012), ἔπιπολαζούσης (013), ἄπεγεύετο (025), θεστέσιος for θεσπέσιος (026), ἄνθρώπος (031), τάσφαλὲς (032), ὃ for the article (033), ἡσυχῆ and μυσοις for μέσοις (034).
- Corrected from the plate or the OCRs: Ὁσάκις (000), ἐκκαιομέναις (005), κἀν and καὶ for κἂν (007), καὶ and κλῶν (011), ἑσπέρᾳ (013), οὕτω (022), ἐκεῖθεν (023), ἁπάντων (025), ἐμποδὼν (034), μεγάλῃ (037). A final acute before a comma is the grave on the plate, as elsewhere in Migne.
- τῆς τοῦ βασιλείας (004) lacks Θεοῦ, which Acts 1:3 and Lang have; the English supplies it.
- John 20:22 at 020 takes the King James wording; the other scripture is paraphrased and translated literally.
- Names: Κλεόπας, Μαγδαληνή and Δίδυμος are entered.
- Corrections to earlier chapters: the quotation marks round the Greek of 1.35.025 and 1.36, which the plates (n374–n375) do not print, are removed; n375 marks the quotation of 1.36 by spaced type. "I" is capitalised in the English of 1.35.008 and 1.37, and the words supplied at 1.35.006 are marked as supplied.

## 2026-12-21 — n369–n371 (chapter 33, sentences 000–053)

- Chapter 33 opens at 729C on n369, fills the Greek column of n370, 732A–D, and ends at 733D at the foot of n371; the plate numbers it ΚΓ΄, 23, for ΛΓ΄. The Greek stands in the left column of n369 (729) and n371 (733) and the right column of n370 (732). Margin letters, from the gutter fragments of the column crops and the first OCR: on n369, C at the heading, D at «καὶ τὰ πρὸς χρείαν»; on n370, B at «κατηναγκάζοντο», C at «τον ἀπιέναι», D at «θητῶν, ἦρθαι»; on n371, B at «Τὴν δ᾽ αὐτίκα», C at «Γαλιλαίας συναναβᾶσαι», D at «βουλὴν ὑφάναντες».
- Kept as the plate clearly prints them, each with a textual note: μοροφόρων for μυροφόρων (001), σύνδιατρίβειν (008), ἐκδέδωκασι (010), Ἰνύδα for Ἰούδα (011), ἡσυχῆ (014), Μάρκος (023), γεγενημήνην (039), πρὶς for τρὶς (042), θεσπέσεον for θεσπέσιον (044), ἄργυρίῳ (052).
- The attested form is given where the letter or accent is worn or blotted, with a note: Κύριος (004), ἄπαιδος (009), ἀνάστασιν (023), ηὐλίζετο (031), Κύριον (032), κἀγὼ (037), Ἰακώβου (046), ἤροντο (047), Λῆρον (051), the relative Ὃ (053).
- Corrected from the plate: ὁσάκις (000), Ἐπεί (003), ὥς (004), αὐτοὺς ἕτεροι without a stop (005), ᾗ θέμις (014), οἱονεὶ and ἑβδομάδος (016), ἑωθινοῦ (019), ἥκειν (021), ἀπῄεσαν (022), ἥκει (025), ᾤετο (026), ἑστῶσαν (030), ἅτερος (031), ὄπισθεν (033), τοὐπίσω (035), ἀρῶ (037), ὁραθέντα (050).
- King James wording is used at 021 (Matthew 28:9), 036 (John 20:14) and the last clause of 037 (John 20:15), which are word for word; the other scripture is paraphrased and translated literally.
- «The other Mary» is a daughter of Joseph at 009 and the Theotokos at 018; both are left as he has them, with a note.
- Names: Μάγδαλα, Κλωπᾶς, Χαναναῖος, Ἰάκωβος, Ἰωσῆς, Ἰωάννα and Μᾶρκος are entered; Ἰούδας is Judas here, against Judah for the son of Jacob, and the other Marys are added to the row of Μαρία.

## 2026-12-21 — n367–n369 (chapter 32, sentences 000–030)

- Chapter 32 opens at 725B on n367, fills the Greek column of n368, 728A–D, and ends at 729B on n369, above the heading of chapter 33. The Greek stands in the left column of n367 (725) and n369 (729) and the right column of n368 (728). Margin letters, from the gutter fragments of the column crops and the first OCR: on n367, C at the second line of the heading, «ὑπερφυῶν σημείων», D at «ἐξισχυόντων συνέχειν»; on n368, B at «νος· λόγοις τε ξενίζουσι», C at «τίζοντα τουτονὶ λίθον», D at «λου σφόδρα εἶναι»; on n369, B at «πλευρὰν καὶ τὰς τῶν ἥλων».
- Kept as the plate clearly prints them, each with a textual note: κατείργασθαι for κατειργάσθαι (001), δραστικώτερυν for δραστικώτερον (006), παριστάνουσιν for παριστάνουσαν (008), ἀπτανόμενος for ὀπτανόμενος (015), τθιήμερος for τριήμερος and βρώσεις for βρώσεως (029).
- The attested form is given where the accent or letter is missing, worn or blotted, with a note: γεγενημένων (000), Οἷα (005), ὀρθὴν (012), ὑπέδειξέ (013), τέχνης (022), ὑφ᾽ (028), θαῤῥῶ (029).
- Corrected from the plate: ἤ τινι (001), μετεωρισθεὶς and τελευτὴν (002), σινδόνων, ἓν and ἁπάσης (006), Ὥσπερ (007), αὖθις (008), Τήν (010), οὖσα (020), διαλυμηνάμενος (021), μή τινι and διαῤῥαγείη (022), τοίνυν (024), οἱονεὶ and ἓν (027), ἥλων (030).
- ἐγγειτόνων (020), printed as one word, is the phrase ἐκ γειτόνων; it takes the lemma γείτων.
- No scripture is quoted word for word; the allusions are translated literally, with notes.
- Names: no new rows. θεάνθρωπος takes the lower-case lemma, as in the earlier chapters.

## 2026-12-21 — n366–n367 (chapter 31, sentences 000–017)

- Chapter 31 opens at 724A on n366, runs to the foot of the Greek there, and ends at 725B on n367, above the heading of chapter 32. The Greek stands in the right column of n366 (724) and the left column of n367 (725). Margin letters, from the gutter fragments of the column crops and the first OCR: on n366, B at «Τὰ μὲν οὖν εἰρημένα», C at «Ὁ γὰρ ἥλιος τῆς δικαιοσύνης», D among the footnotes, below the text; on n367, B between «θρου βαθέος» and «ἄρτι κατὰ τὸν ἐν Ἐδὲμ».
- Kept as the plate clearly prints them, each with a textual note: σε for τε (002), ἀπὸ βεννύμενος for ἀποσβεννύμενος (005), ῥηγνύμεται for ῥηγνύμεναι (007), ἑμφανεῖς (009), ὅδοιπορίας (010), σως for πως (012), ἑσπέραο for ἑσπέραν and ἀνάστασιθ for ἀνάστασιν (015).
- The attested form is given where a letter or accent is lost or doubled by a blot, with a note: δεσμῶν, πότε, ᾅδου and ᾅδῃ (000), πάθη and ἀνθρώπῳ (001), μετὰ (002), ἥλιος (005), ἀξίους (013), νυκτερινῆς and αὐτοῦ (017).
- Corrected from the plate: ἁλλόμενοι (009), αὐθημερὸν and ὥς τισι (011), οἱονεί and ὀψέ (014), Ὥσπερ, ἐπιφανεὶς, Σωτὴρ and προϋπέδειξε (015), αὖθις (016), ὥς γε (017). ἐξαγαγών (013) has its acute before the comma on the plate.
- ὁ χρυσοῦς τὴν γλῶτταν (011) is John Chrysostom, rendered «him of the golden tongue»; Chrysostom is named in the note only.
- No scripture is quoted word for word; the allusions are translated literally, with notes.
- Names: Ἐδέμ is entered.

## 2026-12-21 — n364–n366 (chapter 30, sentences 000–051)

- Chapter 30 opens at 720A at the head of the Greek on n364, fills the Greek column of n365, 721A–D, and ends at 724A in the first three lines of n366. The Greek stands in the right column of n364 (720) and n366 (724) and the left column of n365 (721). Margin letters, from the gutter fragments of the column crops: on n364, B at «γὰρ, καὶ τὸν χιλίαρχον», C at «πέρας αἴσιον σχοίη», D at «πραΰτητί ἐπεστόμιζε»; on n365, B between «ἐπ᾽ αὐτὸν, εἴ» and «τι καὶ βούλοιντο», C at «σταυρὸς κατεπήγνυτο», D at «τῶν τις στρατιωτῶν».
- Kept as the plate clearly prints them, each with a textual note: κῷ for τῷ (001), ᾐρημένας (011), ἀλλ᾽ ἄττα (016), προύκάθητο and περιεκύκλοτν for περιεκύκλουν (017), πραΰτητί (018), διάπεμπομένης and πῆ (022), τά (023), προύβρλετο for προὐβάλετο (026), καντεῦθεν (029), πέριστέψαντες (031), βυσιλεὺς for βασιλεὺς (032), τὴι for τὴν and ἐπεκρότοφν for ἐπεκρότουν (033), Προφήνευσον for Προφήτευσον (034), ἀνήρτᾶτο and ἐπείρετὸ (037), ληστῶν beside λῃστὰς (040), φιλούμανος for φιλούμενος (049).
- The attested form is given where an accent or letter is lost, broken or blotted, with a note: Πιλάτῳ (025), ἀμφιασάμενοι (031), προσάγουσιν (043), παρῆν (049), ἅμα (050).
- Corrected from the plate: ἁρπαγαῖς (002), συμμαχεῖν (011), ἄν (012), ἠγμένος (013), ὁρκίζεται (014), πρωΐας διαυγαζούσης for πρωΐας δ᾽ αὐγαζούσης (016), ἥλοις (037), λῃστὰς (038), ἅπαντα (042), ἀπῃώρητο (046). A final acute before a comma is the grave on the plate, as elsewhere in Migne.
- King James wording is used at 032 (Matthew 27:29), 034 (Matthew 26:68) and 042 (John 19:28), which the plate marks by spaced type and which are word for word; the other scripture is paraphrased and translated literally.
- Names: Καϊάφας, Ἰσκαριώτης, Μάλχος, Ἄννας and Πρόκλη are entered. Herod at 024 is Antipas, and Ἰούδας is Judas Iscariot; both are added to their rows.

## 2026-12-21 — n363 (chapter 29, sentences 000–013)

- Chapter 29 stands wholly in column 717, the left column of n363, where the last words of chapter 28 fill the first two lines. The heading is at 717A and the text closes at the foot of the column, 717D. Column 718 is Lang's Latin. Margin letters, from the gutter fragments of the column crop: B between «χρόνος, ἀρξάμε-» and «νος μὲν», C at «ἱερᾶσθαι Ἄνανον», D at «σύμφωνος τῆς προκειμένης».
- Kept as the plate clearly prints them, each with a textual note: κατᾶ for κατὰ and Καΐφα beside Καϊάφα (001), καναλυομένων for καταλυομένων (003), λειπουργίαν for λειτουργίαν (004), κατὰ τῆς Ἀρχαιολογίας γραφὴν without τήν (005), the period after μεταστήσας (007), ἐπὶ τοῦ Καϊάφα κατάστασιν without τήν (011).
- Corrected from the plate: θεσμῶν for θεσιμῶν and ἠρέμα for ῥῆμα (003), τῆς for τὴν and οὑτωσὶ for οὕτωσι (005), Καΐφας, with a broken φ, for Καΐρας (010).
- Sentences 007 and 008 are one sentence in sense; they are divided at the printed period and the English of 007 ends in a comma.
- 006–010 are quoted from Josephus, Jewish Antiquities 18.2.2, between the printed « and ».
- Names: Οὐαλέριος Γρᾶτος, Ἄνανος, Ἰσμάηλος, Φαβί, Ἐλεάζαρος and Κάμεθος are entered. Ἄνανος is the Annas of the Gospels, in the form of the name Josephus uses. Ἰώσηπος at 010 is Joseph Caiaphas and is written Joseph; at 005 it is Josephus.

## 2026-12-21 — n362–n363 (chapter 28, sentences 000–017)

- Chapter 28 opens at 716A at the head of the Greek on n362, fills column 716, the right column of that plate, and ends at 717A in the first two lines of n363. Margin letters, from the gutter fragments of the column crop: B at «θύεσθαι τὸν ἀμνόν· ὅμως», C between «τὴν οἰκείωσιν·» and «ἔτι δὲ καὶ», D between «νίων καὶ μυστικῶν» and «καὶ ἀπόῤῥητα ἐπειπών».
- Kept as the plate clearly prints them, each with a textual note: ἔν for ἐν and οἰκία for οἰκίᾳ (001), ναὶ for καὶ and ἐκνήσατο for ἐκτήσατο (002), the unclosed bracket before πρῶτον (006), σομβολικῶς for συμβολικῶς (007), εὔχαριστίας (011).
- The attested form is given where a mark is lost, worn or wrongly set, with a note: ἐν and Ἰουδαίας (002), φρικτῶν (010), αἷμα (011), αὐτῷ (015).
- The mark after γεγενημένῳ (010) is blotted and looks like a comma. It is given as a period because a capital follows, and the sentence is divided there.
- Corrected from the plate: σῶμα (007), παρεγγυησάμενος (011), Οὑτωσὶ and ἀκραιφνῆ (012), παρῃτεῖτο (014), βουλητὸν (015), ῥᾴθυμοί (016).
- King James wording is used at 013 for John 15:26, which is word for word; the other scripture is paraphrased and translated literally. Lang's bracketed 'Filioque' has nothing in the Greek and is recorded in a note.
- Names: Σιών and Γεθσημανή are entered.

## 2026-12-21 — n360–n361 (chapter 27, sentences 000–035)

- Chapter 27 opens at 712A in the right column of n360, below the last words of chapter 26, and ends at 713D in the left column of n361. The Greek column of n361 is followed by the end of Lang's Latin across the page. Margin letters, from the gutter fragments of the column crops: on n360, B at the third line of the heading, C between «κηρῦξαι τὴν ἄφεσιν» and «τὸν νοῦν», D at «κηρύγματος, καὶ αὖθις»; on n361, B between «κατ᾽ αὐτοῦ φθόνον» and «καὶ τὴν λυσσώδη», C at «ἐν τῷ αὐτῷ ἑωρᾶτο». D is not in the crop; it falls within sentence 035.
- Kept as the plate clearly prints them, each with a textual note: πόρτης for πόρνης (000), τχοφῆς for τροφῆς (009), παλινζωΐα for παλινζωΐᾳ (010), κλάγους for κλάδους (018), θέλησίς (029).
- The attested form is given where a mark is lost, broken, stray or wrongly set, with a note: τῶν (000), θανάτῳ (003), τοῦτο (004), ἁπτόμενος (009), τοὺς (023), Ἐπεὶ and δὲ (026).
- The mark after αὖθις (025) looks like a period. A comma is given, because a small letter follows and the sentence runs on. The marks over ἣ (013) are run together and are read from the sense.
- Corrected from the plate: Διά (004), τοῦ for τῷ (011), ἁλύσεως (013), ἐξᾴδουσα (016), ὑπέῤῥιπτον (018), ποιούμενοι (022), παρῆν and γενομένῃ (026), ἁπάσης and διατακείσης (027), Ὃ (028), ᾘνίττετο and συκῆ (034).
- King James wording is used at 020 and 021 for Matthew 21:9 and Brenton's at 021 for Psalm 117:27 (118:27); the plate marks them by spaced type and they are word for word. Isaiah 61:2-3 at 005 is fitted into the sentence and is translated literally.
- ἐνέργεια is rendered 'operation', θέλησις 'will', ὑπόστασις 'hypostasis' and ἀνθρωπότης 'humanity' (025, 029–033).
- Names: Σατανᾶς is entered. Σίμων at 008 is Simon the leper and Μαρία at 010 is the sister of Lazarus; both are added to their rows.

## 2026-12-21 — n358–n360 (chapter 26, sentences 000–045)

- Chapter 26 opens at 708D near the foot of the right column of n358, below the end of chapter 25, fills the Greek column 709 of n359, and ends at 712A in the first five lines of n360. The contents list gave 707 as its first column; 707 is Lang's Latin, and the row is corrected. Margin letters, from the gutter fragments of the column crops: on n358, D beside «ηὐλίζετο» in the last lines of chapter 25; on n359, A at the first line, B between «φόνον τῷ υἱῷ τοῦ δεσπό-» and «του ἐγκερασάμενοι», C beside «ψάμμου πήγνυσι», D beside «ἐγγειτόνων καλοῦσα»; on n360, A at the first line.
- Kept as the plate clearly prints them, each with a textual note: πρώτῃ for πρώτη (002), κόκκυς and ὑψούμενυς for κόκκος and ὑψούμενος (005), ἐκαπᾷν for ἐκσπᾷν (021), ποιλά for πολλά (027), στρήσει for στερήσει (034), τὸ for τῷ (041), and the comma in οἰκονόμος, τε (038).
- ἐγγειτόνων (036) is not a misprint. It is ἐκ γειτόνων written as one word, and its lemma is γείτων.
- γάμους (015) is supplied from «γα ους», where the μ and the accent have dropped out.
- The attested form is given where a mark is lost, broken or wrongly set, with a note: ἥ (006, 012), ἰσότητι (012), παῖδες (013), τῶν (021), ταύτας (025), καταξιούμενος (037), μύσται and τελεώτερα (045). ζ is given where the plate's ζ is worn to the look of ξ (004, 032).
- The mark after προσδεχόμενον (033) stands low like a period. A raised point is given, because a small letter follows.
- Corrected from the plate: ὥς and ἐνὸν (001), λʹ (003), ἓν (010), τέχνῃ and ἐπιστήμῃ (017), ὅ (029), ἀκαιρίᾳ (030), ἕλκεσι (039).
- The letter numerals λʹ, ξʹ, δʹ and ζʹ are lemmatised as the number words and translated in words.
- Names: Σαμαρείτης is entered. Λάζαρος at 039 is the beggar of the parable, and is added to the row of Lazarus.
- No scripture is quoted word for word; every parable has a scripture note with its place.

## 2026-12-22 — n358 (chapter 25, sentences 000–021)

- Chapter 25 lies wholly in column 708, the right column of n358: its heading is at 708A at the top of the plate, and it ends at 708D above the heading of chapter 26. The contents list gave 707 as its first column; 707 is Lang's Latin, and the row is corrected. Margin letters, from the gutter fragments of the column crop: A beside the heading, B beside «φανὴς ἀνεδείκνυτο», C between «ριν τῷ μὴ παρεῖναι» and «τεταρταῖος περιεκλείετο», D beside «ηὐλίζετο».
- Kept as the plate clearly prints them, each with a textual note: Ἡλίας (005), ἀλίγον for ὀλίγον (006), ἐθεάσαννο for ἐθεάσαντο (008), ἐξάκουστου for ἐξάκουστον (017), Ἐσφραῒμ for Ἐφραὶμ (020).
- οἴκαδε (018) is supplied from «οἴκ. δὲ», where the α has dropped out.
- The attested form is given where a mark is lost, broken or wrongly set, with a note: οἷάπερ (004), ἀποκρυβῆς (005), Ἱερουσαλήμ (006), μύσται (007), Λάζαρον (019), ὑπερφυῶν (021). A period is given after ἱκέτευον (010), where the mark looks like a comma and a capital follows.
- Corrected from the plate: ἴχνεσιν (002), Μωϋσῆς (005), Ὃ (007), ὃ and αἳ (009), ἐγγίζοντος (010), εἵπετο (016), ὃς (020).
- King James wording is used at 015 for John 11:43, which is word for word.
- Names: Ἠλίας, Μάρθα and Ἐφραίμ are entered. Πέτρος and Μαρία are extended to this chapter.

## 2026-12-22 — n356–n357 (chapter 24, sentences 000–030)

- Chapter 24 opens at 704D near the foot of the right column of n356, below the end of chapter 23, and ends at 705D in the left column of n357. The contents list gave 703–708; 703 and 706 are Lang's Latin, 708 belongs to chapter 25, and the row is corrected. Margin letters, from the gutter fragments of the column crops: on n356, D beside the heading; on n357, A at the first line, B beside «γάμῳ λόγῳ μόνῳ μεταβληθέν», C beside «του λυτρούμενον· παντοίων», D beside «πάσης καὶ παντοίας», inside sentence 030.
- Kept as the plate clearly prints them, each with a textual note: Κυρίον for Κυρίου and the comma before θεότητα (000), Τὰς for Τὰ (001), ἀκεῖνας for ἀκτῖνας (003), ἐν for ἐκ (019).
- The attested form is given where a letter or mark is lost, broken or wrongly set, with a note: Ὕδωρ (008), χειρῶν (016), ἀνόρθωσις (017), παθόντων and κάθαρσις (019), ἁφῇ (020), ἑπτὰ (025).
- Corrected from the plate: εὐπαράδεκτα and ῥᾴδιά (004), ᾑρημένοι (006), ἴασις (009), ἀποπνιγομένῃ (023).
- John 21:25 at 005 differs from the standard text in two words and is translated literally.
- The letter numeral ληʹ (015) is lemmatised as the number words and translated in words.
- κόφινος is rendered 'basket' (024) and σπυρίς 'hamper' (025), to keep apart the two words of the Gospels.
- Names: Κανᾶ, Ἰάειρος and Ναΐν are entered. Πέτρος is extended to this chapter.

## 2026-12-29 — n356 (chapter 23, sentences 000–012)

- Chapter 23 lies wholly in column 704, the right column of n356: its heading is at 704A at the top of the plate, and it ends at 704D above the heading of chapter 24. The contents list gave 703 as its first column; 703 is Lang's Latin, and the row is corrected. Margin letters, from the gutter fragments of the column crop: A beside the heading, B between «ταῦτα μὲν τοῖς μαθηταῖς» and «σιωσιν τῆς σαρκός», C beside «εἴδει ἐκεῖθεν ἐφιπτάμενον».
- Kept as the plate clearly prints them, each with a textual note: ἄνθρωποι for ἄνθρωπον (000), ἀνειδισμοὶ for ὀνειδισμοὶ (002), σταυμὸς for σταυρὸς (003), πίσιωσιν for πίστωσιν (004), ἐσεξῆς for ἐφεξῆς and Εὐτγγελίων for Εὐαγγελίων (005), σογχύσεως for συγχύσεως and πτιούμενος for ποιούμενος (007), παρίστητι for παρίστησι and προσκύνησιν for προσκύνησις (008), τάρασιν for τέρασιν (012).
- The periods after πτιούμενος (007) and βαπτιζόμενον (008) are kept and divide the sentences, though the sense runs on across both; the English carries it on, and the notes say so.
- The attested form is given where a letter or mark is lost, broken or wrongly set, with a note: ἔργων and πάλιν (000), ἀνθρώποις (001), χλεύη (002), ἧλοι (003), ὑποστάσει (007), ταύτῃ and ἀστὴρ (008), τἆλλα (010). A comma is given after χρηστότητος (012), where the mark sits below the line and a small letter follows.
- Corrected from the plate: προσῳκειώσατο (007), ὁρᾷν (011).
- πάθη φυσικὰ καὶ ἀδιάβλητα is rendered 'natural and blameless passions' (001, 008), the term of John of Damascus, Exposition 3.20.
- No scripture is quoted word for word; the places meant are in scripture notes.
- Names: Ἰωάννης (the Baptist) is extended to this chapter.

## 2026-12-29: a second address, with a column for the translator's own translation

- The site is also to be published at z.fust.us/writings-of-the-greek-fathers, by a Cloudflare Worker. GitHub Pages stays as it is.
- There a fourth column lets the translator write a translation of each sentence, kept in a D1 database under the sentence's identifier. It is private to the person signed in and does not change a sentence's status.
- Sign-in is by Cloudflare Access. Turnstile was considered; it tells people from bots and does not say who a person is.
- The column's script and stylesheet are added when the site is built, so the chapter files keep one stylesheet and one optional script (CONVENTIONS.md section 4).

## 2026-12-29 — n353–n355 (chapter 22, sentences 000–046)

- Chapter 22 opens at 697C in the left column of n353, below the end of chapter 21, fills column 700, the right column of n354, and ends at 701C in the left column of n355. The contents list gave 697–704; 704 belongs to chapter 23, and the row is corrected. Margin letters, from the gutter fragments of the column crops: on n353, C beside the heading, D beside «πίστιν ἦγε τῆς πρεσβευομένης»; on n354, A at the first line, B between «ὥσπερ σκοπὸς παντὶ» and «νῳ τῇ τῶν μαθημάτων», C beside «σμοῖς ἀποσοβοῦσι», D beside «μεναι μετὰ διακρίσεις»; on n355, A at the first line, B beside «τος καὶ αἰνίγματα», C beside «σθενῆ τῷ Πατρὶ».
- The plate of n355 prints one line twice, «τὴν πρακτικὴν μετιών. Καί γ᾽ ἐπήβολος τῶν ἀῤῥή-». The line breaks off within a word, so it is given once (037–038), and the repetition is recorded in a note at 038.
- Kept as the plate clearly prints them, each with a textual note: ὑπέρσοφες for ὑπέρσοφος (001), θεοριδῆ for θεοειδῆ (002), ἑαυσῷ for ἑαυτῷ (007), ὄντες for ὄντως and Χριστοῦ for Χριστῷ (015), διακρίσεις for διακρίσεως (027), ἀμηκάνων for ἀμηχάνων (044).
- The attested form is given where a letter or mark is lost, broken or wrongly set, with a note: εὐεργεσίας (001), λόγοις, ἀκροατάς and εἰκὸς (006), εὐαγγελικῆς (008), μάλιστά and ἀναγκαῖόν (010), ῥυθμίζουσαι and ἄγνοιαν (019), ἁπλῶς (024), ἁγνείαν and σεμνότητα (025), τὸν and ἐξασκεῖν (030), ἑτοίμου and ἐπίβασιν (033), ἐρευνᾷ (039), Ἀλλ᾽ (042), ἀδελφούς (043), ῥώμῃ (044), ἑξῆς (045), ἐννοοῦντας (046). A comma is given after ἐπιβῆναι (044), where the mark looks like a period and a small letter follows.
- Corrected from the plate: ὥς (006, 014), Ὥσπερ (011), ᾑρημένον and ζῇν (013), μακράν (019), κατορθούμεναι (027), οἷός and ὢν (036), ἑρμηνευομένων and ἑρμηνεὺς (037), ἐπανῃρημένους (043), ὃ (045); no raised point after ὑπερφυέσι (001) or ἀποσοβοῦσι (020).
- πρᾶξις is rendered 'action' and θεωρία 'contemplation' throughout, πρακτικός 'of action, active', and ἡ πρακτική, with no noun, 'the active life'. λογιστικόν, θυμοειδές and ἐπιθυμητικόν are 'the reasoning part', 'the spirited part' and 'the appetitive part'. ἀπάθεια is 'dispassion'.
- Θεόν τε καὶ (046) is translated as printed; a second member, 'and perfect man', is probably lost, as Lang's Latin has it.
- No scripture is quoted word for word; the places meant are in scripture notes.
- No new names.

## 2026-12-29 — n352–n353 (chapter 21, sentences 000–033)

- Chapter 21 opens at 696A in the right column of n352, below the end of chapter 20, and ends at 697B in the left column of n353, above the heading of chapter 22. The contents list gave 695–698, and the row is corrected. Margin letters, from the gutter fragments of the column crops: on n352, A at the first line, B beside «δρομος ἵετο», C beside «γε κατάλληλον», D beside «γὰρ, καὶ ἤδη ἐπὶ θύραις»; on n353, A at the first line, B beside «τε καὶ ο΄ ὁ Κύριος».
- Kept as the plate clearly prints them, each with a textual note: ααταλείπει for καταλείπει (012), εἶναέ for εἶναι and βασιλείας for βασιλείαν (014), ἐπωνόμασιν for ἐπωνόμασεν (017), Βηθσαϊσδὰ for Βηθσαϊδὰ (018), Δίδυμες for Δίδυμος (019), Ἰάκωνος for Ἰάκωβος (022).
- The attested form is given where a letter or mark is lost, broken or wrongly set, with a note: ἵετο (001), καθάπαξ (003), νοῒ (004), Ἰουδαίας (012), ἠνωτισμένος (016), εἵποντο (017), Ἀδελφόθεος (023), δὲ (025), οἰκεῖον (031), τὰς (032).
- Corrected from the plate: παθὼν and ἑκὼν (004), αὖθις (006), κρείττων γενόμενος (011), Ἕβδομος (020), διῄει (030).
- προσήκειν (028) has no verb of its own; it is translated as the purpose of προσεταιρισάμενος, and the loss of a participle is allowed for in the reasoning.
- νοητῶς is rendered 'noetically', θεαρχικός 'most divine', τελεταί 'mystic rites' and θεουργός 'working the things of God'. Κανανίτης is 'Canaanite', as in the King James Version, with a note on the meaning.
- No scripture is quoted word for word; the places meant are in scripture notes.
- Names: added Ἀνδρέας, Βηθσαϊδά, Βαρθολομαῖος, Κανανίτης, Ἀλφαῖος. First occurrences moved to this chapter: Ματθαῖος, Θωμᾶς, Δίδυμος, Ζεβεδαῖος, Ἰάκωβος, Ἰσκαριώτης, Σατανᾶς. Identifications extended: Ἰωάννης, Πέτρος, Ἰούδας, Σίμων, Φίλιππος, Ἰάκωβος.

## 2026-12-29 — n350–n352 (chapter 20, sentences 000–032)

- Chapter 20 opens at 692C in the right column of n350, below the end of chapter 19, fills column 693, the left column of n351, and ends at 696A in the right column of n352, above the heading of chapter 21. The contents list gave 691–696, and the row is corrected. Margin letters, from the gutter fragments of the column crops: on n350, C beside the heading, D between «δεῆσαν ὥρᾳ» and «βαίνειν, ἐπείπερ»; on n351, A at the first line, B beside «ἔκρινεν εἶναι τὴν ὕβριν», C between «τρός· ἐν ᾧ πολέμῳ» and «στρατὸν ἱστορεῖ», D beside «δαίοις κελεύοντα»; on n352, A at the first line.
- Kept as the plate clearly prints them, each with a textual note: διηνηκυῖα for διηνυκυῖα (001), μὲτ for μὲν and εὐθὸς for εὐθὺς (004), λιγυζομένη for λυγιζομένη (005), κρύτι for κρύει (006), ἀλωλέναι for ὀλωλέναι (027), πλεῖστων for πλεῖστον (030).
- The attested form is given where a letter or mark is lost, broken or wrongly set, with a note: δι᾽, περὶ and Ἡρώδου (000), δὲ (001), ταύτῃ (003), ὑγρῶς (005), ὠρχεῖτο (006), κραταιῶς (015), Ἱστορεῖ and ἀποπεπτωκέναι (022). A closing parenthesis is given at 002, where a second opening one is set, and a comma after χρωμένοις (028), where a period is set and a small letter follows.
- Corrected from the plate: Ἰώσηπος (000), οὔπω (001), Ἐπί τινα and διῄει (003), ἀθεεὶ and δήπου (004), κρυστάλλῳ (006), ἔκειτο and μιαρὰ (007), τἄλλα (011), γυναικὶ (012), ἐργασάμενος (015), φιλαλήθης (016), τἀδελφοῦ (017), ἐδόκει (027), δικαιοσύνῃ (028, 029), κρεῖττον (030).
- 016–026 follow Eusebios, Ecclesiastical History 1.11.1–4, and 027–031 quote Josephus, Jewish Antiquities 18.116–119, through Eusebios 1.11.4–6. Both were compared in the texts of the Greek Wikisource. The plate goes with Eusebios against Josephus in four places at 030, with Josephus in χρωμένοις (028), and alone in αὐτῶν (029).
- δικαιοσύνη is 'righteousness' in the words of Josephus, as elsewhere; ἁγνεία τοῦ σώματος is 'purity of the body', where chapter 22 has 'chastity'.
- No scripture is quoted; the places meant are in scripture notes.
- Names: added Ἡρωδιάς, Ἄραψ, Πετραῖος, Βιέννα, Γαλλίαι, Μαχαιροῦς. Identifications extended: Ἡρώδης, Ἰωάννης, Φίλιππος, Ἀρέτας. First occurrence of Ἰώσηπος, the historian, corrected to chapter 10.
- Chapter 21 is corrected from Eusebios 1.10.7, its source at 015 and 026–027: source notes are added, and οὐ μετὰ πλεῖστον τοῦ κηρύγματος χρόνον (015) is now 'after no very long time of the preaching'.

## 2026-12-29 — n349–n350 (chapter 19, sentences 000–033)

- Chapter 19 opens at 689A at the top of n349, fills column 689, the left column, and ends at 692B in the right column of n350, above the heading of chapter 20. The contents list gave the same columns, and the row gains plate n350. Margin letters: on n349, A beside the heading, B beside «οὖσαν τοῦ ἀδελφοῦ», C between «ἐπειπὼν, τὰ σημεῖα» and «ὧν αὐτουργὸς ἦν», nearer the second, D beside «οὐχ ἁπλῶς ἄφιλον μό»; on n350, A at the first line, B beside «ῥίπτειν διεκελεύετο».
- Kept as the plate clearly prints them, each with a textual note: καθειργμέταις for καθειργμέναις (001), ἔλλεγχον for ἔλεγχον and καντὸς for παντὸς (002), κσὶ for καὶ and ἔχοοτα for ἔχοντα (008), οὔτω for οὔπω and πάμπει for πέμπει (010), ἀφθαλμοῖς for ὀφθαλμοῖς (020), ὅοκων for ὅρκων (024), τύπῳ for τόπῳ (029).
- The attested form is given where a letter or mark is lost, broken or wrongly set, with a note: ᾅδῃ (000), εἰς, αὐτὴν and φίλτρον (002), τἀδελφοῦ (004), ἰσχυρότερος and ἔρως (008), Ἰωάννην (011), Ἰωάννῃ (012), τἀληθὲς (013), παρῆκτο (018), ὦ (022), πολλῷ, ὑπερκείμενον and κεφαλήν (023), δὲ (026), ἀνῄρητο (028), Θηβαΐδα (032), οἷς, εἴληχε and ἓξ (033). A period is given after παραμυθούμενος (032), where a comma is set and a capital follows.
- Corrected from the plate: κἀν (001), διά and ὃς (002), ἐμπεσὼν (008), ἀπολιπὼν (010), Ἔπειτα (015), προῄει (017), ἀρεστὸν (022), εἴργουσαν and ὁρᾷν (027), ἆθλον, κεφαλὴ, ὑπιδομένη and αὖθις (028), ἔν τινι (029), Ὃ (031).
- The narrative follows Matthew 14:3-13 and Mark 6:17-29; no scripture is quoted word for word, and the places meant are in scripture notes. 015 agrees with John Chrysostom, Homilies on Matthew 37, compared in the English text on New Advent. Josephus is named at 004 (Jewish Antiquities 18.136).
- Θηβαΐς (032) is kept as 'Thebaid', with a note that the Gospel has a desert place.
- ὑπόνοια is 'supposition', as at chapter 35; φίλτρον 'affection'; διάκενος 'empty'; κόρη 'girl'; λύγισμα 'twisting'.
- Names: added Θηβαΐς. First occurrences moved to this chapter: Ἡρωδιάς, Ἄραψ. Identifications extended: Ἡρώδης, Ἰωάννης, Φίλιππος, Ἀρέτας.

## 2026-12-29 — n347–n348 (chapter 18, sentences 000–023)

- Chapter 18 opens at 685B in the left column of n347, below the end of chapter 17, and ends at 688D at the foot of the right column of n348. The contents list gave 685–690, and the row is corrected. Margin letters: on n347, B beside the first line of the heading, C beside «κόσμιος τὸ νοούμενον», D beside «τοὺς πλησίον διασείειν»; on n348, A at the first line, B between «ἀπρόσιτος καὶ μόνος» and «ἐμὲ τῆς ἁμαρτίας», C between «τῆς αὐτοαληθείας» and «σματος διακονίαδ», D beside «βραχυτάτην λύσιν».
- Kept as the plate clearly prints them, each with a textual note: Δυσανίου for Λυσανίου (001), ἐννομοθέτοις for ἐνομοθέτει (010), καναδεδεγμένοις for ἀναδεδεγμένοις (017), καθαρὺν for καθαρὸν (021), διακονίαδ for διακονίαν, νομφίῳ for νυμφίῳ and υἱσθεσίας for υἱοθεσίας (023).
- The attested form is given where a letter or mark is lost, broken or wrongly set, with a note: διιθυνόντων (001), ἄν (003), ἁπλότητι (005), οἷά (006), ῥέων and αὐδήν (007), ἥκιστα and ἕκαστον (010), ἥκοντος (013), οὔπω (014), πρόσεισι (016), ἁφῇ, ἁγιάσων and ἁπτόμενος (017), γηγενοῦς (019), σωματικῶς and εἴδει (020), εἷλκεν (021), ὂν (022), ἄριστα, καὶ and εὑρεῖν (023). The raised point after σωματικῶ (020) stands for the lost ς and divides no sentence.
- Corrected from the plate: ἑστήκει and ἀνεὶς (007), ἐπταισμένων (015), ἡ (018), δόκησίν (022), μαρτυρηθεὶς, ἐχρῆν, ἁπάσαις and ἀναγγέλλων (023).
- 001 is compared with Eusebios, Ecclesiastical History 1.9.1 and 1.10.1, in the text of the Greek Wikisource. Eusebios has the fourth year of Pilate where the plate has the third.
- 007 takes up Homer, Iliad 1.249. No scripture is quoted word for word; the places meant are in scripture notes.
- κοσμικός is 'worldly' (004), as the glossary has it, and 'of the world' at 023, after John 1:29, with a lexical note. οἰκονομία is 'dispensation'; θεοπτικός 'given to the vision of God'; ἀπάθεια 'dispassion', as at chapter 22.
- Chapter 19 is corrected at 006: πρόνοια is 'providence', as the glossary has it.
- Names: added Ἰορδάνειος. First occurrences moved to this chapter: Καϊάφας, Ἄννας, Ἀνδρέας; that of Πιλᾶτος is corrected to chapter 16. Identifications extended: Ἡρώδης, Ἰωάννης, Πέτρος, Τιβέριος, Λυσανίας.

## 2026-12-29 — n345–n347 (chapter 17, sentences 000–035)

- Chapter 17 opens at 681D in the left column of n345, below the end of chapter 16. It fills the right column of n346 (684) and ends at 685A in the left column of n347. The contents list had not located it and gave 681–686; the row is corrected. Margin letters: on n345, D beside the number of the chapter; on n346, A at the first line, B beside «τος δὴ καὶ τοὺς τῆς Ῥώμης», C beside «Μωστηνὴ, Ἱεροκαισάρεια», D between «ὄνομα ἔσχεν. Ἐξελάσας» and «τῆς Καππαδοκῶν», nearer the first; on n347, A at the first line.
- Kept as the plate clearly prints them, each with a textual note: Αὔγυστος for Αὔγουστος (001) and ποιάδε for τοιάδε (008).
- The attested form is given where a letter or mark is lost, broken or wrongly set, with a note: καὶ and διήγησις (000), ἀναῤῥηθεὶς (001), θυσίαν (003), ἀνεῖλεν (005), Τόνδε (006), αὐτῷ and ἱδρυσάμενος (008), χαλκαῖς (024), ἕτερα (026), ἡ before κατὰ τὴν Θρᾴκην (027). The period after ἐμφορηθεῖσαι (033) is supplied.
- Corrected from the plate: Ἑκατόμβην (002), προῄει (003), ἀνήρετο (004), εἰσήλαυνε (021), Θρᾴκην (027), Νωθεῖς (032).
- 006–007 are three verses of an oracle. They are divided at the period, and the words that the plate carries over in brackets, ἀνάσσων and the end of ἱκέσθαι, are put back in their places without the brackets.
- 018 breaks off at an asterisk, which marks a gap after καὶ. The asterisk is kept in the Greek and in the English, and the sentence is divided there. Lang supplies Cibyra; the note gives Aegae, from Jerome's Chronicle, as the other possibility.
- 027: the last letters of the name of the city in Thrace are crushed. Τιβερία is given, not the Τιβερίς of the page draft, after the strokes, Lang, and Malalas in translation.
- Sources: Suda alpha 4412, alpha 4413 and tau 551 are compared in the Suda On Line; Josephus, Antiquities 18.36 and 18.170–176, Eusebios, Ecclesiastical History 1.9.2, and Plutarch, Moralia 183F, in the text of the Greek Wikisource; Malalas 10 and Jerome's Chronicle in English translations only.
- πρόγονος is 'stepson' here, with a lexical note; elsewhere it is 'forefather'. μόναρχος is 'sole ruler', as before, and μονοκράτωρ 'sole sovereign'. πρωτόγονος is 'first-begotten', to keep it apart from πρωτότοκος, 'firstborn'. ἀρχή is 'rule' throughout, also of the offices at 032.
- Names: twenty-two are added. The first occurrence of Τιβεριάς moves to this chapter. Identifications are extended for Ἀρχέλαος, Καισάρεια, Ἀντίοχος, Ἀσία and Τιβέριος. Seven forms are added to `known-word-forms.tsv`.

## 2026-12-29 — chapter 1, sentences 006 and 019: the blind second pass

- Sentences 006 and 019 were doubtful. Both were read again on the plates (n306, n307) and translated anew by the language model before the draft and Lang were opened, and then compared. Both are now probable and checked, and so the chapter is checked. No person has read them.
- 006: the two versions differed at μὴ ζητεῖν αἱρεῖσθαι. The draft had 'not to be seeking what to choose'; the second pass made ζητεῖν the object of αἱρεῖσθαι. Diodoros 1.1.4, the source, has μὴ ζήτησιν ... ἀλλὰ μίμησιν, not inquiry but imitation, and decides for the second: 'to choose not to search', with 007, 'but to imitate'. The plate shows ᾑρημένῳ with its rough breathing and iota subscript, and the note of doubt is removed.
- 004–007 follow the preface of Diodoros, Library 1.1.1–1.1.4, compared in the text of the Greek Wikisource.
- 019: the two versions differed at οἱ δέ. The draft made them a second group of readers who dispute the historians. The second pass and Lang make them a second group of historians, answering οἱ μέν in 018, with ἔχουσιν in 021 for their verb. This is adopted. ἐῤῥωμένον is clear on the plate and not garbled: τὸ μὴ ἐῤῥωμένον is 'the unsoundness'.
- What follows from 019 is corrected in the same period. 018: the reasoning on οἱ μέν. 020: φρανῆσαι is a misprint for φρονῆσαι, 'to think', not a form of φράζω, 'to speak', and παραλελοιπότες is a participle, not a main verb. 021: 'not even so', of the historians of 019; τῶν καθ᾽ ἡμᾶς is 'those of our side', not 'those after us'; γραφή is their writing, as in Lang.
- Parses corrected: ἐῤῥωμένον, ἀντίπαλον and καταστῆναι (019), φρανῆσαι (020), διενιστάμενοι (021).

## 2026-12-29 — n380–n381 (Book 2, chapter 1, sentences 000–013)

- Book 2 begins. The title of the second tome, «Νικηφόρου Καλλίστου Ξανθοπούλου Ἐκκλησιαστικῆς ἱστορίας τόμος Β´», stands across the head of n380 with its Latin. It is not numbered as a sentence.
- Chapter 1 opens at 752A in the right column of n380 and ends at 753A in the left column of n381. The contents list gave 751–754; the row is corrected. Margin letters: on n380, A beside the number of the chapter, B beside «πάθους αὐτοῦ, καὶ τῆς ἀναστάσεως», C beside «τοῦ παρθένου καὶ μαθητοῦ»; on n381, A at the first line, B beside the number of chapter 2.
- There is no page draft of n380 or n381, and so no flags to settle. The local models were not run: the memory was held by a reading model that another session had started. The Greek was read line by line on enlarged images of the plates, and then compared word by word with the Open Greek and Latin OCR; every difference was an error of the OCR. `pages.tsv` records only the models' transcriptions and is unchanged.
- The attested form is given where a letter or mark is lost or worn, with a note: ἂν and εἴη (006), οὗτοι (007), ἄχρι (008), προσευχῇ and ὡσεὶ (009). Stray strokes are noted at 000, 005, 007 and 013.
- αὐτῶν (007) is kept with the smooth breathing of the plate and both OCRs.
- 005: ἀποκαταστάσεως is taken of Christ, with τούτου, and not of the world, as Lang has it. 006: Πράξεσι, with its capital, is taken as the title of the book, where Lang has the deeds of the apostles. Both are probable.
- 001–007 follow the preface to Book 2 of Eusebios, Ecclesiastical History, compared with 1.12.3 also in the text of the Greek Wikisource.
- Θεοτόκος is 'Theotokos', as in chapters 7, 8 and 33. μυστηπόλος is 'celebrant of the mysteries'; διακονία, of the apostles' office, 'ministry'; παραδίδωμι, of Judas, 'hand over'.
- Names: added Ἐλαιών (Olivet, as the King James Version at Acts 1:12) and Ἰοῦστος. Identifications extended: Ἰωάννης, Πέτρος, Ἰούδας, Ματθίας.

## 2026-12-29 — n381–n382 (Book 2, chapter 2, sentences 000–036)

- Chapter 2 opens at 753B in the left column of n381, fills it, and ends at 756D in the right column of n382, above the heading of chapter 3. The contents list gave 753–762; the row is corrected. Margin letters: on n381, B beside the number of the chapter, C beside «τὴν Ἰησοῦ θεότητα», D beside «χέειν Θεὸν ἐπὶ πᾶσαν σάρκα»; on n382, A at the first line, B beside «μενοι, ὡς ἄν γε», C beside «εἰ Θεῷ βουλομένῳ», D beside «δεῖν ἔκρινον».
- There is no page draft of n381 or n382. The Greek was read on enlarged images of the plates, as for chapter 1, and compared word by word with the Open Greek and Latin OCR; every difference was an error of the OCR or a fault of the plate noted in the chapter.
- The attested form is given where a letter or mark is lost, worn or wrongly set, with a note: ἦν (002), ἔθεον (005), δὲ (008), κοινωνίᾳ and προσευχῇ (012), πάσῃ (013), αἴφνης (016), ἁλλόμενος (021), Ἑλληνιστῶν (034), ἐπιθέσει (035).
- Stops: the commas after θαύματι (007) and διεβεβαίου (011) are worn to points; the period after διεπράττοντο (026) is missing and is supplied; the raised point after ἐφελκυσάμενον (031) is missing here and is given from the OCR of the other scan, so 031 and 032 are divided there.
- The chapter retells Acts 2:1 to 6:6 and quotes nothing word for word, so the King James Version is not used; the places are in scripture notes. Where the author departs from Acts the note says so (003, 005, 006, 015).
- Probable: 007, the dative διομιλίᾳ as the object of the railing, where Lang has the means; 009, τὸν λόγον as the word of the prophet; 022, τούτοις as the apostles.
- παρουσία is 'presence' at 019, of the apostles, with a lexical note; of Christ it is 'coming'. κοινωνία is 'fellowship' (012), as the King James Version at Acts 2:42; it was 'sharing' at 1.22.014 and 'communion' at 1.27.030. παρρησία is 'boldness', as at 1.27.023. Ἑλληνιστής is 'Grecian', as the King James Version, to keep it apart from Ἕλλην, 'Greek'.
- `known-word-forms.tsv` has δυναστείᾳ and δυναστείαις under δύναμις. The lemma is δυναστεία, and the word is annotated so at 025; the table is not changed.
- Names: eight are added. Identifications extended: Πέτρος, Ἰούδας, Στέφανος.

## 2026-12-29 — n382–n385 (Book 2, chapter 3, sentences 000–068)

- Chapter 3 opens at 756D in the right column of n382, fills the Greek columns of n383 and n384, and ends at 761A on n385, above the heading of chapter 4. Margin letters: on n383, A at the first line, B beside «Ἰάκωβοι· εἷς ὁ Δίκαιος», C beside «τῆς ἀναστάσεως καὶ ἀναλήψεως», D beside «κεμβρίου μηνός. Εἶτα»; on n384, A at the first line, B beside «Ἀποβαλόμενος δὲ», C beside «ἦσαν Βαρακίου», D between «τρου. Ὄνομα» and «τῇ δὲ τρίτῃ», taken with the second.
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared word by word with the Open Greek and Latin OCR, which is of another printing; every difference was an error of the OCR or a fault of the plate noted in the chapter.
- Misprints of the plate kept in the text, with a note: Ἰάκωβου for Ἰάκωβον (001), προτερήμασε with a period for προτερήμασι (002), Ἰάκωβων for Ἰάκωβον (042), Ζεβεδαίου with a question mark for a comma (043), Σαλώμηο for Σαλώμην (062). The other printing has the right form of each. The wrong stops at 002 and 043 do not divide the sentence.
- The attested form is given where a mark is wrongly set or a letter broken: οὑτωσὶ (003), Δικαίου (014), πάθους (021), τοῦ (022), ἐξῆλθον (036), ἅγιον (041), Ἱππολύτῳ (052), Σαλώμης and ἄῤῥενας (053), ἐκείνη (059), θυγατέρες and Κλεοπάτρας (060), Μαρία (062).
- Βαρακίου (053) is in both printings, and is kept beside Βαραχίου (056); the lemma of both is Βαραχίας.
- Extracts: Clement, Outlines 6 and 7, through Eusebios, Ecclesiastical History 2.1.3-5 (003-013); Evodios (016-042); Hippolytos (053-067). The plate's guillemets are not carried over, as in Book 1. Galatians 1:19 is quoted whole at 015 in the King James wording; Migne's footnote has 4:19 in error.
- Probable: 040, ἐπιστοῦτο as middle with the Lord as subject, where Lang has a passive; 067, τοῦ Ἀγγαίου with συγγενείας alone.
- στρωματεύς is 'the compiler', as at 1.01.023. ὁ Δίκαιος, the byname of James, is 'the Just'. τελείωσις is 'perfecting' (024) and μετάστασις 'departure' (025), both of the death of the Theotokos. καταλλαγή is 'exchange' (047); it was 'reconciliation' in Book 1. ὑποτύπωσις, in the title of Clement's work, is 'Outlines'. ἀνεψιός is 'cousin' and ἐξάδελφος 'cousin-german' (066). θεῖος the noun is 'uncle' (056, 057).
- The author contradicts himself on the buyer of John's property: Caiaphas here (046), Annas at 1.28.002. The text is kept in both, with a note at 046.
- Names: nine are added. Ἀγγαῖος is 'Haggai' and Θάμαρ 'Thamar', forms of the King James Version. Identifications extended: Ἰωάννης, Πέτρος, Παῦλος, Ἰωσήφ, Ἰάκωβος, Ἰούδας, Σίμων, Ἰωσῆς, Μαρία, Σαλώμη, Ματθάν.

## 2026-12-29 — n385–n386 (Book 2, chapter 4, sentences 000–071)

- Chapter 4 opens at 761A in the left column of n385 and ends at 764C in the right column of n386, at the foot of the text; D on n386 stands beside the footnotes. The contents list gave 761–766; the row is corrected. Margin letters: on n385, B beside «ἐς Ἰάκωβον δὴ τοῦτον», C beside «μήθη· εἶτα Ἀχιμάας», D beside «Ἰαδαῖος, ἐφ᾽ οὗ»; on n386, A at the first line, B between «δης καθίστησι» and «δολοφονήσας», taken with the second, C beside «ἀνεῖλεν· ᾧ καὶ Παῦλος».
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared word by word with the Open Greek and Latin OCR, which is of another printing; every difference was an error of the OCR or a fault of the plate noted in the chapter.
- Misprints of the plate kept in the text, with a note: Ἰσραήὴ for Ἰσραήλ (005), Πρώδου for Ἡρώδου (049), Ἰωνάθη for Ἰωνάθης (062). In both printings, and kept: ὑπὸ τῆς αἰχμαλωσίας, translated as ἀπὸ (031), and Βοητοῦ (062).
- The attested form is given where a mark is lost or wrongly set or a letter broken: ἑάλω (001), Τοῦ (002), Ὀζεί (012), Πτολεμαίου (036), καταστὰς (050), τελευταῖος (069), τῶν and Πράξεων (071). The commas after Ἀνάνου (060) and Βοητοῦ (062) are worn to points.
- The list of high priests is divided at every raised point, by the rule, so many sentences are a number and a name.
- The count was checked by the names. It is right to the sixtieth if Anaelos is counted twice. Caiaphas, called sixty-seventh, is the sixty-sixth, and Jonathan is then rightly the seventieth. Matthias, called eightieth, is the seventy-sixth; four names that Josephus has are missing before him. The numbers are left as the author gives them, with notes at 057, 061, 062 and 068.
- Where the author departs from Scripture or Josephus, a note says so: Abraham for Amram (004), Pompey and the treasures (048), Herod's death under Eleazar (057), Ananus for Ananias at Acts 23 (066), the war under Claudius (068). References to the Antiquities of Josephus are by book, chapter and section, and were checked against the translation of Whiston (Project Gutenberg 2848); the one to the Jewish War was not.
- Acts 23:3 is quoted word for word at 066 in the King James wording.
- Probable: 071, whether ἀνάγωμεν has τὴν τῆς ἱστορίας ῥύμην as its object.
- Names: fifty-three are added. Where the man is one whom the King James Version names, its form is used, also when the Greek form differs (Ahimelech for Ἀβιμέλεχ, Jehoiada for Ἰωδᾶς, Athaliah for Γοδολία, Jaddua for Ἰαδαῖος); the others are transliterated. Ἰησοῦς is 'Jesus' for the son of Josedech, as for the son of Nave at 1.04. Ἰωακείμ is 'Joiakim' for the high priest and 'Joachim' for the father of Mary. Ἔσδρας stays 'Esdras'. Ἀσαμωναίου is 'Hasmon', as at 1.06.028.
- ῥύμη is 'current' (071), as at 1.03.008. κηδεστής is 'kinsman by marriage' (054) and πενθερός 'father-in-law' (058).

## 2026-12-29 — n387–n388 (Book 2, chapter 5, sentences 000–027)

- Chapter 5 opens at 765A at the head of n387 and ends at 768B on n388, above the heading of chapter 6. The Greek column of n387 is 765 and that of n388 is 768. Margin letters: on n387, A at the heading, B between «σθαι· Θεόν. Ὁ μὲν οὖν» and «Μεγίστου», taken with the second, C beside «βαλόντων ἱμάτια διετήρει», D beside «ἔπνει, τοιοῦτος ὑπὲρ ἡμῶν ἦν»; on n388, A at the first line, B beside «Ἀλλὰ ταῦτα μὲν ὕστερον».
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared word by word with the Open Greek and Latin OCR, which is of another printing.
- Misprints of the plate kept in the text, with a note: τοότων for τούτων (008), ταὶ for καὶ (012), ταῖς for τοῖς (020), and a raised point after ποιεῖσθαι (006). κατήγγελον, with one λ, is in both printings and is taken as an aorist (009).
- The attested form is given where a mark is worn, doubled or wrongly set: ἐκείνων (004), διεῤῥωγότας and οὐρανοὺς (005), οἷά and αἰτῶν (012), λεγούσῃ (013), ἀκριβῶς (021), Ἑλληνιστῶν (025).
- The sentence is not divided at the raised points after Βαρνάβας and χορῷ (022): they enclose a parenthesis, and the subject would be parted from its verb. The parenthesis is given in round brackets in the English.
- σκεῦος ἐκλογῆς is 'vessel of election' (000, 013). The King James Version has 'a chosen vessel', but the author does not quote word for word. ἐκλογή stays 'choosing' elsewhere.
- Acts 9:4 (013) and Acts 9:25 (019) are word for word and take the King James wording. λεγούσῃ, set inside the first, is put before it in the English. Galatians 1:1 and 1:12 are joined at 013 and translated literally.
- τὸ Ἰουδαϊκόν is 'the Judaean people' (003), as the glossary has it. ἔθνη is 'nations' (008), as before; the King James Version has Gentiles.
- Probable: 012, the force of κἂν; 016, whether ὡς gives the result or belongs to τάχιστα; 017, whose words the coils are; 027, whether 'later' is of the events or of the telling.
- Names: Samaria, Phenicia, Cyprus, Tarsus and Damascus are added, in the King James form. Σαοὺλ of Acts 9:4 goes under Σαοῦλ, with the king.

## 2026-12-29 — n388–n389 (Book 2, chapter 6, sentences 000–030)

- Chapter 6 opens at 768B on n388, below the end of chapter 5, and ends at 769D on n389, above the last lines of Lang's Latin. The contents list gave 767–772; the row is corrected. The Greek column of n388 is 768 and that of n389 is 769. Margin letters: on n388, C between «κὼς δύναμιν. Τοσοῦτον» and «τῆς δυνάμεως, ὡς καὶ Σίμωνος», taken with the second, D beside «οὖν καὶ Σίμων αὐτὸς»; on n389, A at the first line, B between «ἀνίστα· … λουτρῷ» and «Ἐκεῖθεν», taken with the second, C beside «νοις Ἰουδαίοις ἐκήρυττον», D beside the last line.
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared word by word with the Open Greek and Latin OCR, which is of another printing.
- Misprints of the plate kept in the text, with a note: ἑκαντοντάρχου for ἑκατοντάρχου (000), πρωθεὶς for τρωθεὶς (007), ἐξιᾶσαι for ἐξιᾶται (013), Πννύματος for Πνεύματος (018), a comma after ἔμπλεως (025), βαρνῖβας for Βαρνάβας and λιμὺν for λιμὸν (030). The comma after ἐφαίνετο (019) stands where the other printing has a period and a capital follows; the sentence is divided there.
- The attested form is given where a mark is worn or wrongly set or a letter broken: δυνάμεως (002), ὥστε and Σίμωνα (003), αὐτῆς (010), Ταβηθᾶς (014), ἀνίστα (015), Ἱεροσολύμοις (021), Ἱερουσαλὴμ (025), Καὶ (026), τῷ (027), ἐσόμενον (029).
- The sentence is not divided at the raised points after δυνάστης and ἐβασιλεύετο (008): they enclose a parenthesis, as at 2.05.022.
- Sources: 001–010 follow Eusebios, Ecclesiastical History 2.1.10–13, and 028–030 his 2.3.3–4; the notes quote him where the wording is close. The text was compared in the Perseus edition.
- Κανδάκης is 'Candaces', the name of the potentate, as the author has it (000, 008). At Acts 8:27 Candace is the queen; a note says so.
- The thirty-eight years of Aeneas (013) are in both printings; Acts 9:33 has eight. The number is kept, with a note.
- Psalm 67:32 (68:31) is word for word at 010 and takes Brenton's wording, compared with his text.
- Probable: 005, whether τῆς νόσου goes with ἰόν; 018, whether διομιλουμένῳ is of Cornelius or of Peter; 030, whether ἁπανταχοῦ goes with the sending or with the famine.
- λουτρόν is 'washing' (016, 020), kept apart from βάπτισμα, 'baptism' (004, 009). οἰκονομία is 'dispensation' (008), as at 1.18.023. γοητεία is 'enchantment' and μαγεία 'sorcery' (002, 003). δυνάστης is 'potentate'. ὄργια is 'sacred rites' (009).
- Names: thirteen are added, in the King James form where it has one: Aeneas, Saron, Joppa, Tabitha. Identifications extended: Στέφανος, Φίλιππος, Σίμων, Πέτρος, Παῦλος.
- Chapter 5 follows Eusebios, Ecclesiastical History 2.1.8 at 008–009 and 2.1.14 at 013, which was not seen when it was checked; source notes are added there at 004, 008 and 013. The Greek and the English of chapter 5 are unchanged.

## 2026-12-29 — n390–n391 (Book 2, chapter 7, sentences 000–040)

- Chapter 7 opens at 772A at the head of n390 and ends at 773D on n391, above the last lines of Lang's Latin. The contents list gave 771–776; the row is corrected. The Greek column of n390 is 772 and that of n391 is 773. Margin letters: on n390, A at the heading, B between «οἰκείαις διασημήνας χερσὶν» and «διεξιὼν», taken with the second, C beside «Καὶ δὴ τὰς ὄψεις», D beside «πρὸς αὐτὸν ἀνελήφθη»; on n391, A at the first line, B between «λεπροῖς δὲ τὴν» and «κάθαρσιν», taken with the second, C beside «πρὸς Χριστὸν δ᾽ ὅμως», D beside «Ταῦτα δ᾽ ἐκ τῶν».
- There is no page draft of these plates. The Greek was read on enlarged images of the plates. n390 was compared word by word with the Open Greek and Latin OCR, as before. That run of the OCR lacks the page answering to n391, so n391 was compared with older texts in the same repository: page 496 of the same copy (njp.32101077773149) and page 394 of the Cornell copy (coo.31924054870500), both of the other printing. The Harvard and Michigan copies there (hvd, mdp) share the misprints of our plate and are of the same printing as it.
- Misprints of the plate kept in the text, with a note: ἐπιστογῆς for ἐπιστολῆς (002), τοι for σοι and ἁπαδῶν for ὀπαδῶν (004), αἰδήματα for αἰτήματα (011), δύυαμιν for δύναμιν (012), ἀπσλλάττοντο for ἀπηλλάττοντο (020), γουτροῦ for λουτροῦ (022), ἀπέγυω for ἀπέγνω (031), a period after ἔργου (034), ἀθόνῃ for ὀθόνῃ (035), Μόγος for Λόγος and αὐοὸν for αὐτὸν (036), τηνικαῦοα for τηνικαῦτα (037), ἐυπεριειλημμένα for ἐμπεριειλημμένα (038).
- The attested form is given where a mark or letter is worn or wrongly set: Ἐδέσσῃ (000), ἥκειν and χερσὶν (003), Ὃ (008), πιστεύω and αἱρεῖσθαι (012), Αὔγαρος and φησὶν (015), πόλεως (020), ἐκκλησιάσας (021), Αὐγάρου (023), Ἥ, ἐπιστολὴ, Χριστὸν and ἐξαπέστειλεν (024), μείζω (025), the raised point after αἰτεῖ (034), ἀπολαβεῖν (036), προσηκόντως (040).
- σοῖς (005) is in both printings and is kept, 'to your own', though Eusebios has σοι.
- Sources: 001–030 and 037–040 follow Eusebios, Ecclesiastical History 1.13, compared in the Perseus edition; the notes quote him. The letter of Abgar (025–030) is reworded by the author. The painter and the cloth (031–035) are not in Eusebios; John of Damascus, On the Orthodox Faith 4.16, tells the same story and is cited for comparison, not as the proven source. No source was found for the painter of the king of the Persians (036).
- Where the author departs from Eusebios, a note says so: Thaddaeus named in the letter of Christ (004), Audos made the son of Abgar (019), the city obscure where Eusebios has it worthy of honour (029), the archives cited for the image as well (037).
- Probable: 010, whether τῇ πίστει is what receives or the means; 019, whether παῖς is son or servant; 036, whose act γράψαι is; 039, whether πραχθέντα goes with βιβλία.
- προσκύνησις stays 'worship' (009), as the glossary has it, though it is paid to an apostle; a note gives the older sense. εἰκών is 'image' (000), as at 1.02.015; 'icon' stays for the icons of 1.01. ὀθόνη is 'linen sheet' (035), 'sheet' at 2.06.017. γράφω is 'to paint' in 031–036. πάθος is 'affliction' (002, 005, 027) and ἰατρεία 'treatment' (025), apart from θεραπεία 'cure' and ἴασις 'healing'.
- Names: Abgar, Edessa, Thaddaeus and Audos are added. Αὔγαρος is 'Abgar', the usual English form. Identifications extended: Τωβίας, Ἀνανίας.

## 2026-12-29 — n392–n393 (Book 2, chapter 8, sentences 000–020)

- Chapter 8 opens at 776A at the head of n392 and ends at 777A on the seventh line of n393, above the heading of chapter 9. The contents list gave 775–778; the row is corrected. Margin letters on n392: A at the heading, B beside «τὸν λόγον κοινώσασθαι», C beside «παλαιὸν ἦν δόγμα», D beside «Αὐτίκα δὲ ταῖς θείαις»; on n393, A at the first line.
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared word by word with the Open Greek and Latin OCR of both pages, and at the doubtful places with the Princeton and Cornell copies in the same repository (njp.32101077773149, pages 497–498; coo.31924054870500, pages 395–396).
- Misprints of the plate kept in the text, with a note: καὶ θιεροῦσθαι, over two lines, for καθιεροῦσθαι (009), given as one word so that it can carry one lemma; υὐρανίου for οὐρανίου (013).
- The attested form is given where a mark is wrongly set: λόγον (006), εἰς (007), ἀγγελθέντος (010), Εὐαγγελίου (014), πᾶσαν (016), εἱρμῶν (018).
- αὐτῆς (012) is in both printings and is kept and translated, 'its decision', though Eusebios has αὐτοῦ, his own, which alone suits the sense. The sentence is probable, and a note says so.
- Sources: the whole follows Eusebios, Ecclesiastical History 2.2.1–2.3.2, compared in the Perseus edition. 000–008 are reworded; 009–011 and 015–020 are his words with small changes, each named in a note. 009–012 are Tertullian, Apology 5.1–2, in the Greek that Eusebios gives. Tertullian's Latin has 'periculum', danger, where the Greek has death (012).
- The closing guillemet of the plate stands after 012, so 013 and 014 are the author's.
- Probable: 012, whose decision; 013, whether providence put this into the mind of Tiberius or took it into its own.
- δόγμα is 'decree' in 009 and 'doctrine' in 005 and 010, as in earlier chapters. βουλή is 'council' of the senate (003, 006) and σύγκλητος 'senate'; βασιλεύς stays 'king' though the emperor is meant (009). φοιτητής is 'pupil' (018), apart from μαθητής 'disciple'. παραδοξοποιία is 'working of marvels' (018), as παραδοξοποιός is 'marvel-working' at 2.07.001. κοινόω is 'share' (003) and ἀνακοινόω 'communicate' (010).
- Names: Tertullian is added. The identification of Τιβέριος is extended.

## 2026-12-29 — n393–n394 (Book 2, chapter 9, sentences 000–038)

- Chapter 9 opens at 777A on n393, below the end of chapter 8, and ends at 780C on n394, above the last lines of Lang's Latin. The Greek columns are 777 and 780. Margin letters on n393: B beside «Δύο δὲ πρὸς τοῖς εἴκοσι», C beside «καταβέβληται, δῆλος», D beside «Ἰουδαίων τε οἳ ἐνοικοῦσι»; on n394, A at the first line, B between «Φίλων τὰ κατὰ μέρος» and «πρεσβείᾳ. Τὰ μὲν οὖν», taken with the second, C beside «καταβλάψαι. Ἃ διὰ».
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared word by word with the Open Greek and Latin OCR of both pages, and at the doubtful places with the Princeton copy (njp.32101077773149, pages 498–499) and, for n393, the Cornell copy (coo.31924054870500, page 396). The Cornell page for n394 is missing from the repository.
- Misprints of the plate kept in the text, with a note: χρόνσυς for χρόνους (006), Ἀλεξανδρείος for Ἀλεξανδρείας (007), ἱστορῶν for ἱστοριῶν (015), μετεσκημάτιζεν for μετεσχημάτιζεν and οἰκεῖνν for οἰκεῖον (037).
- The attested form is given where a mark or letter is worn or wrongly set: Φιλίππου (003), τά and ἱδρυμένων (019), Γάϊος (021), ἤδη (024), δυνάμενον and εἰσάγοντα (029), ἥγημαι (033), μεθηρμόζετο and ἱερόν (037).
- αὐτοὺς (019) is in both printings and is kept, 'receive them', though Eusebios has αὐτὸν.
- Sources: the whole follows Eusebios, Ecclesiastical History 2.4.1–2.6.2, compared in the Perseus edition. 016–024 are Josephus, Jewish Antiquities 18.257–260, and 035–038 Philo, Embassy to Gaius 346, both as Eusebios quotes them, with small changes. The places of Josephus and Philo are cited from the margin of that edition and from the numbering in common use; their own texts were not compared.
- Where the author departs from Eusebios, a note says so: Gaius called the son of Tiberius (001), God marching out against Gaius where Eusebios has Gaius marching out against God (024), 'a new god' added in the title of the temple (038).
- Probable: 026, whether τῇ πρεσβείᾳ is the embassy or the book of that name; 036, whether δυνάμει is in effect or by force.
- 'King' stays for βασιλεύς where the emperor is meant (029). στάσις is 'strife' (016), as at 1.06.023. προσευχή is 'house of prayer' (035). ἐπιφανής is 'Illustrious' in the title of Zeus (038). θέσμιος is 'ordinance' (030), as θεσμός is at 2.08.020.
- Names: Gaius, Agrippa, Plato, Pythagoras, Alexandrian, Apion and Sejanus are added. Πλάτων has a second row, 'Plato' for the philosopher, beside 'Platon' of Sakkoudion. Identifications extended: Τιβέριος, Ἡρώδης, Λυσανίας, Ἀλέξανδρος.

## 2026-12-29 — n394–n396 (Book 2, chapter 10, sentences 000–028)

- Chapter 10 opens at 780D low on n394, takes the whole Greek column of n395, 781, and ends at 784A on the second line of n396, above the last lines of Lang's Latin and the heading of chapter 11. The contents list gave 779–784; the row is corrected. Margin letters: on n394, D beside the heading; on n395, A at the first line, B between «ἔῤῥηξαν ἐπ᾽» and «αὐτοῦ Πιλάτου φωνὴν», taken with the second, C beside «πολλοὶ δὲ ὑπὸ σφῶν αὐτῶν κατα-», D beside «λέγεται· ναὶ μὴν».
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared word by word with the Open Greek and Latin OCR of the three pages, and with the Princeton copy (njp.32101077773149, pages 499–501) and, for n395 and n396, the Cornell copy (coo.31924054870500, pages 398–399).
- Misprints of the plate kept in the text, with a note: ἐόπλους for ἐνόπλους (019), μενελθούσης for μετελθούσης (027).
- The attested form is given where a mark is lost or wrongly set: νύκτωρ (005), τἀληθὲς (010), ἱστορεῖ (022), ὧν and ἠφάνισεν (023), ἠρέμα (024). ὧν is without its marks in the other printing also.
- στρατιωτικαῖς (019) is in both printings and in Lang's Latin and is kept, 'the garments of soldiers', though it spoils the sense: Eusebios has ἰδιωτικαῖς, of private men.
- Sources: the chapter follows Eusebios, Ecclesiastical History 2.6.3–2.7.1, compared in the Perseus edition. 005–009 and 014–021 are Josephus, Jewish War 2.169–170 and 175–177, as Eusebios quotes them. The places are cited from the margin of that edition; the text of Josephus himself was not compared. The journey of Mary Magdalene to Rome (025), and the punishment of Annas, Caiaphas and the others (027–028), are not in Eusebios here.
- The plate closes the second quotation at the end of 019; the words of Josephus go on to the end of 021.
- Probable: 013, whether μετὰ μικρὸν goes with the coming of the calamity or with the place in the book.
- Renderings: νεωτεροποιία 'uprising' (022); στάσις 'revolt' where it stands beside battles (023); δίκη 'justice' as a power that comes upon men (011, 024, 027), 'penalty' where it is paid (028); ἐπίτροπος 'governor' (005), as at 1.16.005; δείκηλον 'likeness' (009), since εἰκών is 'image'; κορβανᾶς is kept as a word, 'korbanas' (015).
- Names: Vespasian and Olympiad are added. Identifications extended: Τιβέριος, Μαρία.

## 2026-12-29: the fourth column becomes a study view

- On the pages published on Cloudflare the translator's own translation now stands in the English column, over the project's, which stays covered until they compare (CONVENTIONS.md section 4). This is the "attempt before reveal" of PLAN.md. A saved translation records when it was first compared.
- Lemma, parse and gloss are uncovered one at a time in a panel, instead of together under the pointer, so that each can be recalled first.
- The translator marks the words they know. The list is theirs, is kept in the database, and does not change `known-lemmas.tsv` or the annotation. Lemmas in `known-lemmas.tsv` are not marked: only their hard forms are annotated.
- The parses shown for words left unannotated come from Morpheus and are labelled so. They are not written into the chapter files.
- No lexicon entry is published: the licence of the Liddell-Scott-Jones files in `references/` differs from the project's. The panel links to Logeion.

## 2026-12-29: three lemmas corrected

- The headword of γίνομαι was written γίγνομαι in 29 chapters, so the verb stood under two lemmas. It is γίνομαι throughout, the spelling of `known-lemmas.tsv` (CONVENTIONS.md section 9). Its compounds were divided in the same way and are written -γίνομαι too.
- `known-word-forms.tsv` had σε under ἐγώ; it is under σύ (1.04.012, 1.04.023, 1.08.013, 1.30.034), and is left unannotated at 2.04.066 and 2.07.025.
- The same table had δυναστείᾳ and δυναστείαις under δύναμις. The lemma is δυναστεία, which is not a known word: the two forms are removed from the table and annotated in full (1.01.058, 1.04.021).
- No Greek and no translation changed.

## 2026-12-29 — n396 (Book 2, chapter 11, sentences 000–016)

- Chapter 11 opens at 784A on n396, below the end of chapter 10, and ends at 784C on the same plate, above the last line of Lang's Latin and the heading of chapter 12. The contents list gave 783–784; the row is corrected to the Greek column. Margin letters: B between «μέγαν ἱστοροῦσι» and «φητεύων, ἐμήνυεν», taken with the second, C beside «καὶ προστάγματι τὸν ποταμὸν».
- There is no page draft of this plate. The Greek was read on enlarged images of the plate and compared word by word with the Open Greek and Latin OCR, the Princeton copy (njp.32101077773149, page 501) and the Cornell copy (coo.31924054870500, page 399).
- Misprints of the plate kept in the text, with a note: φηλυτέραις for θηλυτέραις (001), Παῦλο for Παῦλος (005), διεπέμπετδ for διεπέμπετο (006), υοῖς for τοῖς (007), οὸν for τὸν (009), ἀποτέμνολσι for ἀποτέμνουσι (016).
- Misprints of both printings kept in the text, with a note: λεφθεὶς for ληφθεὶς (001), Ἄγαυος for Ἄγαβος (004), Διαβηνῶν for Ἀδιαβηνῶν (006). They are translated as the word meant, which Lang's Latin and Eusebios have.
- The attested form is given where a mark or letter is lost, broken or wrongly set: Διαβηνῶν (006), Θευδᾶς, ὄνομα and ἀναλαβόντα (009), ὄνασθαι (013).
- Sources: the chapter follows Eusebios, Ecclesiastical History 2.8.1–2, 2.11 and 2.12, compared in the Perseus edition. 009–016 are Josephus, Jewish Antiquities 20.97–98, as Eusebios quotes them; the text of Josephus himself was not compared. The dress of Gaius and his death in a bath (001–002) are not in Eusebios.
- The plate closes the quotation at the end of 015; the words of Josephus go on to the end of 016.
- Renderings: γόης 'sorcerer' (000, 008, 009); διακονία 'ministry' (005), as at 2.06.001, here of the relief sent to Judaea; διαφανής 'conspicuous' of the pillars (007), where of men it is 'distinguished'; στήλη 'pillar', as at 1.17.024.
- Names: Adiabenian, Aelia and Fadus are added. Identifications extended: Ἑλένη, Παῦλος.

## 2026-12-29 — n396–n397 (Book 2, chapter 12, sentences 000–015)

- Chapter 12 opens at 784C low on n396, below the end of chapter 11, and ends at 785B on n397, above the last lines of Lang's Latin and the heading of chapter 13. The contents list gave 783–786; the row is corrected to the Greek columns. Margin letters: on n396, D beside «Ἑξῆς δὲ τούτῳ»; on n397, A at the first line, B between «νύκτωρ ἄγγελος ἐπιστὰς» and «εἰς δὲ τὴν τοῦ κηρύγματος», taken with the second.
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared word by word with the Open Greek and Latin OCR of both pages and the Cornell copy (coo.31924054870500, pages 399–400).
- Misprints of the plate kept in the text, with a note: μἱοῦ for υἱοῦ (000), a period for the raised point after ἐπάγει (001), ἀνείρεσις for ἀναίρεσις (011), ἐπιχειρήστως for ἐπιχειρήσεως (015).
- The attested form is given where a mark is wrongly set: Κἂν (012), ἀναβολαῖς (015).
- The raised points round the parenthesis of 002 do not divide the sentence.
- Sources: the chapter follows Eusebios, Ecclesiastical History 2.8.2–2.10.1, with 2.12.1 for the famine (001), compared in the Perseus edition. 005–010 are Clement of Alexandria, from the lost Outlines, as Eusebios quotes him. The author has the man lead James to the martyrdom where Eusebios has him bring James into the court (005).
- Scripture: 002 and 003 are Acts 12:1–2, given in the King James Version. 011–013 follow Acts 12:3–11 in the author's own words and are translated so.
- The words of Clement are marked by the plate as ending at 006; in Eusebios they go on to the end of 010.
- Renderings: μαρτύριον 'martyrdom'; ὁ στρωματεύς 'the compiler', as at 2.03.003; οἰκονομία 'dispensation'; δίκη 'justice' (015), the sentence being close to 1.20.008; ἀναβολή 'delay' (015), where at 1.30.015 it is a mantle.
- Names: none added. Identifications extended: Ἡρώδης, Ἰάκωβος, Ἰωάννης, Πέτρος.

## 2026-12-29 — n397–n398 (Book 2, chapter 13, sentences 000–035)

- Chapter 13 opens at 785B in the middle of n397, below the end of chapter 12, and ends at 788C on n398, above the heading of chapter 14. The columns of the contents list, 785–788, stand. Margin letters: on n397, C at the second line of the body, «χείρησιν εἰς Καισάρειαν», D between «Συνετέλει δ᾽ ἐνταῦθα» and «μὴν, ὑπὲρ τῆς», taken with the second; on n398, A at the first line, B between «Θεὸς βεβούληται» and «λως, ἀλλ᾽ ἐπὶ», taken with the second, C at «Φιλίππου μὲν τετραρχίας».
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared word by word with the Open Greek and Latin OCR of both pages and the Cornell copy (coo.31924054870500, pages 400–401).
- Misprints of the plate kept in the text, with a note: ά for ὁ (000), αφοδρότητος for σφοδρότητος (020), ἐκασίλευσεν for ἐβασίλευσεν (032). The other printing has the right form of each.
- The attested form is given where a mark is wrongly set: ἀποστόλους (000), ἀνεβόων (013), τοὐντεῦθεν (016), Ἀνακύψας (018), ἕβδομον (031).
- Stops: a comma is given after ὥρμησεν (001), where the plate has a period before a small letter, and after φίλους (021), where the mark is worn to a point. The period after ἐπιλέγοντες (014) is kept; the other printing has a raised point there, so 014 and 015 are divided.
- Sources: 000–005 and 035 follow Eusebios, Ecclesiastical History 2.10. 006–034 are Josephus, Jewish Antiquities 19.8.2 (343–351), compared in the Perseus editions of both. The author has the owl on the rope (018) and the λαμπρότητος of 024, which are in Josephus and not in Eusebios, so he had the text of Josephus and not only the excerpt.
- Readings of both printings kept against Josephus and Eusebios, with a note: no τῶν before κατὰ τὴν ἐπαρχίαν (009), γε for σε (016), ἀνάπλεω for ἀνάπλεα (029).
- Scripture: the cry of the people in 001 is Acts 12:22, in spaced type on the plate, and is given in the King James Version. 002 and 003 follow Acts 12:23 in the author's own words.
- 012 is marked probable: τοῖς εἰς αὐτὸν ἀτενίζουσι is taken of the silver, and may be said of the king.
- Renderings: βουβών 'owl' (018), Josephus's Roman word for the bird; ἄγγελος 'messenger' of the owl (018), 'angel' at 002; θεωρία 'spectacle' (008, 010), elsewhere 'contemplation'; σωτηρία 'safety' (008); σπουδή 'haste' (026); εἱμαρμένη 'fate' and πεπρωμένη 'destiny' (021, 023); ὀδύνη 'pain' and ἄλγημα 'ache'; αὐτοκρατορία 'imperial rule'.
- Names: Στράτων is entered. Identifications extended: Ἡρώδης, of Agrippa the first (000, 005) and Antipas (033).

## 2026-12-29 — n398–n400 (Book 2, chapter 14, sentences 000–029)

- Chapter 14 opens at 788C on n398, below the end of chapter 13, fills the Greek column of n399, and ends at 792A on n400, above the last lines of Lang's Latin and the heading of chapter 15. The contents list gave 787–792; the row is corrected to the Greek columns. Margin letters: on n398, D at «πόλιν, ἐκεῖ δὴ»; on n399, A at the first line, B between «δοκοῦσιν· οὐδὲν δὲ» and «ἧττον ταύτης», C between «Ἀλλ᾽ ἡ θεία χάρις» and «δύναμις τοῖς ἐκείνης», both taken with the second line, D at «συνήργει δὲ ἄρα»; on n400, A at the first line.
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared word by word with the Open Greek and Latin OCR of the three pages and the Cornell copy (coo.31924054870500, pages 401–403).
- Misprint of the plate kept in the text, with a note: ἀλίγων for ὀλίγων (002).
- The attested form is given where a letter or mark is lost, broken or wrongly set, with a note: Ἕω (001), γοητείᾳ (002), ἐστί (004), Φοινίκης (008), τὴν (009), δὲ and πρώτῳ (011), ἐκ (024), δὲ (029).
- Sources: the chapter follows Eusebios, Ecclesiastical History 2.13.1–2.15.1, compared in the Perseus edition. 003–009 go back to Justin, First Apology 26, as Eusebios quotes it.
- Scripture: 020 has 2 Corinthians 10:5 word for word and gives it in the King James Version. 2 Timothy 3:6 (018), Acts 8:18–24 (024) and Ephesians 6:11–17 (028) are alluded to and are translated literally.
- 005 is Latin in Greek letters and is given as Latin; the author translates it in 006.
- 025 is marked probable: Simon is taken as the subject of θέσθαι and the city as the subject of ἀφοσιοῦν. The ruling authority that works with Simon there is the evil power in Eusebios; it is translated so that it can be either that or the rulers of the city.
- Renderings: γοητεία 'sorcery', beside γόης 'sorcerer'; μαγγανεία 'trickery'; σώφρων 'sober'; ἀρχηγός 'author'; ὑπόστασις 'substance' (021), elsewhere 'hypostasis'; φέγγος 'brightness', apart from αἴγλη 'radiance' and φῶς 'light'; διάνοια 'understanding' (024); τέγος 'brothel' (008); ἑσπέρα 'west' (029).
- Names: Γιτθῶν, Τίβερις, Τύρος, Ἀντωνῖνος, Εἰρηναῖος and Λούγδουνα are entered. Identifications extended: Σίμων, Πέτρος, Ἑλένη, Ἰουστῖνος, Σαμαρείτης.

## 2026-12-29 — n400 (Book 2, chapter 15, sentences 000–014)

- Chapter 15 lies wholly on n400: the heading stands at 792B, below the end of chapter 14, and the text ends at 792D, above the last line of Lang's Latin and the heading of chapter 16. Margin letters: B beside the heading, C at «ἐν ἕκτῳ τῶν Ὑποτυπώσεων», D at «εἰσβολῆς, ὡς καὶ».
- There is no page draft of the plate. The Greek was read on enlarged images of the plate and compared word by word with the Open Greek and Latin OCR of the page and the Cornell copy (coo.31924054870500, page 403). The witnesses agree. The attested form is given for ἀμφοτέραις (013), with a note.
- Sources: the chapter follows Eusebios, Ecclesiastical History 2.15.1–2.17.1, compared in the Perseus edition. The laws given by Mark for the monastic way of life (012), and his being called John in the Acts (011), are not in Eusebios there.
- Scripture: 010 has 1 Peter 5:13 word for word and gives it in the King James Version, with its Marcus; the English elsewhere has Mark. Acts 12:12, 12:25 and 15:37 are alluded to at 011.
- 003 is marked probable: the man is taken as the object of κατεργάσασθαι, as in Eusebios, and not as its subject, as in Lang.
- Renderings: λόγος ἔχει 'the account has it', as at 2.10.026; ἄσκησις 'ascetic exercise'; ἀγωγή 'conduct' and δίαιτα 'diet' where they stand beside πολιτεία 'way of life' (013); προθυμία 'eagerness'; ἀξίωσις 'request'; ὑπόμνημα 'memorandum'.
- Names: Ἱεραπολίτης is entered. Identifications extended: Πέτρος, Ἰωάννης.

## 2026-12-29 — n400–n403 (Book 2, chapter 16, sentences 000–056)

- Chapter 16 opens at 792D near the foot of n400, fills the Greek columns of n401 and n402, and ends at 797A on n403, above the last lines of Lang's Latin and the heading of chapter 17. The contents list gave 791–798; the row is corrected to the Greek columns. Margin letters: on n401, A at the first line, B between «Οὓς» and «καταρχὰς» and taken with the second line, C at «ἐν ᾧ οὐδὲν εἰσάγεται», D at «καὶ πλειόνων ὑπομιμνήσκονται»; on n402, A at the first line, B between «διαγωγῆς, ἑτέρας δὲ» and «κῆς, τῆς θεοφιλοῦς», C between «μενοι, τὸν τρόπον» and «θεῖα τῶν ἀποστόλων», both taken with the second line, D at «μᾶλλον ἀσιτίας»; on n403, A at the first line. The Greek columns run 793, 796, 797.
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared with the Open Greek and Latin OCR of the four pages and the Cornell copy (coo.31924054870500, pages 403–406).
- Misprints of the plates kept in the text, with a note: γένας for γένος (010), φιλυσοφίαν for φιλοσοφίαν (018), τριάνοντα for τριάκοντα (035), ἑξήκαντα for ἑξήκοντα (036), συφὸς for σοφὸς (047), ἀκροτιλεύτια for ἀκροτελεύτια (048). The Cornell copy has none of them.
- Readings of both printings kept, with a note: μόνα (031), where Eusebios has μόνη; παρ᾽ ἡμῶν μόνοις (044), translated as ἡμῖν; προσέψημα (052), translated as προσόψημα.
- The attested form is given where a mark is lost or wrongly set, with a note: δὲ (013), Ὥσπερ and τινα (019), αὐτοῖς (025).
- Sources: the chapter follows Eusebios, Ecclesiastical History 2.17, compared in the Perseus edition, and through him Philo, On the Contemplative Life. The comparison of marriage and virginity (032–037) is the author's own. Philo's own text was not compared.
- Scripture: the parable of the sower (035–037), Hebrews 13:4 and 1 Corinthians 7 (034) are alluded to and are translated literally.
- 040 is marked probable: the ancient writings are taken as the subject, and the Gospels and epistles as what the author thinks they are. 043 is marked probable: the doubter is taken as the subject of πειθέτω, with a reflexive supplied, as in Lang.
- Renderings: θεραπευταί and θεραπευτίδες are left as Therapeutai and Therapeutides, and σεμνεῖον as semneion, with notes, since the author explains the names from the Greek; θεραπεία 'service', θεραπεύω 'heal' (006); σεμνός 'revered'; ἐπιστήμη 'knowledge' here, 'science' at 1.22.011; ἄσκησις 'ascetic exercise'; ἀσιτία 'abstinence from food'; δέησις 'entreaty', apart from προσευχή 'prayer'; ᾆσμα 'chant', ᾠδή 'song', ὕμνος 'hymn'; μονάστρια 'nun'; θεοφιλής 'dear to God'.
- Names: no new entries. Identifications extended: Παῦλος, Ἑλλάς.

## 2026-12-29 — n403–n404 (Book 2, chapter 17, sentences 000–036)

- Chapter 17 opens at 797B on n403, below the last lines of Lang's Latin of chapter 16, and ends at 800A on n404, above the heading of chapter 18. The contents list gave 797–800, which agrees. Margin letters: on n403, B at the heading, C between «ὅ τε Περὶ συγχύ-» and «σεως τῶν διαλέκτων» and taken with the second line, D at «καὶ τὸ Περὶ τῆς σκηνῆς»; on n404, A at the first line. The Greek columns run 797, 800.
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared with the Open Greek and Latin OCR of the two pages and the Cornell copy (coo.31924054870500, pages 406–407).
- Misprints of the plates kept in the text, with a note: πολιτός for πολιτικός (029), ἐπίγραψεο for ἐπέγραψεν (035). The Cornell copy has neither.
- Readings of both printings kept, with a note: Περὶ φυγῆς καὶ αἱρέσεως and Περὶ φύσεως καὶ εὑρέσεως as two books (010, 011), where Eusebios has one, Περὶ φυγῆς καὶ εὑρέσεως; ἐπιθυμιῶν (027), where he has ἐπιτιμίων; Κατὰ Ἰουδαίων (029), where he has Περὶ Ἰουδαίων.
- τίνα (026) is kept from the plate, against the τινα of the Cornell copy; Eusebios has the question word.
- The attested form or point is given where a mark is lost or wrongly set, with a note: the point after ἠξιωμένα (007), ἐναντία and τομῆς (013), the point after ζῶα (030). There is no stop after ἐπέγραψε (003), and the sentence is not divided there.
- Sources: the chapter follows Eusebios, Ecclesiastical History 2.18.1–8, compared in the Perseus edition. Philo's own books were not compared.
- 027 is marked probable: ἐπιθυμιῶν is translated as it stands, 'desires'; the alternative is a slip for ἐπιτιμίων, 'penalties'.
- Renderings: the titles of Philo's books are translated literally and not given their usual English or Latin names; αἵρεσις 'choice' beside flight (010), 'heresy' elsewhere; σύνοδος 'coming together' (012), 'council' elsewhere; ἦθος 'feeling' of a way of speaking (035), 'character' elsewhere; σπουδαῖος 'good' and φαῦλος 'base' (031, 032); λόγια 'oracles' and λόγοι 'words' of the ten commandments (023, 024).
- Names: Γένεσις and Ἔξοδος are entered. Identification extended: Ἀλέξανδρος.

## 2026-12-29 — n404–n405 (Book 2, chapter 18, sentences 000–041)

- Chapter 18 opens at 800A on n404 and ends at 801D on n405, above the last lines of Lang's Latin. The heading of chapter 19 is at the top of n406. The contents list gave 799–804; the row is corrected to the Greek columns. Margin letters: on n404, B between the heading and «Κατὰ δὲ τοὺς αὐτοὺς» and taken with the second, C at «πρώτους εἶναι πάντων», D between «σιν μέχρι» and «λείπει τρισχιλίων» and taken with the second line; on n405, A at the first line, B between «τοὺς τὰ μὲν ἔξεστι» and «ἄλλα δὲ αὐτῷ» and taken with the second line, C at «μόνων αὐτῶν», D at «ἀφορᾷν, οὗτος δὲ». The Greek columns run 800, 801.
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared with the Open Greek and Latin OCR of the two pages and the Cornell copy (coo.31924054870500, pages 407–408).
- Misprints of the plates kept in the text, with a note: ἀρισμὸν for ἀριθμὸν (009), βιλλίων for βιβλίων (010), μετὲ for μετὰ (016), κεκώλμται for κεκώλυται (024), δῷ for τῷ (026), γρφῆς for γραφῆς (027), ἐβουλέθη for ἐβουλήθη (032), φαίνεττι for φαίνεται (037). The Cornell copy has none of them.
- Readings of both printings kept, with a note: τινα (009), where Eusebios has the question word; οἷς τὰ and χρόνον (012), where he has neither οἷς τά nor the accusative; χρόνον is translated as χρόνου; ὀλίγῳ (015), where he has ὀλίγον; θεῖα (022), where he has θεοῦ.
- The attested form is given where a mark is lost or wrongly set, with a note: ἐπέδωκα and τὰ (028).
- Sources: the chapter follows Eusebios, Ecclesiastical History 3.9.1–3.10.11, compared in the Perseus edition, and through him Josephus, Against Apion 1.38–42 (010–022) and Life 361–364 (027–033). Josephus's own text was not compared. The judgement of the style of Josephus and Philo (035–039) is the author's own.
- 009 is marked probable: τινα as an indefinite. 012 is marked probable: οἷς τά as a dative of possession. 035 is marked probable: τὸ ἐξ ἐκείνου as an adverb, next after Thucydides.
- Renderings: ἐνδιάθηκος 'canonical'; παράδοσις 'tradition' throughout, also of the handing down of the truth (029, 033); λογισμός 'reasoning'; αὐτοκράτωρ 'sovereign' in the title of the book on reasoning (003), 'emperor' elsewhere; ἀνάθεσις 'setting up', also of books in a library (006); διαβάλλω 'accuse'; ὄργια 'sacred rites'; the title Περὶ τοῦ αὐτοκράτορος λογισμοῦ is translated literally.
- ἐπιτόμῳ (041) is put under ἐπίτομος; at 1.09.006 the same form stands under ἐπιτομή, which is not changed here.
- Names: Μακκαβαϊκός, Ἀρταξέρξης, Ξέρξης, Τιβεριεύς and Θουκυδίδης are entered. Identifications extended: Ἰοῦστος, Ἀγρίππας, Ἀπίων.

## 2026-12-29 — n406–n407 (Book 2, chapter 19, sentences 000–044)

- Chapter 19 opens at 804A at the top of n406, fills its Greek column, and ends at 805B on n407, above the last lines of Lang's Latin and the heading of chapter 20. The contents list gave 803–806; the row is corrected to the Greek columns. Margin letters: on n406, A at the first line, B between «ἐπιτιμήσει Παύλου» and «Ὁ δὲ ἀνθύπατος» and taken with the second line, C at «ἐκεῖσε τὴν τῶν ἐθνῶν πίστιν», D between «Καὶ μετ᾽ ὀλίγον» and «Διΐσταται» and taken with the second line; on n407, A at the first line, B between «Ἐπειδὴ ἠκούσαμεν» and «ὅτι δεῖ» and taken with the second line, C at the heading of chapter 20. The Greek columns run 804, 805.
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared with the Open Greek and Latin OCR of the two pages and the Cornell copy (coo.31924054870500, pages 409–410).
- Misprints of the plates kept in the text, with a note: ἀφορίξονται for ἀφορίζονται (001), ὕστερσν for ὕστερον (003), Σέργος for Σέργιος (005), ἀλίγοι for ὀλίγοι (007), πλήφη for πλήθη (012), ξητήσεως for ζητήσεως (016), Χυρίαν for Συρίαν (025), Λέρβην for Δέρβην (026), ρόλεις for πόλεις (029). The Cornell copy has none of them.
- Reading of both printings kept, with a note: εἴκασε (031), translated as εἴασε, the word of Acts 16:7.
- The attested form or point is given where a letter or mark is lost, displaced or wrongly set, with a note: Βαρνάβαν and Ἱεροσόλυμα (001), Ἱεροσόλυμα (003), the points after ὀλίγοι (007) and ἐδημηγόρει (008), Πισιδίαν (013), εἵπετο (025), τὸν (026), ἔδοξε and Πνεύματι (040). The raised point before «οὗτος γὰρ» (004) opens a parenthesis, and the sentence is not divided there.
- Sources: the chapter goes through Acts 12:25–17:15 in brief. No other source was found.
- Scripture: the letter (039–044) is Acts 15:24–29 shortened and in another order. The King James wording is used only where the words agree: 042, 043, and the clause on Barnabas and Paul in 044. The rest is translated literally.
- 011 is marked probable: προσιεμένων is taken as a middle, accepting the word; the alternative is the passive, as in Lang.
- Renderings: ζῆλος 'zeal' of the Jews' envy and of Paul (009, 010); δόγμα 'decree' of the apostles' letter (029); οἰκονομία 'dispensation' (027); μάγος 'magus' of Elymas (004), with γόης 'sorcerer' kept apart; παροξυσμός 'sharp contention'; ἀναιρέτης 'abolisher'.
- Names: twenty-seven are entered, in the forms of the King James Version: Σελεύκεια, Σαλαμίς, Πέργη, Πάφος, Ἐλύμας, Βαριησοῦς, Σέργιος (Sergius, beside Sergios of Constantinople), Πισιδία, Ἰκόνιον, Λύστρα, Παμφυλία, Βαρσαβᾶς, Σίλας, Δέρβη, Φρυγία, Γαλατία, Μυσία, Βιθυνός, Τρωάς, Μακεδονία, Σαμοθρᾴκη, Νεάπολις, Φίλιπποι, Θεσσαλονίκη, Βέροια, Ἀθῆναι, Κιλικία. Timothy keeps the form already entered. Identifications extended: Παῦλος, Πέτρος, Ἰάκωβος, Ἰωάννης, Ἰούδας, Τιμόθεος, Ἀντιόχεια.

## 2026-12-29 — n407–n409 (Book 2, chapter 20, sentences 000–060)

- Chapter 20 opens at 805C on n407, below the last lines of Lang's Latin of chapter 19, fills the Greek column of n408, and ends at 809A on n409, above the last lines of Lang's Latin and the heading of chapter 21. The contents list gave 805–810; the row is corrected to the Greek columns. Margin letters: on n407, C at the heading, D between «ἅπαντας ἔνδον εἶναι εἰπών» and «Καὶ φωτὸς διαρπάσας» and taken with the second line; on n408, A at the first line, B between «δικαστικῶν θρόνων» and «Ὧν ἐν μέσῳ», C between «πάντων ὁρώντων» and «Καὶ τισὶ μὲν», D between «κατὰ τὴν ἑσπέραν» and «εἰς βαθὺ γῆρας», all taken with the second line; on n409, A at the first line, B at the foot of the chapter. The Greek columns run 805, 808, 809.
- There is no page draft of these plates. The Greek was read on enlarged images of the plates and compared with the Open Greek and Latin OCR of the three pages and the Cornell copy (coo.31924054870500, pages 410–412).
- Misprints of the plates kept in the text, with a note: Θυός for Θεός (006), σοῖς for τοῖς (020), γένεε for γένει (023), ἐντοχόντα for ἐντυχόντα (042), ἀγρελικῶν for ἀγγελικῶν (054), ἀθεοώρητοι for ἀθεώρητοι (059). The Cornell copy has none of them.
- The attested form or point is given where a letter or mark is lost, doubled or wrongly set, with a note: Κἀντεῦθεν (003), the period after ἐπιέζοντο (004), στρατηγῶν (014), ἤγγελλε and its raised point, printed as ἤγγελλει (024), παραθέσθαι (042), συνεγράψατο (043), συντάττει (044), συντέτακται without a stop and the numeral ιεʹ (046), τελευταία (049), νοητῶν, a second τε, and the period after αἰσθητῶν (058).
- εἰρκτῆς (014) is kept with the smooth breathing of the plate, under εἱρκτή.
- Sources: 001–037 go through Acts 16:14–17:34 in brief. No source was found for Dionysius and his writings (038–060).
- Scripture: no clause agrees word for word with Acts, and all is translated literally, with references.
- 025 is marked probable: νεώ is taken with τούτου, the God of the temple; the alternative is to join it with δεισιδαιμονίαν, as in Lang. 028 is marked probable: τῶν ἀγαθῶν as good men, as in Lang; the alternative is the neuter.
- Renderings: the titles of the books of Dionysius are translated literally; κεφάλαιον 'chapter' of a book, 'head' of a law (chapter 17); στρατηγός 'magistrate' of the colony of Philippi (014), 'general' elsewhere; δαιμόνιον 'divinity' in the words of the philosophers (021); γένος 'birth' (023), 'race' elsewhere; ἀθεώρητος 'unseen' (059), 'without design' elsewhere; ἐπίγνωσις 'full knowledge', apart from γνῶσις and ἐπιστήμη; ἱεροκῆρυξ 'sacred herald'; θεοσοφία 'divine wisdom'.
- Names: ten are entered: Διονύσιος (Dionysius the Areopagite, in the form of the King James Version, beside Dionysios of Alexandria), Ἀρεοπαγίτης, Θυάτειρα, Πύθων, Ἀμφίπολις, Ἰάσων, Ἐπίκουρος, Στοά, Ἄρειος (in Ἄρειος πάγος, Areopagus, beside Arius), Ἱερόθεος. Identifications extended: Παῦλος, Ἰωάννης, Ἀπολλωνία.
