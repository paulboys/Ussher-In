# Ch. 2 reconciled translation: review worksheet (for Justin)

**Status: UNREVIEWED.** 14 of 115 units, chosen because the reconciler flagged them, was not highly confident, rejected a major-severity judge claim, or was manually corrected. Units not listed were not examined by a human; absence from this list is not evidence they are correct.
Judge and reconciler outputs are model claims against the Latin, not a key. Full per-unit reasoning is in `translation_notes.md`.

For each: `[ ] accept final` `[ ] accept, change:` `[ ] reject: ______`

---

### R-01  ·  `seg_p0047_fn_001`

**Why listed:** confidence medium

**Latin:** Literis.

**Reconciled English:** By letters.

**Reconciler's decision** (base gemini31; A=gemini31, B=opus48, C=fable5, D=gpt61sol): The Latin authority for this unit is the single word "Literis." (ablative plural of litterae), which is faithfully and minimally rendered as "By letters." Candidates B and C append textual-critical matter ("a variant reading for brevi, 'by charter'") that has no basis in the given Latin; D inserts an interpretive "That is," not present in the source. Candidate A renders exactly what the Latin says and nothing more.


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-02  ·  `seg_p0050_s0006`

**Why listed:** reconciler flagged needs_human; confidence medium

**Latin:** Glastoniæ bis sex hidas dedit Arviragus rex: Joseph cum sociis jura reliquit eis.

**Reconciled English:** King Arviragus gave twelve hides to Glastonbury; Joseph with his companions left the rights to them.

**Reconciler's decision** (base gemini31; A=gemini31, B=opus48, C=fable5, D=gpt61sol): I took A as the base and corrected only its first clause: 'dedit' most naturally governs 'Glastoniæ' as a dative of the recipient, so I render 'gave twelve hides to Glastonbury' rather than A's genitive 'of Glastonbury' (bis sex = twelve). A's second clause is already correct and literal — 'Joseph' (nom.) 'cum sociis' is the subject of 'reliquit', with 'jura … eis' = 'left the rights to them'. C and D are rejected because both reverse this clause, making Arviragus the giver of the rights and Joseph/companions the recipients, whereas the Latin makes Joseph the agent.

