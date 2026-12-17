# Brief: translate one part of Krochmal, *Moreh Nevukhei ha-Zeman*

You work on the Open Seforim reader of Naḥman Krochmal (1785–1840), *Moreh Nevukhei ha-Zeman* ("A Guide for the
Perplexed of the Time", ed. L. Zunz, Lemberg 1851; our text is the corrected third edition, Warsaw 1894, as typed by
Project Ben-Yehuda). The book is a philosophy of Jewish history in the language of German idealism (Kant, Schelling,
Hegel), with long historical chapters on the Second Temple period, the Oral Law, the aggadah, the sects, and a gate on
Ibn Ezra. The pilot (parts 2–6: the author's preface and Gates 1–4) sets the style: read `data/en/part-03.en.txt`
and `data/en/part-04.en.txt` beside `data/he/part-03.he.txt` and `part-04.he.txt` before you start.

Many agents may work in parallel on other parts: write only the files of your own part. Do not run git and do not
run the full build.

## Commands

- `python3 -I scripts/build_site.py --show N`: the Hebrew rows of part N, numbered, as the build reads them.
- `python3 -I scripts/build_site.py --check N`: counts, note calls, ⚠ notes, years without a bracket; writes only
  `docs/part-NN.html`. Run it until it says "all well".

## Output: three files

1. `data/en/part-NN.en.txt`: **one English block for each Hebrew row**, in order, a blank line between blocks.
   - A heading row (`# ` in the Hebrew) → a block that starts with `# `. A motto row (`> `) → a block that starts with
     `> `. A continuation row (`+ `) → a block that starts with `+ ` (it goes on with the sentence or paragraph of the
     block before; a Hebrew row may end in the middle of a sentence, and the English block may too).
   - The section letters in bold (`**א**`, `**ב**`) → `**A**`, `**B**` …; other bold words (Krochmal's catchwords) →
     `**…**` in the English too.
2. `data/en/part-NN.notes.json`: the ⚠ notes, `{"ROW:n": {"he": "<the Hebrew words>", "note": "<why; your reading>"}}`,
   ROW the row number from `--show`, n counted from 1 in each row.
3. `data/en/part-NN.fn.en.txt` (only if the part has notes of the edition, `[^N]` in the Hebrew): one block `N) text`
   for each block of `data/he/part-NN.fn.he.txt`, in order. Keep the call `[^N]` at the same place in the English row.

## The English

- Close to the Hebrew, plain and readable, in Krochmal's voice (first person plural where he uses it). Nothing left
  out, nothing summarized, no hedging words. Long sentences may be cut into several English sentences.
- **Krochmal's own parentheses and square brackets** become parentheses in the English. Square brackets in the
  English are only for the translator: Bible and rabbinic references (`[Prov 2:1]`, `[cf. Judg 5:2]`,
  `[Sotah 22b]`), and a word added for sense. Give a reference only when you are sure of it; "cf." for an allusion.
- **The German, Latin and Greek words** that Krochmal gives in Hebrew letters: write them in their own spelling, in
  italics, in parentheses where he has them: `(שווער־מערייא)` → `(*Schwärmerei*)`, `[פארשטעללונגען]` →
  `(*Vorstellungen*)`. If the word is unclear, ⚠.
- **References as Krochmal gives them** stay in his order, in English form, tractate names as Sefaria spells them:
  `יומא דף ע"ב ע"ב` → `Yoma 72b`; `ירושלמי חגיגה פ"ב ה"א` → `Yerushalmi Chagigah 2:1`; `ויקרא רבה פ' כ"ה` →
  `Leviticus Rabbah 25`. Do not correct them; if one looks wrong, keep it and add ⚠.
- **Book titles** in italics: the *Guide*, *Eight Chapters*, *Kerem Ḥemed*, *Antiquities*. Tractates and biblical
  books are not in italics. Transliterated Hebrew words that Krochmal discusses are in italics.
- **Abbreviations** expanded in the English (ד"מ → for example, עאכ"ו → how much more, ית"ש → blessed be His name).
  The Hebrew of your part was compared with the scan of the print before you got it (`SCAN_BRIEF.md`), so a
  word that looks wrong is most often what the print has: translate your reading and give it ⚠ with the reason. Do
  not write "to be checked on the scan". If a plain typing fault is still there (ועור for ועוד), translate the
  right form and name the row and the word in your report.
- **Dates (NEW_READER.md §5):** every date in a Jewish era gets its common-era year in brackets, every time.
  Krochmal counts mostly in the Seleucid era ("for the Greeks", ליונים, לשטרות): `שנת ק"ע ליונים` → `the year 170
  of the Greeks [143/142 BCE]` (SE year n = (313 − n)/(312 − n) BCE when n ≤ 312, CE (n − 312)/(n − 311) after);
  years from the destruction: `שנת מ"ח לחרבן` → `the year 48 after the destruction [118 CE]` (destruction = 70 CE);
  creation era: AM y = CE (y − 3761)/(y − 3760); `תקצ"ט` → `5599 [1838/9]`. The check flags "year N" without a bracket.
- **Medieval names** get their modern plain name (Ishmaelites → Arabs, Edom (Christian) → the Christians, לשון
  הקודש → Hebrew). Krochmal's "Greeks" for the Seleucids and the Hellenistic world stays "Greeks".
- The end of a quotation (ע"כ, עכ"ל): leave it out where the quotation marks are enough.
- Mark an uncertain rendering, an unclear word, or a reference that looks wrong, with ⚠1, ⚠2 … in that row, and give
  a note. Short and factual; no notes on things you are sure of.

## Fixed terms (the pilot; Ezra may change them)

| Hebrew | English | Note |
|---|---|---|
| הרוחני (noun), רוחני | the spiritual, spiritual | Krochmal's word for *Geist*; not "spirit" alone, not "mind" |
| הרוחני המוחלט | the absolute spiritual | his name for God as absolute *Geist* (Gates 6–7, 16) |
| רוחניות | spirituality (in a people, a time); the spiritual (as an abstract) | |
| ציור, ציורים; ציורי תחלת המחשבה | representation(s); representations of first thought | *Vorstellungen* (Gate 2) |
| מושג, מושגי השכל | concept, concepts of the understanding | *Begriffe* |
| מושכלות, מחשבות הבינה | intelligibles, thoughts of reason | *Ideen* |
| שכל | the intellect; "the understanding" where it stands against בינה | *Verstand* |
| בינה | reason | *Vernunft* |
| השגה, השיג | apprehension, apprehend | |
| הגיון | logic | |
| בקורת | criticism | |
| הזיה | enthusiasm | *Schwärmerei* (Gate 1) |
| אמונה טפלה | superstition | *Aberglaube* |
| מכת פרושים | the plague of the Pharisees | Mishnah Sotah 3:4; *Werkheiligkeit* |
| הכחשת הרוחני | the denial of the spiritual | |
| אמונה; עבודה; דת | faith; worship; religion | |
| מצות שכליות / שמעיות | rational / revealed commandments | |
| חקים ומשפטים | statutes and judgments | |
| מעשה מרכבה; מעשה בראשית; סוד טעמי תורה | the Account of the Chariot; the Account of Creation; the secret of the reasons of the Torah | Gate 2 |
| חכמת התורה; חכמת תלמוד תורה | the science of the Torah; the science of the study of the Torah | Maimonides, *Guide*, introduction |
| מדע, חכמה | science, wisdom (as the context needs) | |
| עם עולם | the eternal people | Gates 8–9 |
| צמיחה, עוז (גבורה), כליון / ירידה | growth, strength, decline | the three ages of every nation (Gate 8) |
| מועד, מועדים | age, ages (of a nation's history) | |
| מועד הצמיחה והגידול; מועד העוז והמפעל; מועד ההתוך והכליון | the age of growth and development (increase); the age of strength and achievement; the age of dissolution and decline | Gates 8–9, the names of the three ages |
| הגמון; הגמוניא; הנציב; נשיא העם; נשיא רובע; פולמוס; יוסף הכהן; לשטרות / ליונים (Gate 10) | procurator or governor; province; legate; ethnarch; tetrarch; war (*polemos*); Joseph the priest [Josephus]; of the Seleucid era / of the Greeks, with the common-era year in brackets |
| (סימן א.) in Gates 8–10 | (Note 1): Krochmal.s numbered notes, which are Gate 11 | |
| הגוים, האומות | the nations | |
| חכמת ישראל | the science of Judaism | *Wissenschaft des Judentums* |
| הרב, הרמב"ם; המורה | Maimonides; the *Guide* | |
| ראב"ע, החכם | Ibn Ezra; "the sage" when Krochmal calls him so | Gate 17 |
| ידידיה (פילא) | Philo (Krochmal: Yedidyah) | Gate 12: "Yedidyah (Philo)" the first time |
| שער | Gate | |
| הלך נפש | the drift of the soul | instinctively, without reflection |
| המשכיל | the thinker, the intelligent reader | not "the maskil" |
| ההמון | the multitude, the common people | |
| נבוב / נלבב | the empty-headed / the wise-hearted | Job 11:12 |
| תכלית חיצוני / פנימי; תכלית טבעי | external / inner purpose; natural purpose | Gate 5, after Kant, *Critique of Judgment* §§62–67 |
| בעל תבנית; תבנית | organized being; organization | Gate 5 |
| סבה פועלת / תכליתית / מיכאנית | efficient / final / mechanical cause | Gate 5 |
| מסכים לתכלית | conformable to a purpose | Gate 5 |
| ציור המחשבה / השכלי / התבוני | representation of thought / of the understanding / of reason | Gates 6–7 |
| דבורי הסימן | the sign-words | Gate 6 |
| האלהיים | the divines | Gate 6 |
| רוח האומה; אלהי האומה; שר האומה | the spirit of the nation; the god of the nation; the prince of the nation | Gate 7; רוח is "spirit", רוחני "the spiritual" |
| מנות, נחלות (רוחניות) | (spiritual) portions, inheritances | Gate 7 |

Names: Moses our master; Ezra the Scribe; the Men of the Great Assembly; Simeon the Just; Antigonus of Sokho; the
Hasmoneans; Judah Maccabee; John Hyrcanus; Alexander Jannaeus; Salome Alexandra; Aristobulus; Herod; Agrippa;
Pharisees, Sadducees, Boethusians, Essenes; Josephus (יוסף בן מתתיהו, יוסיפון as Krochmal uses it); Philo; Hillel;
Shammai; Rabban Yoḥanan ben Zakkai; R. Akiva; R. Judah the Prince (Rabbi); Saadia Gaon; Rashi; Ibn Ezra; Maimonides;
Naḥmanides (רמב"ן); Judah Halevi (ריה"ל, the *Kuzari*); Leopold Zunz; S. D. Luzzatto (שד"ל). "R." for ר' and רבי.

## Credit

The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.

**Spelling of tractates in bracketed references.** The linker knows "Ma'aser Sheni" and "Ma'aserot" with the apostrophe, not "Maaser Sheni": write the form with the apostrophe, and look at the built page (`docs/part-NN.html`) to see that each bracketed reference became a link. A phrase that the search tool gives only as a fuzzy lead (score under 1) is not "not found": read the passage (e.g. התירו פרושין את הדבר, Sanhedrin 82b, found with ן for ם).

**Judah or Judea** (owner, 17-Dec-2026). יהודה, ארץ יהודה as the land in the Greek and Roman periods (from Alexander on) is "Judea" ("king in Judea", "the procurator of Judea", "the hill country of Judea"). Keep "Judah" for a person (Judah the Maccabee, Judah the Galilean, R. Judah), for the tribe and the biblical kingdom, and inside a quotation from the Bible or from 1 Maccabees.

**Festival names** (owner, 17-Dec-2026): חג השבועות is "Shavuot", not "the feast of Weeks"; likewise Sukkot, Rosh Hashanah, Yom Kippur. Passover and Hanukkah keep their common English names.

**Names with בן** (owner, 17-Dec-2026): a sage or a priest of the rabbinic period is "X ben Y" (Ishmael ben Phiabi, Joshua ben Gamla, Eleazar ben Azariah), not "X son of Y". Keep "son of" for kings and princes (Herod son of Antipater), for biblical persons, and where the text states the descent as a fact. שוני ההלכות is "the teachers of the halakhot", not "of the laws".

**נשיא** (owner, 17-Dec-2026): the head of the council is "the *nasi*" (plural *nesi'im*; נשיאות: "the office of *nasi*"), not "president".
