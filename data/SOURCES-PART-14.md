# Part 14 (Gate 10, third part): sources and fact check

Checked 17-Dec-2026. "Row" is the block of `data/en/part-14.en.txt` (row 1 is the first block). Josephus places are
Whiston's book.chapter.section, read in `corpora\sefaria-en\Josephus\` (*Antiquities*, *War*). Rabbinic, Megillat
Ta'anit, Seder Olam, 1 Maccabees and Bible places were found on disk with `tools\corpus_find.py`; the address is
Sefaria's. A Seleucid year N is given as N − 312/311 (BCE before 312 SE, CE after it).

## What the history in this chapter is built on

Josephus is again the frame. The narrative strands (rows 1–7 and 21–34: Hyrcanus II and Antipater, Crassus, Cassius,
the Parthians, Herod's crown and the siege of 37 BCE, the eagle, the revolts of 4 BCE, Archelaus, the census, the
procurators, Agrippa I, Helena, Cumanus, Felix and the sicarii) follow *Antiquities* 14.6–20.8 in the same order, and
nearly every name and number can be found there; the *War* (books 1–2) adds a few details. Here Krochmal names
Josephus more often than in part 13 (*Ant.* 18.1, 18.2, 18.8, 20.2), but he still retells from memory: the
figures for Crassus's gold, the eight days in Rome, the two legions, the 26 years, the crowning on the Capitol and
Helena's death in Jerusalem are not what Josephus says. The middle of the chapter (rows 8–20) is his own essay on
messianic hope, the lowering of kingship and priesthood, education and the "fences" of the sages; it rests on
rabbinic texts (Yoma 8b, 9b, 71b; Bava Batra 21a; Shabbat 13b–15a; Niddah 34a; Mishnah Sotah 9), on Seder Olam and
Seder Olam Zutta, and on the Bible (Ezra, Nehemiah, Malachi, 1 Chronicles 3). Megillat Ta'anit and its scholion
supply the feast of Herod's death (7 Kislev) and the day of Gasqalgas, and the Pesachim 57a baraita and the Mishnah
(Parah, Makhshirin, Sotah, Yoma, Shekalim) give the rabbinic names of the high priests and the sicarii. By my count
about three fifths of the factual statements come from Josephus, about a quarter from rabbinic and other Jewish
texts, and the rest are his own reasoning: the Seleucid dates (Josephus gives olympiads and consuls only for 40 and
37 BCE), the identifications (Pollio and Sameas = Hillel and Shammai; Ananias son of Nebedeus = Johanan ben Narbai;
the house of Kathros = Simon Cantheras), and the account of three *polemoi*. In my judgement his worst errors are in
the Roman dates after Herod (Archelaus, the end of the procurators, Felix), which run two to three years late.

## Main table

