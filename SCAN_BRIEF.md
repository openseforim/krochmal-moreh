# Brief: compare the typed Hebrew of one part with the scan of the print

You proofread the Hebrew of Naḥman Krochmal, *Moreh Nevukhei ha-Zeman* (typed by Project Ben-Yehuda from the third
edition, Warsaw 1894) against page images of that print. This is done **before** the part is translated, so that the
translator reads corrected Hebrew.

You write **one file**, the report `data/scan/part-NN.tsv` (or `part-NN-a.tsv`, `-b` when a part is shared between
agents). You do not edit the Hebrew, you do not run git, you do not run the build. A script applies your report
(`scripts/scan_apply.py`); it stops when a line of the report does not match the text, so be exact.

## What you read

- The rows: `py -3.13 -I scripts/build_site.py --show N` (numbered, as the build reads them). For the exact letters
  of a row read `data/he/part-NN.he.txt` (rows are separated by a blank line; `# ` heading, `> ` motto, `+ ` a row
  that goes on with the paragraph before it, `[^N]` a note of the edition, `**bold**`). The notes of the edition, if
  the part has them, are in `data/he/part-NN.fn.he.txt`: compare them too and report on them in comment lines.
- The page images, already cut into strips: `..\openseforim-scans\scans\krochmal-moreh-nevukhe-ha-zeman\strips\`,
  `PA<n>_1.png` … `PA<n>_5.png` = printed page n from the top down (each strip repeats a little of its neighbours).
  The whole page is `..\google-VK665EXNdUwC\PA<n>.png`. Read the strips with the Read tool, at most 6 images in one
  call. Do not cut your own strips; for a closer look at one word, crop into your own scratch folder under a name
  of your own (`<scratchpad>\scan-part-NN\`). No OCR tool: read the images yourself.
- Where the part starts: the last line of `data/he/pages.tsv` gives the last page that is mapped; your part starts on
  that page or the next. A gate's heading is often in the middle of a page.

## What you compare

Word by word, every row. Letters often confused: ד/ר, ה/ח/ת, ו/ז/י/ן, כ/ב, ס/ם, ע/צ, ג/נ.
Report a different letter, a different word, a missing or added word, a paragraph break that the print does not
have. Do **not** report: punctuation marks, the form of quotation marks or gershayim, spacing, bold. (Report a
punctuation mark only when it changes the sense, as a `doubt`.)

## The report: one finding a line, fields separated by a TAB

```
# comment lines start with #
page	PART	ROW	FIRST 4–5 WORDS OF THE PAGE, as typed in the row	PRINTED PAGE	note
fix	PART	ROW	TYPED WORDS	PRINT WORDS	note
join	PART	ROW			note
doubt	PART	ROW	TYPED WORDS	WHAT THE PRINT HAS	note
```

- `page`: every printed page that begins inside your rows. Copy the first words from the typed row (they are looked
  for without points and punctuation). Do not give the page on which the part begins when it began in the part
  before; say it in a comment (`# part 10 begins in the middle of p. 30`).
- `fix`: only when you are **sure** of the print's reading and the typed text is wrong. TYPED WORDS = the wrong
  word with one or two words around it, copied exactly from the file, so that the words are found exactly one time
  in the row; PRINT WORDS = the same words with the correction. A plain printer's error that the typed text has
  put right is not a fix: leave it, and name it in a comment.
- `join`: a row that is typed as a new paragraph (no `+ `), where the print runs on in the same paragraph.
- `doubt`: a place that is hard to read, a difference you are not sure of, or a word that the print has as typed
  but that looks wrong. It is not applied; a person looks at the image.
- At the end, comment lines: which pages you read, which rows or pages you could not read well, and the count of
  each kind of line.

Check before you stop: `py -3.13 -I scripts/scan_apply.py data/scan/part-NN.tsv` (a dry run; it writes nothing).
It must end with no fault. Then report back shortly: pages read, counts, and the doubts that matter.
