"""Settings of the Moreh Nevukhei ha-Zeman reader, used by split_source.py and build_site.py."""

SHORT = "Krochmal, Moreh Nevukhei ha-Zeman"
TITLE_HE = "מורה נבוכי הזמן"
TITLE_HTML = "Naḥman Krochmal, <i>Moreh Nevukhei ha-Zeman</i>"
SUBTITLE = "A Guide for the Perplexed of the Time, with an English translation paragraph by paragraph"
EDITION = "Warsaw 1894"
BY_URL = "https://benyehuda.org/read/47208"
NOTES_HEAD = "Notes of the edition"

# Parts: number -> (English title, one line on the contents, first block, end block). Blocks are the paragraphs and
# headings of the Ben-Yehuda HTML in order (scripts/split_source.py); a part is blocks[first:end]. The part numbers
# are fixed for the whole book (17-Dec-2026), so that links stay valid as the translation goes on.
PARTS = {
    1: ("The title page and the publisher's preface",
        "The Warsaw editors (1894) on the life of Krochmal, the history of the book, and a summary of its gates", 0, 58),
    2: ("The author's preface",
        "Each generation needs its own way of teaching; two opposite failures of faith in our time", 58, 63),
    3: ("Gate 1: The potions",
        "The three pitfalls of the believer: enthusiasm, superstition, and the deeds that drown the intention; "
        "and the three opposite evils", 63, 71),
    4: ("Gate 2: The paths",
        "The middle way between the paths of fire and of snow", 71, 84),
    5: ("Gate 3: The perplexity",
        "Representation and concept; the perplexity of the age", 84, 90),
    6: ("Gate 4: The middle",
        "The good as the middle way", 90, 93),
    7: ("Gate 5: Intention and purpose",
        "Purpose in nature: external and inner purpose, the organized being; Maimonides against Galen", 93, 116),
    8: ("Gate 6: The spiritual sign and the token",
        "All faith is in the spiritual; the sign-words of the Torah: speech, the holy, the pure", 116, 133),
    9: ("Gate 7: The nations and their gods",
        "The spirit of a nation and its god; the absolute spiritual as the portion of Israel", 133, 146),
    10: ("Gate 8: The eternal people and its ages",
         "The three ages of every nation; the first cycle of Israel, from the patriarchs to the fall of the First Temple", 146, 158),
    11: ("Gate 9: The ages of the eternal people",
         "The age of growth of the second cycle: the exile in Babylon, the return, Ezra and Nehemiah, down to Alexander", 158, 165),
    12: ("Gate 10: New every morning (1)",
         "From Alexander to the Hasmoneans: the Ptolemies and the Seleucids, the decrees of Antiochus, the revolt", 165, 179),
    13: ("Gate 10: New every morning (2)",
         "The Sadducees and the Pharisees; the Hasmonean kings", 179, 187),
    14: ("Gate 10: New every morning (3)",
         "The end of the Hasmoneans, Herod and his house, the procurators", 187, 194),
    15: ("Gate 10: New every morning (4)",
         "The great revolt and the destruction, Yavneh, Bar Kokhba, down to the Mishnah", 194, 206),
    16: ("Gate 11: The inquiry of the fathers (1)",
         "The individual in the life of the nation; the date of Isaiah 40–66 and the hints of Ibn Ezra; Ezra", 206, 262),
    17: ("Gate 11: The inquiry of the fathers (2)",
         "The lists of Nehemiah, Chronicles, the Great Assembly; the Book of Daniel, scroll by scroll", 262, 302),
    18: ("Gate 11: The inquiry of the fathers (3)",
         "Kohelet: its date, its author, and how it came among the Writings", 302, 329),
    19: ("Gate 11: The inquiry of the fathers (4)",
         "The Psalms of the Second Temple period and the Hallel; the storing away of books", 329, 387),
    20: ("Gate 12: Riddles of old (1)",
         "The Essenes and the Jews of Alexandria; what the sages knew of the Alexandrian wisdom", 387, 429),
    21: ("Gate 12: Riddles of old (2): Philo and the Greek sages",
         "Philo's reading of the Torah beside the Greek philosophers and the midrash", 429, 444),
    22: ("Gate 12: Riddles of old (3): the wisdom of the Alexandrians",
         "An abridgement of Neander on Philo, his doctrine of God, and the Gnostics", 444, 452),
    23: ("Gate 13: The source of the tradition of interpretation and halakhah (1)",
         "Why the Oral Torah was not to be written; the Scribes from Ezra to Simeon the Just, the words of the Scribes, and their signs in the spelling of the Torah", 452, 468),
    24: ("Gate 13: The source of the tradition of interpretation and halakhah (2)",
         "The teachers of the halakhot: halakhah, its midrash and the Gemara; why the disputes grew; the short form of the old halakhah", 468, 472),
    25: ("Gate 13: The source of the tradition of interpretation and halakhah (3)",
         "The halakhot given to Moses at Sinai; four grades of halakhah; Hillel, the six Orders and the tractates; tractate Middot as an example", 472, 483),
    26: ("Gate 13: The source of the tradition of interpretation and halakhah (4)",
         "The weaving of the old tractates; R. Akiva and his disciples; Rabbi's Mishnah; the baraita and the Tosefta; the first teacher of a mishnah", 483, 505),
    27: ("Gate 14: The aggadah and the masters of aggadah (1)",
         "Halakhah, aggadah and midrash; the free midrash as a figure of poetry; the kinds of aggadah: fable, parable, invented story, exaggeration", 505, 521),
    28: ("Gate 14: The aggadah and the masters of aggadah (2)",
         "The aggadot that cannot be defended; the public aggadah of the sages and the popular books of aggadah; how strange aggadot came into the Talmud", 521, 550),
    29: ("Gate 15: The way of the outsiders",
        "Is the Kabbalah old or late; the Gnostic sects in the Christian writers beside the teachings of the kabbalists", 550, 567),
    30: ("Gate 16: Definitions and premises for the science of faith, from philosophy and logic",
        "Being, nothing and becoming; determinate being, the finite and the infinite, being for itself; quantity (after Hegel)", 567, 592),
    31: ("Gate 17: The wisdom of the poor man, the system of Ibn Ezra (1)",
        "The plan of the gate; the general and the particular; the roots of the system in number and in the point", 592, 614),
    32: ("Gate 17: The wisdom of the poor man, the system of Ibn Ezra (2)",
        "The one, the point and the hidden substance; the proper name of God; an outline of the three worlds", 614, 642),
    33: ("Gate 17: The wisdom of the poor man, the system of Ibn Ezra (3)",
        "Substance and form; creation as the setting of a limit; the three worlds; the secret of the divinity", 642, 653),
    34: ("Gate 17: The wisdom of the poor man, the system of Ibn Ezra (4)",
        "The knowledge of God; Wisdom and the upper world; the names of God; the middle world", 653, 662),
    35: ("Gate 17: The wisdom of the poor man, the system of Ibn Ezra (5)",
        "The spheres; the lower world; the hints at the secrets of the Torah; abridgements from Ibn Ezra on Genesis and Exodus", 662, 679),
    36: ("Gate 17, second part: excerpts from Ibn Ezra (1)",
        "Ibn Ezra on Leviticus and Numbers", 679, 700),
    37: ("Gate 17, second part: excerpts from Ibn Ezra (2)",
        "Ibn Ezra on the end of Numbers, Isaiah and the Twelve, and the first Psalms", 700, 773),
    38: ("Gate 17, second part: excerpts from Ibn Ezra (3)",
        "Ibn Ezra on the Psalms, 11–102", 773, 834),
    39: ("Gate 17, second part: excerpts from Ibn Ezra (4)",
        "Ibn Ezra on the Psalms from 103, Job, Daniel, Ecclesiastes and the other Scrolls", 834, 908),
    40: ("Notes to various essays",
        "The calendar, prayers and aggadot; the parable of Abraham and the stranger; a letter of defence; a letter on Kant", 908, 947),
    41: ("Letters of the author",
        "To S. L. Goldberg on Kerem Ḥemed: in defence of Maimonides and Ibn Ezra; the principles of faith", 947, 986),
}
# the parts that are translated and built (the rest exist only as Hebrew in data/he/)
DONE = [k for k in PARTS if __import__("pathlib").Path(__file__).resolve().parents[1].joinpath(
    "data", "en", f"part-{k:02d}.en.txt").exists()]
