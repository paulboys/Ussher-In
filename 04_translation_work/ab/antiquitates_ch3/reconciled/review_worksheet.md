# Ch. 3 reconciled translation: review worksheet (for Justin)

**Status: UNREVIEWED.** 8 of 131 units, chosen because the reconciler flagged them, was not highly confident, rejected a major-severity judge claim, or was manually corrected. Units not listed were not examined by a human; absence from this list is not evidence they are correct.
Judge and reconciler outputs are model claims against the Latin, not a key. Full per-unit reasoning is in `translation_notes.md`.

For each: `[ ] accept final` `[ ] accept, change:` `[ ] reject: ______`

---

### R-01  ·  `seg_p0069_s0002`

**Why listed:** confidence medium

**Latin:** SUNT qui Taurinum^a Eboracensem episcopum primis hisce Christianismi temporibus martyrium pertulisse putent: Vincentii Bellovacensis eam in rem producto testimonio. Verum ex ipso Vincentio apparet, non Eboracensium in Britannia, sed Ebroicensium in Gallia, Taurinum fuisse episcopum: ut tabularum^b Ebroicensium, martyrologii^c Romani, Orderici^d Vitalis, Radulphi^e de Diceto, Antonini^f, et aliorum testimonia huc advocare necesse non sit. Quanquam etiam in Werneri^g Laerii Fasciculo Eboracensis ille episcopus appelletur; et in Hartmanni^h Schedelii chronico, inter eos qui sub Trajano floruerunt, non solum Thaurinus episcopus Eboracensis recenseatur, sed etiam Eutropius episcopus Cantu. Qui tamen non alius accipiendus videtur, quam ille Santonicæ urbis in Gallia episcopus; cujus, præter alios, in primo libro de gloria martyrum, capite quinquagesimo et sexto Gregorius Turonensis meminit.

**Reconciled English:** There are some who think that Taurinus, bishop of York, suffered martyrdom in these earliest times of Christianity, producing the testimony of Vincent of Beauvais to that effect. But from Vincent himself it is apparent that Taurinus was bishop not of York in Britain, but of Évreux in Gaul: so that it is not necessary to summon here the testimonies of the records of Évreux, the Roman "Martyrology", Ordericus Vitalis, Ralph de Diceto, Antoninus, and others. Although even in the "Fasciculus" of Werner Laerius he is called bishop of York; and in the chronicle of Hartmann Schedel, among those who flourished under Trajan, not only is Thaurinus listed as bishop of York, but also Eutropius as bishop of Canterbury. He, however, seems to be understood as none other than the bishop of the city of Saintes in Gaul; whom, among others, Gregory of Tours mentions in the first book of "On the Glory of the Martyrs", chapter 56.

**Reconciler's decision** (base gemini31; A=gemini31, B=opus48, C=gpt61sol): A is the most faithful: it preserves the manuscript spelling "Thaurinus" (Latin 'Thaurinus episcopus Eboracensis'), keeps the title "Fasciculus" rather than glossing it, renders 'Werneri Laerii' as the plain 'Werner Laerius' without B's unwarranted historical expansion to 'Rolewinck', and correctly carries every clause (martyrologii Romani, de gloria martyrum cap. 56). 'Episcopus Cantu' is read as Canterbury, consistent with the passage's pattern of British sees (York/Évreux) that are really Gallic, and parallel to how Eboracensis→York and Santonicæ→Saintes are translated rather than left in Latin.


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-02  ·  `seg_p0073_fn_007`

**Why listed:** reconciler flagged needs_human; confidence medium

**Latin:** Id. ann. 159. sec. 8. et 166. sec. 2.

**Reconciled English:** The same author, Annals, 159, section 8, and 166, section 2.

**Reconciler's decision** (base gpt61sol; A=opus48, B=gemini31, C=gpt61sol): The Latin "Id. ann. 159. sec. 8. et 166. sec. 2." is a citation; "Id."=Idem (the same author), and "ann." is a single abbreviation expanding to either Annales (a titled work) or anno (year). Given the numbered sectiones under successive year-numbers, this matches the Baronius-style citation of the Annales, so I expand "ann." once as "Annals" and keep the numbers/sections exact; I base on C but strike its unsupported "AD" (anno Domini is not in the Latin) and its invented quotation marks around Annals.


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-03  ·  `seg_p0076_s0001`

