# Antiquitates ch. 3 (pp. 69-84): reconciliation translation notes

131 units. Reconciler: Opus 4.8, shown Opus 4.8, Gemini 3.1 Pro and GPT-6.1-Sol candidate translations with their merged MQM issues. Decision text refers to the blind letters; the legend under each unit maps letters to models. Issue rulings are the reconciler's verdicts on judge claims, not independent verification.

## seg_p0069_fn_001

**Latin:** Guil. Harrison. in descrip. Britan. lib. 1. cap. 9. ex Vincent. Specul. historial. lib. 10. cap. 17. vel potius 76. Vid. Magdeburgens. centur. 2. cap. 10. col. 228.

**Final:** William Harrison, in the "Description of Britain", book 1, chapter 9, from Vincent, "Speculum Historiale", book 10, chapter 17, or rather 76. See the Magdeburg Centuries, century 2, chapter 10, column 228.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: C renders every element of the Latin citation faithfully: it keeps 'Specul. historial.' as the Latin title 'Speculum Historiale', renders 'Magdeburgens. centur.' as 'Magdeburg Centuries' (the work, matching 'centur. 2'), and adds nothing editorial, unlike B which injects 'Ecclesiastical History' and expands 'Vincent' to 'Vincent of Beauvais' with no warrant in the text.
- Issue on gpt61sol `"Ecclesiastical History,"` → **accept** [judge severity: minor]: The Latin 'Magdeburgens. centur. 2' supplies no work-title; 'Ecclesiastical History' is an editorial addition absent from the source.

## seg_p0069_fn_002

**Latin:** Demochar. de Missa, lib. 2. cap. 21.

**Final:** Demochares, "On the Mass", book 2, chapter 21.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: A pure citation: "Demochar." = Demochares, "de Missa" = On the Mass, lib. 2 cap. 21 = book 2, chapter 21. A and C are identical and use logical (comma-outside) quotation, which suits modern scholarly English; B differs only by placing the comma inside the quotes.

## seg_p0069_fn_003

**Latin:** Martyrolog. di. 11. August.

**Final:** Martyrology, 11 August.

- Base: composite · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin reads only 'Martyrolog. di. 11. August.' — a bare citation with no 'Roman' qualifier and no quotation marks, so I render the unmarked 'Martyrology' with the calendar date; 'di. 11.' = die 11 ('on the 11th'). C has the right content but adds quotation marks the Latin lacks, and A/B wrongly supply 'Roman', so I take C's bare noun without its quotes.
- Issue on opus48 `Roman` → **accept** [judge severity: minor]: Latin has only 'Martyrolog.'; 'Roman' specifies Martyrologium Romanum, an unwarranted addition.
- Issue on gpt61sol `Roman ` → **accept** [judge severity: minor]: Same: 'Roman' is not in the Latin; also B's added quotation marks have no basis in the Latin.

## seg_p0069_fn_004

**Latin:** Orderic. ecclesiastic. histor. lib. 5. pag. 555.

**Final:** Ordericus, "Ecclesiastical History", book 5, p. 555.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin abbreviates the author as "Orderic." with no cognomen, so A's added "Vitalis" introduces a name the Latin does not print; the Latinate "Ordericus" in B/C respects the source. B's "p. 555" mirrors the abbreviated "pag." better than C's spelled-out "page".

## seg_p0069_fn_005

**Latin:** Dicet. Chronic. MS. ad ann. Dom. 90.

**Final:** Diceto, "Chronicle" (manuscript), at the year of the Lord 90.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: C matches the Latin's abbreviations most faithfully: it keeps the name as printed ("Dicet." = Diceto, without inventing the forename "Ralph de" that B adds), preserves the order "Chronic. MS." (Chronicle, then manuscript), and renders "ad ann. Dom. 90" literally as "at the year of the Lord 90." A inverts the order (MS before Chronicle) and B both expands the name and compresses "ann. Dom." to "AD."

## seg_p0069_fn_006

**Latin:** Antonin. histor. part. 1. titul. 6. cap. 28. sec. 4.

**Final:** Antoninus, "History", part 1, title 6, chapter 28, section 4.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin is a bare citation: "Antonin. histor. part. 1. titul. 6. cap. 28. sec. 4." All three candidates expand the abbreviations identically; C renders the full series consistently in modern scholarly English (expanding "sec." to "section" to match the expanded "part"/"title"/"chapter") and places the comma outside the closing quotation mark (logical style). A leaves "sec." unexpanded, inconsistent with its own expansions; B uses American comma-inside-quote punctuation.

## seg_p0069_fn_007

**Latin:** Wern. Fascic. tempor. ad ann. Christi 94.

**Final:** Werner, "Fasciculus temporum", at the year of Christ 94.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin is a bibliographic citation: 'Wern.' = the author Werner (Rolevinck), 'Fascic. tempor.' = the untranslated work-title Fasciculus temporum, 'ad ann. Christi 94' = 'at the year of Christ 94'. B renders all three faithfully and uses the conventional lowercase 'temporum'; C is nearly identical but over-capitalizes to 'Temporum' against standard title form.
- Issue on gpt61sol `Werner Laerius` → **accept** [judge severity: critical]: Latin has only 'Wern.'; 'Laerius' is fabricated and not derivable from the text.
- Issue on gpt61sol `Compendium of Times` → **accept** [judge severity: minor]: 'Fascic. tempor.' is the conventional untranslated title Fasciculus temporum; translating it to 'Compendium of Times' is wrong.

## seg_p0069_fn_008

**Latin:** Schedel. Chronic. in 6. ætate mundi, fol. 111. a. edit. Norimberg. ann. 1493.

**Final:** Schedel, "Chronicle", in the sixth age of the world, fol. 111a, Nuremberg edition, year 1493.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: This is a bibliographic citation; I base on C but restore the Latin's abbreviation "fol." for "fol." and keep the leaf-signature letter "a" exactly as Ussher prints it ("fol. 111. a."). B wrongly converts "a" into "111r" (interpreting it as recto), which is not what the Latin says; A's "6th" is acceptable but "sixth age of the world" is the standard rendering of "6. ætate mundi." "Norimberg." = Nuremberg, "ann. 1493" = year 1493, all retained unchanged.

## seg_p0069_s0001

**Latin:** CAP. III. De Taurino, Eutropio, Timotheo, Novato, Praxede, Pudentiana, Marcello, et Lucio primo Bavarorum ac Rhætorum doctore. De tempore quo Lucius in Britannia regnavisse dicitur, variantes authorum sententiæ, et in qua insulæ parte imperium ille obtinuerit.

**Final:** CHAPTER III. On Taurinus, Eutropius, Timotheus, Novatus, Praxedes, Pudentiana, Marcellus, and Lucius, the first teacher of the Bavarians and Rhaetians. The varying opinions of authors concerning the time when Lucius is said to have reigned in Britain, and in what part of the island he held power.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: C best captures the Latin syntax: 'variantes authorum sententiæ' is the nominative head governing 'De tempore quo...', which C renders as 'The varying opinions of authors concerning the time when...', and it preserves the indirect question 'in qua insulæ parte...obtinuerit' as 'in what part of the island he held power'. It also keeps the Latin nominative name-forms consistently (Timotheus, matching Taurinus/Eutropius/Novatus etc.), unlike A's 'Timothy'.

## seg_p0069_s0002

**Latin:** SUNT qui Taurinum^a Eboracensem episcopum primis hisce Christianismi temporibus martyrium pertulisse putent: Vincentii Bellovacensis eam in rem producto testimonio. Verum ex ipso Vincentio apparet, non Eboracensium in Britannia, sed Ebroicensium in Gallia, Taurinum fuisse episcopum: ut tabularum^b Ebroicensium, martyrologii^c Romani, Orderici^d Vitalis, Radulphi^e de Diceto, Antonini^f, et aliorum testimonia huc advocare necesse non sit. Quanquam etiam in Werneri^g Laerii Fasciculo Eboracensis ille episcopus appelletur; et in Hartmanni^h Schedelii chronico, inter eos qui sub Trajano floruerunt, non solum Thaurinus episcopus Eboracensis recenseatur, sed etiam Eutropius episcopus Cantu. Qui tamen non alius accipiendus videtur, quam ille Santonicæ urbis in Gallia episcopus; cujus, præter alios, in primo libro de gloria martyrum, capite quinquagesimo et sexto Gregorius Turonensis meminit.

**Final:** There are some who think that Taurinus, bishop of York, suffered martyrdom in these earliest times of Christianity, producing the testimony of Vincent of Beauvais to that effect. But from Vincent himself it is apparent that Taurinus was bishop not of York in Britain, but of Évreux in Gaul: so that it is not necessary to summon here the testimonies of the records of Évreux, the Roman "Martyrology", Ordericus Vitalis, Ralph de Diceto, Antoninus, and others. Although even in the "Fasciculus" of Werner Laerius he is called bishop of York; and in the chronicle of Hartmann Schedel, among those who flourished under Trajan, not only is Thaurinus listed as bishop of York, but also Eutropius as bishop of Canterbury. He, however, seems to be understood as none other than the bishop of the city of Saintes in Gaul; whom, among others, Gregory of Tours mentions in the first book of "On the Glory of the Martyrs", chapter 56.

- Base: gemini31 · confidence: medium · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A is the most faithful: it preserves the manuscript spelling "Thaurinus" (Latin 'Thaurinus episcopus Eboracensis'), keeps the title "Fasciculus" rather than glossing it, renders 'Werneri Laerii' as the plain 'Werner Laerius' without B's unwarranted historical expansion to 'Rolewinck', and correctly carries every clause (martyrologii Romani, de gloria martyrum cap. 56). 'Episcopus Cantu' is read as Canterbury, consistent with the passage's pattern of British sees (York/Évreux) that are really Gallic, and parallel to how Eboracensis→York and Santonicæ→Saintes are translated rather than left in Latin.
- Issue on gpt61sol `"Compendium"` → **accept** [judge severity: minor]: 'Fasciculo' names the work (Fasciculus Temporum); 'Compendium' is a defensible sense but erases the recognizable title. Minor; the base (A) avoids it by keeping 'Fasciculus'.

## seg_p0070_fn_001

**Latin:** Vid. M. Velserum, rer. August. Vindelic. lib. 6. ad ann. Dom. 179. Gasp. Bruschium de Germaniæ episcopat. cap. 3. Sebast. Munster. cosmograph. lib. 3. pag. 519. Achillem Gassarum, in Augustanæ urbis descript. ibid. pag. 603. Et Arnoldum Mermannium, in Theatro conversionis gentium. Λούκιος ἐπίσκοπος Λαοδικίας Σωρίας. Hippolyto in libello inedito de 70. discipulis.

**Final:** See M. Velser, "Rerum Augustanarum Vindelicarum", book 6, at the year of the Lord 179. Caspar Brusch, "De Germaniae Episcopatibus", chapter 3. Sebastian Münster, "Cosmographia", book 3, page 519. Achilles Gasser, in the description of the city of Augsburg, ibid., page 603. And Arnold Mermann, in "Theatrum Conversionis Gentium". Λούκιος ἐπίσκοπος Λαοδικίας Σωρίας [Lucius bishop of Laodicea in Syria]. In Hippolytus, in the unpublished booklet on the 70 disciples.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: Based on C, which is the most faithful to this citation list: it keeps the numeral "70" (Latin "de 70. discipulis"), where A and B wrongly expand it to "seventy"; it preserves the authors' Latin work-titles rather than translating them away for style (A, B); and it correctly treats "in Augustanæ urbis descript." as the descriptive phrase it is, not a formal title. Greek is kept verbatim with a bracketed gloss, and "libello inedito" is rendered "unpublished booklet," capturing the diminutive.

## seg_p0070_fn_002

**Latin:** Act. cap. 13. ver. 1.

**Final:** Acts 13:1.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0070_fn_003

**Latin:** Jo. Aventin. annal. Boior. lib. 2.

**Final:** Johannes Aventinus, Annales Boiorum, book 2.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin is a bibliographic citation: Jo(hannes) Aventin(us), annal(es) Boior(um), lib(er) 2. In modern scholarly register the work's actual Latin title 'Annales Boiorum' is kept rather than translated (as in A/B), so C is the right base; I only strip the double quotation marks, since the Latin prints none and the rules forbid adding quotation marks the source lacks. 'lib. 2' = 'book 2'.

## seg_p0070_fn_004

**Latin:** Sigismund. chronic. Augustan. ecclesiastic. cap. 3. tom. 3. scriptor. rerum Germanic. a Pistorio edit. pag. 592. excus. Francofurt. ann. 1607.

**Final:** Sigismund, Ecclesiastical Chronicle of Augsburg, chapter 3, in volume 3 of the Writers of German Affairs edited by Pistorius, page 592, printed at Frankfurt in the year 1607.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: B renders every element of the Latin citation accurately and in idiomatic modern scholarly English: 'chronic. Augustan. ecclesiastic.' = Chronicon Augustanum Ecclesiasticum (Ecclesiastical Chronicle of Augsburg), 'tom. 3' = volume 3, 'scriptor. rerum Germanic. a Pistorio edit.' = Scriptores rerum Germanicarum edited by Pistorius, with page, city and year matching exactly. It adds nothing the Latin lacks (unlike C).
- Issue on gpt61sol `Meisterlin` → **accept** [judge severity: minor]: The Latin has only 'Sigismund.'; 'Meisterlin' is a correct but editorially supplied surname not present in the source, so it is an addition.

## seg_p0070_fn_005

**Latin:** Petr. de Natalib. lib. 1. cap. 24.

