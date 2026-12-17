# Part 13 (Gate 10, second part): sources and fact check

Checked 17-Dec-2026. "Row" is the block of `data/en/part-13.en.txt` (row 1 is the first block). Josephus places are
Whiston's book.chapter.section, read in `corpora\sefaria-en\Josephus\` (*Antiquities*, *War*) and in the Gutenberg
text of the *Life*. Rabbinic, Megillat Ta'anit and 1 Maccabees places were found on disk with
`tools\corpus_find.py`; the address is Sefaria's. A Seleucid year N is given as N − 312/311 BCE.

## What the history in this chapter is built on

Josephus is the frame. From the death of John Hyrcanus to Pompey (rows 11–30) nearly every event, name and number
follows *Antiquities* 13.10–14.4 in the same order; the *War* (1.2–1.7) adds little that the *Antiquities* does
not have, and Krochmal names only the *Antiquities* for the narrative ("in his great work on our antiquities", row
24). The first part of the chapter (rows 1–10), on the sects, sets four free Hebrew renderings of Josephus
(*Ant.* 13.5.9, 13.10.6, 18.1.4; *War* 2.8.14) beside the rabbinic sources: *Avot de-Rabbi Natan* 5:2, the
Kiddushin 66a baraita on Yannai and Eleazar ben Poira, Berakhot 29a and 48a, Sotah 22b, Sanhedrin 19a and 107b,
Mishnah Yadayim 4:6, Ta'anit 3:8 and others. By my count about two thirds of the factual statements come from
Josephus, about one fifth from rabbinic texts, and the rest are his own reasoning: the date of the Sadducee split,
the identifications (Eleazar ben Poira = Josephus's Jonathan; Kokhalit = Coele-Syria), the redating of Joshua ben
Peraḥiah's flight, and every Seleucid date, which Josephus never gives in this era. 1 Maccabees appears only for
the end of the war in 170 SE and for the treaties with Rome. Megillat Ta'anit is not cited, but the name he gives
Aristobulus's wife, שלמינין (row 14), is the form of the Megillat Ta'anit scholion (28 Tevet). The Josephus
passages are paraphrases, not translations, and they carry two slips that a reader with the text open would not
make (the Sadducees as the "third" sect, the Essenes as the "second"). So in my judgement he quotes from notes or
memory of a full text (he knows a variant reading for Hyrcanus's years, row 11), not from a Hebrew Josippon; the
text does not show which edition or language he read.

## Main table

| Row | What Krochmal says (short) | Krochmal's own source | Place in Josephus | Other source, confirmed on disk | Check |
|---|---|---|---|---|---|
| 1 | The Sadducees are traced to Antigonus of Sokho | *Avot de-Rabbi Natan* | – | *Avot de-Rabbi Natan* 5:2 (מה ראו אבותינו לומר) | **not in Josephus**; ARN confirmed |
| 1 | The Sadducees became a separate sect only c. 200 SE [113/112 BCE], "180 years before the destruction" | – | *Ant.* 13.5.9 ("At this time there were three sects", under Jonathan, c. 145 BCE) | – | **Krochmal's own inference**; Josephus already names three sects a generation earlier. His "years before the destruction" all assume the destruction in 380 SE; August 70 CE falls in 381 SE |
| 1 | Through the war, to 170 SE [143/142 BCE], the sources name only Hellenizers, no Sadducees | Daniel, 1–2 Maccabees, Josephus | *War* 1.2.2 ("after one hundred and seventy years of the empire") | 1 Macc 13:41 (בשנת שבעים ומאה) | year **agrees**; the argument from silence is **Krochmal's own inference**, and *Ant.* 13.5.9 puts the sects in this very period |
| 2 | Sadducees deny fate; man is the cause of his good and evil | *Ant.* 13 ch. 5 | *Ant.* 13.5.9 ("they take away fate") | – | **agrees** |
| 2 | Jonathan turned Hyrcanus to the Sadducees; he abolished the Pharisees' ordinances and punished those who kept them; hatred of him and his sons | *Ant.* 13 ch. 10 | *Ant.* 13.10.6 ("abolish the decrees they had imposed") | – | **agrees** |
| 2 | Pharisaic rules from the fathers are not in Moses; Sadducees keep only the written law; the rich with the Sadducees, the people with the Pharisees | *Ant.* 13 ch. 10 | *Ant.* 13.10.6 ("persuade none but the rich") | – | **agrees** |
| 3 | Sadducees: souls perish with bodies; they dispute with their teachers; few, of high rank; in office they must follow the Pharisees | *Ant.* 18 ch. 1 | *Ant.* 18.1.4 ("souls die with the bodies") | – | **agrees** |
| 3 | *War*: "the Sadducees, who are the third society", deny fate and reward after death, are harsh to each other | *War* 2 ch. 8 | *War* 2.8.14 ("compose the second order") | – | **differs:** Josephus calls them the second order, not the third; the rest agrees ("as barbarous as if they were strangers") |
| 3 | The Pharisees' dominance is true only for Josephus's time and some sixty years before | – | – | – | **Krochmal's own inference** |
| 4 | Sadducees still sat in the Sanhedrin and the high priesthood; Caiaphas and Annas | "his own words" | *Ant.* 20.9.1 (the younger Ananus "of the sect of the Sadducees"); 18.1.4 | – | **differs:** Josephus calls only Ananus son of Ananus a Sadducee; he does not say it of Caiaphas or of Annas the elder |
| 4 | Mishnah Yoma: "they make him swear that he will not be a Sadducee" | Mishnah Yoma | – | Mishnah Yoma 1:5; Yoma 19b | **not in Josephus**; the Mishnah has only the oath (⚠ note 4:1) |
| 4 | Tosefta: water libation and red heifer of the Sadducees in the days of R. Yoḥanan ben Zakkai | "the Tosefta there" (Yoma) | – | Tosefta Sukkah (Lieberman) 3:14 (a Boethusian pours the water on his feet); Tosefta Parah 3:5 (R. Yoḥanan ben Zakkai and the priest at the heifer) | **not in Josephus**; the stories are in Tosefta Sukkah and Parah, not Yoma, and only the heifer story names R. Yoḥanan ben Zakkai |
| 4 | A Sadducee court burned a priest's daughter; R. Eliezer ben Hyrcanus saw it as a boy | Sanhedrin 52b | – | Sanhedrin 52b:4 (בית דין של צדוקים הוה) | **not in Josephus**; the witness is R. Eleazar ben Zadok (⚠ note 4:2) |
| 4 | Sadducees used silver and gold vessels; the rich and the office-holders | *Avot de-Rabbi Natan* | *Ant.* 13.10.6; 18.1.4 ("of the greatest dignity") | ARN 5:2 (fuzzy match, read) | **agrees** |
| 4 | Josephus compares the Pharisees to the Stoics, so the Sadducees were Epicureans | Josephus | *Life* 2 ("of kin to the sect of the Stoics") | – | Stoics **agrees**; the Epicurean link is **Krochmal's own inference** |
| 4 | The ARN claim that they were not haughty contradicts Josephus | – | *War* 2.8.14 ("in some degree wild") | – | **Krochmal's own inference**, which the *War* supports |
| 5 | The name "Sadducees" perhaps from "Tsaddikim", turned to disgrace, like עין כל / עין קוץ | ARN; Avodah Zarah 46a | – | Avodah Zarah 46a:3 (עין כל ... עין קוץ) | **Krochmal's own inference**; the Talmud parallel is confirmed |
| 5 | Josephus calls the Essenes the second sect | Josephus | *Ant.* 13.5.9 and *War* 2.8.2 (third); *Ant.* 18.1.2 (first) | – | **differs:** never second (⚠ note 5:1) |
| 5 | Josephus, Philo and others tell much of the Essenes | Josephus, Philo, *Yuḥasin* | *War* 2.8.2–13 | – | **agrees** |
| 6 | The sects were not separate communities: one Temple, intermarriage, shared courts | – | *Ant.* 18.1.4 (Sadducee magistrates follow the Pharisees) | – | **Krochmal's own inference** |
| 7 | Hyrcanus's break with the Pharisees came from a slur on his lineage | – | *Ant.* 13.10.5 ("thy mother had been a captive") | – | **agrees** |
| 7 | The Pharisees envied Hyrcanus before the incident | Josephus | *Ant.* 13.10.5 ("this prosperous state of affairs moved the Jews to envy Hyrcanus") | – | **agrees** |
| 7 | The Kiddushin baraita gives to Yannai what happened to his father Hyrcanus | Kiddushin 66 | *Ant.* 13.10.5–6 (told of Hyrcanus) | Kiddushin 66a:8 (מעשה בינאי המלך) | **agrees**: Krochmal corrects the Talmud by Josephus |
| 7–8 | Abaye says "Yannai is Yoḥanan", and was rightly opposed | Berakhot 29a | – | Berakhot 29a:7 (ינאי הוא יוחנן; Rava: ינאי לחוד ויוחנן לחוד) | **not in Josephus**; confirmed |
| 8 | Yannai went to Kokhalit in the desert and took sixty towns; read Ḥilat = Coele-Syria | Kiddushin 66a | – | Kiddushin 66a:8 (וכיבש שם ששים כרכים) | **not in Josephus**; the emendation is **Krochmal's own inference** |
| 8 | Eleazar ben Poira = Josephus's Jonathan, a Sadducee friend of the ruler | Josephus | *Ant.* 13.10.6 ("one Jonathan, a very great friend of Hyrcanus's") | Kiddushin 66a:8 | **agrees** in role; but in Josephus the man who speaks the slur is called **Eleazar** (13.10.5), the name the Talmud gives to the inciter |
| 8 | The old man who spoke was Judah ben Geridi | Kiddushin 66a | – | Kiddushin 66a (יהודה בן גדידיה) | **not in Josephus**; name differs (⚠ note 8:1) |
| 9 | The slur: his mother was a captive in Modiin; it was investigated and found false | Kiddushin 66a | *Ant.* 13.10.5 ("a captive under the reign of Antiochus Epiphanes ... This story was false") | Kiddushin 66a:10 (אמו נשבית במודיעים) | **agrees** that it was false; place differs: Modiin (Talmud) against "under Antiochus Epiphanes" (Josephus) |
| 9 | When Hyrcanus asked, the Pharisees set only flogging for the reviler | Josephus | *Ant.* 13.10.6 ("he deserved stripes and bonds") | – | **differs:** Josephus has stripes **and bonds** |
| 9 | All the sages were killed until Simeon ben Shetaḥ restored the Torah; Krochmal: this is Yannai's later cruelty mixed in | Kiddushin 66a | *Ant.* 13.10.6 (Hyrcanus only punished those who kept the decrees) | Kiddushin 66a:12 | **agrees** with Josephus, who has no killing of sages under Hyrcanus |
| 9 | Simeon ben Shetaḥ broke the Sadducees' hold on the Sanhedrin | – | – | Megillat Ta'anit, 28 Tevet, scholion (ינאי המלך ושלמינין המלכה; Simeon ben Shetaḥ removes the Sadducees) | **not in Josephus**; the Megillat Ta'anit scholion matches, though Krochmal does not name it |
| 10 | Hyrcanus's ordinances are in the Mishnah; the Pharisees cite "the bones of Yoḥanan the high priest" | Mishnah Yadayim end | – | Mishnah Ma'aser Sheni 5:15; Mishnah Yadayim 4:6 | **not in Josephus**; confirmed |
| 10 | Three crowns: rule, priesthood, prophecy | Josephus | *Ant.* 13.10.7; *War* 1.2.8 ("three of the most desirable things") | – | **agrees** |
| 10 | In the sanctuary he heard of his sons' victory over Antiochus Cyzicenus and told the people | Josephus; Tosefta Sotah | *Ant.* 13.10.3 ("heard a voice, that his sons had just then overcome Antiochus") | Tosefta Sotah 13:6 (Lieberman 13:5): נצחין טליא דאזלי לאגחא קרבא באנטוכת | **agrees**; the Tosefta does not name Cyzicenus |
| 10 | He foresaw that his two sons would not live long | Josephus | *Ant.* 13.10.7 ("would not long continue in the government") | – | **agrees** (Josephus: not long in power) |
| 10–11 | The incident was at the end of his life, and he soon retracted | – | *Ant.* 13.10.5–7 (after the fall of Samaria) | – | late date **agrees**; the retraction is **Krochmal's own inference** |
| 11 | Joshua ben Peraḥiah fled to Alexandria and came back after the letter "my husband dwells in your midst"; this was under John | Yerushalmi Sanhedrin 6:6 | – | Yerushalmi Sanhedrin 6:6:4 names **Judah ben Tabbai** (בעלי שרוי בתוכך ואני יושבת עגומה); Sanhedrin 107b:12 names Joshua ben Peraḥiah, "when King Yannai killed the sages" | **not in Josephus**; **differs** from both texts: the Yerushalmi he cites has another sage, and the Bavli dates the flight to Yannai. The move to John's reign is **Krochmal's own inference** |
| 11 | Simeon ben Shetaḥ is the generation after Joshua ben Peraḥiah | – | – | Mishnah Avot 1:8 (יהודה בן טבאי ושמעון בן שטח קבלו מהם) | **not in Josephus**; confirmed |
| 11 | Josephus: Hyrcanus ended the strife and died in peace | Josephus | *Ant.* 13.10.7 ("put an end to this sedition ... lived happily") | – | **agrees** |
| 11 | He ruled 39 years, "by a more exact reading" 31 | Josephus | *Ant.* 13.10.7 (31); *War* 1.2.8 (33) | – | **differs:** 39 is in neither (⚠ note 11:1) |
| 11 | He died in 206 SE [107/106 BCE], 174 years before the destruction | – | *Ant.* 13.10.7 (31 years) | 1 Macc 16:14: Simon dies in Shevat 177 SE [early 134 BCE] | **differs:** 177 + 31 gives 208 SE [105/104 BCE]. Modern dating: 104 BCE (from general knowledge, not checked against a text) |
| 12 | About forty more years of outward glory followed | – | – | – | **Krochmal's own inference** (106 to 69 BCE is 37 years) |
| 13 | Judah Aristobulus ruled one year; he jailed his brothers and mother and took the crown | – | *Ant.* 13.11.1, 13.11.3 ("having reigned a year") | – | **agrees**; Josephus adds that he starved his mother to death |
| 13 | Kingship returned in 207 SE [106/105 BCE] | – | *Ant.* 13.11.1 (no year) | – | by Josephus's 31 years the crown is 105/104 BCE: **differs** by about a year. Modern dating: 104 BCE (from general knowledge, not checked against a text) |
| 13 | 481 years and 3 months from Zedekiah to this crown | Josephus | *Ant.* 13.11.1 ("after the people had been delivered from the Babylonish slavery"); *War* 1.3.1 (471 y. 3 m.) | – | **differs:** counted from the return, not from Zedekiah (⚠ note 13:1) |
| 13 | No public joy is recorded at the new kingship | – | – | – | **Krochmal's own inference** (argument from silence) |
| 13 | Iturea, "an Arab tribe"; Aristobulus fell ill and left the war to Antigonus, who won and made them convert | – | *Ant.* 13.11.3 (Aristobulus "made war against Iturea ... compelled the inhabitants ... to be circumcised"); 13.11.1 (Antigonus "returned from the army") | – | **differs:** Josephus gives the conquest to Aristobulus, not to Antigonus, and does not call the Itureans Arabs |
| 13 | As Hyrcanus had done with Edom | – | *Ant.* 13.9.1 ("subdued all the Idumeans ... circumcise") | – | **agrees** |
| 14 | Antigonus was killed on his brother's order through informers; Aristobulus repented and died of disease and remorse | – | *Ant.* 13.11.1–3; *War* 1.3.2–6 | – | **agrees** |
| 14 | שלמינין his wife freed the brothers; Alexander Jannaeus became king and priest | – | *Ant.* 13.12.1 ("his wife Salome, who, by the Greeks, was called Alexandra") | Megillat Ta'anit, 28 Tevet (שלמינין, Yannai's queen) | **agrees** in the deed; the name is the Megillat Ta'anit form, not Josephus's. (The English has "Salina".) |
| 14 | Jannaeus was hated by his father from childhood; he killed one brother and let the other live quietly | – | *Ant.* 13.12.1 ("hated by his father as soon as he was born"); *War* 1.4.1 | – | **agrees** |
| 14 | "Yannai was wicked from the start" | Berakhot 29a | – | Berakhot 29a:7 (ינאי רשע מעיקרו; Rava's words) | **not in Josephus**; confirmed |
| 14 | Many wars with changing luck; the people rejoiced at his defeats | – | *Ant.* 13.12.5 (30,000 fall at the Jordan); 13.13.5 (after the defeat by Obedas "the nation insulted him") | – | **agrees** |
| 15 | Jannaeus openly followed the Sadducees | – | *Ant.* 13.16.2 (Alexandra restores the Pharisaic practices that Hyrcanus abrogated) | Megillat Ta'anit, 28 Tevet (Sadducee Sanhedrin with Yannai) | **Krochmal's own inference**; Josephus does not say it of Jannaeus |
| 15 | At Sukkot, at the altar, the people pelted him with etrogs and called him "son of a captive" | (cf. Sukkah 48b) | *Ant.* 13.13.5 ("pelted him with citrons ... derived from a captive") | Sukkah 48b:2 and Tosefta Sukkah (Lieberman) 3:14 tell it of an unnamed priest (a Boethusian) | **agrees** |
| 15 | He cried "Sword!" and his guard killed 6,000 | – | *Ant.* 13.13.5 ("slew of them about six thousand"); *War* 1.4.3 ("more than six thousand") | – | number **agrees**; the cry "Sword!" and the bodyguard are **not in Josephus** |
| 15 | Civil war of about six years; about 50,000 dead | – | *Ant.* 13.13.5; *War* 1.4.4 ("not fewer than fifty thousand ... six years") | – | **agrees** |
| 15 | He sued for peace; they said only his death would end the hatred; they called in foreign enemies | – | *Ant.* 13.13.5 ("he ought to kill himself"; they sent to Demetrius Eucerus); *War* 1.4.4 | – | **agrees** |
| 15 | The last rebels fled to a fortified town; he besieged and took it | – | *Ant.* 13.14.2 (Bethome); *War* 1.4.6 (Berneselis) | – | **agrees** |
| 15 | He feasted with his concubines in a wide meadow | – | *Ant.* 13.14.2 ("in the sight of all the city"); *War* 1.4.6 ("in the midst of the city") | – | **differs:** the meadow is not in Josephus |
| 15 | He crucified 800 Pharisees and killed their wives and children before their eyes | – | *Ant.* 13.14.2 ("about eight hundred of them to be crucified") | – | number and deed **agree**; Josephus does not call them Pharisees (but *Ant.* 13.16.2 has the Pharisees avenge "the eight hundred") |
| 15 | In 225 SE [88/87 BCE] about 8,000 of the elite and the Pharisees fled, most to Alexandria, until the king died | – | *Ant.* 13.14.2 ("about eight thousand ... continued fugitives all the time that Alexander lived") | Sanhedrin 107b:12 (flight to Alexandria) | number **agrees**; **differs:** Josephus says they were soldiers who had fought him and names no place; Alexandria comes from the Talmud; the year is **Krochmal's own** (modern dating: c. 88 BCE, from general knowledge, not checked against a text) |
| 16 | Simeon ben Shetaḥ, the queen's brother, fled too but came back while Yannai lived | – | – | Berakhot 48a:5 (שמעון בן שטח אחוה; Yannai had killed the sages) | **not in Josephus** (he never names Simeon); the return is **Krochmal's own inference** |
| 16 | From 229 to 231 SE [84/83–82/81 BCE] he took many towns; the people received him with honour | – | *Ant.* 13.15.3 ("spent three years in this war ... the Jews joyfully received him") | – | **agrees**; the years are Krochmal's (Josephus's sequence gives about 81 BCE for the return) |
| 16 | Simeon ben Shetaḥ: "It is the Torah that honours me" | Berakhot 48a | – | Berakhot 48a:5 (אורייתא היא דמוקרא לי) | **not in Josephus**; confirmed |
| 16 | Yannai's slave killed a man; hence "a king does not judge and is not judged"; this was late in his reign | Sanhedrin 19a; Mishnah Sanhedrin | – | Sanhedrin 19a:16 (דעבדיה דינאי מלכא קטל נפשא); Mishnah Sanhedrin 2:2 | **not in Josephus**; the late date is **Krochmal's own inference** |
| 16 | In 234 SE [79/78 BCE] he fell ill while besieging Ragaba beyond the Jordan | – | *Ant.* 13.15.5 ("died in the bounds of Ragaba, a fortress beyond Jordan"; a quartan ague of three years) | – | place **agrees**; Josephus's figures (Alexandra's 9 years ending 69 BCE) give 78 BCE. Modern dating: 76 BCE (from general knowledge, not checked against a text) |
| 16 | He left the kingdom to Alexandra, who wept for herself and her sons | – | *Ant.* 13.15.5 ("she came to him weeping and lamenting"); 13.16.1 | – | **agrees** |
| 16 | The sages call her Shelatsiyon and Shelamtsah | – | – | Sifra Beḥukkotai, ch. 1 (שלמצו המלכה); Megillat Ta'anit (שלמינין) | **not in Josephus**; Shelamtsah confirmed; "Shelatsiyon" not found on disk in this sense |
| 17 | Hide his death until the fortress falls; give his body to the Pharisees; they will bury him with honour | – | *Ant.* 13.15.5–13.16.1 ("a funeral more splendid than had any of the kings") | – | **agrees** |
| 17 | "Do not fear the Pharisees ... but the hypocrites" | Sotah 22b | – | Sotah 22b:6 (אל תתיראי מן הפרושין) | **not in Josephus**; confirmed |
| 17 | He won over Cleopatra, who sent him her army in his distress under Ananias and Helkias, Alexandrian Jews | – | *Ant.* 13.12.4 (he "privately" invited Cleopatra); 13.13.1–2 (she came against her son Ptolemy; Ananias kept her from seizing Judea); 13.10.4 (sons of Onias of Heliopolis) | – | **differs:** in Josephus Cleopatra came to fight her son, not to help Alexander; Ananias's advice only saved his kingdom |
| 17 | Jannaeus reigned 27 years | – | *Ant.* 13.15.5; *War* 1.4.8 ("seven and twenty years") | – | **agrees**. Modern dating: 103–76 BCE (from general knowledge, not checked against a text) |
| 17 | Hyrcanus became high priest; Aristobulus dealt with affairs of the kingdom | – | *Ant.* 13.16.2; *War* 1.5.1 ("retained the younger, Aristobulus, with her as a private person") | – | Hyrcanus **agrees**; **differs** for Aristobulus, who was a private person (one army command, *Ant.* 13.16.3) |
| 17 | Simeon ben Shetaḥ, her brother, headed the great court | – | – | Berakhot 48a:5 | **not in Josephus** |
| 17 | She built up a treasury, arms and foreign troops | – | *Ant.* 13.16.2 ("a great body of mercenary soldiers"); *War* 1.5.2 | – | **agrees** |
| 18 | The Pharisees took revenge: first Diogenes, Yannai's counsellor in the 800 killings, then others | – | *Ant.* 13.16.2; *War* 1.5.3 ("they themselves slew Diogenes") | – | **agrees**; Josephus does not call the others Sadducees |
| 18–19 | Aristobulus and their heads pleaded with the queen; they could go to the Arab king; she gave them fortresses | – | *Ant.* 13.16.2–3 ("Aretas, the Arabian king ... would give any reward"; "committed the fortresses to them, all but Hyrcania, and Alexandrium, and Macherus") | – | **agrees** with the *Antiquities*; *War* 1.5.3 says instead that they were dispersed over the country |
| 19 | Peace and great plenty; her neighbours feared her | – | *Ant.* 13.16.2 ("terrible to the neighboring tyrants"); 13.16.6 ("preserved the nation in peace") | Sifra Beḥukkotai, ch. 1 (rain in the days of Simeon ben Shetaḥ and Queen Shelamtsah) | **agrees**; the plenty is rabbinic |
| 20 | In her ninth year, when she was ill, Aristobulus left secretly for the fortresses and was proclaimed king | – | *Ant.* 13.16.5 ("stole away secretly by night"); *War* 1.5.4 ("made himself king") | – | **agrees** |
| 20 | Within a few days he held 22 strongholds | – | *Ant.* 13.16.5 ("in a little more than fifteen days he got twenty-two strong places") | – | **agrees** |
| 20 | She held his wife and sons in Baris (Antonia) as pledges | – | *Ant.* 13.16.5 ("the fortress that was over the temple"); *War* 1.5.4 ("in Antonia") | – | **agrees**; "as pledges" is Krochmal's |
| 20 | The heads of the Pharisees asked her counsel; she told them to use the people, Hyrcanus, the treasury and the army | – | *Ant.* 13.16.5 ("the elders of the Jews, and Hyrcanus with them") | – | **agrees**; Josephus says "elders", not Pharisees |
| 20 | Alexandra died in 243 SE [70/69 BCE], 137 years before the destruction | – | *Ant.* 13.16.6 (nine years, aged 73); 14.1.2 (Hyrcanus begins in the third year of Olympiad 177, consuls Hortensius and Metellus, 69 BCE) | – | **agrees** with Josephus. Modern dating: 67 BCE (from general knowledge, not checked against a text) |
| 20 | The age of glory lasted 260 years, from the Macedonians' coming to Asia | – | – | – | **Krochmal's own inference** (334 to 69 BCE is about 265 years; 334 from general knowledge) |
| 22 | A battle near Jericho; many left Hyrcanus for Aristobulus | – | *Ant.* 14.1.2; *War* 1.6.1 | – | **agrees** |
| 22 | Hyrcanus gave up kingship and high priesthood, swore before the people, and lived in Aristobulus's house | – | *Ant.* 14.1.2 ("as a private man, to the former house of Aristobulus"); 20.10.1 (Aristobulus "did himself both reign, and perform the office of high priest") | – | **agrees** with the *Antiquities*; *War* 1.6.1 has Hyrcanus "retain all the rest of his dignities" |
| 22 | Antipater, an Idumean of the stock converted under John, persuaded Hyrcanus that his life was in danger and took him to Sela (Petra) of Aretas | – | *Ant.* 14.1.3–4 ("an Idumean, called Antipater"; "the city called Petra") | – | **agrees**; "of converted stock" is Krochmal's link to *Ant.* 13.9.1 |
| 23 | Hyrcanus promised Aretas the twelve towns that Yannai took from the Arabs | – | *Ant.* 14.1.4 ("those twelve cities which his father Alexander had taken") | – | **agrees** |
| 23 | Aretas came with 50,000 and besieged Jerusalem in the winter of 247 SE [66/65 BCE] | – | *Ant.* 14.2.1 ("an army of fifty thousand horse and foot"); *War* 1.6.2 | – | number **agrees**; Josephus gives no year (Scaurus came while Pompey fought Tigranes, 14.2.3). Modern dating: 65 BCE (from general knowledge, not checked against a text) |
| 23 | Aristobulus and most of the priests held the Temple Mount | – | *Ant.* 14.2.1 ("none but the priests continued with Aristobulus") | – | **agrees** |
| 23 | At Passover many great men went to Egypt to keep the festival, perhaps at the temple of Onias | – | *Ant.* 14.2.1 ("the principal men among the Jews left the country, and fled into Egypt") | – | **agrees**; the purpose and the Onias temple are **Krochmal's own inference** |
| 24 | The besiegers stoned Ḥoni, who prayed for neither side | Josephus | *Ant.* 14.2.1 ("neither hearken to the prayers of those against these") | – | **agrees** |
| 24 | Ḥoni the wonder-worker of the Mishnah, rebuked by Simeon ben Shetaḥ | Mishnah Ta'anit 3 | *Ant.* 14.2.1 (only: he once prayed for rain) | Mishnah Ta'anit 3:8 (שלח לו שמעון בן שטח) | **not in Josephus** beyond the rain; confirmed |
| 24 | The priests paid 1,000 drachmas; the besiegers kept the money and sent no animals; the priests cursed them; famine followed | Josephus | *Ant.* 14.2.2 ("a thousand drachmae for each head of cattle"; a storm; "a modius of wheat ... for eleven drachmae") | Sotah 49b:8 (Hyrcanus outside, Aristobulus inside, coins in a basket for the daily offerings) | **agrees**; Josephus's price is per head; the Talmud's version differs (daily offerings, a pig sent up) |
| 26 | Rome defeated Tigranes and Mithridates and came to Syria | – | *Ant.* 14.2.3 (Pompey "in Armenia ... with Tigranes"); 14.3.4 (Mithridates dead) | – | **agrees** |
| 26 | Aristobulus bribed the first Roman generals at Damascus; the siege was lifted; he then beat the Arabs | – | *Ant.* 14.2.3 (Scaurus; 400 talents; Papyron, "about six thousand"); *War* 1.6.3 (300 talents) | – | **agrees** |
| 26 | Pompey at Damascus; twelve kings and princes came to him | – | *Ant.* 14.3.1–2 (only "ambassadors ... from all Syria, and Egypt") | – | **not in Josephus**; the twelve kings are probably from Plutarch's *Pompey* (from general knowledge, not checked against a text) |
| 26 | Hyrcanus (prompted by Antipater) against Aristobulus's violence; Aristobulus: Hyrcanus yielded and was unfit; both brought witnesses | – | *Ant.* 14.3.2 ("no fewer than a thousand Jews"; Aristobulus's witnesses "young and insolent") | – | **agrees** |
| 26–27 | A third party of elders asked for rule by the priest, not by kings | – | *Ant.* 14.3.2 ("subjection to the priests of that God whom they worshipped") | – | **agrees** |
| 27 | Pompey favoured the weak Hyrcanus as safer for Rome | – | *Ant.* 14.3.3 ("condemned Aristobulus for his violent procedure") | – | **Krochmal's own inference** |
| 27 | Pompey put them off until he had subdued the region and taken Aristobulus's fortresses | – | *Ant.* 14.3.3–4 | – | **agrees** |
| 27 | Aristobulus came out, promised money, was held; the city shut its gates to Pompey's officers; Pompey imprisoned him | – | *Ant.* 14.4.1 ("Gabinius came back, being both excluded out of the city"; "put Aristobulus into prison") | – | **agrees** |
| 27–28 | Hyrcanus's party opened the city; Aristobulus's party held the Temple and broke the bridge | – | *Ant.* 14.4.2; *War* 1.7.2 ("breaking down the bridge") | – | **agrees** |
| 28 | After about three months, on "a great fast" (probably Yom Kippur), 249 SE [64/63 BCE] | "the writers" | *Ant.* 14.4.3 ("on the third month, on the day of the fast ... Caius Antonius and Marcus Tullius Cicero were consuls") | – | **agrees** (63 BCE); Yom Kippur is **Krochmal's own inference** |
| 28 | The service did not stop during the siege or at the capture | Josephus | *Ant.* 14.4.3; *War* 1.7.4–5 | – | **agrees** |
| 28 | Pompey was astonished and spared many taken alive | Josephus | *War* 1.7.4 ("Pompey could not but admire") | – | **differs:** admiration only, no sparing (⚠ note 28:1) |
| 28 | He killed the leaders of Aristobulus's party in secret, among them Absalom son of John Hyrcanus | – | *Ant.* 14.4.4 ("Absalom ... was taken captive"); *War* 1.7.6 ("punished with decollation") | – | **differs:** Absalom was only taken captive; the guilty were beheaded, not in secret (⚠ note 28:2) |
| 29 | Pompey built his works on Sabbaths, when the Jews only defended themselves | "the writers" | *Ant.* 14.4.2–3; *War* 1.7.3 ("restrained his soldiers from fighting on those days") | – | **agrees** |
| 29 | This let him take the Temple before winter | "the writers" | – | – | **not in Josephus** |
| 29 | Pompey entered the Holy of Holies and took nothing; next day the Temple was cleansed and the service restored; about 12,000 dead | "different writers" | *Ant.* 14.4.4 ("Of the Jews there fell twelve thousand"; "Pompey touch nothing of all this"); *War* 1.7.6 | – | **agrees** (the clearing of the dead is not stated) |
| 29 | Yannai's towns went back to Syria, made a Roman province under Scaurus | – | *Ant.* 14.4.4–5 ("committed Celesyria ... to Scaurus") | – | **agrees** |
| 30 | He tore down the wall of Jerusalem | – | *Ant.* 14.8.5 (walls "demolished by Pompey") | – | **agrees** (told later, under Caesar) |
| 30 | Hyrcanus became priest and prince, without the title of king | – | *Ant.* 20.10.1 ("made him governor of the nation, but forbade him to wear a diadem") | – | **agrees** |
| 30 | Aristobulus and his sons were taken to Rome for a show | – | *Ant.* 14.4.5; *War* 1.7.7 | – | **agrees** (one son, Alexander, escaped on the way; the triumph is not in these places) |
| 30 | Pompey and his generals took much money from Hyrcanus | – | *Ant.* 14.4.5 ("the Romans exacted of us ... above ten thousand talents"); 14.3.2 (bribes of Gabinius and Scaurus, from Aristobulus) | – | **differs:** Josephus does not name Hyrcanus as the payer |
| 30 | The golden vine, a gift of Alexander Jannaeus from the sanctuary, given by Aristobulus, set in a Roman temple | – | *Ant.* 14.3.1 ("'The gift of Alexander, the king of the Jews'"; "the temple of Jupiter Capitolinus") | Mishnah Middot 3:8 (גפן של זהב היתה עומדת) | **agrees**; the link to the vine of the sanctuary is **Krochmal's own inference** |
| 30 | Jonathan, Simon and John made treaties with Rome; the documents are in Maccabees and Josephus | Maccabees; Josephus | *Ant.* 13.5.8 (Jonathan); 13.9.2 (Hyrcanus) | 1 Macc 12:1–4 (Jonathan); 15:15–24 (Simon) | **agrees** |
| 30 | Rashi on Song 6:12: the strife of Hyrcanus and Aristobulus brought Rome | Rashi | – | Rashi on Song of Songs 6:12 (הורקנוס ואריסתובלוס) | **not in Josephus**; confirmed |

