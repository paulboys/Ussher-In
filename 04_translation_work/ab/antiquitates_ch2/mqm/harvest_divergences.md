# Opus vs Gemini ch1 — divergence adjudication worklist

103 shared units; 67 with substantive divergence; top 25 shown (full ranked list in harvest_divergences.jsonl).

For each: does EITHER rendering carry a real error? Mark which model, dimension (Accuracy/Fluency/Terminology/Style), error type, severity (minor/major/critical), and why — or 'both fine / defensible divergence'. This is the human answer key.

---

## 1. seg_p0043_fn_003  (divergence 0.478, 4 spans)
**LATIN:** lib. de conjug. præcept. ad ﬁnem.

**OPUS:** In the book On the Precepts of Marriage, near the end.

**GEMINI:** "On Conjugal Precepts", towards the end.

**Differing spans (opus | gemini):**
- [replace] `in the book` | `"`
- [replace] `the` | `conjugal`
- [replace] `of marriage` | `"`
- [replace] `near` | `towards`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 2. seg_p0035_s0003  (divergence 0.452, 6 spans)
**LATIN:** Cæsar in sententia mansit, comminatus periculum accusatoribus Christianorum." Subdit Eusebius libro secundo historiæ ecclesiasticæ, capite tertio, Ruffino interprete.

**OPUS:** Caesar remained of the same opinion, threatening danger to the accusers of the Christians." Eusebius adds, in the second book of the Ecclesiastical History, chapter three, in Rufinus's translation:

**GEMINI:** Caesar held to his opinion, threatening danger to the accusers of Christians." Eusebius adds in "Ecclesiastical History", book 2, chapter 3, in the translation of Rufinus:

**Differing spans (opus | gemini):**
- [replace] `remained of the same` | `held to his`
- [delete] `the` | ``
- [insert] `` | `in " ecclesiastical history " , book 2 , chapter 3`
- [replace] `second book` | `translation`
- [delete] `the ecclesiastical history , chapter three , in` | ``
- [delete] `' s translation` | ``

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 3. seg_p0043_s0007  (divergence 0.442, 7 spans)
**LATIN:** Candida perpetuo reside Concordia lecto, Tamque pari semper sit Venus æqua jugo.

**OPUS:** Fair Concord, abide forever upon their couch, and may Venus ever be kind to a yoke so evenly matched.

**GEMINI:** May fair Concord reside perpetually in their bed, and may Venus always be favorable to so equal a yoke.

**Differing spans (opus | gemini):**
- [insert] `` | `may`
- [replace] `, abide forever upon` | `reside perpetually in`
- [replace] `couch` | `bed`
- [replace] `ever` | `always`
- [replace] `kind` | `favorable`
- [insert] `` | `so equal`
- [delete] `so evenly matched` | ``

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 4. seg_p0035_fn_004  (divergence 0.422, 7 spans)
**LATIN:** Interpolator epistolæ Ignatii ad Philadelph. ed. Coteler. tom. 2. pag. 77.

**OPUS:** The interpolator of Ignatius's Epistle to the Philadelphians, in Cotelier's edition, volume 2, page 77.

**GEMINI:** Interpolator of the epistle of Ignatius to the Philadelphians, ed. Cotelier, vol. 2, p. 77.

**Differing spans (opus | gemini):**
- [delete] `the` | ``
- [insert] `` | `the epistle of`
- [delete] `' s epistle` | ``
- [replace] `in` | `ed .`
- [delete] `' s edition` | ``
- [replace] `volume` | `vol .`
- [replace] `page` | `p .`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 5. seg_p0043_s0001  (divergence 0.409, 4 spans)
**LATIN:** Quale decus formæ? Romanam credere matres Italides possunt, Atthides esse suam.

**OPUS:** What grace of beauty is hers? Italian mothers could believe her Roman, Attic mothers that she is one of their own.

**GEMINI:** What grace of form! Italian mothers might believe her Roman, and the women of Attica their own.

**Differing spans (opus | gemini):**
- [replace] `beauty is hers ?` | `form !`
- [replace] `could` | `might`
- [replace] `attic mothers that she is one` | `and the women`
- [insert] `` | `attica`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 6. seg_p0043_s0004  (divergence 0.373, 6 spans)
**LATIN:** Atque iterum de nuptiis Pudentis et Claudiæ: Claudia, Rufe, meo nubit peregrina Pudenti; Macte esto tædis, o Hymenæe, tuis.

**OPUS:** And again, concerning the marriage of Pudens and Claudia: "Claudia, a foreigner, Rufus, weds my Pudens; blessing be upon your torches, O Hymen."

**GEMINI:** And again concerning the marriage of Pudens and Claudia: 'The foreigner Claudia, Rufus, is marrying my Pudens; be blessed, O Hymenaeus, with your marriage torches.'