REST = "Gates 15–17, the notes and the letters"

ABOUT = """Naḥman Krochmal (1785–1840) of Żółkiew, in Galicia, the teacher of a generation of Galician maskilim, left
<i>Moreh Nevukhei ha-Zeman</i>, "A Guide for the Perplexed of the Time", unfinished at his death. Leopold Zunz edited
and published it in Lemberg in 1851. It is the founding work of modern Jewish historical thought: a philosophy of
Jewish history in the language of German idealism, and the first critical chapters on the history of the Second
Temple period, the Oral Law, the aggadah and the sects. No English translation has been published."""

BACKGROUND_BLURB = "Krochmal, his circle, and the book."

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> the third edition, Warsaw 1894 (corrected by E. I. Shapira and I. Alapin), as typed by
<a class="self" href="https://benyehuda.org/read/47208">Project Ben-Yehuda</a> (public domain). Spelling, abbreviations
and punctuation are as there. The parts that are translated were compared word by word with a scan of the print; their page marks open it.</li>
<li><b>Notes of the edition:</b> the notes that the editors of the print added at the foot of the page, numbered
through the book as in the Ben-Yehuda text.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>Rows.</b> One row is one heading or one paragraph of the print. A paragraph of more than 300 words is cut at
the end of a sentence into several rows; a row that continues the paragraph above it has no indent.</li>
<li><b>English.</b> Close to the Hebrew. Krochmal's terms for the concepts of German philosophy are rendered the same
way everywhere (the list is in the repository's <code>BRIEF.md</code>); the German words that he himself adds in
parentheses are kept.</li>
<li><b>Uncertain renderings</b> have the mark ⚠ and a note at the end of the page. References in
<span class="ref">[gray brackets]</span> are the translator's.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>

<h2>Translations that exist</h2>
<ul>
<li>German: A. Lehnardt, <i>Führer der Verwirrten der Zeit</i>, 2 vols., Hamburg: Meiner, 2012 (in copyright).</li>
<li>English: none published. A translation by Elias Sacks and Lawrence Kaplan is under contract with Yale University
Press for the Yale Judaica Series (announced in 2025, no date given).</li>
</ul>"""

WORK = {"schema": 1, "slug": "krochmal-moreh", "order": 40, "kind": "translation",
        "title": "Naḥman Krochmal, *Moreh Nevukhei ha-Zeman*", "short_title": "*Moreh Nevukhei ha-Zeman*",
        "title_he": TITLE_HE,
        "author": "Naḥman Krochmal (1785–1840)",
        "status_label": "In progress · the author's preface and Gates 1–14 of 17",
        "start": "part-02.html", "start_label": "The author's preface",
        "summary": "Krochmal's philosophy of Jewish history, the founding work of modern Jewish historical thought, "
                   "with an English translation paragraph by paragraph.",
        "base_edition": {"label": "Warsaw 1894; Project Ben-Yehuda text"},
        "method": "Paragraph-aligned Hebrew and English, with sentence pairs; Hebrew from Project Ben-Yehuda, compared with the scan of Warsaw 1894.",
        "cite": "Naḥman Krochmal, *Moreh Nevukhei ha-Zeman*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/krochmal-moreh/", "repo": "https://github.com/openseforim/krochmal-moreh", "doi": "10.5281/zenodo.25419393",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}

# Parts whose Hebrew was compared with the scan of the base printing (data/he/pages.tsv).
SCAN_CHECKED = set(range(2, 42)) - {35}
