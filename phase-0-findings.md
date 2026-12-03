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