**Differing spans (opus | gemini):**
- [replace] `"` | `' the foreigner`
- [delete] `, a foreigner` | ``
- [replace] `weds` | `is marrying`
- [delete] `blessing` | ``
- [replace] `upon your torches` | `blessed`
- [replace] `hymen` | `hymenaeus , with your marriage torches`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 7. seg_p0034_s0002  (divergence 0.349, 52 spans)
**LATIN:** Et quidem a primo exortu Evangelii suscepisse Britanglaciali frigore rigenti insulæ, et velut longiore terrarum secessu soli visibili non proximæ verus ille non de ﬁrmamento solum temporali, sed de summa etiam cœlorum arce tempora cuncta excedente, universo orbi præfulgidum sui coruscum ostendens tempore, ut scimus, summo Tiberii Cæsaris (quo absque ullo impedimento ejus propagabatur religio comminata, senatu nolente, a principe morte delatoribus militum ejusdem) radios suos primum indulget, id est, sua præcepta Christus. Quæ licet ab incolis tepide suscepta sunt; apud quosdam tamen integre, et alios minus, usque ad persecutionem Diocletiani permansere." Hæc Gildas; ubi quod de tempore summo Tiberii dicit, ex Eusebii chronico exponendum est: in quo ad annum vel ultimum, vel penultimum Tiberii annotatum est, "Pilato de Christianorum dogmate ad Tiberium referente, Tiberius retulit ad senatum, ut inter cætera sacra reciperetur. Verum quum ex consulto patrum, Christianos eliminari urbe placuisset; Tiberius per edictum accusatoribus Christianorum comminatus est mortem.

**OPUS:** And indeed, that [Britain] received the Gospel from its very first rising — that to this island stiff with glacial cold and, as though lying in some remoter recess of the lands and not near to the visible sun, that true Sun, shining not from the temporal firmament alone but from the highest citadel of the heavens that surpasses all times, displaying to the whole world the radiant gleam of himself, first granted his rays in time, as we know, at the close of Tiberius Caesar's reign (when his religion was being propagated without any hindrance — the senate unwilling, but the emperor threatening death against the informers who denounced its adherents) — that is, Christ granted his precepts. And although these were received tepidly by the inhabitants, yet among some entirely and among others less so, they remained until the persecution of Diocletian.” So Gildas; and what he here says about the close of Tiberius's reign must be explained from Eusebius's chronicle, in which, at either the last or the next-to-last year of Tiberius, it is noted: “When Pilate had reported to Tiberius concerning the doctrine of the Christians, Tiberius referred the matter to the senate, that it might be received among the other sacred rites. But when, by the deliberation of the fathers, it had been resolved that the Christians be expelled from the city, Tiberius by edict threatened death to the accusers of the Christians.

**GEMINI:** And indeed, that the Britons received the faith from the first rise of the Gospel... 'to this island, stiff with icy cold, and as if by a wider retreat of lands not near the visible sun, that true sun—not merely from the temporal firmament, but also from the highest citadel of the heavens, surpassing all times, showing his brilliant radiance to the entire world—first grants his rays, that is, his precepts, in the latter time, as we know, of Tiberius Caesar (during which his religion was propagated without any hindrance, death having been threatened by the emperor, against the will of the senate, to the informers against his soldiers), namely, Christ. Which precepts, although they were received lukewarmly by the inhabitants, nevertheless remained entirely with some, and less so with others, right up to the persecution of Diocletian.' These are the words of Gildas; where what he says about the latter time of Tiberius must be explained from the chronicle of Eusebius, in which, at either the last or penultimate year of Tiberius, it is noted: 'When Pilate reported to Tiberius concerning the doctrine of the Christians, Tiberius referred it to the senate, so that it might be received among the other sacred rites. But when, by a decree of the fathers, it had been decided that the Christians should be expelled from the city, Tiberius by an edict threatened death to the accusers of the Christians.'

**Differing spans (opus | gemini):**
- [replace] `[ britain ]` | `the britons`
- [insert] `` | `faith from the first rise of the`
- [replace] `from its very first rising — that` | `. . . '`
- [replace] `glacial` | `icy`
- [replace] `though lying in some remoter recess` | `if by a wider retreat`
- [delete] `the` | ``
- [delete] `and` | ``
- [delete] `to` | ``

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 8. seg_p0032_fn_002  (divergence 0.333, 2 spans)
**LATIN:** Apud Hieronymum ad Ctesiphontem advers. Pelag.

**OPUS:** In Jerome, Letter to Ctesiphon, Against the Pelagians.

**GEMINI:** In Jerome, "To Ctesiphon Against Pelagius".

**Differing spans (opus | gemini):**
- [replace] `letter` | `"`
- [replace] `the pelagians` | `pelagius "`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 9. seg_p0034_fn_005  (divergence 0.333, 4 spans)
**LATIN:** in expositione Psal. 96. op. tom. 4. pag. 1043.

**OPUS:** In his exposition of Psalm 96, Works, volume 4, page 1043.

**GEMINI:** In the exposition of Ps. 96, works, vol. 4, p. 1043.

**Differing spans (opus | gemini):**
- [replace] `his` | `the`
- [replace] `psalm` | `ps .`
- [replace] `volume` | `vol .`
- [replace] `page` | `p .`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 10. seg_p0035_fn_001  (divergence 0.333, 2 spans)
**LATIN:** Tertul. apol. cap. 5. op. pag. 6.