Notes on matches that are not plain from the short quotation:

- Row 3: Krochmal's Hebrew has "**החברה השלישית**". Whiston's *War* 2.8.14 has "the Sadducees are those that compose
  the second order". The *War* counts Pharisees first and Sadducees second (2.8.2, 2.8.14); the Essenes are third.
- Row 4: Josephus's names: "this younger Ananus ... was also of the sect of the Sadducees" (*Ant.* 20.9.1).
  For Caiaphas Josephus says only "Joseph Caiaphas was made his successor" (*Ant.* 18.2.2), with no sect named.
- Row 14: the Hebrew has שלמינין; the English renders it "Salina". Megillat Ta'anit makes שלמינין Yannai's queen.
- Row 15 (8,000): Whiston *Ant.* 13.14.2: "the soldiers that had fought against him, being about eight thousand in
  number, ran away by night".

## Where Krochmal differs from his sources

1. **The Hyrcanus–Pharisee story.** He follows Josephus against Kiddushin 66a (the story belongs to Hyrcanus, not
   Yannai), but he equates Eleazar ben Poira with Josephus's Jonathan. In Josephus the man who speaks the slur is
   himself called Eleazar (*Ant.* 13.10.5); the Talmud gives that name to the inciter. He also has the Pharisees
   set "only flogging", where Josephus has "stripes and bonds".
