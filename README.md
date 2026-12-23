# Naḥman Krochmal, *Moreh Nevukhei ha-Zeman*: Hebrew and English

Naḥman Krochmal (1785–1840) of Żółkiew left *Moreh Nevukhei ha-Zeman*, "A Guide for the Perplexed of the Time",
unfinished at his death; Leopold Zunz published it in Lemberg in 1851. It is the founding work of modern Jewish
historical thought: a philosophy of Jewish history in the language of German idealism, and the first critical chapters
on the Second Temple period, the Oral Law, the aggadah and the sects. No English translation has been published. This
repository holds the Hebrew text, an English translation paragraph by paragraph, and the scripts that build the reader.

<!-- top block: made by openseforim-kit/scripts/readme_top_block.py; edit work.json, not these lines -->
**[Read it at openseforim.org/krochmal-moreh](https://openseforim.org/krochmal-moreh/)**

- **Status:** Pilot · the author's preface and Gates 1–4
- **Cite:** Naḥman Krochmal, *Moreh Nevukhei ha-Zeman*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim, <https://openseforim.org/krochmal-moreh/>.
- **Found a mistake?** [Open an issue](https://github.com/openseforim/krochmal-moreh/issues) on this repository.
<!-- end of top block -->

## Status

| Part | Contents | Hebrew words | Status |
|---|---|---|---|
| 1 | Title page and the publisher's preface (Warsaw 1894) | 3,431 | Hebrew only |
| 2–6 | The author's preface; Gates 1–4 (the general introduction) | 4,537 | 17-Dec-2026, pilot: translated; terminology in `BRIEF.md`. Hebrew checked against the Warsaw 1894 scan (pp. XXXV–XXXVI, 1–10): 11 typing faults corrected; 7 uncertain readings marked ⚠, of which 6 are words that the print has as typed; page starts in `data/he/pages.tsv` |
| 7–9 | Gates 5–7 (intention and purpose; the spiritual sign; the nations and their gods) | 9,420 | 17-Dec-2026: translated, with sentence pairs (367 pairs). Hebrew checked against the Warsaw 1894 scan (pp. 10–30): 24 typing faults corrected, two false paragraph breaks in Gate 6 joined; 18 uncertain renderings marked ⚠ |
| 10–11 | Gates 8–9 (the eternal people and its ages; the first two cycles of its history) | 8,956 | 17-Dec-2026: Hebrew checked against the Warsaw 1894 scan first (pp. 30–48; reports in `data/scan/`): 21 typing faults corrected, one stray full stop and one separator row that the print does not have removed; then translated, with sentence pairs |
| 12–15 | Gate 10 (the Second Temple period, from Alexander to the Mishnah) | 23,911 | 17-Dec-2026: Hebrew checked against the Warsaw 1894 scan first (pp. 49–98; eleven reports in `data/scan/`): 72 typing faults corrected, two stray full stops removed, one false paragraph break joined, one word of a note of the edition corrected; then translated, with sentence pairs |
| 16–19 | Gate 11 (fourteen notes on the late books of the Bible) | 24,060 | 17-Dec-2026: Hebrew checked against the Warsaw 1894 scan first (pp. 99–151; eleven reports in `data/scan/`, whose row numbers for part 16 are one lower than the file's since the motto row was added): 66 typing faults corrected, the gate's subtitle and motto added from the print, three false paragraph breaks joined, one word of a note of the edition corrected; then translated, with sentence pairs |
| 20–22 | Gate 12 (Philo and the Alexandrians) | 9,690 | 17-Dec-2026: Hebrew checked against the Warsaw 1894 scan first (pp. 151–172; five reports in `data/scan/`): 22 typing faults corrected, one false paragraph break joined, the first line of the heading of part 22 added from the print, and "(הגנוסטיקים)" taken out of part 22 (a reader's pen note in the scanned copy, not print); then translated, with sentence pairs |
| 23–26 | Gate 13 (the Oral Law, halakhah) | 21,654 | 18-Dec-2026: Hebrew checked against the Warsaw 1894 scan first (pp. 172–222; ten reports in `data/scan/`): 65 typing faults corrected in the text and 9 in the notes of the edition, one stray full stop taken out; then translated, with sentence pairs (783 pairs). In the notes of the edition, which are in Rashi type, a צ can be read as ל: two such readings of the check were not taken (צ"ח in note 20, תרניצין in note 14) |
| 27–28 | Gate 14 (the aggadah) | 8,312 | 18-Dec-2026: Hebrew checked against the Warsaw 1894 scan first (pp. 222–240; four reports in `data/scan/`): 20 typing faults corrected in the text and one in the notes of the edition, one false paragraph break joined (part 28) and one paragraph break of the print put in (part 27, row 21 of the reports is rows 21–22 of the file); then translated, with sentence pairs (376 pairs) |
| 29–30 | Gates 15–16 | 9,225 | 23-Dec-2026: translated; Hebrew checked against the Warsaw 1894 scan (pp. 240–266; four reports in `data/scan/`): 41 typing faults corrected in the text and 20 in the notes of the edition. No sentence pairs yet |
| 31–39 | Gate 17 (Ibn Ezra), and the excerpts from Ibn Ezra | 49,806 | 23-Dec-2026: translated; Hebrew checked against the Warsaw 1894 scan (pp. 266–370; reports in `data/scan/`): 162 typing faults corrected. No sentence pairs yet |
| 40–41 | Notes to various essays; letters | 10,823 | 23-Dec-2026: translated; Hebrew checked against the Warsaw 1894 scan (pp. 370–392; four reports): 51 typing faults corrected, one of them a printed line that was missing (part 40, row 12). No sentence pairs yet |

Total about 183,500 Hebrew words, and 37 notes of the edition (about 7,800 words).

## Sources

- **Base text:** the third edition, Warsaw: Alapin, 1894 (corrected by E. I. Shapira and I. Alapin), as typed by
  [Project Ben-Yehuda, work 47208](https://benyehuda.org/read/47208) (public domain). The HTML of its public-domain
  dump is `data/source/m47208.html`
  ([projectbenyehuda/public_domain_dump](https://github.com/projectbenyehuda/public_domain_dump), `html/p1220/m47208.html`,
  fetched 17-Dec-2026). Sefaria's text (*Moreh Nevukhei HaZeman*) is taken from it.
- **Scans, for the check still to be done:** Warsaw 1894 at Daat (three PDFs, 1-bit), Google Books
  (`VK665EXNdUwC`) and HathiTrust (record 100319247); Lemberg 1851 at archive.org (`morenevukhehaze00zunzgoog`). The
  research is in the candidate file
  [krochmal-moreh-nevukhe-ha-zeman.md](https://github.com/openseforim/candidates/blob/main/candidates/krochmal-moreh-nevukhe-ha-zeman.md).
- **Maimonides against Galen (Gate 5):** Krochmal quotes the end of treatise 25 of *Pirkei Moshe* (the *Medical
  Aphorisms*) in the medieval Hebrew translation of Nathan ha-Me'ati, from the print of his time (Lemberg;
  the title page says 1804, the bibliographers date it about 1834), and corrects it as he goes: his text is not
  the text of any edition. Not on Sefaria. A free scan of the second print, Vilna 1888 (which says on its title page that the book was
  printed only once before), is at [HebrewBooks 46982](https://www.hebrewbooks.org/46982): the passage begins on
  leaf 58a (p. 109 of the print; scan page 116), in Rashi type. Its first columns were read
  against Krochmal's quotation on 17-Dec-2026: the same translation, nearly word for word; it has הד' where
  Warsaw 1894 has הה' (row 22), and "אברהם אבינו", as the print of Krochmal has. Modern editions (in copyright): S. Muntner, Jerusalem 1959 (Hebrew);
  G. Bos, *Medical Aphorisms: Treatises 22–25*, Provo 2017 (Arabic and English), and Leiden 2020 (Nathan's Hebrew).
  The quotation was not compared with the modern editions.
  An outside reviewer (GPT, 18-Dec-2026) reports that in the numbering of Bos the quotation is aphorisms 25.62–66
  (Bos 2017, p. 250 n. 200; not read by us). The passage of Galen that Maimonides answers there, on the eyebrows
  and eyelids with the comparison of Moses and Epicurus, is *De usu partium* 11.14 (Kühn III 905–907; read in the
  Latin on 18-Dec-2026).
- **Translations that exist:** German by A. Lehnardt (Hamburg: Meiner, 2012, in copyright). English: none
  published; one by Elias Sacks and Lawrence Kaplan is under contract with Yale University Press
  ([University of Colorado, 5 Feb 2025](https://www.colorado.edu/jewishstudies/2025/02/05/elias-sacks-produce-first-english-translation-hebrew-philosophical-classic), no date given).

## Method

- **Hebrew:** `scripts/split_source.py` (run once, 17-Dec-2026) made `data/he/part-NN.he.txt` from the Ben-Yehuda
  HTML: one row per paragraph; a paragraph of more than 300 words is cut at the end of a sentence into rows of about
  180 words (`+ ` rows); the motto under a gate's title is one row (`> `); the short "סימן" lines of Gate 11 are
  headings. Since then `data/he/` is the text: corrections go there, not into the script. Hand changes so far: in
  part 4 the paragraph break after "ומוחשת" (Gate 2, section A) is joined (a page break in Ben-Yehuda); in part 2 the
  verse "פתחו שערים" is the motto before Gate 1.
- **Scan check:** parts 2–6 were compared word by word with the Google Books scan of Warsaw 1894
  (`VK665EXNdUwC`, greyscale page images, 1,600 px wide) on 17-Dec-2026, by reading the page images; no OCR was
  used. Typing faults were corrected in `data/he/`; the spelling, abbreviations and punctuation of the print
  stay. `data/he/pages.tsv` has the row and the first words of each printed page; from it the build puts a page mark
  (`p. 4`) into the Hebrew where the page starts. The mark links to the page at Google Books and gives the site's
  Scan panel its image, `docs/scans/<scan page>.jpg` (made by `scripts/scan_images.py` from the saved page
  images, 1,200 px wide; committed, because CI does not have the scans). For a new part: add its rows to
  `pages.tsv`, run `scan_images.py`, add the part to `SCAN_CHECKED` in `scripts/config.py`.
  In part 1 only one word of the half-title was corrected (ונבון).
- **Order of work for a new part (since 17-Dec-2026):** the scan check comes first, the translation after it.
  All page images of the scan are on disk (PR1–36, PA1–392; fetched with `tools/google_books_fetch.js` of the
  workspace) and are cut into five strips a page (`scripts/scan_strips.py`). An agent compares the rows with the
  strips by `SCAN_BRIEF.md` and writes a report, `data/scan/part-NN.tsv` (lines `fix`, `page`, `join`, `doubt`);
  `py -3.13 -I scripts/scan_apply.py data/scan/part-NN.tsv --apply` checks every line against the text, corrects
  the Hebrew and writes `pages.tsv`. Then the part is translated by `BRIEF.md`. For parts 7–9 the two steps ran
  at the same time, and the corrections were applied by hand.
- **After a push that changes the status label:** run the site build in the site clone (`py -3.13 build.py` in `openseforim-site`; it reads `docs/work.json` of each reader clone that is clean) and commit this reader's entry there (`works.json`, `index.html`, `sitemap.xml`), or the home page keeps the old label (it showed "Gates 1–4 of 17" until 18-Dec-2026).
- **Not yet done:** the translation of part 1 (the publisher's preface) and its check against the scan; sentence pairs for parts 29–41; a comparison of the
  doubtful words with the first edition (Lemberg 1851).
- **Sentence view:** parts 2–9 have sentence pairs (292 pairs in parts 2–6, 367 in parts 7–9), for the Display option
  "Sentences" of the site. `data/seg/part-NN.anchors.txt` is the source: for each pair, the first words of its
  Hebrew and of its English. The pair starts were written by hand (17-Dec-2026); a pair is a sentence or, in
  Krochmal's long periods, a clause. `py -3.13 -I scripts/seg_align.py apply N` writes `data/seg/part-NN.seg.json`,
  which the build reads. A row whose text changed after that is shown as one paragraph until `apply` is run again.
- **English:** close to the Hebrew, one block per Hebrew row; fixed terms and rules in `BRIEF.md`. The translation
  is by Claude (Anthropic), directed and reviewed by Ezra Brand.

## Files

- `data/he/part-NN.he.txt`: the Hebrew rows (`# ` heading, `> ` motto, `+ ` continuation, `[^N]` a note of the
  edition, `**bold**`); `part-NN.fn.he.txt`: the notes of the edition in the part.
- `data/en/part-NN.en.txt`, `part-NN.fn.en.txt`, `part-NN.notes.json`: English rows, notes, uncertain renderings.
- `scripts/config.py`: the parts (fixed numbers for the whole book) and the work's settings; `scripts/build_site.py`
  builds `docs/` (`--show N`, `--check N` for one part); `BRIEF.md`: the brief for translating a part.

## Licence

Text and translation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The Hebrew original is in the
public domain.

## For developers

The pages are built by GitHub Actions on every push and once a day (`.github/workflows/build.yml`, with the shared
build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html` and `docs/work.json` are not
committed. To preview locally: `py -3.13 scripts/build_site.py` (needs the kit:
`py -3.13 -m pip install -e ../openseforim-kit`).