- Baker: Baker instead takes 'Glastoniæ' as locative ('at Glastonia') and supplies Joseph as the recipient ('gave him twice six hides'). That is the defensible alternative reading I flag for a human; I did not adopt his wording. (Baker's lines about the 31st year and the wattle church belong to following units, not this one.)

`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-03  ·  `seg_p0050_s0008`

**Why listed:** confidence medium

**Latin:** Habetur et hodie Welliæ in ædibus D. Thomæ Hugonis equitis aurati, tabula ænea, columnæ Glastoniensis ecclesiæ olim affixa: cui incisum legitur: “ Anno post passionem Domini XXXI. duodecim sancti, ex quibus Joseph ab Arimathia primus erat, huc venerunt, qui Ecclesiam hujus regni primam in hoc loco construxerunt, quam Christus in honorem suæ matris et locum pro eorum sepultura præsentialiter dedicavit.” Est etiam penes nobilissimum virum, D. Guilielmum Howardum, Thomæ Norfolciæ Ducis filium, ingens tabula, Glastonienses antiquitates undique conquisitas complectens : in qua, inter alia fabulosissima, et ista legimus : “ Joseph ab Arimathia beati Philippi apostoli discipulatui se contulit, atque ejus salubri doctrina aﬄuenter refertus et ab ipso cum filio suo Josepho baptizatus est. Postea vero a beato Johanne apostolo ipsi prædicationi Ephesiorum insudante, beatæ perpetuæque virginis Mariæ paranymphus delegatus est : ejusdem quoque gloriosæ virginis venerandæ assumptioni cum beato Philippo cæterisque discipulis interfuit, atque ea quæ de Domino Jesu Christo atque ejus gloriosa genitrice Maria audierat et viderat instanter per diversas regiones prædicans, ac multos convertens et baptizans ; tandem decimo quinto post eandem gloriosam assumptionem anno, cum memorato filio suo Josepho ad sanctum Philippum in Gallias venit. Ac deinde secundum quod legitur in libro qui dicitur Graal, Joseph ab Arimathia, qui dominum sepelivit, baptizatus a beato Philippo apostolo venit in majorem Britanniam, sibi et semini ejus promissam, cum uxore, et filio Josephe nomine, quem ipse Salvator noster in civitate Saraz prius in episcopum consecraverat.”

**Reconciled English:** A bronze tablet, formerly affixed to a column of the Glastonbury church, is still kept today at Wells in the house of Sir Thomas Hughes, knight; its inscription reads: “In the thirty-first year after the Lord’s Passion, twelve saints, foremost among whom was Joseph of Arimathea, came here and built on this site the first church of this kingdom, which Christ dedicated in person in honour of his mother and as a place for their burial.” There is also in the possession of the most noble Lord William Howard, son of Thomas, Duke of Norfolk, an enormous tablet comprising Glastonbury antiquities collected from every quarter, in which, among other utterly fabulous matters, we read the following: “Joseph of Arimathea became a disciple of the blessed apostle Philip, was abundantly filled with his wholesome doctrine, and was baptized by him together with his son Joseph. Afterwards, the blessed apostle John, who was engaged in preaching to the Ephesians, appointed him paranymph of the blessed and ever-virgin Mary; he also attended the venerable Assumption of that same glorious Virgin with the blessed Philip and the other disciples, and, earnestly preaching throughout various regions what he had heard and seen concerning the Lord Jesus Christ and his glorious mother Mary, and converting and baptizing many, he came at length, in the fifteenth year after that same glorious Assumption, to Saint Philip in Gaul with his aforementioned son Joseph. Then, according to what is read in the book called ‘Graal,’ Joseph of Arimathea, who buried the Lord and was baptized by the blessed apostle Philip, came into Greater Britain, promised to him and to his seed, with his wife and his son named Josephe, whom our Saviour himself had previously consecrated bishop in the city of Saraz.”

**Reconciler's decision** (base gpt61sol; A=fable5, B=gpt61sol, C=opus48, D=gemini31): Based on B — the most fluent candidate and the only one that both makes John the agent who appoints Joseph (Latin 'a beato Johanne apostolo … delegatus est', ablative of agent with passive 'delegatus est') and preserves the Latin's own two forms for the son: 'Josepho' (2nd-decl. ablative → Joseph) in the tablet text versus 'Josephe' in the Graal quotation. I restored 'knight' (equitis aurati, omitted by B), 'paranymph' (paranymphus, a technical term, not B's 'attendant'), 'we read' (legimus, 1st pl.), 'Greater Britain' (majorem Britanniam), 'seed' (semini, keeping the Abrahamic echo), and tightened a few renderings (venerandæ, ejusdem/eandem, instanter) to the Latin. Note two unflagged misses: A and C also drop John's agency, and A/C/D all regularize the son to 'Josephes' where the Latin prints 'Josepho'.

- Baker: Baker corroborated two contested points I adopted: John as the agent who appoints Joseph ('appointed by the Blessed Apostle John') and 'we read'. I did not follow Baker where he regularizes the son to 'Joseph' throughout (I preserve the Latin's Josepho/Josephe split) or where he renders 'in civitate Saraz' as 'in the fellowship of Saraz' (civitate = city).

`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-04  ·  `seg_p0052_s0001`

**Why listed:** rejected major judge issue on opus48: `the notion of "real blood"`; rejected major judge issue on gemini31: `'real blood'`

**Latin:** Multa vero inde in fabulosa regis Arthuri acta, lingua Anglicana a se edita, transtulit Thomas Malorius: qui Sangreal vocem hic usurpat, ad sanguinis realis notionem proxime accedentem; partem^l enim pretiosissimi sanguinis Servatoris nostri repoſitum hic fuisse fingit: sive in cruce eﬀusi, sive ex suprema Chriſti cœna reservati: de qua Stephanus Forcatulus: “ Britanni^m sacræ illius cœnæ pignus ac testimonium secum attulisse Josephum commemorant: nempe catinum sanctissimis convivis appositum, diutissime in magna ceremonia, tanquam pignus quoddam securitatis Britannicæ; non aliter atque Trojanum Palladium.” Hæc ille: de aucta etiam a Josepho vetere magia Britannica eﬀatum non minus a ratione quam a religione remotum postea adjiciens: “ Auxit^n prodigiosos ritus Josephus Arimathæus, advena Britanniæ plausibilis; qui de Solomonis fonte artem hauserat. Fuit namque hic sapiens rex imbutus divinitus secretiore sapientia: incantationes^o composuit, quibus morbi pellerentur, et dæmones fugarentur, non redituri.”

**Reconciled English:** But Thomas Malory carried much over from that source into the fabulous deeds of King Arthur which he published in the English tongue: he there employs the word Sangreal, which comes very near the notion of 'real blood' (sanguis realis); for he feigns that a portion of the most precious blood of our Saviour was deposited here — whether shed on the cross, or reserved from Christ's Last Supper — concerning which Stephanus Forcatulus writes: "The Britons record that Joseph brought with him a pledge and testimony of that sacred supper: namely, the dish that was set before those most holy guests, kept for a very long time with great ceremony, as a kind of pledge of Britain's security, just like the Trojan Palladium." So much from him; he afterwards adds, concerning the ancient British magic as likewise augmented by Joseph, a pronouncement no less removed from reason than from religion: "Joseph of Arimathea, a welcome newcomer to Britain, augmented the prodigious rites; he had drawn his art from the fountain of Solomon. For that wise king was divinely imbued with a more secret wisdom: he composed incantations by which diseases were driven out and demons put to flight, never to return."

**Reconciler's decision** (base fable5; A=fable5, B=opus48, C=gemini31, D=gpt61sol): Based on A, the only candidate that both renders 'ad sanguinis realis notionem' correctly as 'real blood' and preserves the Latin gloss (sanguis realis) that exposes the Sangreal pun; Ussher wrote 'realis' (not 'regalis'), and his own gloss ('partem pretiosissimi sanguinis Servatoris') about the Saviour's actual blood confirms 'real,' not 'royal.' Two minimal accuracy edits to A: 'plausibilis' → 'welcome' (it means pleasing/applauded, not English 'plausible'), and dropped the interpolated 'their' in 'augmented the prodigious rites' (Latin has no possessive).

- Rejected claim on opus48 `the notion of "real blood"`: False positive: 'sanguinis realis' = real/actual blood, confirmed by the following gloss on the Saviour's actual blood; Ussher wrote 'realis', not 'regalis'.
- Rejected claim on gemini31 `'real blood'`: False positive, same as B: 'realis' is real/actual; the etymological point (sanguis realis) is preserved, not lost.

`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-05  ·  `seg_p0053_s0001`

**Why listed:** manual correction

**Latin:** In chronico^p quoque Glastoniensi anno MCCLIX. exarato, scriptum legimus: "Anno ab Incarnatione LXIII. discipuli sanctorum Philippi et Jacobi apostolorum venerunt in Britanniam: a quibus primum oratorium in insula Avalloniæ, in honore S. Mariæ fuit constructum, in anno post assumptionem ejusdem quinto decimo." Et in ali0^q, a monacho cœnobii S. Augustini Cantuariensis anno MCCCCVI. conscripto: "Rex Yna fuit primus fundator monasterii Glastoniensis. Monachi tamen ibidem aliam prætendunt fundationem a rege Arvirago (filio Kimbelini regis Britonum, in cujus tempore Christus Jesus de Maria virgine natus fuit) et quod ab Arthuro rege dotatum fuit pluribus possessionibus." Item in libro de prærogativis et dignitatibus ordinem monasticum concernentibus, qui a Thoma Walsinghamio scriptus putatur: "S. Philippus apostolus Jesu Christi misit in Britanniam duodecim prædicatores, quorum primus et præcipuus fuit Joseph ab Arimathia, qui Christum sepelivit. Qui Glasconiam venientes, acceperunt possessionem hidarum duodecim, ab Arvirago nobili rege Britanniæ, adhuc paganicis erroribus involuto. Hi per Gabrielis archangeli admonitionem, ecclesiam in honore sanctæ Dei genetricis Mariæ construxerunt anno post passionem Domini tricesimo primo."

**Reconciled English:** Also in the Glastonbury chronicle written in the year 1259, I read: "In the year 63 from the Incarnation, the disciples of the holy apostles Philip and James came to Britain: by whom the first oratory in the isle of Avalon was constructed in honor of St. Mary, in the fifteenth year after her assumption." And in another, written by a monk of the monastery of St. Augustine at Canterbury in the year 1406: "King Yna was the first founder of the monastery of Glastonbury. The monks there, however, claim another foundation by King Arviragus (son of Kimbelinus, king of the Britons, in whose time Christ Jesus was born of the Virgin Mary) and that it was endowed with many possessions by King Arthur." Likewise in the book "On the Prerogatives and Dignities Concerning the Monastic Order", which is thought to have been written by Thomas Walsingham: "St. Philip, the apostle of Jesus Christ, sent twelve preachers into Britain, of whom the first and chief was Joseph of Arimathea, who buried Christ. Coming to Glastonbury, they received possession of twelve hides from Arviragus, the noble king of Britain, who was still entangled in pagan errors. These men, by the admonition of the archangel Gabriel, constructed a church in honor of Mary, the holy Mother of God, in the thirty-first year after the passion of the Lord."

**Reconciler's decision** (base gemini31; A=gemini31, B=gpt61sol, C=fable5, D=opus48): Candidate A is the most faithful on the points the rules weight most heavily—proper names (it alone keeps both 'Yna' for 'Yna' and 'Kimbelinus' for 'Kimbelini'; B/C/D modernize to Ine/Ina and Cunobelinus/Cymbeline, departing from the printed Latin) and 'aliam fundationem' = 'another foundation'. My only substantive edit restores 'Christ Jesus' to match the Latin word order 'Christus Jesus' (A had reversed it). Note: the parenthetical opening '(' before 'son of Kimbelinus' must be preserved as in the Latin—corrected below.

- Baker: Baker likewise keeps the Latin name forms 'Yna' and 'Kimbeline', corroborating my choice to preserve 'Yna'/'Kimbelinus' rather than modernize; I did not adopt his wording.

`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-06  ·  `seg_p0056_fn_001`

**Why listed:** confidence medium

**Latin:** Domus Dei, in magno Glastoniensis monasterii registro, quod secretum Domini vocatur, fol. 249. b.

**Reconciled English:** Domus Dei [the House of God], in the great register of the monastery of Glastonbury, which is called the Secretum Domini [the Lord's Secret], fol. 249b.

**Reconciler's decision** (base fable5; A=gpt61sol, B=gemini31, C=opus48, D=fable5): This is a citation, not running prose: "Domus Dei" is the designation of the item cited and "Secretum Domini" (quod ... vocatur) is the proper name of the Glastonbury great register, so both are best kept in Latin with a bracketed gloss rather than translated away (as A does) or demoted to lowercase description (as B does). D preserves the Latin proper names, glosses them for a modern English reader, and renders "fol. 249. b." as "fol. 249b", keeping the numeral 249 and the verso marker b exactly as the Latin prints them rather than silently expanding to "249v" (A).


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-07  ·  `seg_p0057_fn_004`

**Why listed:** confidence medium

**Latin:** Vit. histor. Britann. lib. 4.

**Reconciled English:** Vit., "British History," book 4.

**Reconciler's decision** (base composite; A=fable5, B=gemini31, C=gpt61sol, D=opus48): The Latin "Vit. histor. Britann. lib. 4." is an abbreviated marginal citation; the safe, faithful rendering keeps "Vit." as the truncated abbreviation Ussher prints rather than guessing its expansion, and renders "histor. Britann." (historia Britannica, adjectival) as "British History" and "lib. 4" as "book 4." This draws on A (keeping the abbreviation and marking the title with quotation marks) and D (the literal adjectival title "British History").


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-08  ·  `seg_p0057_s0001`

**Why listed:** confidence medium

**Latin:** Ex Juvenale vero constat^f Arviragum Domitiano imperante regem Britannorum extitisse: quum sub Vespasiano anno LXXVI. Josephus noster obiisse dicatur^g.

**Reconciled English:** From Juvenal, however, it is established that Arviragus was king of the Britons in the reign of Domitian, whereas our Joseph is said to have died under Vespasian in the year 76.

**Reconciler's decision** (base fable5; A=gemini31, B=opus48, C=fable5, D=gpt61sol): Based on C, which best renders 'constat' as 'it is established' and 'vero' as 'however'; I removed C's intrusive comma ('under Vespasian, in the year 76') and changed the semicolon to a comma for flow. 'Domitiano imperante' = ablative absolute 'in the reign of Domitian'; 'quum ... dicatur' (subjunctive cum) is read adversatively as 'whereas', the sense all four candidates adopt, contrasting Arviragus under Domitian with Joseph's earlier death under Vespasian.


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-09  ·  `seg_p0058_fn_001`

**Why listed:** confidence medium

**Latin:** Et eo antiquior alius, ad marginem Matthæi Florilegi MS. in bibliotheca D. Jacobi Waræi, Melkinus (vel potius Mewynus) qui ante Merlinum fuit, inter cætera gesta de temporibus Britonum in libro suo hæc dicit; “Joseph ab Arimathia nobilis decurio in insula Avaloniæ cum XI. sociis suis somnum cepit perpetuum: et jacet in meridiano angulo lineæ bifurcatæ oratorii adorandæ virginis. Habet enim secum duo vascula argentea alba cruore et sudore magni prophetæ Jesu perimpleta. Et per multum tempus ante diem Judicii ejus corpus integrum et illibatum reperietur; et erit apertum toti orbi terrarum. Tunc nec ros nec pluvia deficiet habitantibus insulam nobilissimam.

**Reconciled English:** And another, older than he, in the margin of a manuscript of Matthew Florilegus in the library of Sir James Ware — Melkinus (or rather Mewynus), who lived before Merlin — among other deeds concerning the times of the Britons says these things in his book: “Joseph of Arimathea, a noble decurion, took his perpetual sleep in the island of Avalon with his eleven companions; and he lies in the southern corner of the forked line of the oratory of the Virgin who is to be adored. For he has with him two white silver vessels, filled full with the blood and sweat of the great prophet Jesus. And for a long time before the day of Judgement his body will be found whole and undefiled; and it will lie open to the whole world. Then neither dew nor rain will fail those who inhabit the most noble island.”

**Reconciler's decision** (base opus48; A=gemini31, B=gpt61sol, C=fable5, D=opus48): Based on D, which alone keeps the frame grammatically correct (‘alius ... Melkinus ... hæc dicit’ makes Melkinus himself the older author who speaks, with no spurious nested quotation) and renders the gerundive ‘adorandæ virginis’ well. Minimal edits: restored ‘older than he’ for the ablative of comparison ‘eo’ (D dropped it as ‘older still’), corrected the proper names to the Latin forms ‘Melkinus’/‘Mewynus’ (names must match the Latin), and made ‘hæc dicit’ the plural ‘says these things.’


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-10  ·  `seg_p0058_fn_003`

**Why listed:** confidence medium

**Latin:** al. Albadan.

**Reconciled English:** Or, Albadan.

**Reconciler's decision** (base gemini31; A=fable5, B=gemini31, C=opus48, D=gpt61sol): The Latin is a marginal textual-variant note, "al." being the standard apparatus abbreviation (alias/aliter/alii) introducing an alternative reading of the preceding proper name. I keep B's minimal "Or, Albadan," which renders the variant-marker without over-specifying its source; A's "Other copies" presumes manuscript copies specifically, which "al." does not warrant, and D's "Variant reading" is an interpretive gloss rather than the word itself.


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-11  ·  `seg_p0058_s0002`

**Why listed:** reconciler flagged needs_human; confidence medium; rejected major judge issue on opus48: `will be most exalted for those who praise`

**Latin:** Ejus hæc producuntur verba, quæ ex variis^k exemplaribus descripta hic exhibemus, licet quæ legantur prorsus indigna. “Insula Avallonis avida funere paganorum præ cæteris in orbe ad sepulturam eorum omnium sperulis prophetiæ vaticinantibus decorata, et in futurum ornata, erit altissimum laudantibus. Abbadare^l potens in Saphat^m, paganorum nobilissimus, cum centum et quatuor millibus, dormitionem ibi accepit. Inter quos Joseph de Marmore^n (ab Arimathia nomine) cepit somnum perpetuum. Et jacet in linea bifurcata juxta meridianum angulum oratorii cratibus præparatæ^o super potentem adorandam virginem, supradictis sperulatis locum habentibus^p tredecim. Habet enim secum Joseph in sarcophago duo vascula alba et argentea, cruore prophetiæ Jesu et sudore perimpleta.

**Reconciled English:** These words of his are brought forward, which, transcribed from various copies, we here set out, although what may be read in them is utterly unworthy. "The island of Avalon, greedy for the death of pagans, distinguished above all others in the world for the burial of them all by the prophesying spherules of prophecy, and adorned for the time to come, will be for those who praise the Most High. Abbadare, mighty in Saphat, the noblest of the pagans, fell asleep there with one hundred and four thousand. Among them Joseph de Marmore (named from Arimathea) entered perpetual sleep. And he lies in a bifurcated line beside the southern corner of the oratory, made ready with wattles, over the mighty Virgin who is to be adored, the aforesaid thirteen sphere-marked ones occupying the place. For Joseph has with him in his sarcophagus two small vessels, white and of silver, filled with the blood of the prophecy of Jesus and with sweat.

**Reconciler's decision** (base gpt61sol; A=fable5, B=gemini31, C=gpt61sol, D=opus48): Minimal edit of C, which reads smoothly and correctly handles the two hardest cruxes: 'prophetiæ' as 'prophecy' (genitive of prophetia, not prophetæ) and 'tredecim' counting the sphere-marked occupants, not places. I fixed C's one clear error — 'super potentem adorandam virginem' is spatial ('over the Virgin'), not 'in honour of' — restored the diminutive force of 'vascula' ('small vessels'), and rendered 'funere' as 'death' (distinct from 'sepulturam'). The corrupt 'erit altissimum laudantibus' I read with 'altissimum' as object of 'laudantibus' ('the Most High'), the grammatically cleaner option since neuter 'altissimum' cannot agree with feminine 'insula' as a predicate.

- Rejected claim on gpt61sol `will belong to those who praise the Most High`: Latin here is 'prorsus indigna' and corrupt; taking 'altissimum' as the object of 'laudantibus' ('the Most High') is the defensible reading I adopt, and 'will belong/will be for' is an acceptable rendering of 'erit ... laudantibus'.
- Rejected claim on opus48 `will be most exalted for those who praise`: This is the other defensible reading of a corrupt clause ('altissimum' as neuter predicate), not a clear error; D inserts no spurious object. I chose the alternative (Camp 2) but cannot call D's reading wrong.
- Baker: Baker corroborated reading 'altissimum' as 'the Highest' (object of praise) and counting the occupants ('dwellers ... thirteen in all'), which supported adopting that reading of the corrupt 'erit altissimum laudantibus' and rejecting D's 'thirteen places'. No wording was copied.

`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-12  ·  `seg_p0060_s0001`

**Why listed:** confidence medium

**Latin:** Idem etiam in Senensi concilio anno MCCCCXXIV.

**Reconciled English:** The same claim was also put forward at the Council of Siena in the year 1424,

**Reconciler's decision** (base fable5; A=fable5, B=gpt61sol, C=opus48, D=gemini31): The Latin is elliptical ('Idem etiam ... in Senensi concilio anno MCCCCXXIV') with the verb gapped from the surrounding councils narrative, so an English predicate must be supplied; A's 'the same claim was ... put forward' fits the context (a precedence claim pressed at successive councils) and renders 'anno MCCCCXXIV' literally as 'in the year 1424' and 'Senensi concilio' as 'Council of Siena'. I dropped A's internal comma after 'Siena' as the Latin has no pause there.

- Rejected claim on gpt61sol `1424`: Baker shows the sentence continues past 1424; the unit is a dependent fragment, so a terminal period is not required and would falsely close the sentence.
- Rejected claim on gpt61sol `claim was also advanced`: Supplying a verb for the gapped 'Idem etiam' is necessary for English and contextually grounded; meaning is preserved. Same supplied-predicate choice underlies A, which I accept.
- Rejected claim on opus48 `1424,`: The clause continues (cf. Baker), so a trailing comma is appropriate, not an error.
- Rejected claim on opus48 `1424,`: Same as above: the unit is not a complete sentence, so demanding a full stop is a false positive.
- Baker: Baker ('The same claim also was propounded in the Council of Siena in the year 1424 by Richard Fleming...') corroborates both the supplied predicate ('claim put forward') and that this Latin unit is a continuing fragment, which supports keeping non-terminal punctuation.

`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-13  ·  `seg_p0060_s0004`

**Why listed:** confidence medium

**Latin:** Ad primum vero illud de Josepho respondet. I. “Per interemptionem. Nego enim (inquit) Joseph illum venisse in Angliam. Ille ergo qui dicit, probat: (juxta l. Ei qui ff. de proba.) Producatur ergo in medium aliqua historia vel scriptura authentica. II. Per probabilitatem contrariam. Nam licet ei qui negat non incumbat probatio: (ut l. actor. C. de proba.) tamen interdum probatur negativa per judicium; quando habet comitantiam temporum. (ut l. optimam C. contrahentium et com. stipu.)

**Reconciled English:** To that first point concerning Joseph, however, he replies: I. "By destruction of the claim. For I deny (he says) that that Joseph came into England. He therefore who asserts it must prove it (according to the law Ei qui, Digest, On Proofs): so let some authentic history or writing be produced. II. By contrary probability. For although the burden of proof does not rest upon the one who denies (as in the law Actor, Code, On Proofs), nevertheless a negative is sometimes proved by judgment, when it has the concurrence of the times (as in the law Optimam, Code, On the Formation and Enforcement of Stipulations).

**Reconciler's decision** (base fable5; A=opus48, B=fable5, C=gemini31, D=gpt61sol): Minimal edit of B (cleanest, no genuine errors): kept its literal 'By destruction of the claim' for 'Per interemptionem' (interemptio = killing off/elimination of the opposing claim, distinct from the following 'Nego'). Corrected 'Joseph illum' to 'that Joseph' (illum is the distal demonstrative), and adopted D's title for 'De contrahenda et committenda stipulatione' as 'On the Formation and Enforcement of Stipulations', since committenda denotes a stipulation becoming enforceable, not a second act of contracting.

- Baker: Baker corroborated the chronological sense of 'comitantiam temporum' (concurrence of the times); I did not adopt his 'by investigation' for 'per judicium', since judicium = judgment/judicial determination.

`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-14  ·  `seg_p0065_s0001`

**Why listed:** reconciler flagged needs_human; confidence medium

**Latin:** Extat vetustus catalogus sanctorum in Anglia sepultorum Saxonice scriptus, ac Latine, a Gotcelino Bertiniano monacho Cantuariensi, Anselmi archiepiscopi diebus editus: et de reliquis in Glastoniensi monasterio repositis libellus alter, Henrici III. Anglorum regis temporibus exaratus. In neutro vero Josephi ulla occurrit mentio.

**Reconciled English:** There survives an ancient catalogue of saints buried in England, written in Saxon, and published in Latin by Goscelin of Saint-Bertin, a monk of Canterbury, in the days of Archbishop Anselm; and another short book concerning the relics deposited in the monastery of Glastonbury, composed in the time of Henry III, king of the English. But in neither does any mention of Joseph occur.

**Reconciler's decision** (base gemini31; A=gpt61sol, B=fable5, C=gemini31, D=opus48): Minimal edit of C, which reads the two participles distributively — "Saxonice scriptus, ac Latine ... editus" = "written in Saxon, and published in Latin by Goscelin," pairing each adverb with its own participle (scriptus/editus); this also fits the sense of an older Saxon list issued in Latin by Goscelin. C is the most literal on "Anglorum regis" ("king of the English," not "of England") and on "In neutro vero ... occurrit mentio" ("But in neither does any mention of Joseph occur"). I changed only "There is" to "There survives" to carry the extant/surviving force of "Extat."

- Baker: Not followed. Baker takes the conjoined reading ("written in the Saxon tongue, and in Latin, by Gotcelinus ... published"), renders "exaratus" wrongly as "discovered" (it means composed/drawn up), and gives "King of England" for "Anglorum regis." The divergence from Baker's grammatical construal is part of why I flag the Saxon/Latin clause as ambiguous.

`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---