**Why listed:** confidence medium

**Latin:** “ Anno CLXVII. Eleutherus suscepit papatum, et tenuit XV. annos, et hoc ipso anno misit Lucius Britwalanorum rex [on ðẏſan ẏlcan geare ſende luciuſ rex britƿalana cing ⁊ bæd fulƿihteſ. ⁊ he him ſona ſende.] Similiter et recentiores, Platina in vita Eleutheri, et Nauclerus in chronographia^m, “ Inito pontificatu, statim epistolam accepit a Lucio rege Britanno, qua rogabatur, ut se ac suos in Christianorum numerum reciperet.” Jacobus Philippus Bergomensis, in supplemento chronicorum, libro octavo.

**Reconciled English:** “In the year 167 Eleutherus took up the papacy and held it for fifteen years, and in this very year Lucius, king of the Britwalani, sent [on ðắſan ắlcan geare ſende luciuſ rex britƟalana cing ⁊ bæd fulƟihteſ. ⁊ he him ſona ſende.] Likewise too the more recent writers — Platina in the Life of Eleutherus, and Nauclerus in his Chronography: “Upon entering the pontificate, he at once received a letter from Lucius, the British king, by which he was asked to admit him and his people into the number of the Christians.” Jacobus Philippus Bergomensis, in the Supplement of Chronicles, book eight.

**Reconciler's decision** (base opus48; A=gemini31, B=gpt61sol, C=opus48): Built on C, which alone keeps the proper name 'Britwalani' (Lat. 'Britwalanorum', distinct from 'Britanno' later), renders bare 'misit' as 'sent' without an invented object, and does not quote-mark the Latin titles (chronographia etc.). I restored the opening quotation mark the Latin prints before 'Anno CLXVII' (which C dropped) and, since that quote has no closing mark before 'Similiter', left it unclosed per the Latin; and I removed the English gloss of the Old English, since Ussher prints the Old English verbatim without translating it.


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-04  ·  `seg_p0076_s0003`

**Why listed:** confidence medium

**Latin:** Marianus Scotus, et ejus sectator Florentius Wigorniensis, ut ut in applicatione annorum Domini ad annos imperatorum a Beda, Eusebio et aliis omnibus discedat, initium tamen Eleutheri cum Eusebio in chronico ad XVI. Marci (XV. habent vulgati codices, contra fidem MSS. Mariani exemplarium :) legationem Lucii cum Beda ad initium Eleutheri, et horum utrumque ad consulatum Pollionis et Apri non male retulit. Nec temporis, quo fides Christiana a Lucio primum est suscepta, certior aliqua circumscriptio inveniri potest inter tam multas tamque discrepantes hac de re scriptorum sententias: quarum viginti quinque visum est subjicere. Assignant enim hic annum Christi CXXXVII. Burtonensium annalium interpolator.

**Reconciled English:** Marianus Scotus, and his follower Florence of Worcester, although in applying the years of the Lord to the years of the emperors he departs from Bede, Eusebius, and all others, nevertheless rightly assigned the beginning of Eleutherus, together with Eusebius in the Chronicle, to the sixteenth year of Marcus (the common printed copies have the fifteenth, against the authority of the manuscript copies of Marianus); the embassy of Lucius, together with Bede, to the beginning of Eleutherus; and both of these to the consulship of Pollio and Aper. Nor can any more certain delimitation of the time at which the Christian faith was first received by Lucius be found among so many and so divergent opinions of writers on this matter, twenty-five of which I have thought fit to append. For here they assign the year of Christ 137: the interpolator of the Annals of Burton.