**Final:** Petrus de Natalibus, book 1, chapter 24.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin "Petr." abbreviates the Latin name Petrus; the author (Pietro de' Natali) is conventionally cited in scholarly English by his Latin name "Petrus de Natalibus," and expanding the abbreviation to the full Latin form (A) is more faithful than anglicizing to "Peter" (B, C). "lib. 1. cap. 24" is correctly expanded to book 1, chapter 24.

## seg_p0070_fn_006

**Latin:** Bartholemæus Anglicus (ut videtur) in chronico de Sanctis.

**Final:** Bartholomew the Englishman (as it seems), in the Chronicle On the Saints.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: Minimal edit of C: the Latin 'in chronico de Sanctis' has no possessive (no 'suo'), so 'his' is dropped; 'Anglicus' = 'the Englishman' (the conventional form), 'ut videtur' = 'as it seems', and 'de Sanctis' is rendered 'On the Saints' per 'de' + ablative. The Latin carries no quotation marks, so none are added (A's quotes around the title are unwarranted).

## seg_p0070_fn_007

**Latin:** Naucler. chronograph. volum. 2. generat. 6.

**Final:** Nauclerus, "Chronographia", volume 2, generation 6.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The abbreviation "chronograph." expands to the Latin work-title *Chronographia* (Nauclerus's chronicle), which should be kept in its Latin form rather than anglicized to "Chronography"; "volum. 2" and "generat. 6" render straightforwardly as "volume 2" and "generation 6". A is correct as it stands.

## seg_p0070_fn_008

**Latin:** Pantal. de viris illustr. German. part. 1.

**Final:** Pantaleon, On the Illustrious Men of Germany, part 1.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin is an abbreviated bibliographic citation of Heinrich Pantaleon's 'De viris illustribus Germaniae'; candidate A renders it in modern scholarly English and, crucially, adds no quotation marks where the Latin has none. B wrongly introduces quotation marks absent from the Latin, and C both adds quotation marks and leaves the title untranslated.

## seg_p0070_fn_014

**Latin:** Mark. cap. 15. ver. 21.

**Final:** Mark 15:21.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0070_fn_015

**Latin:** Rom. cap. 16. cap. 21.

**Final:** Rom. ch. 16, ch. 21.

- Base: composite · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin prints 'cap. 16. cap. 21.' — two chapter references, not a chapter-and-verse citation. All candidates silently emend this to 'Rom. 16:21', which is not what the Latin says; the faithful rendering preserves both 'cap.' as chapters with the exact numerals 16 and 21.
- Issue on gemini31 `Rom. 16:21.` → **accept** [judge severity: major]: Latin has two 'cap.' (16 and 21); rendering as verse 21 of chapter 16 misrepresents the source's wording and must be preserved as two chapter numbers.
- Issue on gpt61sol `Rom. 16:21.` → **accept**: Same unflagged error as A: 'cap. 21' is a second chapter reference, not verse 21.
- Issue on opus48 `Romans 16:21.` → **accept**: Same unflagged error: collapses 'cap. 16. cap. 21.' into a single verse citation.

## seg_p0070_s0001

**Latin:** Rhætis et Bavaris evangelium Lucius quidam primus annuntiasse dicitur : quem alii^i Britannicum regem fuisse asserunt, alii negant; alii Lucium Cyrenæum fuisse pronuntiant, cujus apud Lucam in Actis^k fit mentio. Eundemque ipsum I.ucium Cyrenæum alii Simonis illius^l qui Christo crucem portavit, filium, alii, in quibus est Aventinus^m, Pauli commilitonem et cognatum (cujus ipse in epistola ad Romanos^n meminit) fuisse censent: alii etiam cum rege Britannico confundunt. “ Principes apostolici senatus Petru: n et Paulum ex Roma unum misisse, qui Lucium regem Britanniæ convertens, faceret regalem sacerdotem,” affirmat Sigisınundus^o Meisterlinus Augustanus. Nec desunt, qui Lucium hunc Britannicum a Timotheo S. Pauli discipulo baptizatum fuisse tradant. Ita Petrus Equilinus: “ Lucius^p beatus confessor fuit rex Britanniæ, baptizatus a Timotheo discipulo sancti Pauli.

**Final:** A certain Lucius is said to have been the first to announce the gospel to the Rhaetians and Bavarians: some assert that he was a British king, others deny it; others declare that he was Lucius of Cyrene, who is mentioned by Luke in the Acts. And this same Lucius of Cyrene some consider to have been the son of that Simon who carried the cross for Christ, while others, among whom is Aventinus, think he was a fellow soldier and kinsman of Paul (whom Paul himself mentions in the Epistle to the Romans); others even confuse him with the British king. Sigismund Meisterlin of Augsburg affirms that "the princes of the apostolic senate, Peter and Paul, sent one from Rome, who, converting Lucius king of Britain, made him a royal priest." Nor are there lacking those who relate that this British Lucius was baptized by Timothy, the disciple of St. Paul. Thus Petrus Equilinus: "The blessed confessor Lucius was king of Britain, baptized by Timothy, the disciple of St. Paul.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: Base A: it keeps the Latin name form 'Petrus Equilinus' (not substituting 'Peter de Natalibus'), supplies no verb for the bare 'Ita ... :', and correctly leaves the final quotation OPEN, since the Latin opens a quote after 'Equilinus:' but prints no closing mark (it continues into the next unit). My one minimal edit is 'whom he himself mentions' → 'whom Paul himself mentions', because the Latin 'cujus ipse in epistola ad Romanos meminit' has 'ipse' = Paul (who names Lucius in Romans 16:21); A's 'he himself' is ambiguous. C was otherwise close but wrongly added a closing quote after 'St Paul.'
- Issue on gpt61sol `Peter de Natalibus` → **accept** [judge severity: minor]: Latin prints 'Petrus Equilinus'; proper names must match the Latin, so the substituted alternate name form is an error even though it identifies the same man.
- Issue on gpt61sol `Peter de Natalibus` → **accept** [judge severity: minor]: Same issue: 'Petrus Equilinus' (or 'Peter Equilinus') is the faithful rendering; the substituted form is not in the source.
- Issue on gpt61sol `Peter de Natalibus writes` → **accept** [judge severity: minor]: Latin has only 'Ita Petrus Equilinus:' with a bare colon; the verb 'writes' is supplied and not in the source, so it is an addition.

## seg_p0070_s0002

**Latin:** Qui regno composito et bene ordinato, relictis omnibus secularibus pompis, multisque ad Deum conversis; veniens per Augustam in civitatem Curiæ, multis ad vitæ perfectionem exemplo et doctrinis inductis, die III. Decenıbris in pace quievit: ut dicit frater Bartholemæus^q.” Et Johannes Nauclerus: “ Invenio^r,” inquit, “ in legenda sancti Timothei apostoli, quod venerit in Britanniam, et Lucium ejus gentis regem cum tota insula ad fidem Christi converterit. Et illud magis concordat legendæ sancti Lucii, quæ habetur in ecclesia Curiensi, ubi fuit episcopus et martyrio coronatus.” Henricus^s Pantaleon similiter ex ecclesiæ Curiensis annalibus: “ Quoniam apostolorum discipuli passim per terrarum orbem Christo Ecclesiam colligerent, factum est ut etiam Britannia a S. Pauli auditoribus ab idolorum cultu ad Christum converteretur. Itaque factum est ut S. Lucius Timothei discipulus, et ex regio Britannorum sanguine prognatus, sibi proposuerit plures homines in errore perseverantes Christo lucrificare. Propterea Rhenum ascendens ubique evangelium prædicavit, atque demum in Boioariam pervenit, &c.” Denique Dempsterus^t, die III. Decembris, quo Curiæ apud Rhætos illum quievisse supra est dictum, “ in Scotia baptizationem Lucii regis per Timotheum S. Pauli discipulum, cum Emerita sorore,” ex Constantini Felicis ephemeridibus factam esse notat.

**Final:** After settling and duly ordering his kingdom, abandoning all worldly pomp, and converting many to God, he travelled through Augsburg to the city of Chur, where, after leading many to perfection of life by his example and teachings, he rested in peace on 3 December, as Brother Bartholomew says.” John Nauclerus writes: “I find,” he says, “in the legend of St Timothy the apostle, that he came to Britain and converted Lucius, king of that people, together with the whole island, to faith in Christ. This also agrees more closely with the legend of St Lucius preserved in the church of Chur, where he was bishop and was crowned with martyrdom.” Heinrich Pantaleon similarly writes, drawing on the annals of the church of Chur: “As the apostles’ disciples were gathering a Church for Christ throughout the world, Britain too was converted from the worship of idols to Christ by those who had heard St Paul. Thus St Lucius, a disciple of Timothy and descended from British royal blood, resolved to win for Christ more people who persisted in error. He therefore travelled up the Rhine, preaching the Gospel everywhere, and finally reached Bavaria, etc.” Finally, under 3 December—the day on which, as stated above, Lucius rested at Chur among the Raetians—Dempster records from the calendar of Constantinus Felix “the baptism in Scotland of King Lucius by Timothy, St Paul’s disciple, together with his sister Emerita.”

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: A has the best modern scholarly register and the correct quotation placement in the Dempster clause (the quote wraps only the accusative noun phrase "in Scotia baptizationem...cum Emerita sorore," with "factam esse notat" outside, unlike B which pulls "took place in Scotland" inside). I made two minimal fixes to A: restored the "inquit" interruption and its two inner quotation marks ("I find," he says, "in the legend...") that A had collapsed, since the Latin prints "Invenio," inquit, "in legenda..."; and corrected the author's name from "Felicius" to "Felix" (genitive Constantini Felicis → nominative Felix). I also restored the Latin word order "per Timotheum...cum Emerita sorore."
- Issue on gpt61sol `Constantinus Felicius` → **accept** [judge severity: minor]: Latin genitive 'Constantini Felicis' yields nominative 'Constantinus Felix'; 'Felicius' is unsupported. Corrected to Felix.

## seg_p0071_fn_001

**Latin:** Dempster. in Menolog. Scotic. Decemb. 3. et histor. ecclesiastic. Scotor. lib. 5. num. 482.

**Final:** Dempster, in Menologium Scoticum, December 3, and Historia Ecclesiastica Scotorum, book 5, number 482.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: C is the most faithful: it preserves the Latin "in" (in Menolog. Scotic.) that B drops, and keeps the Latin work-title rather than Englishing it as A does. I made one minimal edit — rendering the second title in Latin (Historia Ecclesiastica Scotorum, = histor. ecclesiastic. Scotor.) for consistency with the retained Menologium Scoticum, since both are Latin book-titles in the citation.
- Issue on gpt61sol `"Scottish Menology" ... "Ecclesiastical History of the Scots"` → **reject**: No judge claim; noting only that Englishing both Latin titles is less faithful than retaining them, and A also omits the citation's "in".
- Issue on opus48 `Menologium Scoticum, December 3` → **reject**: No judge claim; B silently drops the Latin "in" that governs the title, so C/final is preferable.

## seg_p0071_fn_002

**Latin:** Irenæ. lib. 3. cap. 3. Euseb. lib. 3. cap. 30. (Græc. 35.) lib. 4. cap. 13. (Græc. 14.) et lib. 5. cap. 24. (Græc. 26.)

**Final:** Irenaeus, book 3, chapter 3. Eusebius, book 3, chapter 30 (Greek 35); book 4, chapter 13 (Greek 14); and book 5, chapter 24 (Greek 26).

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: A (identical to C) renders the citation exactly: the Latin's compact parentheticals 'Græc. 35' etc. map best to '(Greek 35)', and all numerals (3.3; 3.30/35; 4.13/14; 5.24/26) match the Latin precisely. B's expansive '35 in the Greek' is a stylistic paraphrase of the same abbreviation and adds nothing, so the minimal, closest rendering is preferred.

## seg_p0071_fn_003

**Latin:** Euseb. lib. 4. histor. cap. 14. (Græc. 15.) et in chronico.

**Final:** Eusebius, Ecclesiastical History, book 4, chapter 14 (Greek 15), and in the Chronicle.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: C renders the citation exactly: "histor." = Ecclesiastical History, "lib. 4. cap. 14." = book 4, chapter 14, the parenthetical "(Græc. 15.)" = (Greek 15), and "et in chronico" = and in the Chronicle. B wrongly inserts quotation marks around the work titles that the Latin does not have; A substitutes a semicolon for the comma without warrant.

## seg_p0071_fn_004

**Latin:** Pii epist. 1. ad Justum Viennens. episc. in Orthodoxograph. et tom. 1. Concil. edit. Binii. ann. 1618. pag. 70.

**Final:** Pius, Epistle 1 to Justus, bishop of Vienne, in the Orthodoxographa and in volume 1 of the Councils, Binius's edition, 1618, page 70.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin is a bare citation: 'Pii epist. 1. ad Justum Viennens. episc.' = Pius's first epistle to Justus bishop of Vienne; 'in Orthodoxograph. et tom. 1. Concil.' = in the Orthodoxographa and in vol. 1 of the Councils; 'edit. Binii. ann. 1618. pag. 70' = Binius's edition, 1618, p. 70. C is the cleanest and correctly keeps the title 'Orthodoxographa'; I restored 'in the' before volume 1 to match the single governing 'in' and kept 'Binius's edition' as a tighter rendering of 'edit. Binii'.
- Issue on gpt61sol `"Orthodoxography"` → **accept** [judge severity: minor]: 'Orthodoxograph.' abbreviates the proper title 'Orthodoxographa'; 'Orthodoxography' alters the title and should be the Latin form.

## seg_p0071_fn_005

**Latin:** Martyrolog. Roman. di. 24. Mart. Baron. annal. tom. 2. ann. 166. sec. 2.

**Final:** Roman Martyrology, March 24. Baronius, Annals, volume 2, year 166, section 2.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin is a pure source citation: 'Martyrolog. Roman. di. 24. Mart.' = Roman Martyrology, die 24 Martii (March 24); 'Baron. annal. tom. 2. ann. 166. sec. 2.' = Baronius, Annals, vol. 2, year 166, section 2. A (identical to C) renders this exactly. B is rejected because it inserts double quotation marks around the titles that the Latin does not have.
- Issue on gpt61sol `"Roman Martyrology" ... "Annals"` → **accept**: The Latin contains no quotation marks; adding them around the titles violates the rule to keep only the quotation marks the Latin has.

## seg_p0071_s0001

**Latin:** Hic vero notandum est, præter Timotheum illum, ad quem a B. Paulo binæ scriptæ sunt epistolæ, alium etiam a scriptoribus commemorari ejusdem Pauli discipulum, qui ad Antonini Pii imperatoris, et Pii episcopi Romani tempora vitam produxisse dicitur. Qua ratione ejusdem fere cum Polycarpo fuisset ætatis, qui, testante Irenæo, “ ab^u apostolis edoctus, et conversatus cum multis ex eis qui Dominum nostrum viderunt;” Romam tamen sub Aniceto Pii successore venit, et septimo^w demum anno Marci Aurelii Veri, successoris Antonini Pii, nobili martyrio vitam consummavit. De Timothei hujus exitu in epistola Pio^x I. Romano episcopo inscripta ita legimus: “ Presbyteri illi qui ab apostolis educati usque ad nos pervenerunt, cum quibus semel verbum fidei partiti sumus, a Domino vocati, in cubilibus æternis clausi tenentur, Sanctus Timotheus et Marcus per bonum certamen transierunt.” Utrumque sub Antonino imperatore martyrio coronatum esse, ex antiquis ecclesiasticis^y tabulis refert Baronius : qui tamen non Antoninum Pium (intra cujus imperium omnes Pii episcopi annos comprehensos esse ex Eusebio intelligimus) sed Marcum Aurelium, qui vulgo Antoninus philosophus appellatur, hic intelligendum esse statuit ; ut suas ipsius hypotheses, quibus primorum urbis Romæ episcoporum tempora mire turbavit, tueatur.

**Final:** Here, however, it should be noted that, besides the Timothy to whom the blessed Paul wrote two epistles, writers also mention another disciple of the same Paul, who is said to have lived until the time of the emperor Antoninus Pius and Pius, bishop of Rome. On that reckoning, he would have been almost the same age as Polycarp, who, according to Irenaeus, “was instructed by the apostles and associated with many of those who had seen our Lord,” yet came to Rome under Anicetus, Pius’s successor, and ended his life in a noble martyrdom only in the seventh year of Marcus Aurelius Verus, the successor of Antoninus Pius. Concerning the death of this Timothy, we read the following in an epistle attributed to Pius I, bishop of Rome: “Those presbyters who were brought up by the apostles and survived into our own time, with whom we once shared the word of faith, have been called by the Lord and now lie enclosed in eternal resting places. Saint Timothy and Mark have passed on through the good fight.” Baronius reports from ancient ecclesiastical records that both were crowned with martyrdom under the emperor Antoninus; he nevertheless maintains that the emperor meant here is Marcus Aurelius, commonly called Antoninus the Philosopher, rather than Antoninus Pius (within whose reign, as we learn from Eusebius, all the years of Pius’s episcopate fell), in order to defend his own hypotheses, by which he has thrown the chronology of the earliest bishops of Rome into extraordinary confusion.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: C is the only candidate that correctly renders both authorial plurals (ita legimus = “we read,” ex Eusebio intelligimus = “as we learn”) and handles the Irenaeus and Pius quotation marks cleanly; I made minimal fidelity edits: “B. Paulo” = “the blessed Paul” (not “St Paul”), and “Sanctus Timotheus et Marcus” = “Saint Timothy and Mark” (singular Sanctus, not C’s “Saints”), plus “have passed on through the good fight” to track per bonum certamen transierunt rather than C’s looser “after fighting.”
- Issue on gemini31 `I read as follows` → **accept** [judge severity: minor]: 'ita legimus' is first-person plural; A wrongly makes it singular. C's 'we read' is correct.
- Issue on gemini31 `I understand from Eusebius` → **accept** [judge severity: minor]: 'ex Eusebio intelligimus' is plural 'we understand/learn'; A renders it singular.
- Issue on opus48 `I understand` → **accept** [judge severity: minor]: B renders plural 'intelligimus' as singular 'I understand'; the authorial plural must be kept.
- Issue on opus48 `passed through by the good contest` → **accept** [judge severity: minor]: Minor awkwardness for 'per bonum certamen transierunt'; justifies preferring C's clearer 'passed on through the good fight,' though sense is not wrong.

## seg_p0072_fn_001

**Latin:** Jacob. de Voragine, in legenda SS. Praxedis et Potentianæ.

**Final:** Jacobus de Voragine, in the legend of Saints Praxedes and Potentiana.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin is a bare citation with no quotation marks, so A's quoted title adds punctuation the Latin lacks; B keeps the author's name in its Latin form (Jacob. = Jacobus, safest for a proper name) and renders 'Potentianæ' correctly as Potentiana, with no added quotes.

## seg_p0072_fn_002

**Latin:** Petr. de Natalib. lib. 5. cap. 130.

**Final:** Peter de Natalibus, book 5, chapter 130.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A citation of "Petr. de Natalib. lib. 5. cap. 130." The expansions are correct; "Petr." = Petrus, conventionally anglicized to "Peter de Natalibus" in scholarly English, with "lib. 5" and "cap. 130" rendered as book 5, chapter 130. A and B are identical and idiomatic; C's "Petrus" is also defensible but less standard in English prose.

## seg_p0072_fn_003

**Latin:** Antonin. chronic. tit. 6. cap. 28. sec. 6.

**Final:** Antoninus, Chronicle, title 6, chapter 28, section 6.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin is an abbreviated marginal citation: 'Antonin. chronic.' = Antoninus (of Florence), his Chronicle (Chronicon), followed by title/chapter/section numbers. 'Chronicle' is a work title and takes a capital in scholarly English, while 'Antoninus' expands the author's abbreviated name; A renders all this correctly.
- Issue on gpt61sol `"Chronicle,"` → **reject**: The Latin 'chronic.' carries no quotation marks; added quotes violate the rule against introducing punctuation the Latin lacks. A work title is capitalized, not quoted.
- Issue on gemini31 `chronicle` → **reject**: Lowercase 'chronicle' reads as a common noun; here it names Antoninus's work and should be capitalized as a title, as in A.

## seg_p0072_fn_004

**Latin:** Volaterran. Anthropolog. lib. 18.

**Final:** Volaterranus, Anthropologia, book 18.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin names the author only by the abbreviation 'Volaterran.' (= Volaterranus) and the work only as 'Anthropolog.' (= Anthropologia); I keep B's correct title 'Anthropologia' and 'book 18' for 'lib. 18', but strip the supplied forename 'Raphael' since the Latin does not state it, expanding instead to the faithful 'Volaterranus'. I add no quotation marks because the Latin has none.
- Issue on gemini31 `"Anthropology"` → **accept** [judge severity: minor]: 'Anthropolog.' abbreviates the work-title 'Anthropologia', which should be retained, not turned into the discipline-name 'Anthropology'.
- Issue on gpt61sol `Raphael of Volterra` → **accept** [judge severity: minor]: 'Volaterran.' names only Volaterranus; the forename 'Raphael' is supplied and not in the Latin.

## seg_p0072_s0001

**Latin:** In vetere Romanæ Ecclesiæ martyrologio quod suo præmittendum curavit Ado, ad XII. Kalendas Julii, Romæ celebrari dicitur natalis “ Novati, fratris Timothei presbyteri, qui ab apostolis eruditi sunt.” Idem etiam in suis martyrologiis habent Beda, Usuardus, Ado, et Notkerus, ad eundem diem. Addit Usuardus, “ horum sorores fuisse beatam Potentianam et Praxedem, sacras virgines Christi.” Quod non in Jacobi^z Januensis solum legenda et Petri^a Equilini sanctorum catalogo, et Antonini^b chronico, sed etiam in vita Praxedis, quæ in collectione historiarum sanctorum Lovanii anno MCCCCLXXXV. edita habetur ; in novo quoque martyrologio Romano traditum invenio : ut Raphaelem^c Volaterranum præteream qui Novato quidem eundem quem Praxedi et Potentianæ patrem Pudentem assignat, sed Pudentem cum tota domo sub Antonino imperatore a Pio pontifice primum Christianum factum esse asserit, licet Pudentem illum, cujus in posteriore epistola ad Timotheum facta est mentio, una cum Paulo sub Nerone capite truncatum fuisse, in fine synopseos suæ affirmet Dorotheus. Petri Equilini verba hæc sunt : “ Novatus discipulus fuit illustrissimi generis urbis Romæ, Pudentis discipuli Pauli apostoli filius, et frater Timothei presbyteri : quorum sorores fuerunt sancta Potentiana et Praxedis.” Martyrologii Romani ista : “ XII. Kalend. Julii, Romæ depositio sancti Novati, filii beati Pudentis senatoris, et fratris sancti Timothei presbyteri, et sanctarum Christi virginum Pudentianæ et Praxedis, qui ab apostolis eruditi sunt in fide.” Ubi Baronius in notationibus, ex horum actis a pastore presbytero scriptis apparere ait, Timotheum et Novatum “ filios Pudentis senatoris, fratres vero prædictarum sanctarum virginum” extitisse. At neque ex illis quæ hinc excerpta vel martyrologio suo Ado^d vel annalibus suis inseruit ipse Baronius^e, neque ex antiquissimis pseudo-pastoris illius exemplaribus, quæ in Cottoniana bibliotheca videre contigit, quicquam ejusmodi colligere potui. In his quidem Pudentiana et Praxedes germanæ, Timotheus et Novatus germani appellantur: sed hos illarum fuisse germanos nusquam dicitur.

**Final:** In the old martyrology of the Roman Church, which Ado took care to prefix to his own, on the twelfth day before the Kalends of July, the birthday is said to be celebrated at Rome of "Novatus, brother of the presbyter Timothy, who were instructed by the apostles." Bede, Usuard, Ado, and Notker also have the same in their martyrologies on the same day. Usuard adds that "their sisters were the blessed Potentiana and Praxedes, holy virgins of Christ." This I find recorded not only in the legend of Jacobus Januensis, the catalogue of saints of Petrus Equilinus, and the chronicle of Antoninus, but also in the life of Praxedes, which is contained in the collection of histories of the saints published at Leuven in the year 1485, and in the new Roman martyrology: to pass over Raphael Volaterranus, who indeed assigns to Novatus the same father, Pudens, as to Praxedes and Potentiana, but asserts that Pudens with his whole household was first made a Christian by the pontiff Pius under the emperor Antoninus, although Dorotheus affirms at the end of his synopsis that the Pudens mentioned in the latter epistle to Timothy was beheaded along with Paul under Nero. The words of Petrus Equilinus are these: "Novatus the disciple was of a most illustrious family of the city of Rome, the son of Pudens the disciple of the apostle Paul, and the brother of the presbyter Timothy: whose sisters were the holy Potentiana and Praxedes." Those of the Roman martyrology are: "The twelfth day before the Kalends of July, at Rome, the deposition of Saint Novatus, son of the blessed senator Pudens, and brother of the holy presbyter Timothy, and of the holy virgins of Christ Pudentiana and Praxedes, who were instructed in the faith by the apostles." Here Baronius in his annotations says that it appears from their acts written by the presbyter Pastor, that Timothy and Novatus were "sons of the senator Pudens, and brothers of the aforesaid holy virgins." But neither from those excerpts drawn from this source which Ado inserted into his martyrology or Baronius himself into his annals, nor from the oldest copies of that pseudo-Pastor which I happened to see in the Cottonian library, could I gather anything of the kind. In these, indeed, Pudentiana and Praxedes are called sisters, and Timothy and Novatus brothers: but it is nowhere said that the latter were brothers of the former.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: C is the best base: it keeps the Latin date form 'the twelfth day before the Kalends of July' (XII. Kalendas Julii) rather than silently converting to 20 June as A does, and it preserves the proper names in the Latin forms Ussher prints (Jacobus Januensis, Petrus Equilinus, Raphael Volaterranus), which the rules require to match the Latin exactly. I made a single minimal edit to render 'hinc' ('excerpted from here/from this source') in the clause 'quæ hinc excerpta ... inseruit.'
- Issue on gemini31 `those excerpts which Ado inserted into his martyrology` → **accept** [judge severity: minor]: Latin 'quæ hinc excerpta' carries 'hinc' = drawn from this source (the acts of Pastor); C dropped it. Genuine minor omission, now restored as 'those excerpts drawn from this source.'

## seg_p0073_fn_001

**Latin:** Ado in Martyrolog. 12. Kalend. Julii.

**Final:** Ado in Martyrology, 12th of the Kalends of July.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin "Ado in Martyrolog. 12. Kalend. Julii." is a bare citation; B renders it faithfully, preserving the Roman calendar date form (ante diem XII Kalendas Julias) exactly as printed rather than converting it. A silently replaces the date with "20 June", which does not match the Latin date form; C is accurate but adds "his" and an editorial "(20 June)" gloss not present in the Latin.

## seg_p0073_fn_002

**Latin:** Baron. ann. 162. sec. 2.

**Final:** Baronius, Annals, year 162, section 2.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin 'Baron. ann. 162. sec. 2.' is a standard abbreviated citation = Baronius, Annales, anno (year) 162, sectio 2; candidates A and C render it exactly and contain no marks not in the Latin.
- Issue on gpt61sol `"Annals"` → **accept**: The Latin 'ann.' (Annales) has no quotation marks; B inserts double quotes with no warrant in the Latin.

## seg_p0073_fn_003

**Latin:** Petr. de Natalibus, catalog. Sanctor. lib. 5. cap. 14.

**Final:** Peter de Natalibus, Catalogue of Saints, book 5, chapter 14.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin is an abbreviated bibliographic citation ('catalog. Sanctor. lib. 5. cap. 14.') expanding to Catalogus Sanctorum. Candidate C renders the title plainly without adding punctuation the Latin lacks; 'Catalogue' is the standard English spelling for a title of this work.
- Issue on gpt61sol `"Catalogue of Saints"` → **reject**: No judge flagged it, but the Latin has no quotation marks around the title; B introduces them, so C's unquoted form is preferred.

## seg_p0073_fn_004

**Latin:** Baron. Martyrolog. Roman. Januar. 16. Jacobus Januensis, in legenda aurea, cap. 91. de SS. Praxede et Potentiana. “ In pace quieverunt circa annos Domini CLXV. sub Marco Antonino.”

**Final:** Baronius, Roman Martyrology, January 16. Jacobus Januensis (James of Genoa), in the Golden Legend, chapter 91, on Saints Praxedes and Potentiana. "They rested in peace around the year of the Lord 165, under Marcus Antoninus."

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: Based on C, which is cleanest, but restoring the epithet the Latin actually prints: 'Jacobus Januensis' = James the Genoese, not the later-standard 'de Voragine.' Kept 'annos Domini CLXV' as the literal 'year of the Lord 165' (not B's 'AD 165'), CLXV=165, and 'Praxede et Potentiana' as Praxedes and Potentiana (not A's 'Praxedis').
- Issue on gpt61sol `Jacobus de Voragine` → **accept** [judge severity: minor]: Latin prints 'Jacobus Januensis'; 'de Voragine' is a silent substitution of a different epithet, so restore 'Januensis'/'of Genoa'.
- Issue on gemini31 `Jacobus de Voragine` → **accept** [judge severity: minor]: Same: the Latin's epithet is 'Januensis' (the Genoese), not 'de Voragine', even though the referent is correct.

## seg_p0073_fn_007

**Latin:** Id. ann. 159. sec. 8. et 166. sec. 2.

**Final:** The same author, Annals, 159, section 8, and 166, section 2.

- Base: gpt61sol · confidence: medium · needs human: True
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin "Id. ann. 159. sec. 8. et 166. sec. 2." is a citation; "Id."=Idem (the same author), and "ann." is a single abbreviation expanding to either Annales (a titled work) or anno (year). Given the numbered sectiones under successive year-numbers, this matches the Baronius-style citation of the Annales, so I expand "ann." once as "Annals" and keep the numbers/sections exact; I base on C but strike its unsupported "AD" (anno Domini is not in the Latin) and its invented quotation marks around Annals.
- Issue on gemini31 `Annals, year` → **accept** [judge severity: minor]: There is a genuine redundancy: "ann." is one abbreviation and must be rendered once. B renders it twice (Annals + year). The correct single expansion here is Annales, so "year" is the superfluous addition (note A commits the same doubling, unflagged, and adds a further "year" before 166 that the Latin's bare "et 166" lacks).

## seg_p0073_s0001

**Latin:** Baronius tamen^f quatuor hisce non unum solum patrem Pudentem, quod ab aliis quoque factum ostendimus, sed unam etiam matrem Priscillam, non alium, opinor, quam seipsum authorem hic secutus, satis confidenter assignat.

**Final:** Baronius, however, quite confidently assigns to these four not only a single father, Pudens, which I have shown was also done by others, but also a single mother, Priscilla, following no other authority here, I think, than himself.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: C renders the Latin most faithfully: it preserves the correlative 'non unum solum... sed etiam' as 'not only... but also' (which A flattens to 'both... and'), translates 'authorem' as 'authority', and keeps Ussher's order by placing the 'hic secutus' clause at the end as in the Latin. B is also accurate but reorders the self-authority clause to the front; C needs no edit.

## seg_p0073_s0002

**Latin:** Verum tum in actis Potentianæ sive Pudentianæ manuscriptis, quæ a pastore etiam illo ad Timotheum scripta finguntur, tum in vita Pudentis apud Petrum^g Equilinum; Priscilla non uxor sed mater Pudentis, Sabinella mater Pudentianæ et Praxedis, uxor vero Pudentis statuitur.

**Final:** But both in the manuscript Acts of Potentiana (or Pudentiana) — which are feigned to have been written by that same pastor to Timothy — and in the Life of Pudens in Peter of Equilino, Priscilla is set down not as the wife but as the mother of Pudens, while Sabinella is made the mother of Pudentiana and Praxedis and, indeed, the wife of Pudens.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: B is the only candidate that renders every element faithfully: 'finguntur' as the skeptical 'are feigned to have been written', the 'etiam illo' emphasis as 'that same pastor', and the full 'non uxor sed mater' / 'uxor vero' contrast (Priscilla recast as mother, Sabinella as wife of Pudens, with the singular 'statuitur' governing both). No edit improves it against the Latin.
- Issue on gemini31 `written by that Pastor to Timothy` → **accept** [judge severity: minor]: 'a pastore etiam illo' carries emphatic 'etiam' ('that same/very pastor also'), which A leaves unrendered; a genuine if minor loss. B's 'that same pastor' captures it.
- Issue on gpt61sol `identify Priscilla as Pudens's mother` → **accept** [judge severity: minor]: Latin 'Priscilla non uxor sed mater Pudentis' states a pointed contrast that mirrors Sabinella as 'uxor vero'; C drops 'non uxor sed', erasing the deliberate wife/mother reassignment.
- Issue on gpt61sol `are likewise represented as having been written` → **accept** [judge severity: minor]: 'finguntur' marks the acts as spurious/forged ('are feigned'); 'represented as' neutralizes Ussher's skepticism.

## seg_p0073_s0003

**Latin:** Quorum prius de Priscilla illud, in suis etiam manuscriptis Pudentianæ actis reperiri agnoscit ipse Baronius^h: posterius hoc de Sabinella, in martyrologiis etiam Bedæ, Adonis et Notkeri, ad XIV. Kalendas Junii, legitur. Quod si Timotheum et Novatum Pudentis filios fuisse admittamus: Claudia fortasse Britanna, ex qua liberos aliquot Pudentem suscepisse Martialis author est, mater illis assignanda videretur, potius quam Priscilla. (Sabinellæ enim filios fuisse nemo dicit) atque ita minus esset mirandum, quod convertendi Britannos curam Timotheus hic in se susciperet, si ipse Britannica satus fuisset origine. Lucii certe regis conversio ultra Pii episcopi Romani tempora, quibus Timotheum vixisse ostendimus, protendi non potest: si verum sit quod in Britannica^i historia est traditum, eum “ ab hac migravisse vita anno ab incarnatione Domini centesimo quinquagesimo sexto.” Id enim post Galfridum Monemuthensem affirmant Johannes Castorius, Thomas Harfeldius, Ponticus^k Virunnius, authores annalium Wigorniensium, Halensium, et aliorum anonymorum complurium.

**Final:** Of these, the former — the point concerning Priscilla — Baronius himself acknowledges is found even in his own manuscript Acts of Pudentiana; the latter, concerning Sabinella, is read also in the martyrologies of Bede, Ado, and Notker, at the fourteenth of the Kalends of June (19 May). But if we grant that Timothy and Novatus were sons of Pudens, then Claudia — perhaps the Briton, by whom, as Martial attests, Pudens had several children — would seem the mother to be assigned to them, rather than Priscilla (for no one says that they were Sabinella's sons); and thus it would be less surprising that this Timothy took upon himself the care of converting the Britons, if he had himself been sprung from British stock. The conversion of King Lucius certainly cannot be extended beyond the times of Pius, bishop of Rome, during which we have shown that Timothy lived — if what is handed down in the British history is true, that he "departed from this life in the one hundred and fifty-sixth year from the incarnation of the Lord." For this, following Geoffrey of Monmouth, is affirmed by John Castorius, Thomas Harfeldius, Ponticus Virunnius, the authors of the annals of Worcester and of Hales, and of several other anonymous annals.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: A is the cleanest and most faithful base: it preserves 'fortasse' ('perhaps'), the Roman-calendar date form 'XIV Kal. Jun.' (with a helpful gloss) rather than silently converting it as C does, keeps the Latinized names (Castorius, Harfeldius), and adds no quotation marks the Latin lacks (C wrongly quotes 'British History'). I made three minimal edits against the Latin: 'admittamus' and 'ostendimus' are authorial plurals, so 'I grant'/'I have shown' → 'we grant'/'we have shown'; 'Sabinellæ filios fuisse' refers to Timothy and Novatus, so 'that Sabinella had sons' → 'that they were Sabinella's sons'; and 'aliorum anonymorum complurium' continues the genitive 'annalium', so 'anonymous works' → 'anonymous annals'.
- Issue on gemini31 `Claudia the Briton` → **accept** [judge severity: minor]: Latin 'Claudia fortasse Britanna' hedges with 'fortasse' (perhaps); B drops it and asserts the identification flatly.
- Issue on gemini31 `from whom Martial is the authority that Pudens had several children` → **accept** [judge severity: minor]: Genuinely awkward rendering of 'ex qua ... Martialis author est'; 'by whom, as Martial attests, Pudens had several children' is the natural scholarly English.
- Issue on gemini31 `of several other anonymous writers` → **accept** [judge severity: minor]: 'aliorum anonymorum complurium' is genitive parallel to 'annalium' (other anonymous annals), not persons; 'authors of ... writers' misattaches the adjective.

## seg_p0074_fn_001

**Latin:** Galfrid. Monemuthens. de gestis Briton. lib. 2. cap. 2.

**Final:** Geoffrey of Monmouth, On the Deeds of the Britons, book 2, chapter 2.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin "Galfrid. Monemuthens. de gestis Briton. lib. 2. cap. 2." is a citation: Galfridus Monemuthensis = Geoffrey of Monmouth, "de gestis Briton." = De gestis Britonum (On the Deeds of the Britons), lib. 2 cap. 2 = book 2, chapter 2. Candidate A renders all elements correctly and, crucially, adds no quotation marks, since the Latin has none; B and C both introduce unwarranted double quotes around the title.

## seg_p0074_fn_002

**Latin:** Initio lib. 5. in prima editione, quæ prodiit Augustæ Vindelic. anno 1534. nam in posterioribus editionibus pro anno 156. male repositus habetur 158.

**Final:** At the beginning of book 5, in the first edition, which appeared at Augsburg in the year 1534; for in the later editions, in place of the year 156, 158 is wrongly substituted.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: B is the most faithful: it renders 'nam' ('for'), preserves 'Augustæ Vindelic.' as Augsburg and the numerals 1534/156/158 exactly, and tracks 'pro anno 156 ... male repositus habetur 158' literally as 'in place of the year 156, 158 is wrongly substituted.'
- Issue on gpt61sol `in later editions` → **accept** [judge severity: minor]: C drops 'nam' ('for'), losing the explicit causal/explanatory force the Latin marks; B retains it correctly.

## seg_p0074_fn_003

**Latin:** Crantz. Metropol. lib. 1. cap. 6.

**Final:** Crantz, "Metropolis," book 1, chapter 6.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin prints the author's name as "Crantz." (abbreviated); proper names must match the Latin, so A's "Crantz" is exact, while B's expansion "Crantzius" and C's modernized "Krantz" both alter the printed form. "Metropol." is the title of Krantz's work, correctly expanded to "Metropolis," and "lib. 1. cap. 6." is book 1, chapter 6.

## seg_p0074_s0001

**Latin:** Sed non est dissimulandum, de tempore conversionis Lucii miram reperiri inter scriptores discordiam. “ Centum ferme annis a partu virginis,” eam contigisse pronuntiat Paulus Jovius in descriptione Britanniæ. Albertus^l Crantzius sub “ Alexandro primo ejus nominis summo pontifice” factam esse notat: Ninius, sub antecessore illius Euaristo.

**Final:** But it must not be concealed that a remarkable disagreement is found among writers concerning the time of Lucius's conversion. Paulus Jovius, in his description of Britain, declares that it happened "nearly a hundred years after the virgin's childbearing." Albertus Crantzius notes that it took place under "Alexander, the first of that name, supreme pontiff"; Ninius, under his predecessor Euaristus.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the most accurate base: it renders "non est dissimulandum" faithfully ("must not be concealed"), keeps "descriptione Britanniæ" unquoted as the Latin has it (B and C wrongly add quotation marks the Latin lacks), and preserves the Latin name-forms Euaristus/Ninius. I made minimal fixes against the Latin: restored "Paulus Jovius"/"Albertus Crantzius" (the Latin forms, which A had changed to Paolo Giovio/Albert Crantz), moved the opening quote so "sub"="under" stays outside the quotation as in the Latin, and rendered "primo ejus nominis summo pontifice" as "the first of that name, supreme pontiff" so the ordinal attaches to Alexander.
- Issue on gpt61sol `Alexander, the first supreme pontiff of that name` → **accept** [judge severity: minor]: Valid: 'primo ejus nominis' is Alexander's ordinal (Alexander I) with 'summo pontifice' in apposition; the reorder obscures this. Fixed to 'the first of that name, supreme pontiff.'
- Issue on gemini31 `Nennius` → **accept** [judge severity: minor]: Valid: the Latin prints 'Ninius'; proper names must match the Latin exactly, so the conventional 'Nennius' is a normalization. Kept 'Ninius.'

## seg_p0074_s0002

**Latin:** “ Anno,” inquit, “ Dominicæ incarnationis centesimo sexagesimo quarto Lucius Britannicus rex cum universis regulis totius Britanniæ baptismum susceperunt; missa legatione ab imperatoribus Romanorum, et a papa Romano Euaristo.” Vel ut habetur in duobus bibliothecæ Cottonianæ exemplaribus antiquissimis, quæ nullum tamen autoris nomen præferunt: “ Post centum et sexaginta septem annos post adventum Christi, Lucius Britannicus rex cum omnibus regulis totius Britannicæ gentis baptismum suscepit; missa legatione ab imperatore Romanorum, et a papa Romano Euaristo.” Quæ temporibus pessime divisa esse, nemo non videt. Euaristum enim undecimo Trajani anno, qui fuit æræ Christianæ centesimo et octavo Gallo et Bradua consulibus vivere desiisse, ex Eusebio et libro pontificali constat: anno vero centesimo sexagesimo quarto et centesimo sexagesimo septimo duo fratres Marcus et Lucius Aurelius simul Romanum imperium administrarunt; sed episcopatum nondum adeptus est Eleutherius, sive (ut in vetustis codicibus rectius appellatur) Eleutherus, sub quo Lucium primum Christo nomen dedisse, tum apud omnes communiter authores, tum in uno etiam ipsius Ninii exemplari scriptum invenio.

**Final:** “In the year,” he says, “one hundred and sixty-four of the Lord's incarnation, Lucius, king of the Britons, together with all the petty kings of all Britain, received baptism, an embassy having been sent by the Roman emperors and by the Roman pope Euaristus.” Or, as it stands in two most ancient copies of the Cottonian library, which nevertheless bear no author's name: “One hundred and sixty-seven years after the coming of Christ, Lucius, king of the Britons, together with all the petty kings of the whole British people, received baptism, an embassy having been sent by the Roman emperor and by the Roman pope Euaristus.” Everyone can see how badly these accounts are apportioned in their chronology. For it is established from Eusebius and from the pontifical book that Euaristus ceased to live in the eleventh year of Trajan, which was the one hundred and eighth year of the Christian era, in the consulship of Gallus and Bradua; while in the years one hundred and sixty-four and one hundred and sixty-seven the two brothers Marcus and Lucius Aurelius administered the Roman empire jointly—yet Eleutherius, or (as he is more correctly called in the ancient codices) Eleutherus, had not yet attained the episcopate, under whom I find it written, both commonly among all authors and even in one copy of Nennius himself, that Lucius first gave his name to Christ.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: B is chosen essentially verbatim: it alone keeps the quotation marks where the Latin sets them, closing after “Anno,” (“In the year,”) and reopening for the rest after “inquit”, whereas A folds the whole date into the first quoted segment. B also spells out every numeral as the Latin does (centesimo sexagesimo quarto, etc.) and renders “Christo nomen dedisse” literally as “gave his name to Christ.” It correctly keeps the singular/plural contrasts (imperatoribus/imperatore, susceperunt/suscepit) and the “sub quo” relative clause tying Lucius's conversion to Eleutherus.

## seg_p0075_s0001

**Latin:** Venerabilis Beda libro primo historiæ Anglorum, capite quarto ita rem explicat: “Anno ab incarnatione Domini centesimo quinquagesimo sexto, Marcus Antoninus Verus, quartus decimus ab Augusto, regnum cum Aurelio Commodo fratre suscepit. Quorum temporibus cum Eleuther vir sanctus pontificatui Romanæ Ecclesiæ præesset, misit ad eum Lucius Britannorum rex epistolam, obsecrans ut per ejus mandatum Christianus efficeretur. Et mox effectum piæ postulationis consecutus est. Susceptamque fidem Britanni usque in tempora Diocletiani principis inviolatam integramque quieta in pace servabant.” Et in epitome ejusdem historiæ: “Anno Dominicæ incarnationis centesimo sexagesimo septimo, Eleuther Romæ præsul factus, quindecim annis Ecclesiam gloriosissime rexit: cui literas rex Britanniæ Lucius mittens, ut Christianus efficeretur petiit et impetravit.”

**Final:** The Venerable Bede, in the first book of his History of the English, chapter 4, explains the matter thus: "In the one hundred and fifty-sixth year from the incarnation of the Lord, Marcus Antoninus Verus, the fourteenth from Augustus, took up the empire with his brother Aurelius Commodus. In their times, when the holy man Eleuther presided over the pontificate of the Roman Church, Lucius, king of the Britons, sent a letter to him, entreating that by his mandate he might be made a Christian. And he soon obtained the effect of his pious request. The Britons preserved the faith they had received inviolate and entire in quiet peace until the times of the emperor Diocletian." And in the epitome of the same history: "In the one hundred and sixty-seventh year of the Lord's incarnation, Eleuther, having been made bishop at Rome, ruled the Church most gloriously for fifteen years: to whom Lucius, king of Britain, sending a letter, asked that he might be made a Christian, and obtained his request."

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: B is the most faithful: it renders "historiæ Anglorum" as "History of the English" without inventing the conventional full title, keeps the plural "tempora" as "times," and tracks the Latin closely throughout. I made only cosmetic edits (removed the markdown italics on the title; rendered "Romæ... factus" as locative "made bishop at Rome," matching the locative Romæ).
- Issue on gpt61sol `Ecclesiastical History of the English People` → **accept** [judge severity: minor]: Latin has only "historiæ Anglorum"; "Ecclesiastical" and "People" are supplied, not in the source. A commits the same addition; B does not.

## seg_p0075_s0002

**Latin:** Ex quibus duobus locis inter se collatis observo, I. Bedam, suas quasdam rationes secutum, exordium imperii Marci et Lucii Aurelii (quod in annum nativitatis Dominicæ, juxta vulgarem nostram supputationem, CLXI. incidit) ab anno Dominicæ incarnationis CLVI. repetere: et quidem a fine illius, ut videtur. Quandoquidem ipsi circa Nonas Martii imperare inceperunt; anni vero incarnationis in IX. Kalend. April. terminantur. II. Lucio Aurelio tribuere illum (cum Julio Capitolino, Aurelio Victore, et Eutropio) annos imperii XI. non IX. ut ab aliis factum.

**Final:** From these two passages, compared with each other, I observe: I. That Bede, following certain reckonings of his own, traces the beginning of the reign of Marcus and Lucius Aurelius (which falls in the year 161 of the Lord's nativity, according to our common reckoning) back to the year 156 of the Lord's incarnation—and indeed, as it seems, from the end of that year; since they began to reign around the Nones of March, whereas the years of the incarnation end on the ninth day before the Kalends of April. II. That he assigns to Lucius Aurelius (together with Julius Capitolinus, Aurelius Victor, and Eutropius) eleven years of reign, not nine, as others have done.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: Candidate A is accurate throughout and alone preserves the Latin's Roman calendar forms ('Nonas Martii', 'in IX. Kalend. April.') as 'the Nones of March' and 'the ninth day before the Kalends of April', the polished scholarly rendering the judge faulted C for lacking; numerals (161, 156, XI/eleven, IX/nine) and all proper names match the Latin exactly. No edit is needed.
- Issue on gemini31 `on the ninth of the Kalends of April` → **accept** [judge severity: minor]: 'in IX. Kalend. April.' is a.d. IX Kal. Apr.; 'ninth day before the Kalends of April' (as in A) is the correct scholarly form, so C's calque is a genuine, though minor, infelicity—meaning preserved.

## seg_p0075_s0003

**Latin:** III. Ad XI. illorum annorum extremum, Eleutheriani episcopatus exordium ab eo referri: ut anni CLVI. ex CLXV. subducti calculus manifestum facit. Et quidem juxta libri pontificalis rationes initium Eleutheri ab XI. Marci anno fuisset deducendum quo consules fuerunt Severus et Herennianus: (erat is vulgaris nostræ æræ annus CLXXI. juxta Bedæ vero hypothesin CLXVII.) licet juxta Eusebianam chronologiam, quam nos ut veriorem sequimur, a XVI. ejusdem anno deduci debuisset, ab anno videlicet Christi CLXXVII. sive æræ vulgatæ Dionysianæ CLXXVI. quo consulatum gesserunt Pollio et Aper. IV. Cum Marci et Lucii Aurelii temporibus Lucium Britannorum regem epistolam misisse Beda significet; et ipsius Eleutheri initium (ut jam ostensum est) in conjuncti duorum fratrum imperii postremo anno collocet : ex illius sententia, Lucii legationem ad primum Eleutheri annum necessario esse referendam. Id quod in Latino-Saxonicis annalibus, quos a V. Cl. Guilielmo Camdeno acceptos in instructissima sua bibliotheca reposuit D. Robertus Cottonus, ita clarius expressum invenio.

**Final:** III. That by him the beginning of Eleutherus's episcopate is referred to the end of those eleven years, as the arithmetic of 156 subtracted from 165 makes plain. And indeed, according to the calculations of the Pontifical Book, the beginning of Eleutherus would have had to be derived from the eleventh year of Marcus, in which Severus and Herennianus were consuls (this was, by our common era, the year 171, but by Bede's hypothesis 167)—although, according to the Eusebian chronology, which I follow as the truer one, it ought to have been derived from the sixteenth year of the same, that is, from the year of Christ 177, or 176 of the common Dionysian era, in which Pollio and Aper held the consulship. IV. Since Bede indicates that Lucius, king of the Britons, sent a letter in the times of Marcus and Lucius Aurelius, and places the beginning of Eleutherus himself (as has already been shown) in the last year of the joint reign of the two brothers, it follows from his view that Lucius's embassy must necessarily be referred to the first year of Eleutherus. This I find expressed more clearly, as follows, in the Latin-Saxon annals, which Sir Robert Cotton, having received them from that most distinguished man William Camden, deposited in his richly furnished library.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: B is the most literal and scholarly across both sections (keeps the enumerated indirect-statement 'That... is referred', 'Eleutherus', and all numerals/consuls correctly). I made two minimal edits: changed B's 'sent his letter' to 'sent a letter' since 'epistolam misisse' has no possessive, and restored 'ita' ('as follows') in the closing sentence, which points forward to the annal quotation and which A and B both dropped.
- Issue on gpt61sol `the learned William Camden` → **accept** [judge severity: minor]: 'V. Cl.' = Vir Clarissimus = 'most distinguished/illustrious'; 'learned' names a different attribute. Minor but genuine; my final uses 'most distinguished'.

## seg_p0076_fn_001

**Latin:** Volum. 2. generat. 6.

**Final:** Volume 2, generation 6.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0076_fn_002

**Latin:** Enneadis 7. lib. 5.

**Final:** Ennead 7, book 5.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin "Enneadis 7. lib. 5." is a terse citation: "Enneadis 7" (genitive, 'of Ennead 7') and "lib. 5" (book 5). B/C render it cleanly without expansion; I pick B (identical to C).
- Issue on gpt61sol `“Enneads”, ennead 7` → **accept** [judge severity: minor]: A doubles the single Latin element 'Enneadis 7' by adding a standalone quoted title 'Enneads' plus 'ennead 7', and introduces quotation marks the Latin lacks; numbers are fine but the titular gloss is an unwarranted addition.

## seg_p0076_fn_003

**Latin:** Scotor. histor. lib. 5.

**Final:** History of the Scots, book 5.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Scotor. histor. lib. 5." (Scotorum historia, liber 5) is an abbreviated citation of a work title with no quotation marks; candidate A renders it faithfully without adding punctuation the Latin lacks. Candidates B and C introduce opening/closing quotation marks absent from the Latin, violating the rule to reproduce only the quotation marks actually present.

## seg_p0076_s0001

**Latin:** “ Anno CLXVII. Eleutherus suscepit papatum, et tenuit XV. annos, et hoc ipso anno misit Lucius Britwalanorum rex [on ðẏſan ẏlcan geare ſende luciuſ rex britƿalana cing ⁊ bæd fulƿihteſ. ⁊ he him ſona ſende.] Similiter et recentiores, Platina in vita Eleutheri, et Nauclerus in chronographia^m, “ Inito pontificatu, statim epistolam accepit a Lucio rege Britanno, qua rogabatur, ut se ac suos in Christianorum numerum reciperet.” Jacobus Philippus Bergomensis, in supplemento chronicorum, libro octavo.

**Final:** “In the year 167 Eleutherus took up the papacy and held it for fifteen years, and in this very year Lucius, king of the Britwalani, sent [on ðắſan ắlcan geare ſende luciuſ rex britƟalana cing ⁊ bæd fulƟihteſ. ⁊ he him ſona ſende.] Likewise too the more recent writers — Platina in the Life of Eleutherus, and Nauclerus in his Chronography: “Upon entering the pontificate, he at once received a letter from Lucius, the British king, by which he was asked to admit him and his people into the number of the Christians.” Jacobus Philippus Bergomensis, in the Supplement of Chronicles, book eight.

- Base: opus48 · confidence: medium · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: Built on C, which alone keeps the proper name 'Britwalani' (Lat. 'Britwalanorum', distinct from 'Britanno' later), renders bare 'misit' as 'sent' without an invented object, and does not quote-mark the Latin titles (chronographia etc.). I restored the opening quotation mark the Latin prints before 'Anno CLXVII' (which C dropped) and, since that quote has no closing mark before 'Similiter', left it unclosed per the Latin; and I removed the English gloss of the Old English, since Ussher prints the Old English verbatim without translating it.
- Issue on gemini31 `[in this same year Lucius, king of the Britons, sent and asked for baptism, and he immediately sent it to him]` → **accept** [judge severity: minor]: Ussher quotes the Old English verbatim inside brackets with no Latin translation; an English rendering is text beyond the source, so I kept the Old English verbatim and dropped the gloss.
- Issue on gpt61sol `sent a message` → **accept** [judge severity: minor]: 'misit' and the Old English 'ſende' are objectless; 'a message' supplies a noun not in the Latin. I use bare 'sent'.

## seg_p0076_s0002

**Latin:** “ Hic in principio sui pontificatus a Lucio Britannico rege epistolam accepit, qua rogabatur, ut se suosque omnes baptizare dignaretur.” Ant. Sabellicus^n, et Hector Boethius^o, “ Cum hoc nuper dignitatem adepto, Lucius Britanniæ rex per literas egit, ut se et suos vellet Christianorum numero addicere.”

**Final:** “At the beginning of his pontificate he received a letter from Lucius, king of the Britons, asking him to consent to baptize him and all his people.” Antonio Sabellico and Hector Boece write: “Shortly after he had attained this dignity, Lucius, king of Britain, approached him by letter, asking him to admit him and his people into the number of Christians.”

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: B is both accurate and already in clean modern scholarly English: it correctly reads the two ablative-absolute-style constructions ('Cum hoc nuper dignitatem adepto' = 'shortly after he had attained this dignity', referring to the newly raised pontiff) and renders 'se suosque omnes'/'se et suos' with their contextual reference to Lucius and his people, with 'omnes' kept as 'all'. A and C translate the same sense correctly but stiltedly; since we must not paraphrase for style alone, the already-fluent B is the better base rather than lightly editing A or C.
- Issue on gemini31 `With him having recently obtained this dignity` → **reject** [judge severity: minor]: Accurate rendering of the ablative absolute 'Cum hoc nuper dignitatem adepto'; the 'hoc' = the pontiff is correctly understood. A style/awkwardness note only, not a translation error.
- Issue on gemini31 `With him having recently obtained this dignity` → **reject** [judge severity: minor]: Same ground as the gpt claim: grammatically and semantically correct; stiltedness is a register preference, not an error against the Latin.
- Issue on opus48 `With this man, lately raised to that dignity, Lucius, king of Britain, dealt by letter, that he might be willing to enroll him` → **reject** [judge severity: minor]: Faithful to 'Cum hoc ... per literas egit, ut ... vellet ... addicere'; the sense is right. Only a style objection, so not a correctness error.

## seg_p0076_s0003

**Latin:** Marianus Scotus, et ejus sectator Florentius Wigorniensis, ut ut in applicatione annorum Domini ad annos imperatorum a Beda, Eusebio et aliis omnibus discedat, initium tamen Eleutheri cum Eusebio in chronico ad XVI. Marci (XV. habent vulgati codices, contra fidem MSS. Mariani exemplarium :) legationem Lucii cum Beda ad initium Eleutheri, et horum utrumque ad consulatum Pollionis et Apri non male retulit. Nec temporis, quo fides Christiana a Lucio primum est suscepta, certior aliqua circumscriptio inveniri potest inter tam multas tamque discrepantes hac de re scriptorum sententias: quarum viginti quinque visum est subjicere. Assignant enim hic annum Christi CXXXVII. Burtonensium annalium interpolator.

**Final:** Marianus Scotus, and his follower Florence of Worcester, although in applying the years of the Lord to the years of the emperors he departs from Bede, Eusebius, and all others, nevertheless rightly assigned the beginning of Eleutherus, together with Eusebius in the Chronicle, to the sixteenth year of Marcus (the common printed copies have the fifteenth, against the authority of the manuscript copies of Marianus); the embassy of Lucius, together with Bede, to the beginning of Eleutherus; and both of these to the consulship of Pollio and Aper. Nor can any more certain delimitation of the time at which the Christian faith was first received by Lucius be found among so many and so divergent opinions of writers on this matter, twenty-five of which I have thought fit to append. For here they assign the year of Christ 137: the interpolator of the Annals of Burton.

- Base: gemini31 · confidence: medium · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A is the strongest for the main period: it keeps the singular verbs (discedat, retulit) as 'he departs' / 'assigned' and renders the litotes 'non male retulit' cleanly as 'rightly assigned.' I made two minimal edits: 'contra fidem' to 'against the authority' (not 'reliability'), and the closing clause, since 'Assignant' is plural and 'interpolator' a singular nominative, so it is the opening of the 25-item list ('they assign ... 137: the interpolator of the Annals of Burton'), not a single sentence with the interpolator as subject. I added no double quotes, as the Latin has none in this unit, and kept 'Marcus' (Latin 'Marci') without expanding to 'Aurelius.'
- Issue on gemini31 `against the reliability of the manuscript copies of Marianus` → **accept** [judge severity: minor]: 'contra fidem MSS.' = against the authority/testimony of the manuscripts, which attest the sixteenth year; 'reliability' wrongly implies Ussher impugns them. Edited to 'authority.'
- Issue on opus48 `among the so many and so discordant opinions of writers` → **accept** [judge severity: minor]: 'tam multas tamque discrepantes' is better as 'so many and so divergent'; 'the so many' is unidiomatic. Adopted the correlative without the article.

## seg_p0077_fn_001

**Latin:** Chronic. de Pipwell.

**Final:** Chronicle of Pipwell.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Chronic. de Pipwell." is an abbreviated source citation (Chronicon de Pipwell); I render it "Chronicle of Pipwell." Candidate C's structure is correct, but the proper name must match the Latin exactly, so I keep the Latin spelling "Pipwell" rather than the modernized "Pipewell" used by A and C.
- Issue on gpt61sol `"Chronicle of Pipwell"` → **reject**: No judge claim, but B adds quotation marks absent in the Latin; B does preserve the correct name spelling 'Pipwell'.

## seg_p0077_fn_002

**Latin:** Vid. Naucler. volum. 1. generat. 6. fol. 25. et generat. 30.

**Final:** See Nauclerus, volume 1, generation 6, folio 25, and generation 30.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: A citation; all three candidates are near-identical. The Latin abbreviations (Vid., volum., generat., fol.) are expanded to natural modern scholarly English ('See', 'volume', 'generation', 'folio'); the numerals 1, 6, 25, 30 and the name Nauclerus match the Latin exactly. Expanding 'fol.' to 'folio' (A/C) reads better in modern scholarly prose than retaining 'fol.' (B); either is defensible, so no human review needed.

## seg_p0077_s0001

**Latin:** CL. Annales monasterii de Crokysdene, et Bartholomæus de Cotton, in tractatu de archiepiscopis et episcopis Angliæ.

**Final:** CL. The Annals of the monastery of Crokysdene, and Bartholomew de Cotton, in his treatise on the archbishops and bishops of England.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: Minimal edit of B: it alone keeps the Roman marginal numeral "CL." (not A's "150."), retains "de Cotton" (which C drops), and adds no quotation marks the Latin lacks (which C invents around the titles). I corrected B's "Crokysden" back to the Latin spelling "Crokysdene," since proper names must match the Latin exactly.

## seg_p0077_s0002

**Latin:** CLV. Galfridus Malmesburiensis, et Johannes Gerbrandus Leydensis, in chronic.

**Final:** CLV. Geoffrey of Malmesbury, and John Gerbrand of Leiden, in their chronicles.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: C matches the Latin exactly: it keeps the running section number 'CLV.' as printed (not converting to Arabic '155' as A does), preserves the comma before 'et', and renders both names in conventional English form ('Galfridus Malmesburiensis' = Geoffrey of Malmesbury; 'Johannes Gerbrandus Leydensis' = John Gerbrand of Leiden), unlike B which leaves the second name untranslated Latin. 'in chronic.' = 'in chronicis', 'in their chronicles.'

## seg_p0077_s0003

**Latin:** Bel. lib. 2. cap. 1.

**Final:** Bel., book 2, chapter 1.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A marginal citation; 'lib.' and 'cap.' are rendered with the conventional English 'book' and 'chapter', while the abbreviated 'Bel.' is retained as printed. A and B are identical; C merely omits the comma after 'Bel.'

## seg_p0077_s0004

**Latin:** CLVI. Gotcelinus Bertinianus monachus, in majore historia vitæ Augustini, capite tricesimo secundo. Guido de Columna, a Fabiano citatus, author libri de primo statu Landavensis Ecclesiæ : eumque secutus Johannes Tinmuthensis et Johannes Capgravius in vita Dubricii. Thomas Rudburnus senior in chronico minore. Thomas Stubs in libro de Eboracensibus archiepiscopis. Chronicon vetus^p, vocatum Brutus, &c. Guil. Caxton in chronic. Anglic^q.

**Final:** CLVI. Goscelin, a monk of Saint-Bertin, in his larger history of the life of Augustine, chapter 32. Guido de Columna, cited by Fabyan, author of the book on the first state of the Church of Llandaff: and following him John of Tynemouth and John Capgrave in the life of Dubricius. Thomas Rudborne the elder in his minor chronicle. Thomas Stubbs in his book on the archbishops of York. An old chronicle, called Brutus, etc. William Caxton in his English chronicles.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A is the most faithful: it adds no quotation marks (the Latin prints none, so C's quoted titles and B's quoted "Brutus" are editorial additions) and avoids B's interpolated "their" for plain "in vita Dubricii." I made two minimal fixes to A: restored the Latin numeral "CLVI" (A converted it to "156") and the Latin name-form "Guido" (A anglicized to "Guy"), both governed by the numeral/proper-name rule. "primo statu" = "first state" (literal, over B's "earliest"/C's "Early").

## seg_p0077_s0005

**Latin:** CLVII. Rogerus de Wendover, et Matthæus Westmonasteriensis MS. (nam impressus habet CLVIII.) CLXII. Marianus Scotus, Florentius Wigorniensis, et Johannes de Taxster in suis chronicis. Item Robertus Glocestrensis in historico poemate de regibus Angliæ : author historiæ Eboracensium archiepiscoporum, qui circa annum MCCCCLX. floruit ; et Richardus Lepidus Bartholinus, in epistola ad D. Robertum Wingfeld.

**Final:** CLVII. Roger of Wendover and Matthew of Westminster in manuscript (for the printed edition has CLVIII). CLXII. Marianus Scotus, Florence of Worcester, and John de Taxster, in their chronicles. Also Robert of Gloucester, in his historical poem on the kings of England; the author of the history of the archbishops of York, who flourished around MCCCCLX; and Richardus Lepidus Bartholinus, in a letter to Sir Robert Wingfield.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: I take B, which best preserves the Latin numerals (CLVII, CLVIII, CLXII, MCCCCLX) per the match-exactly rule and renders 'Matthæus Westmonasteriensis MS.' correctly as 'in manuscript' (contrasting with 'impressus'/printed), but I remove the double quotation marks B added around 'History of the Archbishops of York': the Latin 'author historiæ Eboracensium archiepiscoporum' carries no quotation marks, and the rule forbids introducing any the Latin lacks. C's '157…162' Arabic conversion and its 'the manuscript of Matthew of Westminster' (misreading MS. as the subject rather than the copy that reads CLVII) are the weaker choices.

## seg_p0077_s0006

**Latin:** CLXIV. Antiquitatum Wintoniensis ecclesiæ collector ; et ante eum Ninius in cujus apographo, ad Dunelmensium monachorum bibliothecam quondam spectante, hujusmodi etiam habetur veteris librarii annotatio : “ Ex quo Brittones primum fidem Christi, tradente papa Euaristo, regnante rege Lucio susceperunt ; Hoc anno gratiæ MCLXVI. duo supra mille anni transacti sunt.” Nam in eo codice, et duobus aliis quæ consului Ninii exemplaribus, “ Post CLXIV. annos post adventum Christi Lucius” baptismum suscepisse legitur : licet in alio CXLIV. et duobus anonymis Cottonianis CLXVII. annos exaratos invenerim.

**Final:** CLXIV. The collector of the antiquities of the Church of Winchester; and before him Ninius, in whose copy, formerly belonging to the library of the monks of Durham, there is also found an annotation of an old copyist to this effect: "From the time when the Britons first received the faith of Christ, delivered by Pope Evaristus, during the reign of King Lucius; in this year of grace 1166, one thousand and two years have passed." For in that manuscript, and in two other copies of Ninius which I have consulted, it is read that "164 years after the advent of Christ, Lucius" received baptism: although in another I found 144, and in two anonymous Cottonian manuscripts 167 years written.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A is base: it alone reproduces the Latin's quotation placement, which brackets only "Post CLXIV. annos post adventum Christi Lucius" and leaves "baptismum suscepisse legitur" outside — so the quote correctly closes after "Lucius," with "received baptism" unquoted; B wrongly encloses "received baptism" and C drops "Lucius" from inside the marks. I made two minimal fixes against the Latin: restored the section label "CLXIV." (A had printed "164.") and the author's name "Ninius" (Latin prints Ninius/Ninii, not the normalized Nennius), since numerals and proper names must match the Latin exactly. All three render "duo supra mille" = 1002 correctly; A/B keep the scribe's clause order and medial semicolon, whereas C paraphrastically reorders it, so C was not used.

## seg_p0077_s0007

**Latin:** CLXV. Thomas Rudburnus junior, in majore historia.

**Final:** CLXV. Thomas Rudborne the younger, in his greater history.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: Latin 'in majore historia' is the comparative of magnus, best rendered 'his greater history' (C); the Latin prints the Roman numeral CLXV and gives no quotation marks, so B's conversion to '165' violates the numeral rule and A's added quotes plus 'Longer' (not a rendering of majore) are unwarranted.
- Issue on gemini31 `165.` → **accept**: Latin reads CLXV; numerals must match exactly, so the Roman numeral is required.
- Issue on gpt61sol `"Longer History"` → **accept**: majore = 'greater/larger', not 'longer'; Latin has no quotation marks to reproduce.

## seg_p0077_s0008

**Latin:** CLXVI. Guilielmus Malmesburiensis, in libro de antiquitate Glastoniensis ecclesiæ : necnon Johannes Tinmuthensis et Jo. Capgravius, in vita Patricii, ex libris Glastoniensis monasterii. Item author annalium tempore regis Stephani (ut videtur) scriptorum, et annalium S. Augustini Cantuarensis.

**Final:** CLXVI. William of Malmesbury, in his book on the antiquity of the Church of Glastonbury; as also John of Tynemouth and John Capgrave, in their life of Patrick, from the books of the monastery of Glastonbury. Likewise the author of the annals written (as it seems) in the time of King Stephen, and of the annals of St. Augustine's, Canterbury.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: B is the most faithful: it keeps the Roman numeral CLXVI (Latin 'CLXVI'), renders 'Item author annalium... scriptorum, et annalium...' with a single governing 'author' ('the author of the annals... and of the annals...'), correctly handles 'ut videtur' as 'as it seems', and adds no quotation marks the Latin lacks. C needlessly converts CLXVI to '166' (numerals must match) and renders 'S. Augustini Cantuarensis' as 'St Augustine of Canterbury' rather than the abbey. A repeats 'the author of', implying a second author.
- Issue on gpt61sol `and the author of the "Annals of St Augustine's, Canterbury"` → **accept** [judge severity: minor]: Latin 'author annalium... scriptorum, et annalium S. Augustini' has one 'author' governing both genitives; repeating 'the author of' wrongly implies a second distinct author. Minor but genuine.

## seg_p0077_s0009

**Latin:** CLXVII. Beda, et veteres annales Saxonici, eum secuti. Item monachus cœnobii Augustini Cantuar. qui scripsit anno MCCCCVI. et annalium Roffensis ecclesiæ author, qui circa annum MCCXXIV. claruit.

**Final:** CLXVII. Bede, and the old Saxon annals, which followed him. Likewise a monk of St Augustine's abbey at Canterbury, who wrote in the year MCCCCVI, and the author of the annals of the Church of Rochester, who flourished around the year MCCXXIV.

- Base: composite · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: Based on C/B for "which followed him" (eum secuti) and "St Augustine's abbey at Canterbury" (cœnobii Augustini Cantuar. = the Canterbury house, not Augustine 'of Canterbury' as A has it); corrected C's definite "the monk" to "a monk" since monachus is anarthrous; kept the Latin's Roman numerals (CLXVII, MCCCCVI, MCCXXIV) to match the source exactly and removed B's quotation marks around the Rochester annals, which the Latin does not print.

## seg_p0077_s0010

**Latin:** CLXIX. Henricus de Erphordia, et legum S. Edvardi interpolator.

**Final:** CLXIX. Henry of Erfurt, and the interpolator of the laws of St. Edward.

- Base: opus48 · confidence: medium · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin "Henricus de Erphordia" spells the Latin name of Erfurt (Erfordia/Erphordia, with -ph-), so "Henry of Erfurt" is the faithful rendering; A's "Herford" is a historical identification the Latin spelling does not support, and A also adds quotation marks around "Laws of St Edward" that the Latin ("legum S. Edvardi", no quotes, lowercase) does not have. C changed the Latin numeral "CLXIX" to "169", violating the rule that numerals match the Latin exactly, so B — which keeps the Roman numeral and the plain lowercase phrasing — is the correct base.

## seg_p0077_s0011

**Latin:** CLXXV. Annales Lichfeldenses.

**Final:** CLXXV. The Annals of Lichfield.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin reads "CLXXV. Annales Lichfeldenses." — a Roman numeral marginal/entry number followed by a title. B preserves the numeral CLXXV exactly (A wrongly converts it to Arabic 175) and correctly renders "Annales Lichfeldenses" as "The Annals of Lichfield" with no quotation marks, since the Latin has none (C invents quotation marks).

## seg_p0077_s0012

**Latin:** CLXXVII. Dodechinus, vel quicunque vulgatum Mariani Scoti chronicon edidit.

**Final:** CLXXVII. Dodechinus, or whoever published the commonly circulated chronicle of Marianus Scotus.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: B is correct and complete: it keeps the Roman numeral CLXXVII and the name Dodechinus exactly, and renders 'quicunque ... edidit' as 'whoever published'. I changed only 'commonly available' to 'commonly circulated' as a slightly more precise sense of 'vulgatum' (made public/widely circulated); both are defensible and this is a minimal touch. A fails on numeral (177) and name (Dodechin); C's 'whoever it was that' is mildly expansive.

## seg_p0077_s0013

**Latin:** Hermannus Contractus, in chronico ab H. Canisio edito (si prima pars illius sit.) Annales monachi de Waverly, &c. Chronicon Wintoniense, ad annum MCCLXXVII. productum. Et Guilielmus Harrison descript. Britanniæ libro primo, capite nono.

**Final:** Hermannus Contractus, in the chronicle published by H. Canisius (if the first part of it is his). The annals of the monk of Waverley, etc. The Winchester Chronicle, carried down to the year 1277. And William Harrison, in his Description of Britain, book 1, chapter 9.

- Base: composite · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: Built on A (which alone keeps the proper name as the Latin prints it, "Hermannus Contractus," per the proper-name rule; C's "Hermann of Reichenau" substitutes a modern identification the Latin does not give), borrowing B's fuller "if the first part of it is his" for "si prima pars illius sit" (rendering illius) and "carried down to" for productum. I decline the quotation marks B and C add around the titles because the Latin prints none, and the quote-mark rule forbids adding marks not in the source; capitalizing the work-titles conveys them without inventing punctuation. MCCLXXVII is rendered 1277 (value-preserving).

## seg_p0078_fn_001

**Latin:** Britann. pag. 47.

**Final:** Britannia, p. 47.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin reads "Britann. pag. 47." with no quotation marks; it is a marginal source citation. I expand the abbreviated title "Britann." to "Britannia" and render "pag." with the standard scholarly abbreviation "p.", following C but tightening "page" to "p." for register. I reject A's and B's added double quotation marks, since the Latin has none to preserve.
- Issue on gpt61sol `"Britannia"` → **reject**: No judge claim, but the enclosing quotation marks are not in the Latin ("Britann."), and marks must not be added.
- Issue on gemini31 `"Britannia"` → **reject**: Same as A: quotation marks are absent from the Latin citation and cannot be introduced.

## seg_p0078_s0001

**Latin:** CLXXVIII. Radulphus de Baldoc, Londinensis episcopus in chronico.

**Final:** CLXXVIII. Ralph de Baldock, bishop of London, in his chronicle.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin number is the Roman numeral CLXXVIII and must be kept as such (rejecting A's conversion to '178'), and 'Radulphus de Baldoc' contains 'de', which C drops; B alone preserves both the Roman numeral and the 'de' in the standard anglicized form of the historical Ralph de Baldock.

## seg_p0078_s0002

**Latin:** CLXXIX. Jo. Balæus (centuria prima scriptorum Britannorum capite vicesimo nono.) ex verioribus, ut ille ait, annalibus.

**Final:** CLXXIX. John Bale (first century of the writers of Britain, chapter twenty-nine), from the more accurate annals, as he says.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the most faithful: it keeps the Roman numeral CLXXIX (C wrongly converts to "179"), renders the parenthetical citation without inventing quotation marks around the title (B and C add quotes the Latin lacks), and correctly handles the ablative "capite vicesimo nono" and the interposed "ut ille ait." I made a single minimal change, "as he puts it" → "as he says," to match "ait" literally; "verioribus" (comparative of verus) is defensibly rendered "more accurate."

## seg_p0078_s0003

**Latin:** CLXXXI. Vulgatum Hermanni Contracti chronicon, a Sangallensi monacho editum.

**Final:** CLXXXI. The common chronicle of Hermann Contractus, published by a monk of St Gall.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: B is correct except for its definite article: 'a Sangallensi monacho' is an anarthrous ablative with no demonstrative, so 'a monk of St Gall' (as in A) is more faithful than 'the monk'. I keep the Latin numeral CLXXXI, render 'Vulgatum ... chronicon' as 'the common chronicle', 'editum' as 'published', and preserve the epithet via 'Hermann Contractus' for 'Hermanni Contracti'.
- Issue on gpt61sol `Hermann of Reichenau` → **accept** [judge severity: minor]: Latin 'Hermanni Contracti' names him by the epithet Contractus; 'of Reichenau' substitutes his abbey and drops the information Ussher's wording actually carries.

## seg_p0078_s0004

**Latin:** CLXXXII. Jo. Trithemius, in conpend. libro primo annalium. Polydorus Vergilius, libro secundo Anglicanæ historiæ. Georgius Lilius, in Anglorum regum chronico. Guil. Paradinus in Anglicæ descriptionis compendio, capite vicesimo secundo. Stephanus Forcatulus, de Gallorum imperio et philosophia libro septimo et Alphonsus Ciaconius in vitis pontificum.

**Final:** CLXXXII. John Trithemius, in the first book of his abridged annals. Polydore Vergil, in the second book of his English History. George Lily, in his chronicle of the kings of the English. Guillaume Paradin, in his compendium of the description of England, chapter twenty-two. Étienne Forcadel, On the Empire and Philosophy of the Gauls, book seven; and Alfonso Chacón, in his Lives of the Popes.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C is the most faithful: it preserves the section numeral 'CLXXXII' exactly (B silently reduces it to '182'), adds no quotation marks the Latin lacks (A and B invent title quotes the Latin does not print), and renders the author names correctly (Forcatulus = Forcadel, Ciaconius = Chacón). Its spelled-out ordinals ('book seven', 'chapter twenty-two') track the Latin's own word-ordinals ('libro septimo', 'capite vicesimo secundo'), and 'abridged annals' is a defensible compression of 'conpend[io]... annalium'.
- Issue on gemini31 `CHAPTER XXII` → **accept** [judge severity: minor]: Genuine but cosmetic: the value is right, yet all-caps + Roman numeral clashes with B's own lowercase/Arabic 'book 1/2/7'; moot here since C is the base.

## seg_p0078_s0005

**Latin:** CLXXXIII. Rogerus de Wendover; in illius anni historia. Cæsar Baronius, ad annum eundem.

**Final:** CLXXXIII. Roger of Wendover, in the history of that year. Caesar Baronius, under the same year.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: Took B's idiomatic 'under the same year' for 'ad annum eundem' but restored the Latin numeral CLXXXIII (C wrongly Arabized it to 183) and the Latin name-form 'Caesar Baronius' (B Italianized it to 'Cesare Baronio', violating the proper-name rule). 'illius anni' is genitive modifying 'anni', so it means 'of that year', not a possessive 'his'; and 'historia' is rendered 'history', not B's looser 'account'.
- Issue on opus48 `at the same year` → **accept** [judge severity: minor]: 'ad annum eundem' in an annalistic citation is idiomatically 'under the same year'; 'at the same year' is awkward.
- Issue on gemini31 `at the same year` → **accept** [judge severity: minor]: Same as A: 'under the same year' is the correct annalistic idiom for 'ad annum eundem'.

## seg_p0078_s0006

**Latin:** CLXXXIV. Chronica Britonum abbreviata, et Johannes Fletus, in libro de fundatione ecclesiæ Westmonasteriensis ex vetustissimo chronicarum libro veteri Anglorum sive Saxonum lingua conscripto. Thobias Roffensis, et Malmesburiensis monachus in quarto Eulogii historiarum libro.

**Final:** CLXXXIV. The abridged Chronicle of the Britons, and John Flete, in his book on the foundation of the church of Westminster, drawn from a very ancient book of chronicles written in the old language of the English, or Saxons. Thobias of Rochester, and the monk of Malmesbury in the fourth book of the Eulogium of Histories.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the most faithful: it preserves the Roman numeral CLXXXIV exactly (C renumbers it to 184, violating the numeral rule) and respects the Latin period after 'conscripto' as a sentence break (B merges with a semicolon and adds quotation marks around titles that the Latin does not contain). The only change to A is restoring the Latin spelling 'Thobias' for 'Thobias Roffensis'; 'Roffensis' is correctly Englished as 'of Rochester', but the given name should match Ussher's orthography.

## seg_p0078_s0007

**Latin:** CLXXXV. Matthæus Parisiensis in historia majore. Matthæus Westmonasteriensis, in floribus historiarum. Historia Roffensis. Chronicon de Kirstall. &c. Chronicon a Bruto ad Edvardum III. deductum.

**Final:** CLXXXV. Matthew Paris, in his Greater History. Matthew of Westminster, in the Flowers of Histories. The History of Rochester. The Chronicle of Kirstall, etc. A chronicle brought down from Brutus to Edward III.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: Took A (which alone keeps the Roman numeral CLXXXV and the Latin's period-separated list structure rather than B's '185' or C's semicolon reflow), then fixed two things: restored 'Kirstall' to match the Latin spelling exactly, and translated 'floribus historiarum' as 'Flowers of Histories' for consistency with 'historia majore'>'Greater History' (A inconsistently left it as Latin 'Flores Historiarum'). No double quotes appear in the Latin, so none are added.
- Issue on gemini31 `Kirkstall` → **accept** [judge severity: minor]: Latin prints 'Kirstall'; proper names must match the Latin exactly, so the modern normalization 'Kirkstall' is an error. The same error is unflagged in A and C but is equally wrong there.

## seg_p0078_s0008

**Latin:** CLXXXVII. Hector Boethius, historiæ Scotorum libro quinto et Lanquetus.

**Final:** CLXXXVII. Hector Boece, History of the Scots, book five; and Lanquet.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: B matches the Latin most faithfully: it keeps the Roman numeral CLXXXVII (C renders it as '187', violating the rule that numerals match the Latin exactly), adds no quotation marks around the title (the Latin has none; A and C insert editorial quotes), and spells 'book five' to mirror the spelled-out 'libro quinto'. 'Hector Boece' is the standard English form of the Latinized 'Hector Boethius'.

## seg_p0078_s0009

**Latin:** CLXXXVIII. Petrus Pictaviensis, a Rob. Fabiano citatus, annales de Lacock : et monasterii Abbendonensis; quibus astipulatur et Martinus Polonus.

**Final:** CLXXXVIII. Peter of Poitiers, cited by Robert Fabyan; the annals of Lacock and of the monastery of Abingdon, with which Martinus Polonus also agrees.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C renders the Latin faithfully: it keeps the Roman numeral CLXXXVIII, correctly treats "quibus astipulatur et Martinus Polonus" (dative plural "quibus" = the listed annals/sources, "et" = also) as "with which Martinus Polonus also agrees," and keeps the name in the Latin form Ussher prints. B wrongly converts the numeral to 188; A substitutes the interpretive identification "Martin of Opava," which does not match the Latin "Polonus."

## seg_p0078_s0010

**Latin:** CLXXXIX. Annales Saxonici, ad annum MI. producti : CXC. Johannes Hardingus, in chronico capite quinquagesimo primo : item author annalium MSS. ad annum MCCCLXIV. perductorum, et Johannes de Garlandia, in poemate de triumphis Ecclesiæ, libro quarto.

**Final:** CLXXXIX. The Saxon Annals, carried down to the year 1001. CXC. John Harding, in his chronicle, chapter fifty-one; likewise the author of the manuscript annals carried down to the year 1364, and John of Garland, in his poem on the triumphs of the Church, book four.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: Chose A essentially unchanged: it preserves the Latin citation numerals as the Roman numerals the text prints (CLXXXIX, CXC), which the rule on matching numerals exactly requires. B wrongly converts these to arabic (189/190), and C inserts double quotation marks around the titles ("Saxon Annals", "On the Triumphs of the Church") that the Latin does not have.
- Issue on gemini31 `CHAPTER LI.` → **accept** [judge severity: minor]: 'capite quinquagesimo primo' = chapter fifty-first; meaning is correct but the all-caps Roman numeral is a genuine stylistic inconsistency. Immaterial to the final since B is not the base (it also mis-renders the leading numerals).

## seg_p0078_s0011

**Latin:** CXCIX. Monachus Malmesburiensis anonymus, libro secundo Eulogii.

**Final:** CXCIX. The anonymous monk of Malmesbury, in the second book of the Eulogium.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C is cleanest: it preserves the Roman numeral CXCIX (B wrongly renders it "199") and, matching the Latin which has no quotation marks, does not add quotes around Eulogii (A and B insert "Eulogium"). The single edit is "An" to "The" for "Monachus ... anonymus," since this cites a specific known author (the Eulogium chronicler), which the definite article conveys better than the indefinite.

## seg_p0078_s0012

**Latin:** Quanquam vero in annis æræ Dominicæ ad præsentem historiam applicandis tanta sit inter authores istos discrepantia : in eo tamen maximam eorum partem convenire animadverto, quod ad eundem annum et ingressum Eleutheri, et missam ad eum a Lucio legationem cum Beda et Mariano Scoto referant. Constat autem Eleutherum anno æræ Christianæ vel CLXXI. juxta librum pontificalem vel CLXXVI. juxta Eusebium (cujus major est authoritas) pontificatum iniisse. Utrumvis vero sequaris, a Cæsaris Baronii et aliorum inter quos Camdenus^r, sententia discedendum erit, qui post mortem Marci Aurelii Antonini, sub successore ipsius Commodo Lucii conversionem factam esse statuunt. Id quidem primus, quod sciam, tradidit Rogerus de Wendover in chronico, circa annum MCCXXXV. a se edito: sed antiquiores, quibus potior habenda est fides, Beda, Ado Viennensis, (perperam, ut alterius sententiæ patronus, a Baronio citatus), Annales Anglo-Saxonici, et qui Aberto Menevensi tribuuntur, Hermannus^s Contractus, Marianus Scotus, Sigebertus Gemblacensis (in chronici procœmio), Gotcelinus Bertinianus, Florentius Wigorniensis, Henricus Huntingtoniensis, Radulphus de Diceto, Radulphus Niger, et alii ad Marci tempora retulerunt.

**Final:** Although indeed there is such great discrepancy among these authors in applying the years of the Lord's era to the present history, I observe nevertheless that the greatest part of them agree in this, that, with Bede and Marianus Scotus, they refer both the accession of Eleutherius and the embassy sent to him by Lucius to the same year. It is certain, moreover, that Eleutherius entered upon the pontificate in the year of the Christian era either 171 according to the pontifical book, or 176 according to Eusebius (whose authority is greater). But whichever of the two you follow, one must depart from the opinion of Caesar Baronius and of others, among whom is Camden, who determine that the conversion of Lucius took place after the death of Marcus Aurelius Antoninus, under his successor Commodus. This, as far as I know, Roger of Wendover first recorded, in the chronicle he published around the year 1235; but older writers, to whom greater faith is to be given—Bede, Ado of Vienne (wrongly cited by Baronius as a patron of the other opinion), the Anglo-Saxon Annals, and those attributed to Abertus Menevensis, Hermannus Contractus, Marianus Scotus, Sigebert of Gembloux (in the preface of his chronicle), Goscelin of Saint-Bertin, Florence of Worcester, Henry of Huntingdon, Ralph de Diceto, Ralph Niger, and others—referred it to the times of Marcus.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: Based B essentially verbatim: it renders the structure most faithfully, taking 'cum Beda et Mariano Scoto' with 'referant' (they, together with Bede and Marianus, refer) rather than as the object of 'convenire' as A does, and keeps 'ad Marci tempora' as the plural 'times of Marcus' (C wrongly singularizes). B also preserves 'Abertus Menevensis' exactly, whereas C alters the name to 'Albert of St. David's' (Abert→Albert plus an interpretive epithet gloss), and B adds no quotation marks, whereas A inserts double quotes around 'Book of Pontiffs' and 'Anglo-Saxon Annals' that the Latin does not have.

## seg_p0079_fn_001

**Latin:** Si is prioris partis chronici author sit.

**Final:** If he is the author of the earlier part of the chronicle.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: Latin 'prioris partis' uses 'prior' (comparative = earlier/former), so 'earlier part' (B, C) is more faithful than A's 'first part'; otherwise all three render 'Si is...author sit' identically and correctly.

## seg_p0079_fn_002

**Latin:** Sabellic. Ennead. 7. lib. 5.

**Final:** Sabellicus, Ennead 7, book 5.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin "Sabellic. Ennead. 7. lib. 5." is a bare bibliographic citation: author Sabellicus, the seventh ennead of his Enneades, book 5. B renders this with no additions, no redundancy, and no quotation marks the Latin lacks.
- Issue on gpt61sol `“Enneads”, ennead 7` → **accept** [judge severity: minor]: "Ennead. 7" is one citation element (the seventh ennead of the Enneades); C renders it twice as title + division, a genuine over-rendering. Separately, C also adds quotation marks the Latin does not contain.

## seg_p0079_s0001

**Latin:** Et hæc quidem sunt quæ de temporis ratione, tantopere controversa, dicenda habuimus. De ipso rege, et ejus regno jam aliquid attexendum. Appellatus est ille Britannica quidem lingua Lles, Latina vero Lucius: sive a Romanis, sub quibus vixit, prænomen illud primum traxerit; sive ab eventu cognomen hoc illi postea fuerit inditum. Apud Britannos enim "Lucium agnomine Leuer maur, id est, magni splendoris, propter fidem quæ in ejus tempore venit" vocatum esse, in additionibus ad Ninium author est Samuel Beulani filius. Quo etiam referendi sunt illi Gildæ nescio cui poetæ Britannico adscripti versiculi: Inde patri Coylo succedit Lucius, orto Lucifero prælucidior: nam lucet in ejus Tempore vera fides, errorum nube fugata.

**Final:** And these are the points concerning the reckoning of the time, so much disputed, that I had to make. Of the king himself, and of his kingdom, something must now be added. In the British tongue he was called Lles, but in Latin Lucius: whether he first drew that forename from the Romans, under whom he lived, or whether this byname was afterwards given him from an event. For Samuel son of Beulan, in the additions to Nennius, is the authority that among the Britons he was called "Lucius, by the additional name Leuer maur — that is, of great splendour — on account of the faith which came in his time." To this too are to be referred those verses ascribed to some British poet Gildas or other: Thereupon Lucius succeeds his father Coylus, brighter than the risen morning-star; for in his time the true faith shines, once the cloud of errors has been put to flight.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: B is the only candidate that preserves Ussher's three-way name distinction — prænomen = "forename," cognomen = "byname," agnomen = "additional name" — which A ("surnamed") and C ("surname") collapse into cognomen; it also renders "nescio cui" best as "Gildas or other" and correctly keeps "vocatum esse" (he was called) outside the quotation, whereas C pulls "was called" inside the quote marks. I made three minimal fixes: "date"→"time" for "temporis," "Coel"→"Coylus" to match the Latin "Coylo" exactly, and "these"→"this" for the singular "Quo."

## seg_p0079_s0002

**Latin:** et illud Alexandri Necchami, in libro de laudibus divinæ sapientiæ, distichon: Prima Britannorum fidei lux Lucius esse Fertur, qui rexit mœnia Brute tua.

**Final:** and that distich of Alexander Neckam, in his book "On the Praises of Divine Wisdom": Lucius is said to be the first light of the Britons' faith, who ruled your walls, O Brutus.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin has no double quotation marks around the distich itself, so I rejected B's enclosure of the verse in curly quotes; A and C correctly leave the distich unquoted. A renders 'esse Fertur' as 'is said to be' and the vocative 'Brute' as 'O Brutus' accurately; I made one minimal smoothing of A's doubled genitive ('of faith of the Britons') to 'the Britons' faith' (C's phrasing), which better captures 'Britannorum fidei' without altering sense. The title quotes are a standard scholarly convention and are kept as in all candidates.

## seg_p0079_s0003

**Latin:** Nec hoc prætereundum, repertos esse in Anglia duos antiquissimos nummos, (argenteum unum quem habuit M. Josephus Hollandus, aureum alterum quem inter D. Roberti Cottoni κειμήλια vidimus:) Christiani regis, uti ex signo crucis apposito colligitur, imagine, et literis obscurioribus, quæ LVC denotare videbantur, insignitos.

**Final:** Nor should this be passed over, that two very ancient coins have been found in England (one silver which Mr. Joseph Holland had, the other gold which I saw among the κειμήλια [treasures] of Sir Robert Cotton): distinguished by the image of a Christian king, as is gathered from the sign of the cross placed upon them, and by somewhat obscure letters, which seemed to denote LVC.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A is the most faithful: it keeps "Christiani regis imagine" as a single phrase ("image of a Christian king"), renders "insignitos" as "distinguished by," preserves the comparative "obscurioribus" ("somewhat obscure"), and keeps "quæ LVC denotare videbantur" literally as "seemed to denote LVC." I made one minimal edit, changing "upon it" to "upon them," since the cross marks both coins (plural "nummos... insignitos"). I rejected B, which wrongly turns the genitive "Christiani regis" into "coins of a Christian king" plus "his image," splitting what the Latin makes a single "image of a Christian king"; C loses the comparative force of "obscurioribus" ("indistinct") and over-interprets "denotare" as "read."

## seg_p0079_s0004

**Latin:** In Britannia vero regnasse Lucium, omnes consentiunt: indeque "Britanniam omnium provinciarum primam publicitus Christi nomen recepisse," notant Sabellicus^t, Polydorus Vergilius^u, Georgius Lilius^w, et Reginaldus Polus^x cardinalis. Quod etiam a nostris anno MCCCCXXXIV.

**Final:** But all agree that Lucius reigned in Britain: and from this Sabellicus, Polydore Vergil, George Lily, and Cardinal Reginald Pole note that "Britain was the first of all the provinces to publicly receive the name of Christ." Which also by our men in the year 1434

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A is accurate and complete: it renders adversative/emphatic 'vero' ('But'), 'indeque' ('and from this'), the acc.+inf. quotation 'Britanniam...recepisse', and leaves the clause truncated as the Latin does ('Quod etiam a nostris anno MCCCCXXXIV'). It uses straight double quotes matching the Latin, unlike C which substitutes curly quotes and adds an ellipsis the Latin lacks; B omits 'vero'.

## seg_p0080_fn_001

**Latin:** Polyd. Angl. hist. lib. 2.

**Final:** Polydore Vergil, English History, book 2.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin "Polyd. Angl. hist. lib. 2." is an abbreviated citation = Polydore (Vergil), Anglica Historia ("English History"), book 2. C expands "Polyd." to the standard scholarly form "Polydore Vergil" and renders "Angl. hist." literally as "English History" with no punctuation the Latin lacks; A's "History of England" inverts the Latin phrase and A/B add quotation marks absent from the Latin, while B drops the surname.

## seg_p0080_fn_002

**Latin:** Lil. Epitom. chronic. Britan.

**Final:** Lily, Epitome of the British Chronicle.

- Base: opus48 · confidence: medium · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin marginal citation 'Lil. Epitom. chronic. Britan.' contains no quotation marks, so I reject the added quotes in B and C; A renders the abbreviations faithfully (Lil.=Lily, Epitom.=Epitome, chronic. Britan.=of the British Chronicle) without introducing punctuation the Latin lacks.
- Issue on gemini31 `"Epitome of British Chronicles"` → **reject**: No judge claim, but note: the Latin has no quotation marks, so adding them is unwarranted.
- Issue on gpt61sol `Lilius, “Epitome of British Chronicles.”` → **reject**: No judge claim, but the curly quotes are not in the Latin and 'Lilius' retains the Latin form where English 'Lily' is standard.

## seg_p0080_fn_003

**Latin:** “ Nam ut historiæ testantur, erat prima provinciarum quæ amplexa est ﬁdem Christi.” Polus in oratione ad R. Philippum et Mariam, in comitiis Anglicanis, ann. 1555.

**Final:** “For, as the histories testify, it was the first of the provinces to embrace the faith of Christ.” Pole, in his oration to King Philip and Mary, in the English Parliament, in the year 1555.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: Candidate A is the only one that renders 'R. Philippum et Mariam' faithfully: 'R.' (= Regem) attaches to Philip alone, giving 'King Philip and Mary', with no title supplied for Mary. I made two minimal edits to A: 'oratione' → 'oration' (precise for the Latin) and 'ann. 1555' → 'in the year 1555' (rendering 'ann.'); both the opening and closing double quotation marks of the Latin are preserved.
- Issue on gemini31 `Queen Mary` → **accept** [judge severity: minor]: 'R.' (Regem) governs only 'Philippum'; 'Mariam' has no title in the Latin, so 'Queen' is a supplied addition. Correctly avoided in the final.

## seg_p0080_fn_004

**Latin:** Johannes de Janua in Catholic. voc. Brito. “ Nota quod Britanni quandoque dicuntur Anglici, sed cum adjuncto, ut ﬂavi Britanni, et raro sine adjuncto. Et quandoque dicitur quædam insula ultra Britanniam : Et prope illi Britanni, qui eandem inhabitant. Sed qui nobis sunt contigui proprie sunt Britones.”

**Final:** John of Genoa, in the Catholicon, under the word Brito: “Note that the Britanni are sometimes called English, but with a qualifier, as ‘fair-haired Britanni,’ and rarely without a qualifier. And sometimes a certain island beyond Britain is meant, and near it the Britanni who inhabit it. But those who are adjacent to us are properly the Britones.”

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is correct on every pivotal point: it renders 'Britanni quandoque dicuntur Anglici' in the right direction (the Britanni are called English, not vice versa as in B), preserves the 'prope'/'near it' spatial sense, and, crucially, keeps the Latin forms 'Britanni' and 'Britones' distinct — the whole lexical note turns on that contrast ('proprie sunt Britones'). No edit is needed.
- Issue on gpt61sol `by extension` → **accept** [judge severity: minor]: 'Et prope illi Britanni' uses spatial 'prope' (near it); 'by extension' substitutes a logical connective not in the Latin. (B also silently reverses 'Britanni...dicuntur Anglici' into 'English...called Britanni', which is why B is not the base.)
- Issue on gemini31 `yellow Britons` → **accept** [judge severity: minor]: 'flavi' of people means fair-haired/blond; 'yellow' is an awkward literal that obscures the physical sense.
- Issue on gemini31 `But those who are contiguous to us are properly Britons.` → **accept** [judge severity: minor]: Latin contrasts 'Britanni' (throughout) with 'Britones' (final clause); rendering both as 'Britons' collapses the very distinction the note exists to make.
- Issue on gemini31 `are properly Britons` → **accept** [judge severity: minor]: Same issue: 'proprie sunt Britones' must keep the 'Britones' form distinct from 'Britanni' to retain the point.

## seg_p0080_s0001

**Latin:** in concilio Basileensi, legatis regis Castellæ ita objectum invenio: “ Ante quemcunque regem Castellanorum multi reges Angliæ sive Britanniæ baptizati sunt, sacrosanctam recognoscentes Ecclesiam. Unde quasi in primis cunabulis fidei, Lucius rex Britannorum audita sola fidei fama, non vocatus, non alicujus prædicatione inductus, misit suas epistolas ad papam.” Frivolum vero est, quod contra opponit Alphonsus Garsias regis Castellani orator, “ hoc posse intelligi de alia Britannia quæ est citra mare :” et ratio quam aﬀert, adhuc futilior: “ Nam ut habetur in Catholicon^y,” inquit, “ quando dicimus Britanniam sine alia adjectione, intelligitur de Britannia citramarina, ubi forte tunc erant reges.” Si enim per Britanniam citramarinam, Armoricam intelligat, quæ Francis Britannia cismarina appellatur: ea certe Lucii temporibus Britannia dicta non fuit. Nam diu postea Julius Scaligerus Vicit Aremoricas animosa Britannia gentes, Et dedit imposito nomina prisca jugo.

**Final:** At the Council of Basel, I find the following objection put to the legates of the king of Castile: "Before any king of the Castilians whatsoever, many kings of England or Britain were baptized, acknowledging the most holy Church. Hence, as it were in the earliest cradle of the faith, Lucius, king of the Britons, having heard only the report of the faith, neither summoned nor induced by anyone's preaching, sent his letters to the pope." But frivolous indeed is what Alphonsus Garsias, the orator of the king of Castile, objects against this: "that this can be understood of another Britain which is on this side of the sea"; and the reason he brings forward is still more futile: "For, as it is held in the Catholicon," he says, "when we say Britain without any further qualification, the Britain on this side of the sea is understood, where perhaps the kings then were." For if by Britain on this side of the sea he means Armorica, which the French call cismarine Britain, that region certainly was not called Britain in Lucius's day. For it was long afterwards that, in Julius Scaliger's words, "Spirited Britain conquered the Armorican peoples, and gave ancient names to the yoke it had imposed."

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A has the best, most literal first half and the cleanest verse, preserving plural 'nomina prisca' as 'ancient names' and 'imposito jugo' as 'the yoke it had imposed'; I kept it and made one targeted fix. The verse is reframed on B's model so 'Nam diu postea ... [canit] Julius Scaligerus' reads as 'it was long afterwards that ... Britain conquered,' putting 'diu postea' on the conquest/renaming (Ussher's actual argument) rather than on Scaliger's act of writing. Proper name 'Alphonsus Garsias' is retained per the Latin (B/C modernized it), 'sacrosanctam' kept as 'most holy,' and 'inquit' plus the split Catholicon quotation are preserved.
- Issue on opus48 `For it was long afterwards that Julius Scaliger wrote` → **accept** [judge severity: major]: 'diu postea' dates the conquest/renaming the verse reports, which is the crux of Ussher's claim that Armorica was not called Britain in Lucius's time; attaching it to Scaliger's writing weakens the argument. Fixed by reframing.
- Issue on gemini31 `For long afterwards Julius Scaliger wrote` → **accept** [judge severity: minor]: Same 'diu postea' misattachment as A; the phrase belongs to the historical event, not to when Scaliger composed.
- Issue on gemini31 `acknowledging the holy Church` → **accept** [judge severity: minor]: 'sacrosanctam ... Ecclesiam' is intensive; 'most holy' preserves the register better than plain 'holy.'
- Issue on gemini31 `and gave them its ancient name, having imposed its yoke` → **accept** [judge severity: minor]: 'them' is supplied (not in the Latin, whose recipient is 'imposito jugo'), and plural 'nomina prisca' is reduced to singular; a genuine if minor deviation avoided by A's 'ancient names to the yoke it had imposed.'

## seg_p0080_s0002

**Latin:** Et post acceptum ab Armoricis illud nomen, si quis Bedam et alios gentis nostræ historicos legens, quotiescunque Britanniam sine alia adjectione nominatam invenerit, Britanniam Armoricanam intelligendam existimet: næ ille dignus sit qui ad Anticyras relegetur. Mitto quæ de sedibus episcopalibus et archiepiscopalibus in majore Britannia a Lucio constitutis, nostri produnt annales : alia enim gravior de Lucii regno adhuc movetur quæstio; totamne insulam, an partem ejus aliquam illud comprehenderit.

**Final:** And once that name had been taken over by the Armoricans, if anyone, reading Bede and the other historians of our nation, were to suppose that whenever he finds Britain named without any further qualification Armorican Britain is to be understood, he would truly deserve to be relegated to Anticyra. I pass over what our annals report concerning the episcopal and archiepiscopal sees established in greater Britain by Lucius; for another and weightier question concerning Lucius's kingdom is still being raised—whether it comprised the whole island, or only some part of it.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: A is the most accurate and best-structured: it correctly nests the quotiescunque clause inside existimet ("were to suppose that whenever he finds... is to be understood"), renders 'in majore Britannia' as 'greater Britain' (the larger Britain opposed to Armorica, not the proper noun 'Great Britain' in C), and keeps 'de Lucii regno' with quæstio. I made one minimal edit: 'packed off' is too colloquial for the register, so I used 'relegated,' which also mirrors the Latin verb relegetur precisely.

## seg_p0081_fn_001

**Latin:** Guil. Lambard. 'Αρχαιονομία fol. 130. b. collat. cum MS. Cottoniano.

**Final:** William Lambarde, 'Αρχαιονομία [Archaionomia], fol. 130b, collated with the Cottonian MS.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: B reproduces the embedded Greek 'Αρχαιονομία verbatim (A silently merged the leading breathing-apostrophe into Ἀρχαιονομία; C added double quotation marks absent from the Latin, replaced the Greek with a translation '[Ancient Laws]', and changed 'fol. 130. b.' to '130v'). The Latin has no quotation marks and reads 'fol. 130. b.', so B's faithful 'fol. 130b' and bracketed transliteration (a gloss, not a replacement) are correct; 'Guil. Lambard.'=William Lambarde, 'collat. cum MS. Cottoniano'=collated with the Cottonian MS.

## seg_p0081_fn_002

**Latin:** CLXVII.

**Final:** 167.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0081_fn_003

**Latin:** Ex literis Johannis Elderi ad Robertum Stuartum Cathenesiæ episcopum anno 1555. scriptis: et Matth. Parkero, in vita Poli.

**Final:** From a letter of John Elder written to Robert Stuart, bishop of Caithness, in the year 1555; and Matthew Parker, in his Life of Pole.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: Candidate A is the most faithful: it renders "Stuartum" as Stuart (matching the Latin form, where B/C substitute the modern "Stewart"), keeps "literis" as the singular "a letter" (Latin literae for a single letter), correctly attaches "scriptis" (written) with "anno 1555", and treats "et Matth. Parkero, in vita Poli" as a parallel second source ("and Matthew Parker, in his Life of Pole"). No single edit improves it against the Latin, so I keep it verbatim.

## seg_p0081_fn_004

**Latin:** Fr. Godwin. de convers. Britan. ad Christ. cap. 3. pag. 27.

**Final:** Francis Godwin, "On the Conversion of Britain to Christ," chapter 3, p. 27.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: Latin 'ad Christum' is literally 'to Christ', which A and B render correctly; I take A's wording but adopt the comma-before-close-quote only as a punctuation normalization and keep A's 'p. 27' because the Latin abbreviates 'pag.' (page) rather than spelling it out.
- Issue on gpt61sol `to Christianity` → **accept** [judge severity: minor]: Latin 'ad Christ(um)' is 'to Christ'; 'to Christianity' is an unnecessary interpretive expansion not in the Latin.

## seg_p0081_s0001

**Latin:** Totam illi assignant nostrorum plurimi: insulas quoque omnes ad Norwegiam et Daciam usque adjicere videtur legum Edvardi confessoris interpolator^z; de limitibus regni Britannici ita disserens. "Universa terra et tota, et insulæ omnes usque Norwegiam et usque Daciam, pertinent ad coronam regni ejus, et sunt de appendiciis et dignitate regis: et una est monarchia, et unum est regnum; et vocabatur quondam regnum Britanniæ, modo autem vocatur regnum Anglorum. Tales enim metas et fines, ut prædictæ sunt, constituit et imposuit coronæ regni hujus dominus Eleutherius papa sententia sua, anno scilicet sexagesimo^a septimo post passionem Christi; qui primo destinavit coronam benedictam Britanniæ et Christianitatem Deo inspirante Lucio regi Britonum." Petrus Cratepolius in Trevirensium archiepiscoporum catalogo, "ejus opera Britanniam magna ex parte fidem Christi profiteri cœpisse;"et in libello de sanctis Germaniæ, "ejus studio totam Angliam ad Christi fidem appulsam esse" scribit. Reginaldus Polus^b cardinalis in oratione ad regem Philippum et Mariam, Westmonasterii in regni comitiis habita, "receptam tum publice Christi fidem per totam insulam" fuisse dixit. Britannos enim, "non ut cæteras gentes, quæ sensim et diuturni temporis interposita mora fidem hauserunt, neque ut in horologiis usu venire solet, quæ temporibus paulatim succedentibus horarum suarum accipiunt incrementa; sed uno eodemque pene momento omnes simul religionem Christianam amplexatos esse."

**Final:** Most of our writers assign the whole island to him: the interpolator of the laws of Edward the Confessor seems to add all the islands as far as Norway and Denmark as well, discoursing thus concerning the limits of the British kingdom: "The whole and entire land, and all the islands as far as Norway and as far as Denmark, belong to the crown of his kingdom, and are of the appendages and dignity of the king: and there is one monarchy, and one kingdom; and it was formerly called the kingdom of Britain, but now it is called the kingdom of the English. For the lord Pope Eleutherius, by his sentence, established and imposed such bounds and limits, as are aforesaid, upon the crown of this kingdom, namely in the sixty-seventh year after the passion of Christ; who first destined the blessed crown of Britain and Christianity, by the inspiration of God, to Lucius, king of the Britons." Peter Cratepolius writes in his catalogue of the archbishops of Trier, that "by his effort Britain for the most part began to profess the faith of Christ;" and in his little book on the saints of Germany, that "by his zeal the whole of England was brought to the faith of Christ." Cardinal Reginald Pole, in an oration delivered to King Philip and Queen Mary at Westminster in the parliament of the kingdom, said that "the faith of Christ was then publicly received throughout the whole island." For the Britons, "not like other peoples, who imbibed the faith gradually and with the delay of a long time interposed, nor as is customary in clocks, which receive the increments of their hours as times gradually succeed one another; but in almost one and the same moment they all embraced the Christian religion together."

- Base: gemini31 · confidence: medium · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: B is the most faithful: it alone keeps the genitive in 'coronam benedictam Britanniæ' ('blessed crown of Britain'), which A drops, and it preserves every quotation boundary correctly — notably opening the final quote at 'non ut' ('not like'), with 'Britannos enim' left outside the quote as in the Latin. C mishandles that boundary (opening at 'did not') and produces a broken 'did not...embraced' construction, so I did not adopt its final sentence. Only minimal edit: 'Totam'→'the whole island' (fem. acc. agreeing with the island of the preceding context).
- Issue on gpt61sol `a blessed crown and Christianity` → **accept** [judge severity: minor]: Latin 'coronam benedictam Britanniæ' carries the genitive 'Britanniæ'; A drops it, losing 'of Britain'. Genuine omission — decisive against A.
- Issue on gpt61sol `a blessed crown` → **accept** [judge severity: minor]: Same omission of 'Britanniæ'; the crown is specifically Britain's.
- Issue on gemini31 `who first destined the blessed crown of Britain and Christianity` → **reject** [judge severity: major]: 'destinare' core sense is 'appoint/destine/assign'; 'sent' is only a secondary, later meaning. 'Destined' is a defensible, faithful rendering and is attested in translations of this Leges Edwardi passage — not a major error.
- Issue on gemini31 `who imbibed the faith gradually and with the delay of a long time interposed` → **reject** [judge severity: minor]: Accurate for 'sensim et diuturni temporis interposita mora...hauserunt'; somewhat literal but within scholarly register and meaning-preserving — a style-only flag, not an error to fix.
- Issue on gemini31 `For the Britons, "not like other peoples...but in almost one and the same moment they all embraced the Christian religion together."` → **reject**: The judge itself concedes meaning is preserved; the ellipsis faithfully mirrors the Latin acc.+inf. 'Britannos...amplexatos esse' with 'Britannos' outside the quote and resumed by 'they all embraced'. Quote boundary matches the Latin.
- Issue on opus48 `did not, like the other peoples...but at one and almost the very same moment all together embraced the Christian religion` → **accept**: 'did not...embraced' is genuinely ungrammatical, and it opens the quote at 'did not' rather than at 'non ut' ('not like'), shifting the Latin quotation boundary. Correctly avoided.
- Issue on opus48 `over the interposed delay of a long span of time...which receive the increase of their hours by times succeeding one another little by little` → **reject**: Over-literal but accurate for 'diuturni temporis interposita mora' and the clock simile; style-only, no mistranslation.

## seg_p0081_s0002

**Latin:** Ego vero in reverendi patris Francisci Godwini episcopi Herefordensis sententiam libens concedo; "Lucium^c universæ Britanniæ regem nunquam fuisse, imo nec potioris alicujus partis ejusdem, quam tam multis ante id tempus annis Romani subegerant, et in provinciæ formam redegerant." Veteres enim Britannos non uni alicui monarchæ, sed pluribus regibus paruisse, ex Cæsare^d, Diodoro^e, Strabone^f, Mela^g, Suetonio^h, Tacito^i, Dione^k, ipsoque Gilda^l manifestum est: et meliorem^m partem insulæ jamdudum in provinciam a Romanis redactam, ac non ita pridem sub Antonino Pio^n a cæteris indomitis gentibus interjecto vallo diremptam esse, norunt vel mediocriter in hisce studiis versati.

**Final:** But I willingly concede to the opinion of the reverend father Francis Godwin, bishop of Hereford, that "Lucius was never king of the whole of Britain, nor indeed of any more important part of it, which the Romans had subdued so many years before that time, and had reduced into the form of a province." For that the ancient Britons obeyed not any single monarch, but several kings, is manifest from Caesar, Diodorus, Strabo, Mela, Suetonius, Tacitus, Dio, and Gildas himself: and even those moderately versed in these studies know that the better part of the island had long since been reduced into a province by the Romans, and not long before, under Antoninus Pius, had been separated from the rest of the untamed peoples by an interposed rampart.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: A is the most accurate and literal: it renders 'potioris alicujus partis' as 'any more important part' (preserving the comparative of potior), 'meliorem partem' correctly as 'the better part', and keeps the relative clause and the 'norunt vel mediocriter... versati' construction in their natural Latin order. No edit improves fidelity to the Latin.
- Issue on gpt61sol `the greater part of the island` → **accept** [judge severity: minor]: 'meliorem partem insulae' is 'the better/more valuable part' (melior), denoting quality/desirability (the provincialized south), not extent; 'greater' is a genuine sense-shift. A avoids this with 'the better part'.

## seg_p0082_fn_001

**Latin:** Cæsar. de bello Gallic. lib. 5.

**Final:** Caesar, Gallic War, book 5.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin "Cæsar. de bello Gallic. lib. 5." is a bare citation with no quotation marks; since the rule forbids adding quotation marks the Latin lacks, C is preferred over A and B, which wrap the title in double quotes. "de bello Gallic[o]" = Gallic War and "lib. 5" = book 5.

## seg_p0082_fn_002

**Latin:** Diodor. Sicul. lib. 5. cap. 8.

**Final:** Diodorus Siculus, book 5, chapter 8.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0082_fn_003

**Latin:** Strabo Geograph. lib. 4.

**Final:** Strabo, Geography, book 4.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Strabo Geograph. lib. 4." is a bare marginal citation with no quotation marks; candidate A renders the abbreviations (Geograph. = Geography, lib. = book 4) correctly without adding punctuation the Latin lacks. B and C insert quotation marks around "Geography" that have no warrant in the Latin, violating the rule to keep only the marks the Latin has.

## seg_p0082_fn_004

**Latin:** Mela, de situ orbis, lib. 3. cap. 6.

**Final:** Mela, On the Situation of the World, book 3, chapter 6.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin "de situ orbis" is literally "On the Situation of the World," which A renders exactly; B and C wrongly add quotation marks that the Latin does not have, and C further paraphrases the title as "Description of the World" rather than translating the words.

## seg_p0082_fn_005

**Latin:** Sueton. in Claudio, cap. 21.

**Final:** Suetonius, Life of Claudius, chapter 21.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin 'Sueton. in Claudio, cap. 21.' is a citation with no quotation marks; 'in Claudio' expands naturally to '(the Life of) Claudius', so B's unquoted 'Life of Claudius' best matches the Latin's wording and punctuation. A and C add double quotation marks the Latin does not have, violating the quotation-mark rule.

## seg_p0082_fn_006

**Latin:** Tacit. annal. lib. 12. et 14. et in vita Agricolæ.

**Final:** Tacitus, Annals, books 12 and 14, and in the Life of Agricola.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin 'Tacit. annal. lib. 12. et 14. et in vita Agricolæ' contains no quotation marks, so candidates A and C's added double quotes around the work titles are editorial insertions not present in the source; B renders the citation faithfully and preserves 'et in' with 'and in the Life of Agricola' (matching 'et in vita Agricolæ').

## seg_p0082_fn_007

**Latin:** Dio Cass. lib. 60.

**Final:** Dio Cassius, book 60.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A simple citation: "Dio Cass. lib. 60." Candidates A and B render "Dio Cassius" following Ussher's Latin form "Dio Cass." (= Dio Cassius), while C inverts to "Cassius Dio"; the Latin word order gives Dio first, so A/B match it exactly. "lib. 60" = book 60.

## seg_p0082_fn_008

**Latin:** Gildas, epist. de excid. Britann.

**Final:** Gildas, Epistle on the Destruction of Britain.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Gildas, epist. de excid. Britann." is an abbreviated citation of Gildas's "De Excidio Britanniae" (epistola de excidio Britanniae); "excidium" means destruction/ruin, so A's rendering is faithful. Critically, the Latin contains no quotation marks, so A is preferred over B/C, which add double quotes the source does not have.
- Issue on gpt61sol `"Epistle on the Ruin of Britain"` → **reject**: No judge claim, but note: B inserts double quotation marks absent from the Latin, violating the quotation-mark rule; 'Ruin' itself is an acceptable rendering of 'excidium'.
- Issue on gemini31 `"Epistle on the Ruin of Britain"` → **reject**: Same as B: adds quotation marks not present in the Latin citation.

## seg_p0082_fn_009

**Latin:** Appianus in procœmio histor. Τῆς Βρεττανίδος νήσου τὸ κράτιστον ἔχουσιν ὑπὲρ ἥμισυ, οὐδὲν τῆς ἄλλης δεόμενοι· Οὐ γὰρ εὔφορος αὐτοῖς ἐστὶ οὐδ’ ἣν ἔχουσι.

**Final:** Appian, in the preface to his history: Τῆς Βρεττανίδος νήσου τὸ κράτιστον ἔχουσιν ὑπὲρ ἥμισυ, οὐδὲν τῆς ἄλλης δεόμενοι· Οὐ γὰρ εὔφορος αὐτοῖς ἐστὶ οὐδ’ ἣν ἔχουσι. [They hold the best part of the British island, more than half, having no need of the rest; for not even what they hold is fruitful for them.]

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A renders εὔφορος as 'fruitful' (fertility of land, exactly right here) and preserves the οὐ...οὐδ' force with 'not even what they hold', which B and C flatten to 'even the part they hold is not profitable'. 'procœmio histor.' is 'preface to his history', with no quotation marks around 'history' (B wrongly adds them). Greek is kept verbatim in all three.
- Issue on gpt61sol `is not profitable to them` → **accept** [judge severity: minor]: εὔφορος denotes agricultural fertility ('fruitful/fertile'), not economic 'profit'; 'profitable' shifts the sense. A's 'fruitful' is more exact.

## seg_p0082_fn_010

**Latin:** Julius Capitolinus, in Antonino Pio. “ Britannos per Lollium Urbicum legatum vicit, alio (præter illum sc. quem prius extruxerat Hadrianus) muro cespititio submotis barbaris ducto.”

**Final:** Julius Capitolinus, in the Life of Antoninus Pius: “He defeated the Britons through his legate Lollius Urbicus, driving back the barbarians and constructing another turf wall (besides, that is, the one Hadrian had previously built).”

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: A is the only candidate that renders the two ablative absolutes 'submotis barbaris' and 'alio muro cespititio ... ducto' in natural scholarly English ('driving back the barbarians and constructing another turf wall'), and it correctly carries 'sc.' (scilicet) as 'that is' and 'alio' as 'another'; I only normalized the citation 'in Antonino Pio' to 'in the Life of Antoninus Pius,' the standard way to cite a Historia Augusta vita.
- Issue on opus48 `carried a second turf wall` → **accept** [judge severity: minor]: 'ducto' (of 'muro') means the wall was built/laid out; 'carried a wall' needs a course and is unidiomatic, and 'second' narrows 'alio' ('another') unnecessarily.
- Issue on gemini31 `having drawn another turf wall` → **accept** [judge severity: minor]: Although literal for 'muro ... ducto,' 'drawn a wall' is unidiomatic; 'constructing/building' conveys the physical work meant.

## seg_p0082_fn_011

**Latin:** Beda, lib. 1. hist. cap. 5.

**Final:** Bede, History, book 1, chapter 5.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin cites only 'hist.' (= historia), so the faithful rendering is 'History'; expanding to 'Ecclesiastical History' supplies a word the Latin does not print. The Latin also has no quotation marks around the title, so none should be added. Candidate C alone matches both points.
- Issue on gpt61sol `"Ecclesiastical History"` → **accept** [judge severity: minor]: Latin prints only 'hist.'; 'Ecclesiastical' is an unwarranted expansion, and the added quotation marks have no basis in the Latin, which has none.

## seg_p0082_fn_012

**Latin:** Vid. Baron. annal. tom. 2. ann. 183. sec. 6. Et Nicol. Sander. de visib. monarch. lib.

**Final:** See Baronius, Annals, volume 2, year 183, section 6. And Nicholas Sander, On the Visible Monarchy, book.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C is most faithful: the Latin 'Sander.' names Nicholas Sander (not 'Sanders' as in B), and the Latin prints the titles ('annal.', 'de visib. monarch.') without any quotation marks, so A and B's added double quotes are editorial additions the source does not warrant. 'Vid.'=See, 'tom. 2'=volume 2, 'ann. 183'=year 183, 'sec. 6'=section 6, 'lib.'=book (the book number evidently continuing in the next unit).

## seg_p0082_fn_013

**Latin:** Tertullian. in lib. adversus Judæos, cap. 7.

**Final:** Tertullian, in the book Against the Jews, chapter 7.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin 'in lib. adversus Judæos, cap. 7' expands to 'in the book Against the Jews, chapter 7'; candidate A renders all elements (in libro, the title, the chapter number) and introduces no punctuation the Latin lacks. The Latin prints no quotation marks, so B and C's added double quotes around the title are editorial insertions not present in the source.

## seg_p0082_fn_014

**Latin:** Gotcelinus in histor. minore vitæ Augustini. cap. 24.

**Final:** Goscelin, in the shorter history of the Life of Augustine, chapter 24.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin "in histor. minore vitæ Augustini. cap. 24" is a bare citation with no quotation marks; A alone preserves the preposition "in" and the descriptive phrase without inserting quotation marks the Latin lacks (B and C both add spurious quotes around the work title). "Gotcelinus" is the Latinized form of the author's conventional English name Goscelin, which A correctly supplies; "histor. minore" = "shorter/lesser history," rendered faithfully.
- Issue on gemini31 `"Minor History of the Life of Augustine"` → **reject**: No judge claim, but noted: the Latin has no quotation marks, so B's added quotes are unwarranted.
- Issue on gpt61sol `Gotcelinus, "Shorter History..."` → **reject**: No judge claim, but C drops the Latin's "in" and adds quotation marks not present in the Latin.

## seg_p0082_s0001

**Latin:** Ultra vallum illud erat ea Britanniæ pars quæ Caledonia appellabatur, maximam hodiernæ Scotiæ partem complexa: in qua sub Victore I. Eleutheri successore, et Severo imperatore primum receptam esse fidem Christianam, Scotorum tradunt historici. Quanquam author annalium lingua Anglo-Saxonica ante sexcentos annos scriptorum, hanc ipsam Eleutheri et Lucii historiam ad Severi tempora referat, quem anno Domini CLXXXIX. imperium adeptum esse, cum Beda^o affirmat.

**Final:** Beyond that wall lay the part of Britain called Caledonia, comprising the greatest part of present-day Scotland; Scottish historians relate that the Christian faith was first received there under Victor I, Eleutherius's successor, during the reign of the emperor Severus. Yet the author of the annals written in the Anglo-Saxon language six hundred years ago assigns this very history of Eleutherius and Lucius to the times of Severus, affirming with Bede that Severus obtained the empire in AD 189.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: C is the only candidate that renders the opening 'Quanquam' as a self-standing qualification ('Yet') rather than leaving an 'Although...' fragment with no main clause; it is otherwise accurate. I made minimal faithful edits: 'maximam partem' -> 'the greatest part' (not loose 'most of'), 'tempora' -> plural 'times', 'lingua Anglo-Saxonica' -> 'the Anglo-Saxon language', and 'imperium adeptum esse' -> 'obtained the empire'. 'cum Beda affirmat' is read as cum+ablative ('together with Bede he affirms'), the reading all candidates share and the natural one given the word order.
- Issue on opus48 `Although the author of the annals written in the Anglo-Saxon tongue six hundred years ago assigns this very history of Eleutherius and Lucius to the times of Severus, whom he affirms, together with Bede, to have obtained the empire in the year of the Lord 189.` → **accept** [judge severity: minor]: Latin 'Quanquam' here opens a free-standing concessive qualification; rendered as a stand-alone English sentence 'Although...' leaves a subordinate clause with no main clause (a fragment). 'Yet' preserves the concessive force grammatically. Note A has the same fragment but was not flagged.

## seg_p0082_s0002

**Latin:** Nec desunt, qui^p in hac insulæ parte quam Britanni libere possederunt Lucium regnasse existiment; et Tertullianum^q hic testem advocent sub Severi imperio scribentem, “ Britannorum inaccessa Romanis loca Christo subdita.”

**Final:** Nor are there lacking those who think that Lucius reigned in this part of the island which the Britons freely possessed; and who cite Tertullian here as a witness, writing under the reign of Severus, “the places of the Britons inaccessible to the Romans, subjected to Christ.”

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: A is the most faithful and complete: it renders 'hic' ('here'), keeps 'advocent' as 'cite ... as a witness', takes 'sub Severi imperio' as 'under the reign of Severus', and renders the verbless quotation 'Christo subdita' literally as the participial 'subjected to Christ' without supplying a verb or paraphrasing. It is clean modern scholarly English needing no edit, with both quotation marks preserved.
- Issue on gpt61sol `and invoke as a witness Tertullian` → **accept** [judge severity: minor]: C omits 'hic' ('here'/'at this point'), which A and B preserve; genuine minor omission, but C also loosens 'regnasse'→'ruled' and 'possederunt'→'held independently', so A is preferable regardless.

## seg_p0082_s0003

**Latin:** In citeriore tamen insulæ parte a Lucio Christianam fidem propagatam fuisse, communis scriptorum nostrorum est sententia: pro qua etiam facit, quod de Cambro-Britannis refert Gotcelinus Bertinianus monachus; eos Augustino Romano legato sese opposuisse, illi “ velut^r in acie non solum repugnantes, verumetiam suos usus omnibus præeminentiores, sancti papæ Eleutherii auctoritate pronuntiantes.” Allegantes insuper “suas^s ceremonias non solum a sancto Eleutherio papa primo institutore suo ab ipsa pene infantia Ecclesiæ dicatas, verum a sanctis patribus suis Dei amicis et apostolorum sequacibus hactenus observatas; quas non deberent mutare propter novos dogmatistas.” Ita Galfridus Monemuthensis, de eadem Augustini legatione verba faciens, “In^t parte Britonum adhuc vigebat Christianitas; quæ a tempore Eleutherii papæ habita, nunquam inter eos defecerat.” Similiter scribit Rogerus de Wendover, ejusque sequaces Matthæus Parisiensis, Matthæus Westmonasteriensis, et Roffensis historiæ author; ad annum gratiæ DLXXXXVI. Giraldus^u denique Cambrensium suorum laudabilia describens; “Olim,” inquit, “longeque ante excidium Britannicum (quia per annos circiter ducentos) per Faganum et Damianum ad petitionem Lucii regis ab Eleutherio papa in insulam transmissos, in fide fundati sunt et solidati.”

**Final:** Nevertheless, that the Christian faith was propagated by Lucius in the nearer part of the island is the common opinion of our writers: this view is also supported by what Goscelin, a monk of Saint-Bertin, relates concerning the Cambro-Britons; namely, that they set themselves against Augustine, the Roman legate, "as if in battle-line not only resisting him, but also declaring, on the authority of the holy pope Eleutherius, their own usages to be preeminent above all." Alleging moreover that "their ceremonies had been consecrated not only by the holy pope Eleutherius, their first founder, from almost the very infancy of the Church, but had also hitherto been observed by their holy fathers, the friends of God and followers of the apostles; and that they ought not to change them on account of new dogmatists." So Geoffrey of Monmouth, speaking of the same legation of Augustine, says, "In the region of the Britons Christianity still flourished; which, maintained from the time of pope Eleutherius, had never failed among them." Roger of Wendover writes similarly, and his followers Matthew Paris, Matthew of Westminster, and the author of the Rochester history, at the year of grace 596. Finally Giraldus, describing the praiseworthy deeds of his own Cambrians: "Long ago," he says, "and long before the destruction of Britain (by about two hundred years), through Faganus and Damianus—sent into the island by pope Eleutherius at the request of king Lucius—they were founded and made firm in the faith."

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C is the most faithful base: it renders 'primo institutore suo' correctly as 'their first founder' (not A's 'who first instructed them'), reads 'quia per annos circiter ducentos' as the ~200-year interval ('by about two hundred years', not B's duration sense), and keeps 'Cambro-Britannis'/'Cambrensium' precise. I made two minimal edits: smoothed C's ungrammatical 'in favor of which there also tells what...' to a clear rendering of 'pro qua etiam facit, quod...refert', and restored the quotation break Ussher prints at "Olim," inquit, "longeque... (which all candidates merged) to preserve every quotation mark at its place.
- Issue on gpt61sol `who first instructed them` → **accept** [judge severity: minor]: 'primo institutore suo' is appositive to Eleutherius = 'their first founder/institutor' of the rites (dicatas); 'who first instructed them' wrongly shifts to personal teaching of persons.
- Issue on gemini31 `long before the British destruction (because for about two hundred years)` → **accept** [judge severity: major]: 'quia per annos circiter ducentos' quantifies the interval ('long before'—by about 200 years); 'for about two hundred years' misreads it as duration.
- Issue on gemini31 `for which also makes what Goscelin, a monk of Saint-Bertin, reports` → **accept** [judge severity: minor]: Over-literal of 'pro qua etiam facit, quod...refert'; ungrammatical in English—the sense is 'this view is also supported by what Goscelin relates.'
- Issue on gemini31 `In the part of the Britons Christianity still flourished; which, held from the time of pope Eleutherius` → **accept** [judge severity: minor]: Accurate but stylistically clunky for scholarly English; 'In the region of the Britons... maintained from the time of' is cleaner for 'In parte Britonum... quæ a tempore... habita'.
- Issue on opus48 `in favor of which there also tells what Goscelin, the Bertinian monk, relates` → **accept** [judge severity: minor]: 'there also tells what' is unidiomatic; smoothed to 'this view is also supported by what Goscelin... relates' without changing the sense of 'pro qua etiam facit, quod...refert'.

## seg_p0083_fn_001

**Latin:** Gotcelinus in historia majore cap. 32.

**Final:** Goscelin, in the Greater History, chapter 32.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin is a bare citation: 'Gotcelinus in historia majore cap. 32.' B renders 'maiore' correctly as 'greater' (A's 'Longer' is a loose equivalent; the Latin is 'maior', not 'longior') and avoids C's unwarranted possessive 'his', which the Latin ablative 'in historia majore' does not supply. I capitalized 'Greater History' since it names Goscelin's work.

## seg_p0083_fn_002

**Latin:** Hist. Britann. lib. 8. cap. 4.

**Final:** British History, book 8, chapter 4.

- Base: opus48 · confidence: medium · needs human: True
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Hist. Britann." is an abbreviated work-title with no quotation marks; "Britann." most naturally expands to the adjectival "Britannica" (Historia Britannica = "British History"), so I edit the A/C text "History of the Britons" (which would answer to Britonum/Britannorum) to "British History" and keep the numerals 8 and 4. I reject B because it adds double quotation marks the Latin does not have.
- Issue on gpt61sol `History of the Britons` → **accept** [judge severity: minor]: "Britann." = adjectival Britannica ("British History"), not Britonum/Britannorum; "of the Britons" shifts subject to people — the same wording stands uncorrected in A and C.
- Issue on gpt61sol `“History of the Britons,”` → **accept** [judge severity: minor]: The Latin prints no quotation marks around the title; B's added double quotes must be dropped.

## seg_p0083_fn_003

**Latin:** Girald. descript. Cambriæ, lib. 1. cap. ult.

**Final:** Gerald, Description of Wales, book 1, last chapter.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin "Girald. descript. Cambriæ, lib. 1. cap. ult." is a bare citation: author abbreviation Girald. (Giraldus), work Descriptio Cambriae, book 1, cap. ult. (capitulum ultimum, the last chapter). A renders this most literally: "Gerald," "Description of Wales," and "last chapter" for ult. (ultimum). I rejected B because it introduces quotation marks around the title that the Latin does not have and expands "Girald." to "Gerald of Wales," which the Latin does not warrant.

## seg_p0083_fn_004

**Latin:** Capitolin. in Marco.

**Final:** Capitolinus, in [the Life of] Marcus.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin "Capitolin. in Marco" is a source citation: Julius Capitolinus, in his biography of Marcus (Aurelius) in the Historia Augusta. "in Marco" is ablative, meaning "in [the Life of] Marcus"; B keeps the proper name "Marcus" exactly as the Latin has it and supplies the implied "Life of" in editorial square brackets, which is standard scholarly practice and does not distort the Latin.
- Issue on gpt61sol `Life of Marcus Aurelius` → **reject**: No judge claim, but note: Latin has only "Marco," so adding "Aurelius" and expanding the full title goes beyond the wording; B is preferable.
- Issue on gemini31 `in Marcus` → **reject**: No judge claim; "in Marcus" is ungrammatical/opaque in English without the bracketed "Life of," which B supplies editorially.

## seg_p0083_fn_005

**Latin:** Tacit. in vita Agricolæ, cap. 14. De Musonii Philosophi tempore, Jo. Stobæus. (serm. de regno.) ἦσαν ἔτι τότε ἐν Συρίᾳ Βασιλεῖς Ῥωμαίων ὑπήκοοι.

**Final:** Tacitus, Life of Agricola, chapter 14. On the time of the philosopher Musonius, John Stobaeus (Oration on Kingship): ἦσαν ἔτι τότε ἐν Συρίᾳ Βασιλεῖς Ῥωμαίων ὑπήκοοι [there were still at that time in Syria kings subject to the Romans].

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: A renders the citation accurately and keeps the Greek verbatim with a correct bracketed gloss of ἦσαν ἔτι τότε... ("there were still at that time in Syria kings subject to the Romans"). It is preferred over C, which invents quotation marks around "Life of Agricola" and "On Kingship" that the Latin does not have, and over B, whose "on the kingdom" is weaker than "On Kingship" for serm. de regno (Stobaeus's περὶ βασιλείας).

## seg_p0083_fn_008

**Latin:** Tacit. annal. lib. 14. cap. 31.

**Final:** Tacitus, Annals, book 14, chapter 31.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin is a standard abbreviated citation ('Tacit. annal. lib. 14. cap. 31.') expanded to modern scholarly form; A/B render it correctly with no added punctuation, matching the Latin which has no quotation marks.
- Issue on gpt61sol `“Annals,”` → **reject**: No judge claim, but C introduces quotation marks absent from the Latin; work title should not be quoted. A/B are preferred.

## seg_p0083_s0001

**Latin:** Neque est quod miremur, illis temporibus in Romana provincia regi Britannico locum esse potuisse. Nam præterquam quod imperante Marco arma in Romanos sumpserint Britanni, adversus quos Calphurnium Agricolam missum esse author est Julius Capitolinus^w : tenendum est, Romanos ut Judæis et aliis provincialibus compluribus, ita et Britannis reges suos concessisse. Indeque apud Tacitum legimus, “Regem^x Icenorum Prasutagum, longe opulentia clarum,” Neronem hæredem scripsisse; “tali obsequio ratum, regnum et domum suam procul injuria fore :” et Cogiduno regi postea civitates aliquot in Britannia donatas, “vetere^y ac jampridem recepta populi Romani consuetudine, ut haberet instrumenta servitutis et reges." Atque ut hoc ipso tempore de quo agimus, Lucium Verum imperatorem in oriente confecto bello Parthico, " regna regibus, provincias vero comitibus suis regendas dedisse," docet Capitolinus^z: ita hic " Lucium Pium, Coilli filium unicum, Romanorum fautorem, Cæsaris Marci Antonini Veri tum benevolentia, tum authoritate, Britannis post patrem imperasse;" non male scripsit Balæus^a noster. Addit idem^b, postea " Britannis ademptam fuisse publico et perpetuo Romanorum decreto dignitatem regiam:" quod etiam a Scotorum chronographis proditum invenio; a Johanne Fordono quidem obscurius, ab Hectore vero Boethio, quem secutus videtur Balæus, multo expressius. Fordoni verba hæc sunt: " Defuncto^c, vel, ut alibi, non comparente Britonum rege Lucio, post quem eorum regia stirps in Britannia regnare desiit, tribuni pro regibus constituuntur ibidem a Romanis :" Boethii ista, libro quinto historiæ suæ: " Post Lucium Britonum regem extinctum, cujus paulo ante mentionem feci, (dixerat autem antea, illum Britonibus Cæsaris benevolentia et authoritate imperitasse, et Romanorum fautorem extitisse:) Romani gnari Britannos reges, multarum in populo seditionum, et rebellionum in se fuisse autores; ut res Romana in Britannia foret quietior, publico vetuere decreto, ne quispiam Britannici sanguinis deinceps regia insigniretur dignitate." Galfridus Monemuthensis, et ejus sequaces, id tantum referunt: Coillum^d, Marii regis filium, Arviragi nepotem, ab infantia Romæ nutritum, moresque Romanorum edoctum, tributum quod ab eis exigebatur solventem in pace regnum suum obtinuisse; filium ejus Lucium, ut alterum Coillum habitum, omnes bonitatis paternæ actus imitatum esse, eoque demum sine^e sobole quæ sibi succederet defuncto Britannos a Romana potestate descivisse.

**Final:** Nor is there any reason to wonder that in those times there could have been a place for a British king within a Roman province. For besides the fact that, during Marcus's reign, the Britons took up arms against the Romans — against whom Julius Capitolinus attests that Calphurnius Agricola was sent — it must be held that the Romans granted their own kings to the Britons, just as they did to the Jews and to many other provincials. And so in Tacitus we read that "Prasutagus, king of the Iceni, renowned far and wide for his wealth," had named Nero his heir, "reckoning that by such compliance his kingdom and his household would be kept far from harm"; and that several states in Britain were afterwards granted to king Cogidunus, "according to the ancient and long-received custom of the Roman people, that it might have even kings as instruments of servitude." And just as Capitolinus teaches that at this very time of which I am speaking, when the Parthian war had been concluded in the East, the emperor Lucius Verus "gave kingdoms to kings, but provinces to his own companions to govern," so here our Balaeus rightly wrote that "Lucius Pius, the only son of Coillus and a supporter of the Romans, ruled over the Britons after his father, both by the goodwill and by the authority of Caesar Marcus Antoninus Verus." The same author adds that afterwards "the royal dignity was taken away from the Britons by a public and perpetual decree of the Romans" — which I find reported also by the chroniclers of the Scots: by John of Fordun indeed more obscurely, but by Hector Boece, whom Balaeus seems to have followed, much more explicitly. Fordun's words are these: "Upon the death of Lucius, king of the Britons — or, as elsewhere, upon his disappearance — after whom their royal line ceased to reign in Britain, tribunes are appointed there by the Romans in place of kings." Boece's words, in the fifth book of his history, are these: "After the death of Lucius, king of the Britons, whom I mentioned a little earlier (for he had said before that this man ruled over the Britons by the goodwill and authority of Caesar and had shown himself a supporter of the Romans): the Romans, aware that British kings had been the authors of many seditions among the people and of rebellions against themselves, in order that Roman affairs in Britain might be more peaceful, forbade by public decree that anyone of British blood should thereafter be marked out with the royal dignity." Geoffrey of Monmouth and his followers report only this: that Coillus, son of king Marius and grandson of Arviragus, reared at Rome from infancy and schooled in the customs of the Romans, held his kingdom in peace by paying the tribute that was demanded of them; that his son Lucius, regarded as a second Coillus, imitated all the acts of his father's goodness; and that at last, when he died without offspring to succeed him, the Britons fell away from Roman power.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the cleanest and most accurate candidate (no judge claims); I take it as base with minimal fidelity edits. I restored the historic present of 'tribuni...constituuntur' ('are appointed'), the adversative 'vero' in 'provincias vero' ('but provinces'), rendered 'Cæsaris' as 'Caesar' (not 'emperor') to preserve Ussher's distinct title from 'imperatorem' used of Lucius Verus, and gave the standard form 'John of Fordun' for 'Johanne Fordono'.
- Issue on gpt61sol `the reign of Marcus Aurelius` → **accept** [judge severity: minor]: The Latin is bare 'imperante Marco'; supplying the cognomen 'Aurelius' adds a name not in the source, though historically correct.
- Issue on gpt61sol `our countryman Bale` → **accept** [judge severity: minor]: 'Balæus noster' is simply 'our Bale'; 'countryman' asserts shared nationality not in 'noster' (and inexact, Bale being English, Ussher Irish).
- Issue on gemini31 `long renowned for his wealth` → **accept** [judge severity: minor]: In the printed 'longe opulentia clarum,' 'longe' is adverbial degree with 'clarum' (far/greatly renowned), not duration; 'long' misreads it as if 'longa opulentia.'
- Issue on gemini31 `many seditions and rebellions among the people against them` → **accept** [judge severity: minor]: Latin distributes the modifiers: 'seditionum in populo' (seditions among the people) and 'rebellionum in se' (rebellions against themselves); C conflates them, misplacing 'among the people.'
- Issue on gemini31 `fuisse autores; so that the Roman state in Britain might be quieter, forbade` → **accept**: Minor fluency: the semicolon strands the subject 'Romani' from its main verb 'vetuere'; modern scholarly English wants a comma, as the final (A-based) text has.

## seg_p0084_fn_001

**Latin:** Capitolin. in Vero.

**Final:** Capitolinus, in Verus.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Capitolin. in Vero" is a source citation: "Capitolinus" (abbreviated) and the ablative "in Vero" = "in [the Life of] Verus". C alone preserves "in"; I kept its wording but removed the double quotation marks it added around "Verus", since the Latin has none. A adds the praenomen "Julius" (not in the Latin) and drops "in"; B both drops "in" and adds quotation marks absent from the Latin.

## seg_p0084_fn_002

**Latin:** Bal. Centur. 1 Script. Britan. cap. 29.

**Final:** Bale, Scriptores Britanniae, Century 1, chapter 29.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin is a bibliographic citation: 'Bal.' = Bale, 'Centur. 1' = Century 1, 'Script. Britan.' = Scriptores Britanniae (the Latin title of Bale's catalogue), 'cap. 29' = chapter 29. B best matches scholarly citation convention by preserving the Latin work-title 'Scriptores Britanniae' rather than translating it to 'British Writers' as A and C do; untranslated Latin titles are standard in modern scholarly apparatus.

## seg_p0084_fn_003

**Latin:** Bal. Centur. 1. script. Britan. cap. 30.

**Final:** Bale, Scriptores Britanniae, Century 1, chapter 30.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: This is a bibliographic citation: 'Bal.' = Bale, 'script. Britan.' = his Scriptores Britanniae (Catalogus), 'Centur. 1' = the first century/centuria, 'cap. 30' = chapter 30. In modern scholarly English the Latin work-title is conventionally kept rather than rendered as 'British Writers' (B/C), so A is the cleanest faithful form; the numerals and chapter match the Latin exactly.

## seg_p0084_fn_004

**Latin:** Fordon. lib. 2. Scotichronici, cap. 31.

**Final:** Fordun, Scotichronicon, book 2, chapter 31.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin "Fordon. lib. 2. Scotichronici, cap. 31." contains no quotation marks, so candidate B is preferred over A and C, which wrap the title in quotes the Latin does not have. "Scotichronici" is the genitive of the title, correctly given in nominative form as Scotichronicon; the author's abbreviated name Fordon. is the standard John of Fordun.

## seg_p0084_fn_005

**Latin:** Histor. Britannic. lib. 4. cap. 18. et 19. edit. Heidelberg.

**Final:** "British History", book 4, chapters 18 and 19, Heidelberg edition.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin 'Histor. Britannic.' is the adjective 'Britannica' (= British), so 'British History' (C) is the correct English rendering of the title, with 'lib. 4. cap. 18. et 19.' = 'book 4, chapters 18 and 19' and 'edit. Heidelberg.' = 'Heidelberg edition'. B leaves the title untranslated as Latin; A mis-renders it as 'History of the Britons', shifting the referent to the people.
- Issue on gpt61sol `"History of the Britons"` → **accept** [judge severity: minor]: 'Britannic.' is the adjective 'Britannica' (British), not the genitive 'Britonum' (of the Britons); A shifts the referent to a people.

## seg_p0084_fn_006

**Latin:** Histor. Britan. lib 5. cap. 1, 2.

**Final:** Historia Britannica, book 5, chapters 1 and 2.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin 'Histor. Britan.' is a citation of a work-title abbreviation; standard scholarly practice is to expand it to its Latin form 'Historia Britannica' rather than silently translate or add quotation marks the Latin does not have (A adds quotes and renders 'British History'). 'lib 5. cap. 1, 2' = 'book 5, chapters 1 and 2', an enumeration, so C's wording is correct and needs no edit.
- Issue on gpt61sol `History of the Britons` → **accept** [judge severity: minor]: 'Britan.' is the adjectival stem (Britannica/Britanniae); the genitive 'Britonum' would be required for 'of the Britons', so this expansion is the less likely reading.
- Issue on gpt61sol `chapters 1–2` → **accept** [judge severity: minor]: 'cap. 1, 2' is a comma-separated enumeration of chapters 1 and 2; rendering it as the span '1–2' recasts the enumerated form.
