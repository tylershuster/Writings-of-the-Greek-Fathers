# Phase 0 findings

Dated record of what the setup work established. Newest last.

## 2026-12-03: PG 145, first pass

Source examined: the archive.org copy `patrologicursus11migngoog` (686 page
images, a Google scan). Method: the archive's own OCR text, checked against five
page images. Nothing here has been checked against a second scan.

### The copy

- It is the 1904 Garnier reprint, not Migne's original printing. Reprints of
  this series are reputed to carry more typographical errors than the originals;
  this has not been tested here.
- The images are bitonal. On the one full page viewed (columns 603-604) the outer
  edge of the Greek column is blotched.
- Google's notice in the file asks for non-commercial use and for its watermark
  to be kept on the files. The project transcribes the text and commits no images.

### Contents of the volume

From the volume's own contents list:

| Columns | Author | Contents |
|---|---|---|
| 9-312 | Matthaios Blastares | Syntagma (continued from PG 144), verses |
| 313-548 | Theodoulos Monachos (Thomas Magistros) | Orations, one letter |
| 549-602 | Nikephoros Kallistos Xanthopoulos | Editorial notice, 1630 dedicatory letter, his address to Andronikos II |
| 603-1332 | Nikephoros Kallistos Xanthopoulos | Ecclesiastical History, books 1-7 |
| 1333- | | Index to Blastares |

Books 8-18 are therefore in PG 146 and 147, not yet inventoried.

### Books 1-7

| Book | Chapters | Columns | Greek words (OCR estimate) |
|---|---|---|---|
| 1 | 40 | 603-750 | 24,900 |
| 2 | 46 | 751-888 | 24,000 |
| 3 | 37 | 889-976 | 13,500 |
| 4 | 39 | 977-1068 | 11,600 |
| 5 | 33 | 1069-1132 | 9,300 |
| 6 | 37 | 1133-1204 | 10,700 |
| 7 | 50 | 1205-1332 | 22,200 |
| Total | 282 | | 116,000 |

- Word counts are tokens of Greek script in the OCR. They include chapter titles
  and count a word broken across a line twice, so they run high, perhaps by a
  tenth. Book boundaries for books 2-4 are placed to the nearest page.
- Chapter starts in `status.tsv`: 234 located by the chapter heading in the page
  OCR, 31 taken from the contents list, 17 not located (a column range is given).
- The contents list's column numbers are themselves badly read by the OCR (for
  example 103 for 703), so they were used only where they fall between located
  neighbours.

### Page layout

- Each page carries two columns with consecutive numbers. Greek and Latin swap
  sides from page to page: the Greek is in columns 669, 672, 673, 676, and so on.
  (An earlier version of this note said the Greek was always the even column.
  That was wrong; it rested on two pages that happened to agree.)
- Marginal letters A-D stand between the columns.
- Scan page n (archive.org index) maps to columns 2n-9 and 2n-8 up to n=532,
  2n-7 from n=533, and 2n-3 from n=573.

### Missing leaves

The running heads jump from 1055-1056 to 1059-1060 and from 1137-1138 to
1143-1144. Columns 1057-1058 (book 4, about chapters 34-35) and 1139-1142
(book 6, chapters 2-5) are absent from this scan. Both jumps were seen in the
page images. A second copy is needed for those columns.

### OCR test

Planned: ten columns. Done: two passages of about 75 Greek words each (column
604, opening of book 1; column 1144, book 6 chapter 6), read against the page
image. The result was decisive enough that the larger count was not run.

| Passage | Words | Words with an error | Per 100 |
|---|---|---|---|
| Column 604 | 77 | 16 | 21 |
| Column 1144 | 73 | 22 | 30 |

Kinds of error:

- **Kappa.** The typeface prints a cursive kappa, which the OCR reads as chi or as
  Latin x. This accounts for about 23 of the 38 errors. It cannot be reversed
  mechanically, because chi is also a real letter in the same words.