| Row | What Krochmal says (short) | Krochmal's own source | Place in Josephus | Other source, confirmed on disk | Check |
|---|---|---|---|---|---|
| 1 | From 249 SE [64/63 BCE] another 23 years of Hyrcanus as high priest and ruler | – | *Ant.* 20.10.1 ("ruled, besides his first nine years, twenty-four years more") | – | **differs:** Josephus has 24 years; Krochmal's own dates (249 to 272 SE) give 23 |
| 1 | Antipater held the real power; Rome gave him the title *epitropos* | – | *Ant.* 14.8.5 ("so he made him procurator of Judea", by Caesar) | – | **agrees** |
| 1 | His sons governed the districts | – | *Ant.* 14.9.2 (Phasaelus over Jerusalem, Herod over Galilee); *War* 1.10.4 | – | **agrees** |
| 1 | Shemaiah and Avtalyon, of a family of proselytes, headed the two houses; they shunned power and warned the sages to be careful in speech | Avot; Yoma 71b | – (Josephus names only "Pollio the Pharisee, and Sameas", *Ant.* 15.1.1) | Pirkei Avot 1:10 (ושנא את הרבנות), 1:11 (חכמים הזהרו בדבריכם); Yoma 71b:3 (ייתון בני עממין לשלם) | **not in Josephus**; confirmed |
| 1 | Aristobulus and his sons Alexander and Antigonus kept the land in turmoil; once they fled captivity in Rome, once they were set free by others | – | *Ant.* 14.6.1 ("Aristobulus ran away from Rome to Judea"); 14.7.4 (Caesar "freed Aristobulus from his bonds") | – | **agrees** |
| 2 | Caesar's victory over Pompey, his murder, the murderers in the East, then Antony and Octavian | "the history of Rome" | *Ant.* 14.8.1, 14.11.1, 14.12.2–3 | – | **agrees** |
| 2 | Roman governors of Syria extorted money from Judea, then an ally | – | *Ant.* 14.4.5 ("the Romans exacted of us ... above ten thousand talents") | – | **agrees** in general; the detail is Krochmal's |
| 2 | Crassus followed Gabinius, "the second governor of Syria" | – | *War* 1.8.8 ("Crassus came as successor to Gabinius"); *Ant.* 14.5.2 (Gabinius after Scaurus) | – | **agrees** with Josephus's sequence |
| 2 | Crassus needed money against the Parthians; the treasurer Eleazar made terms with him | – | *Ant.* 14.7.1 ("the priest who was guardian of the sacred treasures ... Eleazar") | – | **agrees** |
| 2 | Eleazar gave a gold bar of 7 litrae, hidden under the threshold of the Temple | – | *Ant.* 14.7.1 ("of the weight of three hundred minae"; "contained in a wooden beam that was hollow") | – | **differs:** 300 minae, not 7 litrae; hidden in a hollow beam that held the veils, not under the threshold |
| 2 | Crassus broke his oath and took the rest, worth 15 million gold pieces (18 million in our money) | – | *Ant.* 14.7.1 (2,000 talents of money "and ... all the gold ... eight thousand talents"); *War* 1.8.8 | – | oath broken **agrees**; **differs:** Josephus gives 2,000 + 8,000 talents; the sum in gold pieces is Krochmal's |
| 3 | The treasury was gathered for about a hundred years from the gifts of all the exiles and of kings and nations | Hag 2:9 | *Ant.* 14.7.2 ("all the Jews throughout the habitable earth ... sent their contributions ... from very ancient times") | – | **agrees**; "about a hundred years" is Krochmal's |
| 3 | Pompey had not touched it; Crassus took it about ten years later | – | *Ant.* 14.4.4 ("two thousand talents of sacred money: yet did Pompey touch nothing"); *War* 1.8.8 | – | **agrees** (54 BCE: from general knowledge, not checked against a text) |
| 3 | Crassus fell with all his army before the Parthians | "the histories" | *Ant.* 14.7.3 ("both he himself and all his army perished"); *War* 1.8.8 | – | **agrees** |
| 3 | Cassius taxed the East so hard that four cities were sold as slaves | – | *Ant.* 14.11.2 ("reduced four cities into a state of slavery ... Gophna and Emmaus ... Lydia and Thamna"); *War* 1.11.2 | – | **agrees** |
| 3 | They were freed when Antony and Octavian prevailed | – | *Ant.* 14.12.3 (Antony's letter: those "sold under the spear by Caius Cassius ... may be set free") | – | **agrees** (the letters are Antony's alone) |
| 3 | At each new governor or general the leaders came by hundreds to accuse Antipater's sons | – | *Ant.* 14.12.2 (at Bithynia); 14.13.1 ("a hundred of the most potent of the Jews"); 14.13.2 ("a thousand of the Jews came to Tyre") | – | **agrees** |
| 4 | The accusers were mostly imprisoned and killed | – | *Ant.* 14.13.2 ("the Romans ran upon them with their daggers, and slew some") | – | **agrees** |
| 4 | Antipater and his sons helped each Roman commander with troops, arms and provisions | – | *Ant.* 14.8.1 (Antipater with Caesar in Egypt); 14.11.2 (Herod raises Cassius's tribute) | – | **agrees** |
| 4 | In 272 SE [41/40 BCE] the Parthians took Syria and made Antigonus king | – | *Ant.* 14.13.3–10; 20.10.1 ("Barzapharnes and Pacorus ... made Antigonus ... king") | – | **agrees**; Josephus gives no year here (Herod's crown, 40 BCE, follows: *Ant.* 14.14.5) |
| 4 | Antigonus was then the only one left of Aristobulus's seed in Judea | – | *Ant.* 14.7.4 (Aristobulus poisoned, Alexander beheaded) | – | **Krochmal's own inference**, consistent with Josephus |
| 4 | At Antigonus's request the Parthians seized Hyrcanus and cut off his ears, so he could not serve as priest | – | *Ant.* 14.13.10 ("he cut off his ears"); *War* 1.13.9 ("Antigonus himself also bit off Hyrcanus's ears") | – | **differs:** Antigonus did it himself; the reason (the law of blemishes) **agrees** |
| 4 | Hyrcanus was led to Babylon, honoured by its Jews, and later went back to Herod of his own will | – | *Ant.* 15.2.2 ("a habitation at Babylon ... These Jews honored Hyrcanus"); 15.2.3 ("did Hyrcanus still desire to depart") | – | **agrees** |
| 4 | The Parthians killed Phasael, governor of Jerusalem, Antipater's firstborn | – | *Ant.* 14.13.10 ("he dashed his head against a great stone"; or poisoned by Antigonus's physicians) | – | **differs:** Josephus says he killed himself (or was poisoned by Antigonus); he was taken by the Parthians (⚠ note 4:1) |
| 4 | Antipater had died earlier | – | *Ant.* 14.11.4 (poisoned by the butler of Hyrcanus, at Malichus's instigation) | – | **agrees** |
| 4 | Herod put his wives and children in a fortress of Idumea under his brother Joseph | – | *Ant.* 14.13.8–9 ("the place Masada ... placed there his wives"); 14.14.6 ("Joseph, Herod's brother") | – | **agrees**; Josephus names Masada |
| 4 | He fled alone by way of Alexandria to Rome, expecting Rome to win back the East | – | *Ant.* 14.14.2–3 (Pelusium, Alexandria, Rhodes, Brundusium, Rome) | – | route **agrees**; the motive is **Krochmal's own inference** |
| 5 | Herod meant to ask the rule for the boy Aristobulus, grandson of both brothers | – | *Ant.* 14.14.5 ("intended to desire it for his wife's brother, who was grandson by his father to Aristobulus, and to Hyrcanus by his mother") | – | **agrees** |
| 5 | Hyrcanus's daughter was the wife of Alexander son of Aristobulus, who was killed before his brother reigned | – | *Ant.* 14.12.1 (Mariamne, "daughter of Alexander ... and the granddaughter of Hyrcanus"); 14.7.4 (Scipio beheads Alexander) | – | **agrees** |
| 5 | The senate wanted a strong friend of Rome in Judea against the Parthians, not a Hasmonean | – | *Ant.* 14.14.4 ("it was for their advantage in the Parthian war that Herod should be king"); 14.14.5 (Romans "used to bestow it on some of the royal family") | – | **agrees** |
| 5 | They led him to the Capitol and set a royal crown on his head | – | *Ant.* 14.14.5 ("went out of the senate house with Herod between them ... to offer sacrifices, and to lay up their decrees in the capitol") | – | **differs:** a procession to the Capitol to sacrifice; no crowning |
| 5 | "Antigonus" and Augustus and the senators proclaimed him king | – | *Ant.* 14.14.4–5 (Antony and Caesar) | – | **differs:** Antony, not Antigonus (⚠ note 5:1) |
| 5 | This was in 273 SE [40/39 BCE] | – | *Ant.* 14.14.5 ("the hundred and eighty-fourth olympiad, when Caius Domitius Calvinus was consul the second time, and Caius Asinius Pollio") | – | **agrees** (40 BCE) |
| 5 | Herod stayed in Rome only eight days | – | *Ant.* 14.14.5 ("departed out of Italy in so few days as seven in all") | – | **differs:** seven days |
| 5 | He took two Roman legions back with him | – | *Ant.* 14.15.7 (Ventidius later sent Macheras "with two legions"); 14.15.9 (Sosius "sent two legions before into Judea") | – | **differs:** he came back without legions; Roman legions came later, twice |
| 5 | Antigonus bribed the Roman generals to hold back their help | – | *Ant.* 14.14.6 (Ventidius); 14.15.7 (Macheras "at the instigation of Antigonus") | – | **agrees** |
| 5 | Sosius, governor of Syria, came with an army; they besieged Jerusalem | – | *Ant.* 14.15.9; 14.16.1 | – | **agrees** |
| 6 | Antigonus stored food and arms and burned the siege engines | – | *Ant.* 14.16.2 ("burnt not only those engines that were not yet perfected, but those that were") | – | **agrees** |
| 6 | The lower city fell after about two months; the defenders held the upper city and the Temple mount | – | *Ant.* 14.16.2 ("the first wall was taken in forty days, and the second in fifteen more"; "fled into the inner court of the temple, and into the upper city") | – | **agrees** (55 days) |
| 6 | Herod called them to peace and sent cattle and sheep for the sanctuary | – | *Ant.* 14.16.2 ("permit them to bring in beasts for sacrifices, which Herod granted") | – | **agrees** in substance; in Josephus the besieged asked and Herod allowed it |
| 6 | When they refused, the Romans took the rest and killed in their wrath | – | *Ant.* 14.16.2 ("by the rage of the Romans at the long duration of the siege") | – | **agrees** |
| 6 | Herod killed his enemies, among them sages and elders of the Sanhedrin of the three sects | – | *Ant.* 14.9.4 ("he slew all the members of this Sanhedrim"); 15.1.2 ("slew forty-five of the principal men of Antigonus's party") | Bava Batra 3b:16 (קטלינהו לכולהו רבנן) | **agrees**; "of the three sects" is Krochmal's |
| 6 | Herod asked the army to stop killing, so as not to be king of a desert, and paid every soldier from his own money | – | *Ant.* 14.16.3 ("leave him king of a desert"; "he would give every one their reward out of his own money") | – | **agrees** |
| 6 | Sosius and his officers gave gifts to the Temple treasury, empty since Crassus | – | *Ant.* 14.16.4 ("Sosius had dedicated a crown of gold to God") | – | **agrees** for Sosius; the officers' gifts and the empty treasury are Krochmal's |
| 6 | The city fell in 275 SE [38/37 BCE] | – | *Ant.* 14.16.4 ("Marcus Agrippa and Caninius Gallus were consuls ... the hundred eighty and fifth olympiad") | – | **agrees** (37 BCE) |
| 6 | 26 years after Pompey took it, 105 years before the destruction | – | *Ant.* 14.16.4 ("this was after twenty-seven years' time", on the same fast day) | – | **differs:** 27 years in Josephus; the 105 years follow from his own destruction year (380 SE) |
| 6 | Antigonus reigned three years and three months | – | *Ant.* 20.10.1 ("when he had reigned three years and three months") | – | **agrees** |
| 6 | He threw himself before Sosius, who mocked him | – | *Ant.* 14.16.2 ("fell down at the feet of Sosius ... called him Antigone") | – | **agrees** |
| 6 | He was judged by the Romans and put to death | – | *Ant.* 14.16.4; 15.1.2 (Antony "resolved to behead him at Antioch", after Herod's bribes) | – | **agrees** |
| 6 | Hasmonean rule from 171 SE [142/141 BCE], when the people gave Simon the presidency, to 275: 103 full years, as in *Seder Olam* | *Seder Olam* | *Ant.* 14.16.4 ("a hundred twenty and six years after it was first set up") | Seder Olam Rabbah 30:1 (מלכות בית חשמונאי מאה ושלש); 1 Macc 13:41–42 (year 170, "first year of Simon"); 1 Macc 14:27 (decree of Elul 172) | 103 **agrees** with Seder Olam; **differs** from Josephus (126). 171 is in neither 1 Macc date (170 or 172) |
| 7 | The new kings were proselytes, Ashkelonites of Idumean stock, converted under John Hyrcanus | – | *Ant.* 14.1.3 ("an Idumean, called Antipater"); 13.9.1 (the Idumeans circumcised under Hyrcanus) | – | Idumean and converted **agree**; "Ashkelonites" is **not in Josephus** (a Christian tradition: from general knowledge, not checked against a text) |
| 7 | Herod was called "the Great" | – | *Ant.* 18.5.4 ("Herod the Great had two daughters"; Sefaria's segment 18.5.5) | – | **agrees** (as an epithet; "by his friends" is Krochmal's) |
| 7 | He widened Israel's border and subdued the neighbours | – | *Ant.* 15.10.1–3 (Trachonitis, Batanea, the land of Zenodorus) | – | **agrees** |
| 7 | His help to Rome was not a fixed tax and stopped under Augustus; Rome did not touch internal government | – | – | – | **Krochmal's own inference** |
| 7 | He rebuilt the Temple with great beauty | – | *Ant.* 15.11.1–3 | – | **agrees** |
| 8 | Josephus is the only writer of the period | – | – | – | **Krochmal's own inference** (a general statement) |
| 8 | "The former, whose sin was revealed, had their end revealed"; the hidden sin is causeless hatred | Yoma 9b | – | Yoma 9b:12 (ראשונים שנתגלה עונם נתגלה קצם) | **not in Josephus**; confirmed |
| 9 | The returning exiles waited for a priest with Urim and Thummim; Malachi's messenger | Ezra, Nehemiah, Malachi | – | Ezra 2:63; Neh 7:65; Mal 3:1, 3:3 | **not in Josephus**; confirmed |
| 9 | Ezra and the covenant: "we are slaves" | Ezra 9:9; Neh 9:36 | – | Ezra 9:9; Neh 9:36; Neh 10:1 | **not in Josephus**; wording of Ezra 9:9 differs (⚠ note 9:1) |
| 10 | Sanballat's charge: Nehemiah set up prophets to proclaim "a king in Judah" | Nehemiah | – | Neh 6:6–7 | **not in Josephus**; confirmed |
| 10 | 1 Chronicles 3 lists seven, or nearer ten, generations after Zerubbabel | 1 Chr 3:19–20 | – | 1 Chr 3:19–24 (Hananiah, Jeshaiah, Rephaiah, Arnan, Obadiah, Shecaniah, Shemaiah, Neariah, Elioenai, his seven sons) | **agrees** (ten if the names of 3:21 are read as successive generations); the list runs to 3:24 (⚠ note 10:1) |
| 11 | The Davidic house in Babylon had exilarchs while the Temple stood and after | *Seder Olam Zutta* | – | Seder Olam Zutta 8:1–9:1 (Zerubbabel's line, generation by generation, to the Persian era) | **not in Josephus**; confirmed |
| 11 | Herod was of the seed of Jacob on his mother's side only | – | *Ant.* 14.7.3 (Cypros, a woman of the Idumeans); *War* 1.8.9 ("a wife of an eminent family among the Arabians, whose name was Cypros") | – | **differs:** Josephus makes his mother an Idumean or an Arab, not a Jew |
| 11 | The Herodians did good in famine and earthquake | – | *Ant.* 15.9.1–2 (Herod's corn in the famine); 15.5.2 (the earthquake) | – | famine **agrees**; for the earthquake Josephus tells of no relief |
| 11 | Herod told the people that the Hasmoneans did nothing for the Temple in the 125 years of their rule | – | *Ant.* 15.11.1 ("nor let any one condemn our fathers ... it was not their fault"; Cyrus, Darius, "the Macedonians") | – | **differs:** Herod excuses the builders of the Second Temple and names no Hasmoneans and no 125 years |
| 12 | The Herodians protected the Jews of the Roman world | – | *Ant.* 16.2.3–5 (Herod and Nicolaus before Agrippa for the Jews of Ionia) | – | **agrees** |
| 12 | Rome kept moving the rule from one Herodian to another | – | *Ant.* 17.11.4; 18.6.10; 19.5.1; 20.5.2 | – | **agrees** |
| 13 | After the Hasmoneans the high priests were set up and removed by Herod, his heirs and the Roman governors | – | *Ant.* 20.10.1 ("made certain men to be so that were of no eminent families"; "twenty-eight; the time ... a hundred and seven years") | – | **agrees** |
| 13 | The high priests' chamber was first called the chamber of the *bouleutai*, then of the *paredroi*, who are changed month by month | cf. Yoma 8b | – | Yoma 8b:6 (בתחלה היו קורין אותה לשכת בלווטי ... ומחליפין אותה כל שנים עשר חודש); Yerushalmi Yoma 1:1:19 | **not in Josephus**; **differs:** the Gemara says the *paredroi* were changed every twelve months, not every month |
| 13 | The messianic hope grew in every sect, Samaritans too | – | – | – | **Krochmal's own inference** |
| 14 | The messianic tumults began right after Herod's death and lasted to Bar Kokhba | – | *Ant.* 17.10.4–8 (4 BCE) | – | **agrees** for the start; the rest is told in later chapters |
| 14 | Thirty years of war from 245 SE [68/67 BCE], when the Hasmonean quarrel began, to 275 | – | *Ant.* 14.1.2 (Hyrcanus begins in 69 BCE) | – | **differs** from Josephus by a year or two, and from Krochmal's own 243 SE in part 13. Modern dating: 67 BCE (from general knowledge, not checked against a text) |
| 14 | Shemaiah and Avtalyon headed the two councils under Hyrcanus son of Jannaeus; after them the academies dwindled | – | – | Pirkei Avot 1:10–11 | **not in Josephus**; the decline is **Krochmal's own inference** |
| 14 | When the city fell Herod killed most of the sages, his opponents | – | *Ant.* 14.9.4; 15.1.2 | Bava Batra 3b:16 (only Bava ben Buta spared) | **agrees** |
| 15 | They had pursued him over his killing of Hezekiah, a band leader who raided Rome's allies | – | *Ant.* 14.9.2 ("Hezekiah, a captain of a band of robbers, who overran the neighboring parts of Syria"); 14.9.3–5 (the trial) | – | **agrees** |
| 15 | Herod spared Hillel and Shammai, who advised opening the city to him | – | *Ant.* 15.1.1 ("Pollio the Pharisee, and Sameas ... advised the citizens to receive Herod"); 14.9.4 (Sameas spared) | Bava Batra 3b:16 (Herod spares only Bava ben Buta) | **differs:** Josephus names Pollio and Sameas; Hillel = Pollio and Shammai = Sameas is **Krochmal's own inference** (in the Talmud only Bava ben Buta is spared) |
| 15 | The wars caused the "first forgetting" of the traditions | – | – | – | **Krochmal's own inference** |
| 16 | Simeon ben Shetaḥ ordained that children go to school | – | – | Yerushalmi Ketubot 8:11:5 (ושיהו התינוקות הולכין לבית הספר) | **not in Josephus**; confirmed |
| 16 | Rav's baraita: schools were founded step by step, for children of six and seven, until Joshua ben Gamla spread them | Bava Batra 21 | – | Bava Batra 21a:3–4 (בירושלים ... עד שבא יהושע בן גמלא) | **not in Josephus**; confirmed |
| 16 | Joshua ben Gamla, a high priest, was killed by the Zealots in the war | – | *War* 4.3.9 ("Jesus the son of Gamalas"); 4.5.2 (the Idumeans "sought for the high priests ... slew them") | – | **agrees**; Josephus has him killed by the Idumeans whom the Zealots called in |
| 16 | "Torah before worship" in Simeon the Just's saying | Avot | – | Pirkei Avot 1:2 | **not in Josephus** |
| 17 | The decree of the eighteen things was made at the start of Herod's reign | – | – | Tosefta Shabbat (Lieberman) 1:16; Yerushalmi Shabbat 1:4:4 (שמונה עשר דבר גזרו) | **not in Josephus**; the date is **Krochmal's own inference** |
| 17 | The court of "eighty years before the destruction" decreed near Herod's death | Shabbat 15a | – | Shabbat 15a:9 (שמנים שנה עד שלא חרב הבית גזרו טומאה על ארץ העמים) | **not in Josephus**; confirmed (80 years before 70 CE is c. 10 BCE) |
| 17 | Decrees after each war until the destruction | Sotah ch. 9 | – | Mishnah Sotah 9:14 (בפולמוס של אספסינוס ... של טיטוס ... האחרון) | **not in Josephus**; confirmed |
| 17 | The great sent their children to Rome | – | *Ant.* 15.10.1 (Herod sends his sons Alexander and Aristobulus to Rome) | – | **agrees** (Josephus speaks of Herod's sons) |
| 17 | Herod built theatres and games in Jerusalem, Damascus, Caesarea | – | *Ant.* 15.8.1 ("built a theater at Jerusalem"); *War* 1.21.11 ("theatres at Sidon and Damascus"); *Ant.* 15.9.6 (Caesarea) | – | **agrees** |
| 19 | Zealots who called the moderate "slaves to idolaters" came out of the sages' own disciples | Josephus | *Ant.* 18.1.1 (Judas and Sadduc call the census "an introduction to slavery"); 18.1.6 | – | **agrees** in general |
| 20 | The sages decreed that gentiles be like those with a flux | cf. Niddah 34a | – | Shabbat 83a:3 and Rashi on Niddah 34a:5 (גזרו עליהן שיהו כזבין לכל דבריהן) | **not in Josephus**; confirmed |
| 20 | The Romans called the Jews haters of mankind, *odium generis humani* | "their writings" | – | – | **not in Josephus**; the phrase is Tacitus's, said of the Christians (*Annals* 15.44) (from general knowledge, not checked against a text) |
| 21 | Judah son of Sariphaeus and Matthias son of Margalothus, Pharisee teachers, incited their pupils | – | *Ant.* 17.6.2 ("Judas, the son of Saripheus, and Matthias, the son of Margalothus ... interpreters of the Jewish laws") | – | **agrees** |
| 21 | They pulled down the eagle that Herod set over the eastern gate | – | *Ant.* 17.6.2 ("over the great gate of the temple a large golden eagle") | – | **agrees**; Josephus says the great gate, not the eastern |
| 21 | Forty were seized; the king burned them and their teachers | – | *Ant.* 17.6.3 ("no fewer than forty of the young men"); 17.6.4 ("burnt the other Matthias ... with his companions, alive") | – | **agrees** |
| 21 | He removed Matthias the high priest and appointed Joezer, his wife's brother | – | *Ant.* 17.6.4 ("Joazar, who was Matthias's wife's brother") | – | **agrees** |
| 21 | Herod's death day, 7 Kislev, was made a feast in Megillat Ta'anit | Megillat Ta'anit | – | Megillat Ta'anit, Kislev (בשבעה בו י"ט ... יום שמת הורדוס) | **not in Josephus**; confirmed (the day of death is in the scholion) |
| 21 | Only for Jannaeus and Herod was this done | – | – | Megillat Ta'anit, Shevat 2 (scholion: בראשון מת הורדוס ובזה מת ינאי המלך) | **agrees** with the scholion |
| 21 | The people demanded of Archelaus the blood of those who were burned | – | *Ant.* 17.9.1 ("lamented Matthias ... desired of Archelaus ... punishment") | – | **agrees** |
| 21 | Varus sent Sabinus with one legion to Jerusalem; he sat in the citadel and oppressed them | – | *Ant.* 17.10.1 (Varus left "one legion of his army at Jerusalem"; "Sabinus, Caesar's procurator, staid behind") | – | **differs** a little: Sabinus was Caesar's procurator, not Varus's envoy; Varus left the legion |
| 21 | Revolt before Pentecost; much blood; the outer chambers of the Temple mount burned | – | *Ant.* 17.10.2 ("on the approach of pentecost"; "set fire to the cloisters") | – | **agrees** |
| 21 | The people besieged Sabinus; Herod's captains saved him | – | *Ant.* 17.10.2–3 ("Rufus and Gratus, who had three thousand of the most warlike of Herod's army") | – | **agrees** |
| 21 | Judah, son of that Gaulanite Hezekiah whom Herod killed, took Sepphoris | – | *Ant.* 17.10.5 ("Judas, the son of that Ezekias who had been head of the robbers") | – | **agrees**; "Gaulanite" is **not in Josephus** for Hezekiah (it is Josephus's word for Judas of the census, *Ant.* 18.1.1) |
| 21 | Simon, Herod's slave, a tall man, seized the palace at Jericho | – | *Ant.* 17.10.6 ("a slave of Herod ... of a tall and robust body ... burnt down the royal palace at Jericho") | – | **agrees** (he burned it) |
| 21 | Athronges, a shepherd, and his four brothers raised an army round Emmaus | – | *Ant.* 17.10.7 ("He had also four brethren"; "attacked a company of Romans at Emmaus") | – | **agrees** |
| 22 | All the rebels said Rome's time to fall had come | – | *Ant.* 17.10.8 ("he was created a king immediately") | – | **Krochmal's own inference**; Josephus speaks of men who made themselves kings |
| 22 | Varus came with two legions and the neighbours Tyre, Sidon and the Arabs | – | *Ant.* 17.10.9 ("the two other legions"; "The citizens of Berytus ... fifteen hundred"; Aretas) | – | two legions **agree**; **differs:** Berytus and Aretas of Arabia, not Tyre and Sidon |
| 22 | He crucified 2,000; many were sold as slaves; much plunder and burning | – | *Ant.* 17.10.10 ("crucified ... two thousand"); 17.10.9 (Sepphoris "made its inhabitants slaves, and burnt the city"; Emmaus burnt) | – | **agrees** |
| 22 | From then the rebels were called Zealots, most of them pious Pharisees | – | *War* 2.22.1 ("those that had the name of zealots", in 66 CE); *Ant.* 18.1.6 (Judas's sect agrees with the Pharisees) | – | **differs:** Josephus first uses the name for the party of 66 CE |
| 22 | This first revolt was in 308 SE [5/4 BCE], 72 years before the destruction | – | *Ant.* 17.8.1 (Herod reigned 37 years from his crown in 40 BCE) | – | **agrees** (4 BCE) |
| 22 | The sages counted three *polemoi*: of Sabinus, of Vespasian and Titus, of Trajan and Hadrian | Mishnah Sotah end; *Seder Olam* | – | Mishnah Sotah 9:14 (Vespasian, Titus, "the last"); Seder Olam Rabbah 30:1 (מפולמוס של אסוירוס ... של אספסינוס ... של טיטוס) | **differs:** no source names a *polemos* of Sabinus; Seder Olam's first is of "Asverus" (⚠ note 22:1) |
| 23 | Herod's will divided the kingdom, on condition that Augustus confirm it; he left Augustus great wealth | – | *Ant.* 17.8.1; 17.11.5 ("all that was bequeathed to himself ... one thousand five hundred talents") | – | **agrees** |
| 23 | Envoys of the Jewish elders pleaded against the whole family before Augustus in the temple of Apollo | – | *Ant.* 17.11.1 ("in the temple of Apollo") | – | **agrees** |
| 23 | Archelaus was made ethnarch, not king, over Judea and Samaria with Jerusalem, Joppa, Caesarea, Sebaste | – | *Ant.* 17.11.4 ("ethnarch of the one half"; "Strato's Tower and Sebaste, with Joppa and Jerusalem") | – | **agrees** (Josephus adds Idumea) |
| 23 | Antipas tetrarch of Galilee "and Bashan"; Philip of Gaulanitis, Trachonitis, Batanaea and Paneas | – | *Ant.* 17.11.4 (Antipas: "Peres and Galilee"; Philip: "Batanea, with Trachonitis, as well as Auranitis, with ... the House of Zenodorus") | – | **differs** for Antipas: Peraea, not Bashan (⚠ note 23:1); Philip **agrees** |
| 23 | Salome got Jamnia, Azotus and Phasaelis; Augustus gave his legacy back to the sons | – | *Ant.* 17.11.5 ("Jamnia, and Ashdod, and Phasaelis"; "granted all that was bequeathed to himself to the king's sons") | – | **agrees** |
| 23 | Archelaus was removed in 320 SE [8/9 CE] and banished to Gaul | – | *Ant.* 17.13.2 ("in the tenth year ... appointed Vienna, a city of Gaul"); *War* 2.7.3 ("ninth year"); *Ant.* 18.2.1 (census "in the thirty-seventh year of Caesar's victory ... at Actium") | – | Gaul **agrees**; **differs:** Josephus's figures give 6 CE (317/318 SE). Modern dating: 6 CE (from general knowledge, not checked against a text) |
| 24 | Judea became a province under the governor of Syria, with a procurator | – | *Ant.* 18.1.1 ("Judea, which was now added to the province of Syria"; Coponius "to have the supreme power") | – | **agrees** |
| 24 | Internal government was left to the chief priests and elders | – | *Ant.* 20.10.1 ("the government became an aristocracy, and the high priests were intrusted with a dominion") | – | **agrees** |
| 24 | The great of Herod's house later had authority over the Temple and the high priests | – | *Ant.* 20.1.3 (Herod of Chalcis gets "the choice of the high priests") | – | **agrees** |
| 24 | 45 years under Herod and his son; the province began 60 years before the destruction | – | – | – | **Krochmal's own inference** (275 to 320 and 320 to 380 SE) |
| 24 | That year a registered poll tax began | – | *Ant.* 18.1.1 ("to take an account of their substance") | – | **agrees** |
| 24 | Judah the Galilean and Zadok, Pharisees, founded the sect of the Galileans | *Ant.* 18.1.1, 18.1.6 | *Ant.* 18.1.1 ("Judas, a Gaulonite ... Sadduc, a Pharisee"); 18.1.6 ("the fourth sect of Jewish philosophy, Judas the Galilean was the author") | – | **agrees**; Josephus calls it the "fourth sect", not "Galileans" |
| 24 | They ignored the high priest Joezer, who counselled submission | – | *Ant.* 18.1.1 ("by the persuasion of Joazar ... high priest") | – | **agrees** |
| 24 | A debate with them remains in Mishnah Yadayim | Yadayim | – | Mishnah Yadayim 4:8 (צדוקי גלילי ... המושל עם משה) | **not in Josephus**; confirmed |
| 24 | Josephus says he would fear to tell their endurance had the Romans not seen it | Josephus | *Ant.* 18.1.6 | – | **differs** (⚠ note 24:1) |
| 25 | The procurators ruled to 349 SE [37/38 CE], 29 years; their names are in Josephus | *Ant.* 18.2.2 | *Ant.* 18.2.2 (Coponius, Ambivius, Rufus, Gratus, Pilate); 18.4.2 (Marcellus); 18.6.10 (Gaius "sent Marullus to be procurator of Judea") | – | names **agree**; **differs:** procurators went on under Gaius to 41 CE |
| 25 | High priests: Joezer son of Boethus, Eleazar his brother, Joshua son of Sie | – | *Ant.* 17.13.1 ("Eleazar his brother"; "Jesus, the son of Sie") | – | **agrees** |
| 25 | Then Ḥanan son of Seth; in his time the Samaritans defiled the Temple with human bones and the service stopped until it was cleansed | – | *Ant.* 18.2.1 ("Ananus, the son of Seth"); 18.2.2 (under Coponius "threw about dead men's bodies, in the cloisters") | – | **agrees** for the bones; **differs:** Josephus says the Jews then kept the Samaritans out, not that the service stopped |
| 25 | Then Ishmael son of Phiabi, Eleazar son of Ḥanin, Simon son of Kimhit, Jonathan son of Ḥanin, Theophilus his brother | – | *Ant.* 18.2.2 (Ismael, Eleazar, Simon son of Camithus, "Joseph Caiaphas"); 18.4.3 (Jonathan); 18.5.3 (Theophilus) | – | **agrees**, but Krochmal leaves out Joseph Caiaphas |
| 25 | Ishmael son of Phiabi is called "a disciple of Phinehas" | – | – | Pesachim 57a:10 (ישמעאל בן פיאכי תלמידו של פנחס) | **not in Josephus**; confirmed |
| 25 | Hence the Mishnah's "sons of high priests" and "the serving priest and the priest who has passed" | cf. Mishnah Megillah 1:9 | – | Mishnah Ketubot 13:1 (בני כהנים גדולים); Mishnah Megillah 1:9; Horayot 3:4 | **not in Josephus**; confirmed |
| 25 | The baraita of Abba Saul ben Batnit in the name of Abba Joseph ben Ḥanin: "Woe is me because of the house of Boethus ..." | Tosefta Menachot 13; Pesachim 57a | – | Pesachim 57a:8 (משום אבא יוסף בן חנין אוי לי מבית בייתוס); Tosefta Menachot 13:4 | **not in Josephus**; confirmed in Pesachim; the Tosefta gives the second name as Abba Yosi ben Yoḥanan of Jerusalem |
| 26 | The house of Kathros is Simon son of Kantheras, whom Agrippa appointed | – | *Ant.* 19.6.2 ("Simon the son of Boethus, whose name was also Cantheras") | Pesachim 57a:8 (בית קתרוס) | appointment **agrees**; the identification is **Krochmal's own inference** |
| 26 | "They used to buy it for money" | "our sages" | – | Yoma 8b:6 (שנותנין עליו ממון לכהונה) | **not in Josephus**; confirmed in sense |
| 26 | Simeon son of Hillel was head of the council | – | – | Shabbat 15a:10 (הלל ושמעון גמליאל ושמעון נהגו נשיאותן) | **not in Josephus**; confirmed |
| 26 | "The last procurator" brought standards with the emperor's image into Jerusalem; the elders went to Caesarea; he gave way | – | *Ant.* 18.3.1 ("Pilate ... introduced Caesar's effigies, which were upon the ensigns") | – | **agrees** for Pilate; **differs:** Pilate was not the last (Marcellus and Marullus followed, *Ant.* 18.4.2, 18.6.10) |
| 26 | He spent Temple money on an aqueduct; zealots resisted and much blood was shed | – | *Ant.* 18.3.2 ("a current of water ... with the sacred money"; "a great number of them slain") | – | **agrees**; "zealots" is Krochmal's word (Josephus: "many ten thousands of the people") |
| 26 | Then the Mishnah was taught: the water channel and city walls come from the remainder of the chamber; Herod had paid from his own purse | – | – | Mishnah Shekalim 4:2 (ואמת המים וחומת העיר ומגדלותיה ... משירי הלשכה) | Mishnah confirmed; the link to Pilate is **Krochmal's own inference** |
| 26 | Antipas built Tiberias, named for the emperor | – | *Ant.* 18.2.3 ("built a city of the same name with him, and called it Tiberias") | – | **agrees** |
| 26 | In 349 SE, when Tiberius died, Vitellius passed through, lifted the heavy taxes and gave back the vestments kept in Antonia | – | *Ant.* 18.4.3 (at Passover: "released the inhabitants of Jerusalem from all the taxes upon the fruits"; vestments "laid up in the tower of Antonia"); 18.5.3 (later visit, at the news of Tiberius's death) | – | **agrees** in content; **differs** in time: the remission and the vestments came at the earlier visit, before Tiberius died |
| 27 | Gaius ("Gasqalgas") raised Agrippa, his childhood friend, over most of Herod's land | – | *Ant.* 18.6.10 ("put a diadem upon his head, and appointed him to be king of the tetrarchy of Philip"); 18.7.2 | Megillat Ta'anit, Shevat 5 (גסקלגס); Sotah 33a:8 | **agrees**; the name is the rabbinic one |
| 27 | Gaius wanted his statue in the Temple; the whole nation resisted; Petronius gave way at the risk of his life until Gaius was killed | *Ant.* 18.8.2–9 | *Ant.* 18.8.2–9 ("Petronius escaped that danger of death"); 18.8.1 (Alexandria) | Megillat Ta'anit, Shevat 4–5 (בטילת עבידתא דאמר סנאה להיתאה להיכלא) | **agrees** |
| 27 | Megillat Ta'anit made 22 Tammuz a day of joy for it | Megillat Ta'anit | – | Megillat Ta'anit, Shevat 4 (בעשרין ותרין ביה, in Shevat) | **differs:** 22 Shevat (⚠ note 27:1) |
| 27 | Agrippa worked to turn the emperor back | – | *Ant.* 18.8.7 | – | **agrees** |
| 27 | Claudius, emperor in 353 SE [41/42 CE], added the name of king | – | *Ant.* 19.5.1 ("confirmed that kingdom to Agrippa which Caius had given him"; added "Judea and Samaria") | – | year **agrees** (41 CE); **differs:** the royal title came from Gaius (*Ant.* 18.6.10); Claudius added Judea and Samaria |
| 27 | Agrippa came home in 354 SE [42/43 CE], reigned over the whole land, sacrificed, and hung up Gaius's gold chain | – | *Ant.* 19.6.1 ("the golden chain which had been given him by Caius ... he hung it up within the limits of the temple") | – | deeds **agree**; **differs:** in Josephus he returned at once, in 41 CE |
| 28 | A Pharisee named Simon reviled Agrippa for the games; the king seated him beside him in the theatre at Caesarea and asked what was against the law; Simon fell at his feet and was forgiven | – | *Ant.* 19.7.4 ("accuse him as not living holily ... excluded out of the temple"; "he bid him sit down by him"; "begged his pardon") | – | **agrees** in the story; **differs:** the charge was that he was not pure enough for the Temple, not the games |
| 28 | Agrippa kept the law like the Pharisees, and the Mishnah praised him | Yoma 20b; Ketubot 17a; Sotah ch. 7 | *Ant.* 19.7.3 ("exactly careful in the observance of the laws of his country") | Mishnah Sotah 7:8 (אחינו אתה); Ketubot 17a:9; Yoma 20b (Agrippa hears Gvini the crier) | **agrees** |
| 28 | He won charters for the Jews of the empire, engraved on bronze tablets | – | *Ant.* 19.5.2–3 ("engraven on tables by the magistrates of the cities") | – | **agrees**; "bronze" is Krochmal's |
| 28 | An academy was set up at Yavneh in those quiet years | – | – | – | **not in Josephus**; **Krochmal's own inference** |
| 29 | The title Rabban and the chairs of the sages began then; Yoma, Shekalim and Tamid were fixed then | – | – | – | **Krochmal's own inference** (not checked) |
| 29 | Rabban Gamaliel the Elder, son of Simeon son of Hillel, was president | – | – | Shabbat 15a:10; Mishnah Gittin 4:2 (רבן גמליאל הזקן) | **not in Josephus**; confirmed |
| 29 | His great-grandson: "a thousand children in my father's house, five hundred learned Torah and five hundred Greek wisdom" | Bava Kamma ch. 3 | – | Bava Kamma 83a:2; Sotah 49b:13 | **not in Josephus**; confirmed (the place is 83a: ⚠ note 29:1) |
| 30 | Josephus is the proof that priests' sons learned Greek | – | *Ant.* 20.11.2 ("taken a great deal of pains to obtain the learning of the Greeks") | – | **agrees** |
| 30 | Gamaliel the Elder fixed the month by sight and calculation | – | – | Mishnah Rosh Hashanah 2:8 (דמות צורות לבנות היו לו לרבן גמליאל, at Yavneh) | **not in Josephus**; **differs:** the Mishnah of the moon shapes belongs to Rabban Gamaliel of Yavneh |
| 30 | He wrote the letters on the intercalation to the exiles in Babylon and Media | – | – | Sanhedrin 11b:4 (לאחנא בני גלוותא בבבל ולאחנא דבמדי) | **not in Josephus**; confirmed |
| 30 | He was Paul's teacher, and in the Sanhedrin he counselled against persecuting the apostles | Acts | – | – | **not in Josephus**; Acts 5:34, 22:3 (from general knowledge, not checked against a text) |
| 30 | The blessing against the sects was ordained in his days and before | – | – | Berakhot 28b:23 (before Rabban Gamaliel at Yavneh; שמואל הקטן) | **not in Josephus**; **differs:** the Talmud puts it at Yavneh under Gamaliel II |
| 30 | Agrippa's kingship was held cheap by the governors and the Greeks | – | *Ant.* 19.8.1 (Marcus, president of Syria, breaks up his meeting of kings); 19.9.1 (Caesarea and Sebaste insult him after his death) | Sotah 47b:21 (ומלכותא אזלא ונולא) | **agrees**; the saying is in a baraita of the Gemara, not in the Mishnah |
| 31 | Agrippa died suddenly in 356 SE [44/45 CE] while his son was a boy; Judea again became a province | – | *Ant.* 19.8.2 ("in the fifty-fourth year of his age, and in the seventh year of his reign"); 19.9.1 ("a youth in the seventeenth year of his age"); 19.9.2 | – | **agrees** (44 CE) |
| 31 | His high priests: Simon son of Kantheras, Matthias son of Ḥanin, Elioenai son of ha-Kof | – | *Ant.* 19.6.2; 19.6.4; 19.8.1 ("Elioneus, the son of Cantheras") | Mishnah Parah 3:5 (אליהועיני בן הקוף) | **agrees**; Josephus calls Elioneus son of Cantheras; "ha-Kof" is the Mishnah's name |
| 31 | Seven procurators in the last 24 years | – | *Ant.* 20.1.1 (Fadus); 20.5.2 (Tiberius Alexander, Cumanus); 20.7.1 (Felix); 20.8.9 (Festus); 20.9.1 (Albinus); 18.1.6 (Gessius Florus) | – | **agrees** |
| 31 | Fadus wanted the vestments back in Antonia; priests and the young Agrippa went to Rome; Claudius agreed with them | – | *Ant.* 20.1.1–2 ("bade them to return their thanks to Agrippa") | – | **agrees** |
| 31 | Herod, Agrippa's brother, of Chalcis, got the Temple and the high priests, and appointed Joseph son of Kimhit | – | *Ant.* 20.1.3 ("the choice of the high priests"; "Joseph, the son of Cantos") | – | **agrees** (⚠ note 31:1) |
| 31 | Tiberius Alexander, an Alexandrian Jew who left his ancestral law, killed the sons of Judah the Galilean | – | *Ant.* 20.5.2 ("he did not continue in the religion of his country"; "James and Simon, whom Alexander commanded to be crucified") | – | **agrees** |
| 31 | Great famine in 358 SE [46/47 CE]; Queen Helena fed the poor | – | *Ant.* 20.5.2 ("Under these procurators that great famine happened ... queen Helena bought corn in Egypt"); 20.2.5 | – | **agrees** |
| 32 | Helena of Adiabene and her sons became Jews and she came to Jerusalem | *Ant.* 20.2.1–5 | *Ant.* 20.2.1, 20.2.5 | – | **agrees** |
| 32 | Her sons Monobazus and Izates went back to their kingdom; she stayed in Jerusalem until her death | – | *Ant.* 20.2.5 (Izates "conducting her on her journey a great way"); 20.4.3 ("she went to him in haste ... into Adiabene, she did not long outlive her son"; Monobazus sent her bones to Jerusalem) | – | **differs:** her sons did not come with her; she went back to Adiabene and died there; only her bones came to Jerusalem |
| 32 | The Mishnah remembers her gifts | Yoma ch. 3 | – | Mishnah Yoma 3:10 (Yoma 37a:6, הילני אמו עשתה נברשת של זהב) | **not in Josephus**; confirmed |
| 32 | In 359 SE [47/48 CE] Joseph son of Kimhit was removed and Johanan son of Nedavai appointed, the great eater of the baraita | Pesachim 57 | *Ant.* 20.5.2 ("removed Joseph, the son of Camydus ... made Ananias, the son of Nebedeu, his successor") | Pesachim 57a:11 (יוחנן בן נרבאי שהיה אוכל שלש מאות עגלים) | **agrees** with Josephus's sequence; the identification is **Krochmal's own inference** (⚠ note 32:1) |
| 32 | In 360 SE [48/49 CE] Cumanus followed Alexander | – | *Ant.* 20.5.2 (Cumanus comes as Herod of Chalcis dies "in the eighth year of the reign of Claudius") | – | **agrees** (48 CE) |
| 32 | At Passover his soldiers stood in the Temple porticoes; one exposed himself; Cumanus brought the army to the citadel; in the crush thousands died | – | *Ant.* 20.5.3 ("let down his breeches"; "come to Antonia"; "not fewer than twenty thousand"); *War* 2.12.1 ("ten thousand") | – | **agrees** |
| 32 | He executed a soldier who tore a Torah scroll; the people began to attack single Romans | – | *Ant.* 20.5.4 ("tore them to pieces"; "beheaded"; Stephanus, a servant of Caesar, robbed) | – | **agrees**; in Josephus the robbery of Stephanus came before the scroll |
| 33 | In 363 SE [51/52 CE] Samaritans plundered Galilean pilgrims; the procurator looked away | – | *Ant.* 20.6.1 ("killed a great many of them"; Cumanus "induced by the Samaritans, with money, to do nothing") | – | **agrees** in substance; Josephus says they were killed, not plundered |
| 33 | Ignoring the best of the Pharisees, the people burned Samaritan villages; Cumanus struck them; the elders of Jerusalem pleaded | – | *Ant.* 20.6.1 (with "Eleazar, the son of Dineus ... plundered many villages"; the eminent men "put on sackcloth"); 20.6.2 ("setting their villages on fire") | – | **agrees** |
| 33 | The governor of Syria crucified offenders of both sides at Lydda and Samaria | – | *Ant.* 20.6.2 (Quadratus crucified "those whom Cumanus had taken captives"; at Lydda put Dortus and four others to death); *War* 2.12.6 | – | **differs:** only Jews were executed |
| 33 | He sent the heads of both sides to Rome; of the Jews Hananiah the priest and Anan the officer of the Temple; Cumanus too | – | *Ant.* 20.6.2 ("Ananias the high priest, and Ananus the commander [of the temple]"; Cumanus and Celer) | – | **agrees** |
| 33 | Agrippa, who had inherited his uncle's tetrarchy, interceded with "Nero's wife"; the Jews won, the Samaritan envoys were executed | – | *Ant.* 20.5.2 (Chalcis given to "Agrippa, junior"); 20.6.3 ("entreated Agrippina, the emperor's wife"; "those who came up to him should be slain") | – | **agrees**; **differs:** Agrippina, wife of Claudius (⚠ note 33:1) |
| 33 | Felix was procurator from 364 to 374 SE [52/53–62/63 CE] | – | *Ant.* 20.7.1 (Felix sent by Claudius); 20.8.9 (Festus succeeds Felix under Nero); 20.9.1 (Albinus after Festus's death) | – | start **agrees**; **differs:** Festus came between Felix and 62 CE. Modern dating: Felix c. 52–59/60 CE (from general knowledge, not checked against a text) |
| 33 | Felix went out against the zealots, but meant to increase the confusion and destroy the people | – | *Ant.* 20.8.5 ("Felix catch and put to death many of those impostors every day") | – | campaign **agrees**; the intent is **Krochmal's own inference** |
| 34 | At his instigation the high priest Jonathan was murdered | – | *Ant.* 20.8.5 ("Felix persuaded ... Doras, to bring the robbers upon Jonathan") | – | **agrees** |
| 34 | Then killers with short knives under their garments, the first called *sicarii* | – | *War* 2.13.3 ("which were called Sicarii ... concealed daggers under their garments"; "The first man who was slain by them was Jonathan") | – | **agrees** |
| 34 | The name is from *sica*, a Greek word | – | *Ant.* 20.8.10 ("like the Roman sicae") | – | **differs:** Josephus calls the *sica* Roman (⚠ note 34:2) |
| 34 | The Mishnah: the men of Jerusalem hid their fig cakes in water because of the *sicarii* | Makhshirin ch. 1 | – | Mishnah Makhshirin 1:6 (מפני הסיקרין) | **not in Josephus**; confirmed (⚠ note 34:3) |
| 34 | Most were reckless hired men | – | *Ant.* 20.8.5 ("were subservient to other men for money") | – | **agrees** |
| 34 | At their head Eleazar ben Dinai, whom Felix sent bound to Rome, who was pardoned through Felix and came back | Josephus | *Ant.* 20.8.5; *War* 2.13.2 ("took Eleazar the arch-robber ... and sent them to Rome"); 2.13.3 ("When the country was purged of these, there sprang up another sort ... Sicarii") | – | **differs:** no pardon or return (⚠ note 34:4); in the *War* the sicarii arise after Eleazar is gone, so he did not lead them |
| 34 | The sicarii began in 369 SE [57/58 CE], eleven years before the destruction | – | *War* 2.13.3 (under Felix, no year) | – | **Krochmal's own inference** |
| 34 | "When murderers multiplied the heifer ceased; when Eleazar ben Dinai came" | Sotah 9, 47 | – | Mishnah Sotah 9:9 (משרבו הרצחנים בטלה עגלה ערופה משבא אליעזר בן דינאי) | **not in Josephus**; confirmed (⚠ note 34:5) |
| 34 | Felix killed a wonder-worker on the Mount of Olives and all of his about four hundred followers | – | *Ant.* 20.8.6 ("slew four hundred of them, and took two hundred alive. But the Egyptian himself escaped"); *War* 2.13.5 (thirty thousand; "the Egyptian ran away"); *Ant.* 20.8.10 (under Festus an impostor is killed "and those that were his followers also") | – | **differs:** 400 are the dead, not the whole following; the Egyptian escaped. Krochmal joins him with the impostor killed under Festus |
| 34 | Villages that refused to join were set on fire in secret | – | *Ant.* 20.8.6 ("when any persons would not comply with them, they set fire to their villages"); *War* 2.13.6 | – | **agrees** |

Notes on matches that are not plain from the short quotation:

- Row 2: Whiston *Ant.* 14.7.1: "a beam, which was made of solid beaten gold, of the weight of three hundred minae,
  each of which weighed two pounds and a half ... this beam was contained in a wooden beam that was hollow".
  Krochmal's Hebrew: עשת זהב גדולה משקלה שבעת ליטרא, שהטמין תחת סף ההיכל; the sum is ט"ו מיליאן זהו', ח"י מיליאן
  מעות שלנו.
- Row 11: the Hebrew is מזרע יעקב מן האם לבד. Whiston *Ant.* 14.7.3 says Antipater "was at that time in great
  repute with the Idumeans also: out of which nation he married a wife ... Cypros"; *War* 1.8.9 makes her an Arab.
- Row 13: Yoma 8b:6 in full: בתחלה היו קורין אותה לשכת בלווטי. ומתוך שנותנין עליו ממון לכהונה, ומחליפין אותה כל
  שנים עשר חודש כפרהדרין הללו ... לפיכך היו קוראין אותה לשכת פרהדרין.
- Row 21: the Hebrew is לאותו הגבלן חזקיה, "that Gaulanite Hezekiah". Josephus uses "Gaulonite" only for Judas of
  Gamala, the founder of the fourth sect (*Ant.* 18.1.1); Krochmal seems to take the two Judases as one family.
- Row 25: the procurators' end in 349 SE matches the death of Tiberius (March 37 CE; *Ant.* 18.6.10), not the end of
  procurators, who ruled until Claudius gave Judea to Agrippa (*Ant.* 19.5.1).

## Where Krochmal differs from his sources

1. **Roman dates after Herod.** Archelaus's fall in 320 SE [8/9 CE] is two to three years late (Josephus: his ninth or
   tenth year, and the census in the 37th year after Actium: 6 CE). The procurators did not stop in 349 SE [37/38 CE]
   (Marullus came under Gaius). Agrippa came home in 41 CE, not 354 SE. Felix did not rule to 374 SE [62/63 CE]:
   Festus came between him and Albinus.
2. **Herod's coronation in Rome (40 BCE).** Josephus has seven days, not eight; a procession to the Capitol to
   sacrifice, not a crowning; and no legions with Herod: Roman legions came later, under Macheras and Sosius.
3. **Crassus's plunder.** Josephus: a beam of 300 minae hidden in a hollow wooden beam, and 2,000 + 8,000 talents;
   Krochmal: a bar of 7 litrae under the threshold, and 15 million gold pieces.
4. **Helena of Adiabene.** She did not die in Jerusalem: she went back to Adiabene and died there, and Monobazus sent
   her bones to Jerusalem. Her sons did not come with her.
5. **Herod's descent and his speech.** Josephus makes his mother an Idumean or an Arab, not a Jew. In his Temple
   speech Herod excuses the earlier builders; he does not blame the Hasmoneans or count 125 years.
6. **Hillel and Shammai.** Josephus names Pollio and Sameas as the men whom Herod honoured for advising surrender;
   the Talmud (Bava Batra 3b) spares only Bava ben Buta. Hillel and Shammai are Krochmal's identification.
7. **The Hasmonean years.** 103 years (Seder Olam) against Josephus's 126; 26 years from Pompey against 27; 171 SE for
   Simon against 170 and 172 in 1 Maccabees.
8. **Felix and the sicarii.** Eleazar ben Dinai was not pardoned and did not lead the sicarii; the Egyptian on the
   Mount of Olives escaped, and 400 were killed and 200 taken (Krochmal joins him with an impostor killed under
   Festus).
9. **Agrippa I.** Gaius, not Claudius, gave him the title of king. Simon the Pharisee accused him of impurity, not of
   the games.
10. **Small points.** Hyrcanus's ears were cut (or bitten) by Antigonus himself; Phasael killed himself; Varus's allies
    were Berytus and Aretas, not Tyre and Sidon; Quadratus executed only Jews; the Samaritans' bones did not stop the
    service; Pilate was not the last procurator; Vitellius's remission came before Tiberius's death; Caiaphas is left
    out of the list of high priests; the eagle was over the great gate; the name "Zealots" appears in Josephus only in
    66 CE. On the rabbinic side: the *paredroi* changed every twelve months (Yoma 8b), not monthly; the moon-shapes
    Mishnah and the blessing against the sects belong to Gamaliel of Yavneh; "the kingship goes and is debased" is a
    baraita in Sotah 47b, not a Mishnah.

## Not found

- The bar of 7 litrae and the sum of 15 (18) million gold pieces (row 2).
- The crowning on the Capitol, the eight days and the two legions of row 5.
- "Ashkelonites" for the family of Herod (row 7): not in Josephus; not checked in Christian writers.
- A *polemos* "of Sabinus" (row 22) in any rabbinic text.
- *Odium generis humani* said of the Jews (row 20); not checked in Tacitus.
- The title Rabban, the chairs of the sages and the date of Yoma, Shekalim and Tamid (row 29): not checked.