2. **Joshua ben Peraḥiah's flight.** He dates it to John Hyrcanus and cites the Yerushalmi. The Yerushalmi
   (Sanhedrin 6:6) names Judah ben Tabbai; the Bavli (Sanhedrin 107b) names Joshua ben Peraḥiah but dates the
   flight to Yannai's killing of the sages.
3. **The fall of the Temple Mount (63 BCE).** Pompey "spared many" and Absalom was "killed in secret": Josephus
   says only that Pompey admired the priests, that Absalom was taken captive, and that the guilty were beheaded.
4. **The 8,000 fugitives.** In Josephus they are soldiers who had fought Jannaeus and he names no place; Krochmal
   makes them the elite and the Pharisees and sends them to Alexandria (from the Talmud).
5. **The sects' order in the *War*.** He calls the Sadducees the "third" society and says Josephus calls the
   Essenes the "second"; Josephus has them second and third.
6. **Hyrcanus's years and death.** 39 years is in no text of Josephus (31 in *Ant.*, 33 in *War*); his date 206 SE
   is two years earlier than 1 Macc 16:14 + 31 years.
7. **Iturea.** Josephus gives the conquest and the forced circumcision to Aristobulus, not to Antigonus.
8. **Cleopatra.** A small difference only. In Josephus she sends her army against her son Ptolemy (*Ant.* 13.13.2), and then makes "a league of mutual defense" with Alexander (heading of *Ant.* 13.13.1). So "help to Jannaeus" is the effect, not her first purpose.
9. **481 years.** Counted by Josephus from the return from Babylon, not from Zedekiah.
10. **Small points.** Caiaphas and Annas are not called Sadducees by Josephus; Aristobulus under Alexandra was a
    private person (*War*), not a manager of the kingdom; Pompey's money came from the nation, not from Hyrcanus;
    the 800 are not called Pharisees; the "meadow" and the cry "Sword!" are additions. The Tosefta stories he
    places in Yoma are in Sukkah and Parah.

## Not found

- The twelve kings at Damascus (row 26): not in Josephus; not checked in Plutarch.
- Pompey's haste to finish before winter (row 29).
- The cry "Sword!" and the "wide meadow" of Yannai's feast (row 15).
- The name "Shelatsiyon" for Alexandra (row 16), in the sense he gives it; Sifra has שלמצו.
- The Itureans as an Arab tribe (row 13): not in Josephus.