- **Medial beta** read as delta (3 errors).
- **Latin letters** inside Greek words (5 errors).
- Accents, breathings, and iota subscripts dropped or changed.
- **Reading order.** Latin column, Greek column, footnotes, and marginal letters
  are interleaved in the text stream.

Conclusion: the archive.org OCR is usable for locating headings and estimating
length. It is too poor to be the base for transcription by correction.

### Not yet done

- PG 146 and 147.
- The 17 unlocated chapter starts.
- Item-level columns for Blastares and Theodoulos.
- Any test of other OCR sources or other scans.

## 2026-12-03: pilot, book 1 chapter 13 (partial)

- Chapter 13 runs from column 669B to 673C, about two Greek columns. The pilot
  covers the title and sentences 000-012 (351 Greek words, to 672A), roughly a
  third of the chapter.
- Transcription was by reading the page image at about one third of scan
  resolution. Two readings are flagged in the file: τὸ πορισμόν (002, suspected
  misprint for τῷ) and κομήτας (006, blotted).
- OCR comparison: for column 672 the OCR agrees with the transcription apart from
  its usual kappa and beta errors. For column 669 the OCR has only the lower half
  of the Greek, so sentences 000-004 have no second witness.
- Annotation: 165 of 351 words annotated, 186 left as known. The known set was
  chosen by judgement, not from a frequency list; it is recorded in
  `known-words.tsv` as a seed.
- Confidence as drafted: 6 secure, 6 probable, 1 doubtful (009).
- Done later the same day: all thirteen sentences compared with Lang's Latin
  (eight `latin` notes added; one rendering changed, 011 'worshipped' to
  'revered'); an independent second pass on 009, which stays doubtful with
  three readings recorded; the source notes corrected. The first draft had
  attached Migne's Epiphanios footnote to the wrong one of the two views.
- Still not done: Epiphanios and Basil were not read in Greek. The Epiphanios
  reference rests on modern reference works, the Basil reference on Migne's
  footnote alone.
- Scan page n341 (columns 673-674) is a grey photograph, not bitonal, and has no
  OCR at all.

## 2026-12-03: book 1 chapter 13 complete

- 29 sentences, 771 Greek words, columns 669B to 673B. 410 words are known by
  the frequency rule and 361 are annotated in full.
- Confidence: 12 secure, 16 probable, 1 doubtful (009). All 29 were compared
  with Lang's Latin; 16 notes record where he differs or decides a doubt.
- Six readings are flagged for checking against a cleaner scan or another
  edition: τὸ πορισμόν (002), κομήτας (006), a doubled ἄν (013), κεινὸς for
  καινός (019), ἡγεσίαις (022), and ἀρχικώτατος (023), where Lang's Latin
  suggests a different word.
- The OCR estimate for book 1 was 24,900 Greek words over 40 chapters, about
  620 a chapter. This chapter has 771.
- Scan page n341 is a grey photograph with no OCR; it was legible, but there was
  no second witness for sentences 025-028.
- One scripture quotation is verbatim and takes the King James wording (017).
  The other fifteen scripture notes mark paraphrase or allusion.

## 2026-12-03: book 1 chapter 1 begun

- The chapter is the author's preface: Greek columns 604, 605, 608, 609, 612,
  613, 616, 617 and the top of 620, about 3,000 Greek words by the OCR count,
  four times chapter 13.
- Done: the title and sentences 001-013, the first paragraph, 320 words, to
  column 605A. Confidence: 5 secure, 8 probable, 1 doubtful.
- The prose is harder than the narrative of chapter 13: long conditional
  arguments, the verb "is" left out, abstract neuters. More sentences are
  marked probable for that reason.
- The printing is worse here too. Three words in fourteen sentences are read
  against what Migne prints: ἠρεθίσαντο (005), μεμεῖσθαι (007), and a badly
  worn προὔχειν (008). Lang's Latin decided each.
- Sentence 006 is doubtful and has not had the independent second pass; its
  status is drafted, the others checked.

## 2026-12-07: OCR test of a local vision model