**OPUS:** Tertullian, Apology, chapter 5; Works, page 6.

**GEMINI:** Tertullian, "Apologeticus", chapter 5, works, p. 6.

**Differing spans (opus | gemini):**
- [replace] `apology` | `" apologeticus "`
- [replace] `page` | `p .`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 11. seg_p0039_s0001  (divergence 0.333, 11 spans)
**LATIN:** Simonem Zelotem evangelii doctrinam “ ad occidentalem oceanum, Britannicasque insulas” pertulisse, author est Nicephorus Callisti. Eundem “ in Britannia crucifixum, occisum et sepultum esse,” tradit in synopsi Dorotheus: astipulantibus etiam Græcorum menologiis.

**OPUS:** It is on the authority of Nicephorus Callistus that Simon the Zealot carried the teaching of the Gospel “to the western ocean and the British Isles”; and Dorotheus, in his synopsis, records that the same man “was crucified, slain, and buried in Britain,” the Greek menologies likewise concurring.

**GEMINI:** Nicephorus Callisti is the authority who states that Simon the Zealot brought the doctrine of the gospel "to the western ocean and the British islands." Dorotheus records in his synopsis that the same man "was crucified, slain, and buried in Britain," with the menologies of the Greeks also agreeing.

**Differing spans (opus | gemini):**
- [replace] `it` | `nicephorus callisti`
- [delete] `on` | ``
- [replace] `of nicephorus callistus` | `who states`
- [replace] `carried` | `brought`
- [replace] `teaching` | `doctrine`
- [replace] `isles ” ; and` | `islands . "`
- [replace] `,` | `records`
- [delete] `, records` | ``

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 12. seg_p0038_s0001  (divergence 0.314, 11 spans)
**LATIN:** Tandem vero prædicatione sua innumeris gentibus illustratis, Torquatus Acci, Tisephon Vergi, Secundus Abulæ, Indalecius Ursi, Cæcilius Eliberri, Esicius Carsecæ, Eufrasius Eliturgi, scilicet Idibus Maii quieverunt.”

**OPUS:** But at last, when countless peoples had been enlightened by their preaching, Torquatus of Acci, Tisephon of Vergium, Secundus of Abula, Indaletius of Urci, Caecilius of Eliberri, Esicius of Carseca, and Eufrasius of Eliturgi rested, namely on the Ides of May.”

**GEMINI:** But at length, having enlightened countless peoples by their preaching, Torquatus rested at Acci, Tisephon at Vergi, Secundus at Abula, Indalecius at Ursi, Caecilius at Eliberri, Esicius at Carseca, and Eufrasius at Eliturgi, namely on the Ides of May."

**Differing spans (opus | gemini):**
- [replace] `last` | `length`
- [replace] `when` | `having enlightened`
- [delete] `had been enlightened` | ``
- [replace] `of` | `rested at`
- [replace] `of vergium` | `at vergi`
- [replace] `of` | `at`
- [replace] `indaletius of urci` | `indalecius at ursi`
- [replace] `of` | `at`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 13. seg_p0043_s0008  (divergence 0.313, 9 spans)
**LATIN:** Diligat ipsa senem quondam: sed et illa marito Tunc quoque cum fuerit, non videatur anus.

**OPUS:** May she love him one day when he is old; but may she too, even when she shall have grown old to her husband, then likewise not seem an old woman.

**GEMINI:** May she herself love him when he is an old man: but may she also, even when she is old, not seem an old woman to her husband.

**Differing spans (opus | gemini):**
- [insert] `` | `herself`
- [delete] `one day` | ``
- [insert] `` | `an`
- [replace] `;` | `man :`
- [replace] `too` | `also`
- [replace] `shall have grown` | `is`
- [delete] `to her husband` | ``
- [delete] `then likewise` | ``

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 14. seg_p0043_s0009  (divergence 0.313, 37 spans)
**LATIN:** Quod epigramma cum ad Rufum de Pudente scriptum fuerit: Thomas Dempsterus, homo multæ lectionis, sed nullius plane judicii, ipsi Pudenti nomen etiam Rufi apposuit, ut inde fortasse disceremus, quare uxor illius “Claudia Romano cognomento assumpto Ruﬁna dicta” fuerit: pari nempe acumine, quo eandem Claudiam “inter matronas laude continentiæ clarissimas numerare Plutarchum” idem asserit: cum is Κλαυδίας τῆς παλαιᾶς Claudiæ illius priscæ, Vestalis utique illius nominatissimæ, Quæ contra satis Albulam tumentem Duxit virgineo ratem capillo: Non hujus, quæ eodem cum illo vixit seculo, mentionem faciat. Et quo Pudentem maritum, centurionem aut primipilarem in Britannia vel Germania militantem, exulem in Scotiam, ob Christianæ pietatis professionem, extra Romani imperii fines, relegatum fuisse colligit, ex illo Martialis carmine : Cernere Parrhasios dum te juvat, Aule, triones Cominus et Scythici sidera ferre poli.