**Reconciler's decision** (base gemini31; A=gemini31, B=opus48, C=gpt61sol): A is the strongest for the main period: it keeps the singular verbs (discedat, retulit) as 'he departs' / 'assigned' and renders the litotes 'non male retulit' cleanly as 'rightly assigned.' I made two minimal edits: 'contra fidem' to 'against the authority' (not 'reliability'), and the closing clause, since 'Assignant' is plural and 'interpolator' a singular nominative, so it is the opening of the 25-item list ('they assign ... 137: the interpolator of the Annals of Burton'), not a single sentence with the interpolator as subject. I added no double quotes, as the Latin has none in this unit, and kept 'Marcus' (Latin 'Marci') without expanding to 'Aurelius.'


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-05  ·  `seg_p0077_s0010`

**Why listed:** confidence medium

**Latin:** CLXIX. Henricus de Erphordia, et legum S. Edvardi interpolator.

**Reconciled English:** CLXIX. Henry of Erfurt, and the interpolator of the laws of St. Edward.

**Reconciler's decision** (base opus48; A=gpt61sol, B=opus48, C=gemini31): The Latin "Henricus de Erphordia" spells the Latin name of Erfurt (Erfordia/Erphordia, with -ph-), so "Henry of Erfurt" is the faithful rendering; A's "Herford" is a historical identification the Latin spelling does not support, and A also adds quotation marks around "Laws of St Edward" that the Latin ("legum S. Edvardi", no quotes, lowercase) does not have. C changed the Latin numeral "CLXIX" to "169", violating the rule that numerals match the Latin exactly, so B — which keeps the Roman numeral and the plain lowercase phrasing — is the correct base.


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-06  ·  `seg_p0080_fn_002`

**Why listed:** confidence medium

**Latin:** Lil. Epitom. chronic. Britan.

**Reconciled English:** Lily, Epitome of the British Chronicle.

**Reconciler's decision** (base opus48; A=opus48, B=gemini31, C=gpt61sol): The Latin marginal citation 'Lil. Epitom. chronic. Britan.' contains no quotation marks, so I reject the added quotes in B and C; A renders the abbreviations faithfully (Lil.=Lily, Epitom.=Epitome, chronic. Britan.=of the British Chronicle) without introducing punctuation the Latin lacks.

- Rejected claim on gemini31 `"Epitome of British Chronicles"`: No judge claim, but note: the Latin has no quotation marks, so adding them is unwarranted.
- Rejected claim on gpt61sol `Lilius, “Epitome of British Chronicles.”`: No judge claim, but the curly quotes are not in the Latin and 'Lilius' retains the Latin form where English 'Lily' is standard.