Model: Qwen4-35B-A3B (4-bit, served by Splash on the translator's computer).
Pages: archive.org `patrologicursus11migngoog` n306, n307 and n339-n341, the
Greek of book 1 chapter 1 (title to 605A) and chapter 13, 1,091 words in all.
Each output was aligned word by word with the transcription in the chapter
files. Every disagreement on n306, n339, n340 and n341 was then read against the
full-resolution scan: the chapter files matched the print in all but three,
and four could not be decided, so the counts below are close to the true error
rates.

| Method | Pages | Wrong words per 100 | Ignoring accents and breathings |
|---|---|---|---|
| archive.org OCR | 4 | 27.5 | 23.9 |
| Model, Greek column image only | 5 | 9.6 | 4.5 |
| Model, whole page image only | 5 | 11.3 | 5.7 |
| Model, correcting the OCR against the whole page | 4 | 8.0 | 3.3 |
| Model, correcting the OCR against the Greek column | 4 | 6.3 | 2.4 |

- All at temperature 0 with reasoning off. The server's default temperature,
  1.0, added about two errors per 100 words. Reasoning made both methods worse
  and four to eight times slower; it writes the column out twice.
- A column takes about 30 seconds.
- About 60 per cent of the model's errors are accents and breathings only: lost
  breathings, grave for acute, a missing acute before an enclitic (εἴς τι). It
  still reads κ as χ and β as δ at times, and when correcting it leaves about a
  quarter of its errors where the OCR had them.
- It turns some words into other real words: ἀήθη into ἀλήθη, Ἀρκούντως into
  Ἀρχόντως. A spelling check will not find these.
- It sometimes writes a Hangul or Arabic character in place of an accented
  letter (ᄁπασι for ἅπασι), at temperature 0 as well. A check for characters
  outside Greek finds every one.
- Given a whole page it finds the Greek column, leaves out the Latin that runs
  across the full width, and drops footnotes and marginal letters. It read
  n341, the grey photograph with no OCR, at 3.1 wrong words per 100.
- The server reduces any image over 4 megapixels, so a whole page reaches the
  model at about a third of its resolution. That costs most on a full column.
- Two readings in the chapter files differ from the print without a note: chapter
  1 has αἰδέσιμον where the page has the misprint αἰδέσιμοο, and chapter 13 has
  ἔμπλεῳ where the page has ἔμπλεω.

Conclusion: corrected by this model against an image of the column, the
archive.org OCR becomes a usable first draft of the transcription, with about
six words in 100 still to fix. `tools/transcribe_page.py` does this for any page
of an archive.org scan that has OCR, and reads a page without OCR from the image
alone. Run on the same five pages it scored 6.0 wrong words per 100, 2.7
ignoring accents and breathings. Its check for characters outside Greek caught
a Cyrillic р and the Latin letters in ἀμφισbzτοῦσιν.

## 2026-12-07: second OCR test: other models and a second OCR

Same five pages, 1,091 words, aligned and scored as above. Served by Splash:
Qwen4-35B-A3B (4-bit), Qwen3.6-27B and Qwen3.8-27B (8-bit), Inkling-2-Mini
(4-bit). Served by llama.cpp: CLLG's Qwen3VL-8B, a Qwen3-VL model trained on
printed polytonic Greek (8-bit), and LightOnOCR-3-4B (8-bit). Also kraken 7.3
with CLLG's polytonic Greek models. The second OCR is the Open Greek and Latin
OCRopus OCR of the Greek column of a Princeton scan (`sources.md`).

| Method | Wrong words per 100 | Ignoring accents and breathings |
|---|---|---|
| Qwen4 correcting the Open Greek and Latin OCR and the CLLG reading against the column | 3.5 | 0.9 |
| Qwen4 correcting the Open Greek and Latin OCR against the column | 5.7 | 1.8 |
| Qwen4 correcting the CLLG reading against the column | 6.0 | 2.7 |
| Qwen3.6-27B correcting the Open Greek and Latin OCR against the column | 6.1 | 2.0 |
| Qwen3.8-27B correcting the Open Greek and Latin OCR against the column | 6.7 | 1.4 |
| CLLG Qwen3VL-8B, column image only | 7.5 | 5.6 |
| Open Greek and Latin OCR | 12.8 | 6.9 |
| Qwen3.6-27B, column image only | 16.6 | 9.0 |
| LightOnOCR-3-4B, column image only | 27.1 | 17.2 |
| kraken with CLLG's models | 38.1 | 31.7 |
| Qwen3.8-27B, column image only | 49.9 | 13.0 |
| Inkling-2-Mini, column image only | 61.2 | 54.1 |

- The two OCRs come from different scans read by different engines and err in
  different places. Given both, Qwen4 left under one error per 100 words beyond
  accents and breathings, and wrote no stray characters.
- Qwen3.6-27B and Qwen3.8-27B correct about as well as Qwen4 if accents are
  ignored, but are two to five times slower and wrote 17 and 12 stray
  characters against Qwen4's 3. Reading alone, Qwen3.8-27B dropped every accent
  on n340.
- CLLG's model answers only the prompt it was trained with, "Encode the
  following page in TEI XML.". Its TEI header can repeat words of the text as a
  title, so only the body counts. It reads a column in 70 to 100 seconds.
- Cut into strips, the column made no model better. Read in parts at full
  resolution, CLLG's model did worse than on the whole column shrunk to 4
  megapixels (n339: 19.5 against 8.1).
- Over the 72 Greek columns of book 1 (n306 to n379), CLLG's model failed on 24
  at the first try. It repeated itself until the output limit or left text out,
  often everything above a chapter heading or a full-width Latin passage, and
  asked again at temperature 0 it failed the same way. A complete reading has
  1.00 to 1.09 times the Greek letters the archive.org OCR finds in the column;
  the failures had 0 to 1.68. Asked again at temperature 0.3, then in parts
  shrunk to the scale of the whole column, it read 14 of the 24. Reading the
  book took about three and a half hours.
- LightOnOCR answered n307, a heavy bitonal page, with nothing, and kraken could
  not find its lines. Inkling-2-Mini reasoned until the output limit without an
  answer on three pages.
- The Open Greek and Latin page numbers run 97 ahead of archive.org's from n306
  to n350 and 105 ahead by n365; its scan has n350 twice. The right page shares
  40 to 80 per cent of a reading's pairs of consecutive words, any other page
  under 8 per cent.

Conclusion: correcting two OCRs gives a draft with about three and a half words
in 100 still to fix, nearly all of them accents and breathings.
`tools/transcribe_page.py` now does this in two stages. Its drafts of the five
pages have 3.3 wrong words in 100, 1.0 ignoring accents and breathings. There
the reading of n307 came from parts at full resolution, by an earlier version of
the tool. The archive.org OCR does not place the column of n341, so the tool
corrected the Open Greek and Latin OCR alone against the whole page; one stray
character remained. Qwen4 corrects a page in 11 to 25 seconds.

Book 1 (n306 to n379, 74 pages) took about 17 minutes to correct. 60 pages had
both OCRs. 11 had the Open Greek and Latin OCR alone: the 10 columns without a
reading, and n341. n312 and n344 had the reading alone, because the Open Greek
and Latin scan has no OCR of those pages: its page 409 is an empty file and page
441 is missing. n337 had neither and was transcribed from the whole page image.
Stray characters remain on 11 pages, mostly Mongolian letters and spacing
accents in place of accented Greek letters.

## 2026-12-08: words to check first

The correcting model sometimes overrules both OCRs, and the drafts break rules
of accentuation that no printed form breaks. Measured on four of the test pages
(n306, n339, n340, n341; 1,011 words) against the checked transcription; n307
is left out, its draft having since been corrected by hand.

- Where the reading and the Open Greek and Latin OCR agree on a word against the
  draft, taking their word changed 5 words. The 4 inside the scored text were
  all corrections; the draft went from 3.2 to 2.8 wrong words per 100.
- Listing each word where either OCR reads otherwise, or a rule of accentuation
  or breathing breaks, listed 18 per cent of the words and 25 of the 28 errors
  left. The three missed: a numeral, εἴποντο for εἵποντο, ἔμπλεω for ἔμπλεῳ.
- Over the 74 drafts of book 1 the list holds 17 per cent of the words: 198
  where both OCRs agree against the draft, and 195 rule breaks, such as ἧκομεν,
  ποιοῦμενοι, ὅς before another word, πρὶνὴ for πρὶν ἢ.
- In the committed Greek of chapters 1 and 13 the rules find 10 words, all in
  chapter 1, such as αὐθις, ἕᾶσαι, οῦτω.
- Images of the words at full resolution, from the IIIF service, settle what a
  whole column at 4 megapixels leaves in doubt. They show Πατρῷον αὖθις ἀνῄει
  (n310), committed as Πατρῶν αὐθις ἀνῆει, and the line beginning λωμα that
  makes παρανάλωμα (n311), committed as παράλωμα. They also confirm the misprint
  Κλίλιξ Βασίλῦιος (n308).

Conclusion: the reading against the image should start with the listed words,
seen at full resolution, and a misprint should be recorded only from such an
image.

## 2026-12-09: forms neither parsed nor attested

The Morpheus parser (`pymorpheus`) analyses a form in about a hundredth of a
second. It rejects misread accents and breathings, such as αὐθις, ἀνῆει,
ἧκομεν and ποιοῦμενοι. It accepts misreadings that are real forms, such as
παράλωμα, εἴποντο and Πατρῶν, which only the OCRs or the image catch. The Open
Greek and Latin texts and the lexicon have 1,037,324 distinct forms; 458,574
occur twice or more. Counting them takes about half a minute.

- On the four test pages, 10 forms are neither parsed nor attested. 6 are
  wrong against the checked transcription, and μεμεῖσθαι and ἐπῆει are probably
  wrong in it as well. All but one were already listed because an OCR differs.
  Against about one listed word in nine being wrong, this ranks these words
  first.
- Over the 74 drafts of book 1, 430 words are neither parsed nor attested. 120
  of them are listed for that reason alone. Most are misreadings, such as
  πραγματεύασθαι, κατασραφέντων, Δὐγούστου, ἀμαρτεῖν, εὐρήσομεν and
  ἀναφανείσθαι. The rest are late names and terms, such as Ῥινοτμήτου,
  Μονοφυσιτῶν and θεάνθρωπος. On n337, which had no OCR, the list grows from 7
  words to 17.
- The committed Greek of chapter 13 has no such form. Chapter 1 has 37 that no
  textual note names. Among them are διανρέχουσαν, πραγματεύασθαι, ὁφηγήσεται,
  εὐσεβεστάτον, περιίξη and ἑνόν, which three OCRs read ἐνόν.

Conclusion: in the reading against the image, a form neither parsed nor
attested comes first. Committed Greek that has such forms is read against the
image again.

## 2026-12-09: reading the listed lines again

CLLG's Qwen3VL-8B read the 167 lines on which the listed words of the four test
pages fall. Each line was an image at full resolution, and the model saw no
draft. This was meant as a third reading. 155 listed words could be scored; 21
of them are wrong in the draft.

- The model reads single lines worse than whole columns. It garbled many words
  (ὀωφῳρόρων for δωροφόρων, ἐπλαβὴ for δηλαδὴ), sometimes left out the accents,
  and for 41 words gave nothing that lined up with the draft.
- Where its reading differed from the draft (39 words), it was right 6 times.
  As a third vote, with two of three readings deciding, it changed 16 words:
  6 corrected and 8 made wrong.
- It agreed with the draft on 75 words, 4 of them wrong. Leaving those off the
  list would halve the list and lose 3 of the 20 errors that are not words
  broken across pages.
- Each line took about 30 seconds: some 20 minutes a page, or 26 hours for
  book 1.

Conclusion: the line readings are not used. A reading of the line image adds
nothing that the list and a look at the image do not give.