**OPUS:** Although this epigram was written to Rufus about Pudens, Thomas Dempster — a man of much reading but plainly of no judgement — even assigned the name Rufus to Pudens himself, so that from this we might perhaps learn why his wife "Claudia, having taken on the Roman cognomen, was called Rufina": with that same acumen, indeed, by which he likewise asserts that "Plutarch numbers this same Claudia among the matrons most renowned for the praise of continence" — although Plutarch makes mention of Κλαυδίας τῆς παλαιᾶς [that ancient Claudia], that most celebrated Vestal, of course, "Who, against the swelling Albula, well enough / Drew the vessel with her maiden's hair," and not of this Claudia, who lived in the same age as Pudens. And [it is with the like acumen] that he gathers, from that poem of Martial, that the husband Pudens, a centurion or primipilus serving in Britain or Germany, was banished as an exile into Scotland, beyond the bounds of the Roman empire, on account of his profession of Christian piety: "While it delights you, Aulus, to behold the Parrhasian / oxen at close range, and to bear the stars of the Scythian pole."

**GEMINI:** Since this epigram was written to Rufus concerning Pudens: Thomas Dempster, a man of much reading but clearly of no judgment, applied the name of Rufus to Pudens himself, so that from this we might perhaps learn why his wife 'was called Claudia Rufina, having assumed a Roman surname': with the same acumen, to be sure, by which he asserts that Plutarch numbers this same Claudia 'among the matrons most famous for the praise of continence': when he (Plutarch) makes mention of Κλαυδίας τῆς παλαιᾶς [that ancient Claudia], that most renowned Vestal Virgin, Who drew the ship against the swelling currents of the Albula with her maiden hair: not of this one, who lived in the same century as him. And by which he infers that her husband Pudens, a centurion or chief centurion serving in Britain or Germany, was banished as an exile to Scotland, beyond the borders of the Roman empire, on account of his profession of Christian piety, from that poem of Martial: While it pleases you, Aulus, to see the Parrhasian bears close at hand, and to endure the stars of the Scythian sky.

**Differing spans (opus | gemini):**
- [replace] `although` | `since`
- [replace] `about` | `concerning`
- [replace] `plainly` | `clearly`
- [replace] `judgement — even assigned` | `judgment , applied`
- [insert] `` | `of`
- [replace] `"` | `' was called`
- [insert] `` | `rufina`
- [replace] `taken on the` | `assumed a`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 15. seg_p0038_fn_006  (divergence 0.304, 4 spans)
**LATIN:** Petro, sc. et Paulo, ut habet Gregorius VII. lib. 1. Registr. epist. 64.

**OPUS:** By Peter, that is, and Paul, as Gregory VII has it in his Register, book 1, letter 64.

**GEMINI:** Namely, Peter and Paul, as Gregory VII has it, *Register*, book 1, epistle 64.

**Differing spans (opus | gemini):**
- [replace] `by` | `namely ,`
- [delete] `, that is ,` | ``
- [replace] `in his` | `, *`
- [replace] `letter` | `epistle`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 16. seg_p0035_s0002  (divergence 0.299, 11 spans)
**LATIN:** Verba Tertulliani hæc sunt; "Tiberius, cujus tempore nomen Christianum in sæculum introivit, annunciatum sibi ex Syria Palæstina, quod illic veritatem illius divinitatis revelaverat, detulit ad senatum cum prærogativa suffragii sui. Senatus, quia non in se probaverat, respuit.

**OPUS:** Tertullian's words are these: "Tiberius, in whose time the Christian name entered the world, when it had been reported to him from Syria Palaestina that there the truth of that divinity had been revealed, brought the matter before the senate with the endorsement of his own vote. The senate, because it had not itself approved it, rejected it.

**GEMINI:** The words of Tertullian are these: "Tiberius, in whose time the Christian name entered the world, having received a report from Syria Palestina of the events that had revealed the truth of his divinity there, brought the matter before the senate with the prerogative of his own vote. The senate rejected it, because it had not approved it for itself.

**Differing spans (opus | gemini):**
- [insert] `` | `the words of`
- [delete] `' s words` | ``
- [replace] `when it had been reported to him` | `having received a report`
- [replace] `palaestina` | `palestina of the events`
- [replace] `there` | `had revealed`
- [replace] `that` | `his`
- [replace] `had been revealed` | `there`
- [replace] `endorsement` | `prerogative`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 17. seg_p0039_fn_002  (divergence 0.296, 8 spans)
**LATIN:** Menolog. tom. 2. Antiqu. lect. Henr. Canisii. Antholog. Græc. edit. Rom. ann. 1598. pag. 406. et Menæis edit. Venet. ann. 1588.

**OPUS:** Menology, in volume 2 of the Antiquae Lectiones of Henricus Canisius; the Greek Anthology, Roman edition of 1598, page 406; and in the Menaea, Venice edition of 1588.

**GEMINI:** Menologion, volume 2 of the "Antiquae Lectiones" of Henricus Canisius. Greek Anthology, Roman edition, year 1598, page 406, and the Menaia, Venetian edition, year 1588.