`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-07  ·  `seg_p0081_s0001`

**Why listed:** confidence medium; rejected major judge issue on gemini31: `who first destined the blessed crown of Britain and Christianity`

**Latin:** Totam illi assignant nostrorum plurimi: insulas quoque omnes ad Norwegiam et Daciam usque adjicere videtur legum Edvardi confessoris interpolator^z; de limitibus regni Britannici ita disserens. "Universa terra et tota, et insulæ omnes usque Norwegiam et usque Daciam, pertinent ad coronam regni ejus, et sunt de appendiciis et dignitate regis: et una est monarchia, et unum est regnum; et vocabatur quondam regnum Britanniæ, modo autem vocatur regnum Anglorum. Tales enim metas et fines, ut prædictæ sunt, constituit et imposuit coronæ regni hujus dominus Eleutherius papa sententia sua, anno scilicet sexagesimo^a septimo post passionem Christi; qui primo destinavit coronam benedictam Britanniæ et Christianitatem Deo inspirante Lucio regi Britonum." Petrus Cratepolius in Trevirensium archiepiscoporum catalogo, "ejus opera Britanniam magna ex parte fidem Christi profiteri cœpisse;"et in libello de sanctis Germaniæ, "ejus studio totam Angliam ad Christi fidem appulsam esse" scribit. Reginaldus Polus^b cardinalis in oratione ad regem Philippum et Mariam, Westmonasterii in regni comitiis habita, "receptam tum publice Christi fidem per totam insulam" fuisse dixit. Britannos enim, "non ut cæteras gentes, quæ sensim et diuturni temporis interposita mora fidem hauserunt, neque ut in horologiis usu venire solet, quæ temporibus paulatim succedentibus horarum suarum accipiunt incrementa; sed uno eodemque pene momento omnes simul religionem Christianam amplexatos esse."

**Reconciled English:** Most of our writers assign the whole island to him: the interpolator of the laws of Edward the Confessor seems to add all the islands as far as Norway and Denmark as well, discoursing thus concerning the limits of the British kingdom: "The whole and entire land, and all the islands as far as Norway and as far as Denmark, belong to the crown of his kingdom, and are of the appendages and dignity of the king: and there is one monarchy, and one kingdom; and it was formerly called the kingdom of Britain, but now it is called the kingdom of the English. For the lord Pope Eleutherius, by his sentence, established and imposed such bounds and limits, as are aforesaid, upon the crown of this kingdom, namely in the sixty-seventh year after the passion of Christ; who first destined the blessed crown of Britain and Christianity, by the inspiration of God, to Lucius, king of the Britons." Peter Cratepolius writes in his catalogue of the archbishops of Trier, that "by his effort Britain for the most part began to profess the faith of Christ;" and in his little book on the saints of Germany, that "by his zeal the whole of England was brought to the faith of Christ." Cardinal Reginald Pole, in an oration delivered to King Philip and Queen Mary at Westminster in the parliament of the kingdom, said that "the faith of Christ was then publicly received throughout the whole island." For the Britons, "not like other peoples, who imbibed the faith gradually and with the delay of a long time interposed, nor as is customary in clocks, which receive the increments of their hours as times gradually succeed one another; but in almost one and the same moment they all embraced the Christian religion together."

**Reconciler's decision** (base gemini31; A=gpt61sol, B=gemini31, C=opus48): B is the most faithful: it alone keeps the genitive in 'coronam benedictam Britanniæ' ('blessed crown of Britain'), which A drops, and it preserves every quotation boundary correctly — notably opening the final quote at 'non ut' ('not like'), with 'Britannos enim' left outside the quote as in the Latin. C mishandles that boundary (opening at 'did not') and produces a broken 'did not...embraced' construction, so I did not adopt its final sentence. Only minimal edit: 'Totam'→'the whole island' (fem. acc. agreeing with the island of the preceding context).

- Rejected claim on gemini31 `who first destined the blessed crown of Britain and Christianity`: 'destinare' core sense is 'appoint/destine/assign'; 'sent' is only a secondary, later meaning. 'Destined' is a defensible, faithful rendering and is attested in translations of this Leges Edwardi passage — not a major error.
- Rejected claim on gemini31 `who imbibed the faith gradually and with the delay of a long time interposed`: Accurate for 'sensim et diuturni temporis interposita mora...hauserunt'; somewhat literal but within scholarly register and meaning-preserving — a style-only flag, not an error to fix.
- Rejected claim on gemini31 `For the Britons, "not like other peoples...but in almost one and the same moment they all embraced the Christian religion together."`: The judge itself concedes meaning is preserved; the ellipsis faithfully mirrors the Latin acc.+inf. 'Britannos...amplexatos esse' with 'Britannos' outside the quote and resumed by 'they all embraced'. Quote boundary matches the Latin.
- Rejected claim on opus48 `over the interposed delay of a long span of time...which receive the increase of their hours by times succeeding one another little by little`: Over-literal but accurate for 'diuturni temporis interposita mora' and the clock simile; style-only, no mistranslation.

`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---

### R-08  ·  `seg_p0083_fn_002`

**Why listed:** reconciler flagged needs_human; confidence medium

**Latin:** Hist. Britann. lib. 8. cap. 4.

**Reconciled English:** British History, book 8, chapter 4.

**Reconciler's decision** (base opus48; A=opus48, B=gpt61sol, C=gemini31): The Latin "Hist. Britann." is an abbreviated work-title with no quotation marks; "Britann." most naturally expands to the adjectival "Britannica" (Historia Britannica = "British History"), so I edit the A/C text "History of the Britons" (which would answer to Britonum/Britannorum) to "British History" and keep the numerals 8 and 4. I reject B because it adds double quotation marks the Latin does not have.


`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`

---