**Differing spans (opus | gemini):**
- [replace] `menology` | `menologion`
- [delete] `in` | ``
- [replace] `; the` | `.`
- [replace] `of` | `, year`
- [delete] `in` | ``
- [replace] `menaea` | `menaia`
- [replace] `venice` | `venetian`
- [replace] `of` | `, year`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 18. seg_p0043_s0006  (divergence 0.292, 7 spans)
**LATIN:** Nec melius teneris junguntur vitibus ulmi, Nec plus lotos aquas, littora myrtus amat.

**OPUS:** No better are elms joined to the tender vines; the lotus loves the waters no more, nor the myrtle the shores.

**GEMINI:** Nor are elms better joined to tender vines, nor does the lotus love the waters more, or the myrtle the shores.

**Differing spans (opus | gemini):**
- [replace] `no better` | `nor`
- [insert] `` | `better`
- [delete] `the` | ``
- [replace] `;` | `, nor does`
- [replace] `loves` | `love`
- [delete] `no` | ``
- [replace] `nor` | `or`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 19. seg_p0044_s0001  (divergence 0.29, 56 spans)
**LATIN:** Ubi argutissimus criticus Scotici vocabulum, pro Scythici, reponendum esse conjicit: oblitus, apud Claudianum, Apollinarem Sidonium ac veteres illos, primam Scotici nominis syllabam semper productam legi; et in antiquis manuscriptis Scottos geminata litera passim exarari consuevisse. Neque sui dissimilis est, quum addit, Personium “probare in conversione Anglicana Claudiam non potuisse esse Anglam,” quasi quisquam eam Dempsteri insaniret insaniam, ut Claudiæ temporibus Angliam quæreret in Britannia: aut id argumentatione sua conficere non conaretur Personius, B. Claudiam cujus Paulus meminit, non fuisse Britannam illam, cujus formæ decus Trajano imperante Martialis laudaverit; et consequenter, absque ullo fundamento vel Scotam constitui vel Anglam. Quanquam argumentum illud, quo potissimum ille nititur, a temporis ratione deductum, non multum urgeat. Neque enim si in undecimo quem citavimus epigrammatum libello occurrrunt aliqua sub tertio vel Nervæ vel Trajani consulatu conscripta carmina; sequetur, et reliqua omnia eodem tempore fuisse composita. Et licet sub Trajano mortem poeta obierit: senem tamen decessisse cogitandum est, et prius familiariter usum esse Silio Italico, secundi belli Punici scriptore: quo consulatum gerente, Neronem interiisse, et alii authores confirmant, et ipse Martialis significat illis de Silio versiculis : Postquam bis senis ingentem fascibus annum Rexerat, asserto qui sacer orbe fuit : Emeritos Musis et Phœbo tradidit annos, Proque suo celebrat nunc Helicona foro.

**OPUS:** Here the most ingenious critic conjectures that the word "Scotici" should be substituted for "Scythici" — forgetting that in Claudian, Apollinaris Sidonius, and those ancient writers the first syllable of the name "Scoti" is always read long, and that in old manuscripts "Scotti" was regularly written throughout with a doubled letter. And he is quite in character when he adds that Persons "proves, in his "Conversion of England," that Claudia could not have been an Englishwoman" — as though anyone would rave with Dempster's madness and search for England in Britain in Claudia's day, or as though Persons were not trying to establish by his argument that the blessed Claudia whom Paul mentions was not that British woman whose beauty Martial praised under the emperor Trajan, and was consequently set up, without any foundation, as either a Scotswoman or an Englishwoman. And yet that argument on which he chiefly relies, drawn from chronological reckoning, carries little weight. For even if, in the eleventh book of epigrams which I cited, there occur certain poems composed under the third consulship of either Nerva or Trajan, it does not follow that all the rest were composed at the same time. And although the poet died under Trajan, it must be supposed that he died an old man, and that he had earlier been on familiar terms with Silius Italicus, the writer on the Second Punic War — during whose consulship Nero perished, as both other authorities confirm and Martial himself indicates in those verses about Silius: "After he had governed the mighty year with its twice-six fasces — he who was hallowed when the world had been set free — he gave his retirement years to the Muses and to Phoebus, and now frequents Helicon in place of his own forum."

**GEMINI:** Here the most astute critic conjectures that the word Scoticus should be substituted for Scythicus, forgetting that in Claudian, Apollinaris Sidonius, and those ancients, the first syllable of the Scottish name is always read as long, and that in ancient manuscripts Scotti was everywhere customarily written with a double letter. Nor is he unlike himself when he adds that Persons "proves in The English Conversion that Claudia could not have been English," as if anyone would share that madness of Dempster, to seek England in Britain in the time of Claudia; or as if Persons did not attempt to establish by his argument that the blessed Claudia whom Paul mentions was not that British woman whose beauty Martial praised during the reign of Trajan, and consequently, that she is established as either Scottish or English without any foundation. Although that argument on which he chiefly relies, drawn from chronology, is not very pressing. For even if in the eleventh book of epigrams which I cited there occur some poems written under the third consulship of either Nerva or Trajan, it will not follow that all the rest were composed at the same time. And although the poet died under Trajan, it must be considered that he died an old man, and had previously been on familiar terms with Silius Italicus, the author of the Second Punic War: during whose consulship Nero perished, as other authors confirm, and as Martial himself indicates in those verses concerning Silius: After he had ruled the great year with twelve fasces, which was sacred because the world was freed, he handed over his retired years to the Muses and Phoebus, and now celebrates Helicon instead of his forum.

**Differing spans (opus | gemini):**
- [replace] `ingenious` | `astute`
- [replace] `" scotici "` | `scoticus`
- [replace] `" scythici " —` | `scythicus ,`
- [replace] `ancient writers` | `ancients ,`
- [insert] `` | `scottish`
- [delete] `" scoti "` | ``
- [insert] `` | `as`
- [replace] `old` | `ancient`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 20. seg_p0033_s0001  (divergence 0.286, 5 spans)
**LATIN:** Piscium ritu ac locustarum, et velut muscæ et culices conterebantur; absque notitia enim sui Creatoris, omnis homo pecus est. Nunc vero passionem Christi, et resurrectionem ejus, cunctarum gentium et voces et literæ sonant.”

**OPUS:** They were being crushed in the manner of fish and locusts, and like flies and gnats; for without knowledge of his Creator, every man is a beast. But now the passion of Christ and his resurrection resound in the voices and writings of all peoples.”

**GEMINI:** They were crushed like fishes and locusts, and like flies and gnats; for without the knowledge of his Creator, every man is a beast. But now the voices and writings of all peoples proclaim the passion of Christ and his resurrection."

**Differing spans (opus | gemini):**
- [delete] `being` | ``
- [replace] `in the manner of fish` | `like fishes`
- [insert] `` | `the`
- [insert] `` | `voices and writings of all peoples proclaim the`
- [delete] `resound in the voices and writings of all peoples` | ``

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 21. seg_p0039_s0002  (divergence 0.28, 12 spans)
**LATIN:** In quibus ad Maii diem decimum de Simone ita scriptum legimus. Ὕστερον δὲ ἐν Βρετανίᾳ γενόμενος, καὶ πολλοὺς τῷ λόγῳ τοῦ εὐαγγελίου φωτίσας, ὑπὸ τῶν ἀπίστων σταυρωθεὶς καὶ τεθεὶς θάπτεται ἐκεῖ. Postremo in Britanniam profectus, cum multos evangelii verbo illustrasset, ab infidelibus crucifixus, illic sepultus est.” In martyrologio tamen et breviario Romano, ut et in Bedæ, Usuardi, atque Adonis martyrologiis, ad Octobris diem octavum et vigesimum in Perside martyrium subiisse legitur.

**OPUS:** In them, under the tenth day of May, the following is written concerning Simon: Ὕστερον δὲ ἐν Βρετανίᾳ γενόμενος, καὶ πολλοὺς τῷ λόγῳ τοῦ εὐαγγελίου φωτίσας, ὑπὸ τῶν ἀπίστων σταυρωθεὶς καὶ τεθεὶς θάπτεται ἐκεῖ [Afterward, having come into Britain and enlightened many by the word of the Gospel, he was crucified by the unbelievers and, being laid in the tomb, is buried there]. Yet in the Roman Martyrology and Breviary, as also in the martyrologies of Bede, Usuard, and Ado, he is recorded under the twenty-eighth day of October to have undergone martyrdom in Persia.

**GEMINI:** In these I read the following written concerning Simon on the tenth day of May: "Ὕστερον δὲ ἐν Βρετανίᾳ γενόμενος, καὶ πολλοὺς τῷ λόγῳ τοῦ εὐαγγελίου φωτίσας, ὑπὸ τῶν ἀπίστων σταυρωθεὶς καὶ τεθεὶς θάπτεται ἐκεῖ [Finally, having gone to Britain, when he had enlightened many with the word of the gospel, he was crucified by unbelievers and buried there]." However, in the Roman martyrology and breviary, as well as in the martyrologies of Bede, Usuard, and Ado, he is recorded to have suffered martyrdom in Persia on the twenty-eighth day of October.

**Differing spans (opus | gemini):**
- [replace] `them , under` | `these i read the following written concerning simon on`
- [delete] `, the following is written concerning simon` | ``
- [replace] `afterward` | `finally`
- [replace] `come into` | `gone to`
- [replace] `and` | `, when he had`
- [replace] `by` | `with`
- [delete] `the` | ``
- [delete] `, being laid in the tomb , is` | ``

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 22. seg_p0043_s0002  (divergence 0.278, 7 spans)
**LATIN:** Dii bene, quod sancto peperit fœcunda marito Quot sperat generos, quotque puella nurus.

**OPUS:** Thank the gods that, fruitful, she has borne to her devoted husband as many sons-in-law, and as many daughters-in-law, as the girl could hope for.

**GEMINI:** The gods be thanked, that she has fruitfully borne to her revered husband as many sons-in-law and daughters-in-law as the young woman hopes for.

**Differing spans (opus | gemini):**
- [delete] `thank` | ``
- [insert] `` | `be thanked ,`
- [delete] `, fruitful ,` | ``
- [insert] `` | `fruitfully`
- [replace] `devoted` | `revered`
- [delete] `as many` | ``
- [replace] `girl could hope` | `young woman hopes`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 23. seg_p0036_s0003  (divergence 0.275, 28 spans)
**LATIN:** Unde inter gentes apostolorum ministerio ad fidem conversas, Britannos quoque connumerat Theodoretus libro nono Ἑλλήνων παθημάτων θεραπευτικῆς. Οἱ δὲ ἡμέτεροι ἁλιεῖς, inquit, καὶ οἱ τελώναι, καὶ ὁ σκυτοτόμος ἅπασιν ἀνθρώποις τοὺς εὐαγγελικοὺς προσενηνόχασι νόμους· καὶ οὐ μονον ῾Ρωμαίους καὶ ὑπὸ τούτοις τελοῦντας, ἀλλὰ καὶ τὰ Σκυθικὰ καὶ τὰ Σαυροματικὰ ἔθνη, καὶ Ἰνδοὺς καὶ Αἰθίοπας, καὶ Πέρσας καὶ Σῆρας, καὶ Ὑρκανοὺς, καὶ Βακτριανοὺς, καὶ Βρεττανοὺς, καὶ Κίμβρους, καὶ Γερμανοὺς, καὶ ἁπαξαπλῶς πᾶν ἔθνος καὶ γένος ἀνθρώπων, δέξασθαι τοῦ σταυρωθέντος τοὺς νόμους ἀνέπεισαν. Nostri illi piscatores ac publicani, sutorque ille noster, cunctis nationibus legem evangelicam detulerunt. Neque solum Romanos, quique sub Romano vivunt imperio, sed Scythas quoque ac Sauromatas, Indos præterea, Æthiopas, Persas, Seras, Hyrcanos, Bʀɪᴛᴀɴɴᴏs, Cimmerios et Germanos, utque semel dicatur, omne hominum genus, nationesque omnes induxerunt crucifixi leges accipere.” Sed quisnam ex illo apostolorum choro ad Britannicas nostras insulas accesserit; non eadem est omnium authorum sententia.

**OPUS:** Hence Theodoret too, in the ninth book of the Ἑλλήνων παθημάτων θεραπευτικῆς ["The Cure of the Greek Maladies"], numbers the Britons among the peoples converted to the faith by the ministry of the apostles: Οἱ δὲ ἡμέτεροι ἁλιεῖς, καὶ οἱ τελώναι, καὶ ὁ σκυτοτόμος ἅπασιν ἀνθρώποις τοὺς εὐαγγελικοὺς προσενηνόχασι νόμους· καὶ οὐ μόνον Ῥωμαίους καὶ ὑπὸ τούτοις τελοῦντας, ἀλλὰ καὶ τὰ Σκυθικὰ καὶ τὰ Σαυροματικὰ ἔθνη, καὶ Ἰνδοὺς καὶ Αἰθίοπας, καὶ Πέρσας καὶ Σῆρας, καὶ Ὑρκανοὺς, καὶ Βακτριανοὺς, καὶ Βρεττανοὺς, καὶ Κίμβρους, καὶ Γερμανοὺς, καὶ ἁπαξαπλῶς πᾶν ἔθνος καὶ γένος ἀνθρώπων, δέξασθαι τοῦ σταυρωθέντος τοὺς νόμους ἀνέπεισαν [Our own fishermen and tax-collectors, he says, and that cobbler of ours, have brought the teachings of the Gospel to all men; and they have persuaded not only the Romans and those who live under their rule, but also the Scythian and Sarmatian peoples, the Indians and Ethiopians, the Persians and Seres, the Hyrcanians and Bactrians, the Britons and the Cimbri and the Germans, and, to say it once for all, every nation and race of men, to accept the teachings of the Crucified One]. But as to which member of that company of apostles came to our British isles, the authors are not all of one opinion.

**GEMINI:** Hence, among the peoples converted to the faith by the ministry of the apostles, Theodoret also counts the Britons in the ninth book of "*On the Cure of Greek Maladies*". Οἱ δὲ ἡμέτεροι ἁλιεῖς, inquit, καὶ οἱ τελώναι, καὶ ὁ σκυτοτόμος ἅπασιν ἀνθρώποις τοὺς εὐαγγελικοὺς προσενηνόχασι νόμους· καὶ οὐ μονον ῾Ρωμαίους καὶ ὑπὸ τούτοις τελοῦντας, ἀλλὰ καὶ τὰ Σκυθικὰ καὶ τὰ Σαυροματικὰ ἔθνη, καὶ Ἰνδοὺς καὶ Αἰθίοπας, καὶ Πέρσας καὶ Σῆρας, καὶ Ὑρκανοὺς, καὶ Βακτριανοὺς, καὶ Βρεττανοὺς, καὶ Κίμβρους, καὶ Γερμανοὺς, καὶ ἁπαξαπλῶς πᾶν ἔθνος καὶ γένος ἀνθρώπων, δέξασθαι τοῦ σταυρωθέντος τοὺς νόμους ἀνέπεισαν [But our fishermen and publicans, and the cobbler, have brought the evangelical teachings to all men; and they have persuaded not only the Romans and those subject to them, but also the Scythian and Sauromatian peoples, and the Indians and Ethiopians, and Persians and Seres, and Hyrcanians, and Bactrians, and Britons, and Cimbrians, and Germans, and in a word every nation and race of men, to receive the teachings of the crucified one]. But exactly who from that choir of apostles approached our British isles, authors do not all share the same opinion.

**Differing spans (opus | gemini):**
- [delete] `theodoret too` | ``
- [delete] `in the ninth book of the ἑλλήνων παθημάτων θεραπευτικῆς [ " the cure of the greek maladies " ] , numbers the britons` | ``
- [replace] `:` | `, theodoret also counts the britons in the ninth book of " * on the cure of greek maladies * " .`
- [insert] `` | `, inquit`
- [replace] `μόνον ῥωμαίους` | `μονον ῾ ρωμαίους`
- [insert] `` | `but`
- [delete] `own` | ``
- [replace] `tax - collectors , he says` | `publicans`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 24. seg_p0035_fn_002  (divergence 0.273, 2 spans)
**LATIN:** Psal. 94. ver. 4. Rom. cap. 10. ver. 19.

**OPUS:** Psalm 94:4; Romans 10:19.

**GEMINI:** Ps. 94:4; Rom. 10:19.

**Differing spans (opus | gemini):**
- [replace] `psalm` | `ps .`
- [replace] `romans` | `rom .`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---

## 25. seg_p0037_s0001  (divergence 0.256, 28 spans)
**LATIN:** Verum Jacobum ab Herode occisum, priusquam apostoli divisi essent in “diversa cosmi climata” (ut cum Turpino loquitur Vincentius) ostendunt alii: et quos ipse Vincentius secutus est authores. Turpinus in vita Caroli Magni, et Calixtus II. in libro de miraculis S. Jacobi apostoli, et translatione corporis ejus (si tamen idem utriusque operis author non fuerit) non in Hibernia, sed in Galæcia ista facta referunt. “ Novem discipulos in Galæcia,” ait in præfatione sua Calixtus, “ dum adhuc viveret, apostolus elegisse dicitur: quorum septem, aliis duobus in Galæcia prædicandi causa remanentibus, cum eo Hierosolymis perrexerunt, ejusque corpus post passionem per mare ad Galæciam deportaverunt. De quibus beatus Hieronymus in suo martyrologio sic dixit, ac beato Chromatio scripsit : quod sepulto in Galæcia beati Jacobi corpore, ab apostolis Petro et Paulo infulis episcopalibus apud Romam ordinantur, et ad prædicandum Dei verbum ad Hispanias, adhuc gentili errore implicatas, diriguntur.

**OPUS:** But others show that James was killed by Herod before the apostles were divided into "the various regions of the world" (as Vincent puts it, following Turpin) — namely, the very authors whom Vincent himself followed. Turpin, in the Life of Charlemagne, and Calixtus II, in the book on the miracles of St. James the apostle and the translation of his body (if indeed one and the same person was not the author of both works), report that these things took place not in Ireland but in Galicia. "The apostle," says Calixtus in his preface, "is said to have chosen nine disciples in Galicia while he was still living: seven of whom, the other two remaining in Galicia to preach, went with him to Jerusalem, and after his passion carried his body by sea to Galicia. Of these the blessed Jerome spoke thus in his martyrology, and wrote to the blessed Chromatius: that, once the body of blessed James had been buried in Galicia, they were ordained at Rome by the apostles Peter and Paul with episcopal mitres, and were sent to preach the word of God to the Spains, still entangled in pagan error."

**GEMINI:** But others, and the authors whom Vincent himself followed, show that James was killed by Herod before the apostles were divided into 'different regions of the world' (as Vincent says, along with Turpin). Turpin in his *"Life of Charlemagne"*, and Callixtus II in his book *"On the Miracles of the Apostle St. James, and the Translation of His Body"* (if indeed the same man was not the author of both works), relate that these things were done not in Ireland, but in Galicia. 'The apostle is said to have chosen nine disciples in Galicia,' says Callixtus in his preface, 'while he was still living: seven of whom, while the other two remained in Galicia to preach, proceeded with him to Jerusalem, and after his passion transported his body by sea to Galicia. Concerning whom the blessed Jerome spoke thus in his *"Martyrology"*, and wrote to the blessed Chromatius: that after the body of the blessed James was buried in Galicia, they were ordained with episcopal insignia at Rome by the apostles Peter and Paul, and directed to preach the word of God to the Spains, which were still entangled in pagan error.'

**Differing spans (opus | gemini):**
- [insert] `` | `, and the authors whom vincent himself followed ,`
- [replace] `" the various` | `' different`
- [replace] `puts it` | `says`
- [replace] `following` | `along with`
- [delete] `— namely , the very authors whom vincent himself followed` | ``
- [replace] `the` | `his * "`
- [replace] `calixtus` | `callixtus`
- [replace] `the` | `his`

**Adjudication:** which model (if either) errs | dimension | type | severity | why:
> 

---
