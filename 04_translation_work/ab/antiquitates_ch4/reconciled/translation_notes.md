# Antiquitates ch. 4 (pp. 85-99): reconciliation translation notes

80 units. Reconciler: Opus 4.8, shown Opus 4.8, Gemini 3.1 Pro and GPT-6.1-Sol candidate translations with their merged MQM issues. Decision text refers to the blind letters; the legend under each unit maps letters to models. Issue rulings are the reconciler's verdicts on judge claims, not independent verification.

## seg_p0085_s0001

**Latin:** CAP. IV. De literis, quæ a rege Lucio, per legatos Eluanum et Medwinum, ad Eleutherum Romanum episcopum missæ fuisse dicuntur. De doctoribus Cantabrigiensibus, nec non Timotheo, Fagano, Derwiano et Aarone, qui fidem tum Britannis feruntur prædicavisse.

**Final:** CHAPTER IV. On the letters which are said to have been sent by King Lucius, through the ambassadors Eluanus and Medwinus, to Eleutherus, the Roman bishop. On the Cambridge doctors, as well as Timotheus, Faganus, Derwianus, and Aaron, who are reported to have preached the faith to the Britons at that time.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: B is the only candidate right on every substantive point: plural 'literis' = 'letters' (A wrongly has 'letter'), 'Romanum episcopum' = 'the Roman bishop' literally, 'doctoribus' = 'doctors' not 'teachers' (A), and it preserves the Latin name-stems 'Eluanus'/'Eleutherus' (A alters these to 'Elvanus'/'Eleutherius'; C paraphrases 'Romanum episcopum' as 'bishop of Rome'). I made one minimal edit, 'Timothy' -> 'Timotheus', so the enumeration Timotheo/Fagano/Derwiano/Aarone is rendered uniformly in Latinate form rather than mixing an anglicized name with Latinate ones.
- Issue on gemini31 `Timothy` → **accept** [judge severity: minor]: Latin 'Timotheo' sits in one list with 'Fagano'/'Derwiano', kept as Faganus/Derwianus; anglicizing only 'Timothy' is a real inconsistency, fixed to 'Timotheus'.

## seg_p0085_s0002

**Latin:** DE Lucii regno satis jam dictum : quibus authoribus et quibus rationibus adductus, Christo nomen dederit, jam porro disquiramus. Et ex Ninio quidem audivimus, baptismum eum suscepisse, “ missa legatione ab imperatoribus Romanorum et a papa Romano.” Fabius Questor Ethelwerdus, libro primo annalium, ea de re ita scribit.

**Final:** Enough has now been said about the reign of Lucius; let us now proceed to inquire by what authorities and by what reasons he was led to give his name to Christ. And from Nennius we have indeed heard that he received baptism, “an embassy having been sent by the emperors of the Romans and by the Roman pope.” Fabius Quaestor Ethelwerd, in the first book of his annals, writes thus on the matter.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the cleanest literal candidate (“give his name to Christ” = Christo nomen dederit; “by what authorities and by what reasons” = quibus authoribus et quibus rationibus; proper name “Ethelwerd” matches Ethelwerdus; quotation preserved). My only edit restores the authorial plural the Latin explicitly carries—disquiramus (“let us…inquire”) and audivimus (“we have…heard”)—which A had silently singularized.
- Issue on gpt61sol `whose influence` → **accept** [judge severity: minor]: 'quibus authoribus' = 'by what authorities/authors'; 'influence' softens the appeal to named authorities Ussher is about to cite (Nennius, Ethelwerd), so 'authorities' is preferable.
- Issue on gpt61sol `I will now investigate further` → **accept** [judge severity: minor]: 'disquiramus' is first-person plural hortatory subjunctive; singular future drops both the plural and the hortatory mood. Restored to 'let us now…inquire'.
- Issue on gemini31 `by what authorities` → **reject** [judge severity: minor]: 'quibus authoribus' is correctly rendered 'by what authorities/authors'; the 'at whose prompting' gloss is one reading, but the literal rendering is defensible and fits Ussher's citation of named sources.
- Issue on gemini31 `let me now further investigate` → **accept** [judge severity: minor]: Latin 'disquiramus' is plural; singular 'let me' shifts grammatical person. Restored the authorial plural, consistent with 'audivimus'.

## seg_p0085_s0003

**Latin:** “Idem beatissimus Christi famulus Eleuther per nuntium et literas Lucium adiit insulæ regem, ammonens eum de fide et baptismo Catholico, qui tum Britanniæ rex potestate pollebat : qui etiam concessit verisimili ratione Christianum se esse futurum; quod et perfecit.” Ubi a Romano episcopo consilium hoc primo profectum fuisse innuitur: cum antiquiores authores, quod a legatis regis Anglorum in Basileensi concilio propositum est, potius confirment ; Lucium, “ audita sola fidei fama, non vocatum, non alicujus prædicatione inductum, misisse suas epistolas ad papam.” Ita author libri pontificalis (ab aliis Damasus, ab aliis Hieronymus perperam existimatus) in vita Eleutheri: “Hic accepit epistolam a Lucio Britannico rege, ut Christianus efficeretur per ejus mandatum.” Idem iisdem fere verbis, non solum a Luithprando Ticinensi et Abbone Floriacensi in vitis pontificum, sed etiam a Beda et Adone Viennensi in martyrologiis suis, ad VIII. Kalendas Junii, repetitum est. Similiter etiam in ejusdem Bedæ et Adonis chronicis, et annalibus Anglo-Saxonice conscriptis, legitur: “ Lucius Britanniæ rex, missa ad Eleutherum Romæ episcopum epistola, ut Christianus eﬃciatur obsecrat^a." Et apud Johannem Fordonum, in Scotichronico: "Lucius^b rex Britonum, ut fertur, ad papam Eleutherum epistolam misit; obsecrans ut per ejus mandatum Christianus eﬃceretur." Et apud Gotcelinum Bertinianum, in majore historia vitæ Augustini, "Rex^c Brittonum Lucius sanctum Eleutherium, tunc temporis papam, per epistolam suppliciter expetiit, et gratanter obtinuit; quatenus ﬁdeles doctores destinaret, qui se ac gentem suam in Christo regenerarent.

**Final:** “This same most blessed servant of Christ, Eleutherius, approached Lucius, king of the island, by messenger and letter, admonishing him concerning the faith and catholic baptism—Lucius, who then held sway as king of Britain by his power; and he agreed, on plausible grounds, that he would become a Christian, which he also accomplished.” Here it is intimated that this counsel first proceeded from the Roman bishop, whereas the more ancient authorities rather confirm what was proposed by the legates of the king of the English at the Council of Basel—namely, that Lucius, “having heard only the report of the faith, neither summoned nor induced by anyone’s preaching, sent his letters to the pope.” So the author of the Liber Pontificalis (wrongly thought by some to be Damasus, by others Jerome), in the life of Eleutherius: “He received a letter from Lucius, the British king, asking that he might be made a Christian by his command.” The same thing, in almost the same words, is repeated not only by Liutprand of Ticino and Abbo of Fleury in their lives of the popes, but also by Bede and Ado of Vienne in their martyrologies, at the eighth of the Kalends of June. Similarly, in the chronicles of the same Bede and Ado, and in the annals written in Anglo-Saxon, one reads: “Lucius, king of Britain, having sent a letter to Eleutherius, bishop of Rome, entreats that he may be made a Christian.” And in John of Fordun, in the Scotichronicon: “Lucius, king of the Britons, as is reported, sent a letter to Pope Eleutherius, entreating that by his command he might be made a Christian.” And in Goscelin of Saint-Bertin, in the greater history of the life of Augustine: “The king of the Britons, Lucius, humbly besought the holy Eleutherius, then pope, by letter, and gratefully obtained his request: that he should send faithful teachers to regenerate him and his people in Christ.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: A is the most accurate and natural; its only fault is adding a closing quotation mark after "...in Christ", which I removed because the Latin leaves the Goscelin quotation open (opening " before "Rex Brittonum" but no closing mark—it closes in the next unit). A also correctly limits "Catholico" to "baptismo" ("the faith and catholic baptism"), which B and C mis-distribute as "Catholic faith and baptism".
- Issue on gemini31 `conceded by a probable reason that he would become a Christian` → **accept** [judge severity: minor]: 'verisimili ratione' rendered as 'by a probable reason' is opaque/stilted; 'on plausible grounds' (A) preserves sense in scholarly English.
- Issue on gemini31 `Lucius, king of Britain, a letter having been sent to Eleutherus, bishop of Rome, entreats` → **reject** [judge severity: minor]: The ablative absolute 'missa ... epistola' with finite 'obsecrat' is faithfully kept; the suggested rewrite would wrongly demote 'obsecrat' to a participle. Literal but not an error.
- Issue on gemini31 `admonishing him concerning the Catholic faith and baptism, who then was powerful as king of Britain` → **accept** [judge severity: minor]: 'qui ... pollebat' refers to Lucium, but placed after 'baptism' the 'who' dangles; A resolves by re-naming Lucius. (B also mis-distributes 'Catholico', which agrees only with 'baptismo'.)
- Issue on gemini31 `who also conceded by a probable reason that he would become a Christian` → **accept** [judge severity: minor]: Same opaque over-literal rendering of 'verisimili ratione'; meaning preserved but phrasing stilted.

## seg_p0086_fn_001

**Latin:** al. impetrat. Ado petiit.

**Final:** Another reading: impetrat. Ado: petiit.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: This is a critical-apparatus note: "al." (= alias/alibi, 'elsewhere') introduces the variant reading impetrat, and "Ado" (Ado of Vienne) attributes the variant petiit. In a variant-reading note the cited word-forms ARE the data and must be preserved verbatim, not translated; B does this and renders "al." clearly, with colons marking attribution.
- Issue on gemini31 `otherwise impetrat. Ado petiit.` → **reject** [judge severity: minor]: The judge itself concedes this is correct scholarly practice, not a mistranslation; 'otherwise' for al. and preserving the Latin variants are defensible. Only a minor terseness flag, which mirrors the equally terse Latin — no genuine error.

## seg_p0086_fn_002

**Latin:** Scotichronic. lib. 2. cap. 30.

**Final:** Scotichronicon, book 2, chapter 30.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin is an abbreviated bibliographic citation: "Scotichronic." = Scotichronicon, "lib. 2" = book 2, "cap. 30" = chapter 30. A (identical to B) expands these correctly with no additions. C wrongly wraps the title in double quotation marks the Latin does not have.
- Issue on gpt61sol `"Scotichronicon,"` → **accept**: The Latin has no quotation marks; C introduces spurious ones, violating the rule to keep only the marks the Latin has.

## seg_p0086_fn_003

**Latin:** Vitæ August. cap. 32.

**Final:** Life of Augustine, chapter 32.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin "Vitæ August. cap. 32." is a bare bibliographic citation (genitive 'Vitæ' = 'of the Life', 'August.' abbreviating Augustini, 'cap. 32' = chapter 32) with no quotation marks; A/B render it correctly and identically.
- Issue on gpt61sol `"Life of Augustine,"` → **reject**: No judge flagged this, but the Latin has no quotation marks; adding them violates the rule to keep quotation marks only where the Latin has them.

## seg_p0086_fn_004

**Latin:** Historiæ Britannicæ lib. 2. cap. 1.

**Final:** British History, book 2, chapter 1.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A bare citation: genitive title "Historiæ Britannicæ" (a reference to the work commonly called the British History / Historia Britannica), with "lib. 2. cap. 1." = book 2, chapter 1. A and C are identical and correct; I take A. The Latin prints no quotation marks, so B's added quotes are not warranted.
- Issue on gpt61sol `"History of Britain,"` → **accept**: The Latin has no quotation marks; adding them (and the paraphrase 'History of Britain') departs from the printed citation. (No judge flagged this; noted independently.)

## seg_p0086_s0001

**Latin:** Quid Lucium ad hoc permoverit, varie refertur a recentioribus. Collector Britannicarum antiquitatum, quas evulgandas curavit Matthæus Parkerus Cantuariensis archiepiscopus, "hujus temporibus, edicto Romano de abolenda Druydum superstitione e provinciis cautum" fuisse asserit; indeque "cœpisse eum de religione et vero Dei cultu, cujus perstudiosus fuit, inprimis deliberare." Sed edictum ejusmodi a Romanis eo tempore fuisse promulgatum, nullus author conﬁrmat. Thomas Rudburnus senior, in chronico minore, et historiolæ Wintoniensis Ecclesiæ collector, hanc tantummodo occasionem commemorant; quod "famam Christianitatis audisset Lucius:" et author historiæ archiepiscoporum Eboracensium (circa annum MCCCCLX. scriptæ) quod "audisset cæteras nationes ﬁdem Christi suscepisse:" Chronicon Giseburnense; quod "audisset de miraculis Domini nostri Jesu Christi, et de prædicatione apostolorum:" Johannes Castorius et chronica Britonum abbreviata similiter; quod "audisset de apostolis Jesu Christi, et de eorum miraculis:" Radulphus Niger, in chronico; "Vates quidam paganus in Britannia Dominicam nativitatem prædixerat; unde rex Lucius Romam pro orthodoxæ ﬁdei doctoribus misit:" Galfridus Monemuthensis^d, "Serenaverunt mentem ejus miracula quæ tyrones Christi per diversas nationes faciebant: unde in amorem veræ ﬁdei anhelans, piæ petitionis eﬀectum consecutus est." Quo referendum celebre illud, quod nuperrime tum contigerat, de pluvia in bello Marcomannico Christianorum precibus impetrata miraculum : de quo in apologetico suo Tertullianus ; “ Literæ^e Marci Aurelii gravissimi imperatoris requirantur, quibus illam Germanicam sitim, Christianorum militum precationibus impetrato imbri, discussam contestatur : qui sicut palam ab ejusmodi hominibus (Christianis sc.) pœnam dimovit ; ita alio modo palam dispersit, adjecta etiam accusatoribus damnatione, et quidem tetriore.” Ut non male conjecerit Nicolaus^f Harpsfeldius, has Marci literas Lucium fortasse movisse : licet rescriptum ad quod ille nos remittit, cum Justini martyris operibus excusum, doctiorum^g calculo sublestæ fidei censeatur.

**Final:** What moved Lucius to this is variously reported by more recent writers. The compiler of the British antiquities which Matthew Parker, archbishop of Canterbury, saw published asserts that "in his times provision had been made by a Roman edict for abolishing the superstition of the Druids from the provinces," and that "from this he began above all to deliberate upon religion and the true worship of God, of which he was most studious." But no author confirms that an edict of this kind was promulgated by the Romans at that time. Thomas Rudborne the elder, in his lesser chronicle, and the compiler of the little history of the Church of Winchester record only this occasion—that "Lucius had heard the fame of Christianity"; the author of the history of the archbishops of York (written around the year 1460), that "he had heard that the other nations had received the faith of Christ"; the Guisborough Chronicle, that "he had heard of the miracles of our Lord Jesus Christ and of the preaching of the apostles"; John Castorius and the abridged chronicle of the Britons likewise, that "he had heard of the apostles of Jesus Christ and of their miracles"; Ralph Niger, in his chronicle: "A certain pagan seer in Britain had foretold the Lord's nativity, and so king Lucius sent to Rome for teachers of the orthodox faith"; Geoffrey of Monmouth: "The miracles which the young soldiers of Christ were performing among the various nations brought calm to his mind, and so, yearning with love for the true faith, he obtained the fulfilment of his devout petition." To this must be referred that famous miracle of the rain obtained by the prayers of the Christians in the Marcomannic War, which had occurred only very recently at that time, concerning which Tertullian in his Apology writes: "Let the letters of Marcus Aurelius, that most grave emperor, be sought out, in which he testifies that that German drought was dispelled by rain obtained through the prayers of Christian soldiers; he who, just as he openly removed the penalty from men of this kind (that is, the Christians), so in another way openly dispersed the charge against them, even adding condemnation to their accusers, and indeed a more hideous one." So that Nicholas Harpsfield has conjectured, with reason, that perhaps these letters of Marcus moved Lucius—although the rescript to which he refers us, printed with the works of Justin Martyr, is judged by the reckoning of the more learned to be of untrustworthy authenticity.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the most accurate and complete rendering overall (correct 'us' for 'nos', 'Castorius' kept, 'tetriore' = 'more hideous', natural 'fulfilment of his petition'), and carries no valid judge claim save one the judges missed: 'e provinciis' is an ablative of separation ('from the provinces'), which A rendered as 'throughout the provinces.' I made that single minimal fix. C alone rendered 'e provinciis' correctly but shortens 'Castorius' and weakens 'tetriore'; B mistranslates 'dispersit' and 'nos'.
- Issue on gpt61sol `extended it to others` → **accept** [judge severity: minor]: 'dispersit' means scattered/dispelled; 'extended it to others' reverses the favourable sense toward Christians that the context (penalty removed, accusers condemned) requires.
- Issue on gpt61sol `the rescript to which he refers me` → **accept** [judge severity: minor]: 'ad quod ille nos remittit' — 'nos' is first person plural; 'me' wrongly changes the pronoun.
- Issue on gpt61sol `the abolition of the superstition of the Druids in the provinces` → **accept** [judge severity: minor]: 'e provinciis' is an ablative of separation ('from the provinces'); 'in the provinces' loses it. (The same miss applies to A, which I corrected.)
- Issue on gpt61sol `so in another way he openly extended it to others` → **accept** [judge severity: minor]: 'dispersit' is 'scattered/dispelled', object unexpressed; 'extended it to others' is an interpretive supplement diverging from the literal sense.
- Issue on gemini31 `he obtained the effect of his pious petition` → **accept** [judge severity: minor]: 'effectum consecutus est' is accurate but 'effect' is awkward in modern scholarly English; 'fulfilment' conveys the same sense idiomatically, so the final uses it.
- Issue on gemini31 `the most grave emperor` → **reject** [judge severity: minor]: 'gravissimi imperatoris' — 'most grave' is a defensible literal rendering of the epithet in formal register; not an error.
- Issue on gemini31 `John Castor` → **accept** [judge severity: minor]: Latin 'Johannes Castorius'; the surname must match, so 'Castorius' is retained (as in A).

## seg_p0087_fn_001

**Latin:** Tertul. Apol. advers. gent. cap. 5. Euseb. lib. 5. hist. eccles. cap. 5. Oros. lib. 7. cap. 15.

**Final:** Tertullian, Apology against the Pagans, chapter 5. Eusebius, Ecclesiastical History, book 5, chapter 5. Orosius, book 7, chapter 15.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The unit is a string of abbreviated source citations. C renders every element faithfully: "Apol. advers. gent." = Apologeticus adversus gentes (Apology against the Pagans/Gentiles), "hist. eccles." = Historia ecclesiastica, with all book/chapter numbers (5.5, 7.15) matching the Latin. I reject A's markdown asterisks and B's added double quotation marks as artifacts not present in the Latin, which has no quote marks to preserve.

## seg_p0087_fn_002

**Latin:** Harpsfeld. histor. ecclesiast. prim. sex centur. cap. 3.

**Final:** Harpsfeld, Ecclesiastical History of the First Six Centuries, chapter 3.

- Base: opus48 · confidence: medium · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin is an abbreviated citation ("Harpsfeld. histor. ecclesiast. prim. sex centur. cap. 3.") = Harpsfeld, Historia ecclesiastica primarum sex centuriarum, caput 3. Candidate C expands the abbreviations correctly with no added punctuation; I keep the source spelling "Harpsfeld" since proper names must match the Latin exactly, rather than the modernized "Harpsfield" all three candidates used.
- Issue on gpt61sol `“Ecclesiastical History...”` → **reject**: No judge claim, but B adds quotation marks absent from the Latin; A/C/base correctly omit them. Noting for completeness.

## seg_p0087_fn_003

**Latin:** Jos. Scalig. Animadvers. in Euseb. chronic. num. 2189. Cl. Salmas. not. in Julii Capitolini Marcum.

**Final:** Joseph Scaliger, Animadversions on the Chronicle of Eusebius, no. 2189. Claudius Salmasius, notes on Julius Capitolinus's "Marcus."

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: A renders the abbreviations correctly: "Animadvers." = Animadversions (Scaliger's Animadversiones in Chronologica Eusebii), "num. 2189" = no. 2189, "Cl. Salmas." = the Latinized Claudius Salmasius, "not." = notes, "in...Marcum" = on Julius Capitolinus's Marcus. I chose A over B because B uses markdown asterisks not warranted in a JSON text value, and over C because C freely renders Animadvers. as "Observations" and substitutes the French form "Claude Saumaise" for the Latin Salmasius.
- Issue on gpt61sol `Observations on the Chronicle of Eusebius` → **accept**: "Animadvers." = Animadversiones; "Observations" is a loose paraphrase of the established title Animadversions, not justified by the Latin.
- Issue on gpt61sol `Claude Saumaise` → **accept**: The Latin writes "Cl. Salmas." = Claudius Salmasius; the French form is a substitution not in the Latin.

## seg_p0087_fn_004

**Latin:** Baron. Annal. tom. 2. an. 183. sec. 4.

**Final:** Baronius, *Annals*, volume 2, year 183, section 4.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A citation: 'Baron. Annal. tom. 2. an. 183. sec. 4.' expands to Baronius, Annales (= Annals), vol. 2, year 183, sec. 4. A is correct and uses italics for the work title, standard scholarly convention; the numerals 2, 183, 4 all match the Latin. C wrongly puts the title in double quotation marks, which the Latin does not have.

## seg_p0087_fn_005

**Latin:** Centur. 2. cap. 2. col. 8.

**Final:** Century 2, chapter 2, column 8.

- Base: composite · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin "Centur." abbreviates "Centuria" — the Magdeburg Centuries are cited by century-division, so "Centur. 2" is simply "Century 2" (the division name and its number together), with "cap. 2" = chapter 2 and "col. 8" = column 8. No candidate renders this cleanly without either a redundant extra word or an unwarranted added title, so I compose the minimal faithful reading.
- Issue on opus48 `Centuries, ` → **accept** [judge severity: minor]: "Centur. 2" already means "Century 2"; prefixing a separate "Centuries," doubles the work-division word and is a redundant addition not in the Latin.
- Issue on gpt61sol `“Magdeburg Centuries”, ` → **accept** [judge severity: minor]: The Latin has no quotation marks and no word "Magdeburg"; supplying a quoted expanded title both adds matter and inserts quotation marks the Latin lacks.

## seg_p0087_s0001

**Latin:** Cæsar Baronius, in^h Lucii actis nescio quibus hujus rei narrationem invenisse se ait, paulo fusius in hunc modum explicatam. “ Lucius nunquam se Christianæ religioni infensum exhibuit hostemve; sed quod Christianorum miracula simul et vitæ integritatem admiraretur, in eosdem propensior videbatur : amplexusque fuisset jam ante Christianam religionem, nisi avita velut nexibus obligatus esset superstitione, nisi etiam conspexisset Christianos ab Ethnicis ipsis ut infames vilesque haberi, a Romanis ipsis apud quos summa rerum esse videbatur, et gladio et injuriis assiduo lacerari. Comperit tamen postea, novitque ex legatis Cæsaris, senatores etiam aliquos Christianos factos esse, et inter alios Pertinacem quendam atque Trebellium: imperatoremque ipsum Marcum Aurelium, victoria eorum precibus obtenta, benigne habuisse Christianos.”

**Final:** Caesar Baronius says that he found a narrative of this matter in some Acts of Lucius or other, set out somewhat more fully in this manner: “Lucius never showed himself hostile to the Christian religion or its enemy; but because he admired both the miracles of the Christians and the integrity of their life, he seemed rather well-disposed toward them; and he would have embraced the Christian religion even earlier, had he not been bound, as if by fetters, by his ancestral superstition, and had he not also observed that the Christians were held to be infamous and vile even by the pagans themselves, and were continually torn by the sword and by injuries at the hands of the very Romans among whom the supreme power seemed to reside. Afterward, however, he learned, and came to know from the emperor’s legates, that even some senators had become Christians, and among others a certain Pertinax and Trebellius; and that the emperor himself, Marcus Aurelius, having obtained a victory through their prayers, had treated the Christians kindly.”

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: Candidate A is accurate throughout and needs no change: it preserves the categorical negative 'nunquam ... infensum ... hostemve' ('never ... hostile ... or its enemy'), the adversative 'sed', the fetters simile, the proper names, and both quotation marks exactly where the Latin has them.
- Issue on gpt61sol `Lucius always showed himself well disposed towards the Christian religion` → **accept** [judge severity: major]: Latin 'nunquam se ... infensum exhibuit hostemve; sed' is a negated statement ('never hostile or an enemy; but'); B flips it to a positive 'always well disposed', drops 'hostemve' and the adversative 'sed'.
- Issue on gemini31 `Rather than showing himself hostile or an enemy to the Christian religion` → **accept** [judge severity: minor]: 'nunquam ... sed' means 'never ...; but'; C's 'Rather than' softens the absolute 'nunquam' and loses the explicit adversative, though sense is broadly preserved (minor).

## seg_p0087_s0002

**Latin:** Sed fallit nos cardinalis, cum “ hæc ex vetustioribus monumentis de Lucio prodita haberi” pronuntiat. Neque enim ex aliis hausta ista sunt fontibus, quam Magdeburgensium nostrorum Centuriis^i, in quibus eandem rem, verbis aliis et quidem plenioribus, hoc modo enarratam invenimus; " Non erat omnino iniquus Lucius Christianorum religioni, statim initio sui imperii. Movebatur enim nonnihil miraculis illustribus, quæ a Christianis in testimonium et ornamentum suæ doctrinæ passim edebantur : ut Gildas Albanius in libro de victoria Aurelii Ambrosii refert. Verum ne prorsus ei assentiretur, retrahebatur avita sua religione, quæ erat ethnica. Altissime enim hærent, difficillimeque ex animo ejiciuntur, quæ in teneris annis nobis instillata sunt. Ad quod accedit, quod natura nostra per se proclivior sit ad superstitiones, quam ad veram Dei doctrinam, quæ apparet rationi absurdissima. Offendebatur etiam externa specie Christianorum, quod videret homines viles et abjectos Christianam religionem profiteri. Præcipue vero spectabat Romanos, et ipsum adeo imperatorem : sicut homines mundani plerunque potentes spectare, eorumque exemplum sequi solent. Posteaquam igitur comperit ex legatis Cæsaris, præpotentes atque illustres quosdam ex Romanis, Trebellium nempe et Pertinacem, aliosque nonnullos Christianæ religioni accessisse ; imo etiam ipsum imperatorem Christianis æquum factum, miraculosa pluvia a Christianis impetrata permotum : cœpit ipse quoque Christianorum doctrinam attentius et plenius cognoscere." Hæc ibi.

**Final:** But the cardinal deceives us when he declares that "these things are held to have been handed down concerning Lucius from older monuments." For these things were drawn from no other sources than the Centuries of our Magdeburg scholars, in which I find the same matter related in other and indeed fuller words, in this manner: "Lucius was not altogether hostile to the religion of the Christians, right at the beginning of his reign. For he was somewhat moved by the illustrious miracles which were everywhere performed by the Christians as a testimony and ornament of their doctrine: as Gildas Albanius records in his book On the Victory of Aurelius Ambrosius. But lest he should entirely assent to it, he was held back by his ancestral religion, which was pagan. For those things which are instilled in us in our tender years cling most deeply and are most difficult to cast out of the mind. To this is added that our nature is in itself more inclined to superstitions than to the true doctrine of God, which appears most absurd to reason. He was also offended by the outward appearance of the Christians, because he saw that vile and abject men professed the Christian religion. But he especially looked to the Romans, and even to the emperor himself: just as worldly men usually look to the powerful and are accustomed to follow their example. Therefore, after he discovered from the emperor's legates that certain very powerful and illustrious men among the Romans, namely Trebellius and Pertinax, and some others, had acceded to the Christian religion; and indeed that the emperor himself had become favorable to the Christians, moved by a miraculous rain obtained by the Christians: he himself also began to investigate the doctrine of the Christians more attentively and fully." These things are found there.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: C is the most literal and complete: it alone renders the key cardinal-claim "prodita haberi" as "are held to have been handed down" (A drops the "haberi"/"are held" nuance; B paraphrases to "are recorded" and loses the comparative "vetustioribus"), renders "non omnino iniquus" correctly as "not altogether hostile" (A's "not at all opposed" overshoots "omnino"), and keeps "ne prorsus ei assentiretur" as a purpose clause. I only stripped C's markdown italics on the two titles, since the Latin marks them with neither quotation marks nor emphasis and the rules bar adding quotation marks (B wrongly adds them around "Centuries" and the book title, and B adds "through their prayers," which has no warrant in "a Christianis impetrata").

## seg_p0088_fn_001

**Latin:** Euseb. lib. 5. histor. ecclesiast. cap. 21.

**Final:** Eusebius, Ecclesiastical History, book 5, chapter 21.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin "Euseb. lib. 5. histor. ecclesiast. cap. 21." is a bibliographic citation expanded correctly by all candidates; I chose B because the Latin contains no quotation marks, and the rule forbids adding punctuation the Latin lacks. A/C's quotation marks around the title are an unwarranted addition (modern scholarly style italicizes titles, it does not quote them).

## seg_p0088_fn_002

**Latin:** Bergom. supplem. chronic. lib. 8.

**Final:** Bergomensis, Supplementum Chronicarum, book 8.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin is a bibliographic citation: 'Bergom.' = Bergomensis (the author's byname, Jacobus Philippus Foresti of Bergamo), 'supplem. chronic.' = Supplementum Chronicarum (a Latin work title kept verbatim per scholarly convention), 'lib. 8' = book 8. C renders each element faithfully without adding or distorting anything.
- Issue on gpt61sol `Jacopo Filippo` → **accept** [judge severity: minor]: The personal name is not in the Latin 'Bergom.'; it is an editorial expansion beyond what the abbreviation supplies, hence a (minor) addition.
- Issue on gemini31 `Bergamo` → **accept** [judge severity: minor]: 'Bergom.' = Bergomensis is the author's byname functioning as the author's name in the citation; the bare city 'Bergamo' obscures that it names the author.

## seg_p0088_s0001

**Latin:** Et hoc quidem nos Baronio non inviti concedimus, quod Eusebii^k authoritate confirmatur, Commodo imperium gubernante, pacem omnes Ecclesias in toto terrarum orbe occupavisse ; et evangelium ita propagatum esse, ut " Romæ complures, et genere illustres et rerum affluentia admodum locupletati, una cum omni familia et cognatione sua, se ad suam ipsorum salutem amplexandam reciperent."

**Final:** And this indeed we not unwillingly concede to Baronius, which is confirmed by the authority of Eusebius, that while Commodus governed the empire peace took hold of all the Churches throughout the whole world, and that the gospel was so widely propagated that "at Rome many persons, both illustrious by birth and greatly enriched with abundance of wealth, together with all their household and kindred, betook themselves to embracing their own salvation."

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the most faithful base: it keeps 'quidem' (indeed), the correct direction of 'pacem ... omnes Ecclesias ... occupavisse' (peace seized the Churches, not churches enjoying peace as in B), and renders the Eusebius quotation and 'se ... reciperent' accurately. I made one minimal edit — restoring the litotes 'non inviti' ('not unwillingly') and the first-person plural 'nos concedimus' ('we concede') that A had smoothed to 'I willingly grant' — since both are features of the Latin wording.
- Issue on gemini31 `very wealthy in abundance of goods` → **reject** [judge severity: minor]: Meaning of 'rerum affluentia admodum locupletati' is preserved; a style-only quibble, and the rules forbid paraphrasing for style alone. Not a genuine error.
- Issue on gemini31 `I willingly concede this` → **accept** [judge severity: minor]: 'nos ... concedimus' is first-person plural and 'non inviti' is a deliberate litotes; 'I willingly' flattens both. A genuine fidelity loss, which is why the final restores 'we not unwillingly concede.'

## seg_p0088_s0002

**Latin:** Sed hoc post susceptum a Lucio baptismum contigisse defendimus: quod etiam a Jacobo^l Philippo Bergomensi his verbis notatum observavimus. " Lucio baptizato, data est quasi ubique pax Ecclesiis, et nomen Christi mirum in modum excrescere cœpit, et quam maxime Romæ, ubi multi nobiles cum conjugibus et liberis baptizati sunt."

**Final:** But I maintain that this happened after Lucius had received baptism—a point which I have also found noted in these words by Jacobus Philippus Bergomensis: "When Lucius had been baptized, peace was given to the Churches almost everywhere, and the name of Christ began to increase in a wonderful manner, and most of all at Rome, where many nobles were baptized along with their wives and children."

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: B best renders the Latin: it preserves the author's name in its Latin form ("Jacobo Philippo Bergomensi" → nominative "Jacobus Philippus Bergomensis", as the proper-name rule requires) with straight quotation marks matching the Latin, correctly handles the ablative absolute "Lucio baptizato" ("When Lucius had been baptized"), "quasi ubique" ("almost everywhere"), "excrescere" ("increase"), and "cum conjugibus et liberis". I lightly smoothed B's "observed noted" to "found noted" to express "notatum observavimus" in natural scholarly English.
- Issue on gemini31 `which I have also observed noted by Jacobus Philippus of Bergamo` → **accept** [judge severity: minor]: Meaning is correct, but the stacked 'observed noted' for 'notatum observavimus' is genuinely awkward in modern scholarly English; the same clumsiness in B was smoothed. A also renders 'Bergomensi' as 'of Bergamo', weaker than preserving the Latin name form.

## seg_p0089_fn_001

**Latin:** Jul. Capitolin. in Pertinace.

**Final:** Julius Capitolinus, Life of Pertinax.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Jul. Capitolin. in Pertinace" is a source citation: Julius Capitolinus, in [his Life of] Pertinax (the Historia Augusta life). The Latin contains no quotation marks, so candidates B and C's added double quotes around the title are editorial insertions not warranted by the source; A renders the citation cleanly in modern scholarly form.

## seg_p0089_fn_002

**Latin:** Hect. Boeth. Scot. hist. lib. 5.

**Final:** Hector Boethius, Scotorum Historia (History of the Scots), book 5.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin abbreviations expand to Hector Boethius (the Latin form of the author's name, from "Boeth."), Scotorum Historia ("Scot. hist."), and liber 5. C best matches the Latin: it keeps the Latin author-name form and title, and its gloss "History of the Scots" correctly renders Scotorum (genitive of the Scots), whereas A ("Scottish History") and B ("History of Scotland") both soften Scotorum into a reference to the country rather than the people.

## seg_p0089_fn_003

**Latin:** Balæus, centur. 1. cap. 29.

**Final:** Bale, century 1, chapter 29.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0089_fn_004

**Latin:** Person. de Angl. convers. part. 1. cap. 4. sec. 2.

**Final:** Persons, "On the Conversion of England," part 1, chapter 4, section 2.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: This is a bibliographic citation. "Person." is the author Robert Persons (the modern scholarly spelling he himself used, over the variant Parsons); "de Angl. convers." expands to 'de Anglorum conversione,' which I render as the English title 'On the Conversion of England,' and the abbreviations part./cap./sec. give part 1, chapter 4, section 2 exactly. B matches the Latin on all counts; I prefer it to C, which leaves the title untranslated in a text being rendered into English.

## seg_p0089_s0001

**Latin:** Illud vero plane ridiculum est, comperisse Lucium "ex legatis Cæsaris, senatores etiam aliquos Christianos factos esse, et inter alios Pertinacem quendam atque Trebellium."

**Final:** But it is plainly ridiculous that Lucius learned "from the legates of Caesar, that even some senators had been made Christians, and among others a certain Pertinax and Trebellius."

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: C renders the Latin most faithfully: 'comperisse Lucium' is the plain acc.+inf. 'that Lucius learned', with no interpolated verb of assertion, and 'inter alios' is correctly 'among others'. I changed only 'entirely' to 'plainly' to better match 'plane', and kept C's passive 'had been made Christians' for 'Christianos factos esse' and the comma after 'Caesar' that mirrors the Latin punctuation; the quotation opens at 'ex legatis' and closes at 'Trebellium' exactly as in the Latin.
- Issue on gpt61sol `among them` → **accept** [judge severity: minor]: 'inter alios' = 'among others' (other senators, not the ones just named); 'among them' shifts the reference.
- Issue on gpt61sol `to claim that` → **accept** [judge severity: minor]: 'ridiculum est, comperisse Lucium' = 'it is ridiculous that Lucius found out'; 'to claim that' interpolates a verb of assertion absent from the Latin.

## seg_p0089_s0002

**Latin:** Neque enim alius fuit Pertinax iste, quam ille ipse qui sub Commodo legationem^m obiit in Britannia, eique postea in imperio successit: quem Christianum factum fuisse nunc primum audimus. Sed ita res se habet. Legerat in Hectore Boethio Balæus, "Lucium^n de Christianorum pietate et miraculis, a Romanis in Britannia sub Trebellio et Pertinace merentibus, permulta audisse." Id ille^o hunc in modum amplificat: "Erat Lucius aliquantulum, ut apparet, in Christo paupere cum Judæis scandalizatus.

**Final:** For this Pertinax was none other than the very man who discharged the legateship in Britain under Commodus and afterwards succeeded him in the empire — and we now hear for the first time that he had become a Christian. But the matter stands thus. Bale had read in Hector Boethius that "Lucius had heard a great deal about the piety and miracles of the Christians, from the Romans serving in Britain under Trebellius and Pertinax." Bale amplifies this in the following manner: "Lucius, as it appears, was somewhat scandalized, along with the Jews, at Christ in his poverty.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is adopted unchanged: it is the only candidate that gets all three decisive points right — 'audimus' as first-person plural ('we now hear', not C's 'I'), 'cum Judæis' as accompaniment ('along with the Jews', not B's comparative 'like'), and 'in Christo paupere' as scandal at the person ('at Christ in his poverty', not B's abstracted 'poverty of Christ'). 'scandalizatus' is rightly kept in its technical scriptural sense ('scandalized') rather than C's weaker 'offended'.
- Issue on gpt61sol `like the Jews` → **accept** [judge severity: minor]: 'cum Judæis scandalizatus' is accompaniment — Lucius took offense together with the Jews; 'like' makes it mere resemblance. A's 'along with the Jews' is correct.

## seg_p0089_s0003

**Latin:** Nam licet a centum et amplius annis propagata fuisset per Britanniam Christiana religio, ei nihilominus debito videbatur carere splendore, quod illucusque administrata fuisset per solos pauperes, abjectos et simplices homines, saltem non fulcita Romana authoritate. Quum audisset igitur per Cæsaris legatos Trebellium et Pertinacem, Romanorum illustres aliquot, acquiescente persecutione, illam admisisse; cogitabat aliquanto rem esse digniorem." Ista negligentius Magdeburgensis historiæ collectores percurrentes, ipsos legatos pro illustribus illis Romanis acceperunt, a quibus religionem Christianam susceptam fuisse, Lucium per Cæsaris legatos audivisse voluit Balæus.

**Final:** For although the Christian religion had been propagated throughout Britain for a hundred years and more, it nevertheless seemed to him to lack its due splendour, because up to that point it had been administered solely by poor, lowly, and simple men, or at least had not been supported by Roman authority. When, therefore, he heard through Caesar's legates, Trebellius and Pertinax, that several illustrious Romans had embraced it after the persecution had subsided, he thought the matter somewhat more worthy." The compilers of the Magdeburg history, reading this rather carelessly, took the legates themselves to be those illustrious Romans whose acceptance of the Christian religion, according to Bale, Lucius had heard about through Caesar's legates.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: B is the only candidate that construes both pivotal clauses correctly: 'per Cæsaris legatos Trebellium et Pertinacem' makes Trebellius and Pertinax the legates (not the subject of 'admisisse'), while 'Romanorum illustres aliquot ... illam admisisse' makes some illustrious Romans the ones who embraced it — and in the last sentence 'a quibus ... susceptam fuisse' (the Romans by whom it was received) is rendered cleanly without the garden-path of A. I made only literal edits to B: 'simple' for simplices, 'administered' for 'ministry conducted', and 'and more' for et amplius.
- Issue on gemini31 `by whom Bale meant that Lucius had heard, through Caesar's legates, the Christian religion had been undertaken` → **accept** [judge severity: minor]: Content is accurate (a quibus = the illustrious Romans; susceptam fuisse = had been received), but the stranded 'by whom' and dropped 'that' make it a genuine garden-path; a minor style flaw, hence B preferred.
- Issue on gemini31 `by whom Bale meant that Lucius had heard, through Caesar's legates, the Christian religion had been undertaken` → **accept** [judge severity: minor]: Same clause: meaning preserved but parsing strained; valid minor style observation, not a mistranslation.
- Issue on opus48 `that, through Caesar's legates, Trebellius and Pertinax — several illustrious Romans — had admitted it` → **accept** [judge severity: major]: Genuine major error: Latin makes Trebellius and Pertinax the legates (per ... legatos T. et P.), not the subject apposed to 'Romanorum illustres aliquot' who admisisse — the very misreading Ussher next attributes to the Magdeburg compilers.
- Issue on opus48 `through Caesar's legates, Trebellius and Pertinax — several illustrious Romans — had admitted it` → **accept** [judge severity: major]: Same genuine error; Trebellius and Pertinax are the legates through whom Lucius heard, not the Romans who embraced the faith.

## seg_p0089_s0004

**Latin:** Atque hæc vera origo est jocularis hujus fabellæ; quam velut oraculum quoddam ex Baronii tripode obtrudit nobis Robertus^p Personius.

**Final:** And this is the true origin of this comical little fable, which Robert Persons thrusts upon us as if it were some oracle from the tripod of Baronius.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A is the most literal: "jocularis fabellæ" keeps the diminutive ("comical little fable"), "obtrudit" = "thrusts upon us," "velut oraculum quoddam" = "as if ... some oracle" (retaining quoddam), and "ex Baronii tripode" = "from the tripod of Baronius." I made the single change "Parsons"→"Persons" to match the Latin "Personius" and standard modern scholarly usage (ODNB). C drops "quoddam" and adds "delivered," which is not in the Latin.

## seg_p0089_s0005

**Latin:** Quid vero Lucium potissimum impulerit, ut Roma doctores fidei arcesseret, apud antiquiores non invenio.

**Final:** But what chiefly impelled Lucius to summon teachers of the faith from Rome, I do not find among the older writers.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: C renders the Latin most faithfully clause by clause: 'vero' = 'But', 'potissimum impulerit' = 'chiefly impelled', the purpose clause 'ut Roma... arcesseret' = 'to summon teachers of the faith from Rome' (Roma ablative = 'from Rome'), and 'apud antiquiores non invenio' = 'I do not find among the older writers'. B is nearly identical but drops 'vero'; A paraphrases the structure and also softens 'vero' to a misplaced 'however'.

## seg_p0089_s0006

**Latin:** In libro tantum Abingdoniensi lego; "Lucium audita fama et sanctitate prædicatorum in civitate Romana tunc temporis degentium, nuncios suos cum literis suis patentibus ad venerabilem papam Eleutherium destinavisse quantocius: rogantem devotissime et supplicantem attentius, quatenus per mandatum et voluntatem ejus Christianus effceretur." Et quanta necessitudine cum urbe Romana provinciales Britanni conjuncti fuerint, quæque commercia utrinque intercesserint, nemo ignorat: ut ad primatum Romani pontificis hic recurrere nihil necesse sit. Literarum vero illarum patentium, ut sui seculi more appellat Abindoniensis monachus, quis tenor fuerit; ex poeta Britannico, cui Gildæ nomen est impositum, si placet, accipe, de Lucio sic canente.

**Final:** Only in the Abingdon book do I read that "Lucius, having heard of the fame and sanctity of the preachers then dwelling in the city of Rome, sent his messengers with his letters patent to the venerable pope Eleutherius as quickly as possible, most devoutly asking and earnestly entreating that by his command and will he might be made a Christian." And no one is unaware of how close a bond united the provincial Britons with the city of Rome, and what mutual dealings passed between the two sides — so that there is no need here to have recourse to the primacy of the Roman pontiff. As for the tenor of those letters patent — as the Abingdon monk calls them, after the fashion of his own age — receive it, if you please, from the British poet on whom the name of Gildas has been imposed, who sings of Lucius thus:

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: B is the most literal throughout: it keeps 'nemo ignorat' as 'no one is unaware' (not C's free 'Everyone knows'), renders 'commercia utrinque intercesserint' as 'mutual dealings... on both sides' (catching 'utrinque'), 'recurrere' as 'have recourse', 'impositum' as 'imposed', and 'accipe' as 'receive it' — each closer to the Latin than C's looser choices. It also handles the accusative-infinitive ('Lucium... destinavisse') cleanly as 'do I read that...' and places the single open/close quote exactly where the Latin has it.
- Issue on gemini31 `most earnestly supplicating` → **accept** [judge severity: minor]: 'attentius' is comparative ('rather/more earnestly'); A's 'most earnestly' is a superlative that duplicates the force of the preceding superlative 'devotissime' and loses the devotissime/attentius degree contrast. B's plain 'earnestly' avoids the false superlative and is a defensible rendering of the absolute comparative.

## seg_p0090_s0001

**Latin:** Qui simul audierat Christi vulgasse clientes Verbum incarnatum, regem de virgine natum In cruce defunctum, vita post funera functum: Scribit Eleutherio dictamina talia papæ.

**Final:** He, as soon as he had heard that Christ's followers had proclaimed the incarnate Word — a king born of a virgin, who died upon the cross and after death was restored to life — wrote the following dispatch to Pope Eleutherius.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: A renders the Latin accurately and idiomatically: 'simul ... audierat' as 'as soon as he had heard' (pluperfect kept), the appositive 'regem de virgine natum / In cruce defunctum / vita post funera functum' as the king-of-a-virgin / crucified / risen sequence, and 'dictamina talia' as 'the following dispatch' (talia pointing forward to the letter that follows). No single edit improves it, so I keep it as the base.
- Issue on gemini31 `When he had at the same time heard` → **accept** [judge severity: minor]: With the pluperfect 'audierat' leading to 'Scribit', 'simul' here carries the 'as soon as' temporal sense; 'at the same time' blurs the succession, so the flag is correct.
- Issue on gpt61sol `these words` → **reject** [judge severity: minor]: 'dictamina talia' = 'such/the following messages'; 'these words' is a defensible rendering that introduces the quoted letter and is not a genuine error, though A's 'the following dispatch' tracks 'talia' (forward-pointing) more precisely.

## seg_p0090_s0002

**Latin:** Ecce, pater, patrum me turbant traditiones Qui plures fecere Deos, pluresque penates, Quique Creatori res præposuere creatas.

**Final:** Behold, father, the traditions of the fathers trouble me — the fathers who made many gods and many household deities, and who set created things before the Creator.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: A is the only candidate that renders the interjection 'Ecce' and correctly attaches the relative 'Qui' (masc. pl. nom.) to 'patrum' (the fathers) rather than to the feminine 'traditiones', giving 'the fathers who made many gods'; it needs no edit.
- Issue on gemini31 `"Behold, father,` → **accept** [judge severity: minor]: The printed Latin verse carries no quotation marks, so the added opening quote is an intrusion and is left unclosed.
- Issue on gemini31 `"Behold, father` → **accept** [judge severity: minor]: Same: the Latin has no quotation mark; adding an unmatched one is a punctuation error.
- Issue on gpt61sol `Father,` → **accept** [judge severity: minor]: 'Ecce' is a genuine lexical element dropped in C; it must be rendered ('Behold').
- Issue on gpt61sol `Father, the traditions` → **accept** [judge severity: minor]: 'Ecce' is omitted; the apostrophic 'Behold' is part of the Latin wording.

## seg_p0090_s0003

**Latin:** Idola plena dolo reor esse: potentia cœli Non est in lignis, dæmon respondet in illis Vana suis membris. Deus extat trinus et unus, A quo, per quem, in quo sunt omnia: gloria, virtus, Laus et honor sit ei soli per secula cuncta.

**Final:** I hold the idols to be full of deceit: the power of heaven is not in blocks of wood; a demon gives empty answers in them to its own adherents. God exists, three and one, from whom, through whom, and in whom are all things: to him alone be glory, power, praise, and honor through all the ages.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: C is the only candidate that renders 'respondet' with its proper oracular 'answers/gives answers' sense while reading as idiomatic scholarly English; it correctly takes 'in illis' as 'in them' (the wooden idols) and 'Vana' as the object ('empty answers'), with 'suis membris' as the dative 'to its own adherents'. No edit improves it against the Latin.
- Issue on gemini31 `a demon answers vain things in them to his members` → **accept** [judge severity: minor]: Faithful but strained word-for-word English; a genuine fluency defect, not a mistranslation. C renders the same Latin more naturally.
- Issue on gpt61sol `a demon speaks empty words` → **accept** [judge severity: minor]: 'respondet' is 'answers/responds' (the oracle giving responses through idols); 'speaks' flattens this nuance, so the note is valid though minor.

## seg_p0090_s0004

**Latin:** Uniat ergo Deo Christi nos unio, tanquam Membra suo capiti: sacri baptismatis unda Postulo mundari, conformarique creatum Plasma Creatori. Male pars connectitur omnis A toto diversa suo. Te deprecor ergo Ut mittas aliquos in Christi lege peritos Ad partes nostras; qui me populumque Britannum Informent, mundentque sacri baptismate fontis.

**Final:** May the union with Christ therefore unite us to God, as members to their head: I ask to be cleansed by the water of holy baptism, and that the created creature be conformed to its Creator. Every part set apart from its whole is ill-joined. I beg you, therefore, to send to our regions some men skilled in the law of Christ, who may instruct me and the British people, and cleanse us with the baptism of the sacred font.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the most literal throughout: 'unda ... mundari' = 'cleansed BY the water' (ablative of means, better than B's 'in the water'), and 'sacri baptismate fontis' = 'baptism OF the sacred font' (genitive, better than B's 'baptism in the sacred font'). 'Christi unio' as 'union with Christ' (objective genitive, Christ being the head) and 'creatum Plasma' as 'created creature' both faithfully render the Latin.
- Issue on gemini31 `sacred font."` → **accept** [judge severity: minor]: The Latin ends '...fontis.' with no quotation mark; C's trailing closing quote is unmatched and spurious. (Not an issue in chosen base A, which has no such mark.)

## seg_p0095_fn_003

**Latin:** Petr. de Natalib. lib. 5. cap. 46.

**Final:** Peter de Natalibus, book 5, chapter 46.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0096_fn_005

**Latin:** Galfrid. Monemuth. lib. 9. cap. 15.

**Final:** Geoffrey of Monmouth, book 9, chapter 15.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0097_fn_001

**Latin:** S. Decombes.

**Final:** S. Decombes.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0090_s0005

**Latin:** Receptis his literis, papam gratias agentem, præ gaudio cecinisse canticum angelicum, Gloria in excelsis Deo; scribit Radulphus de Baldoc Londinensis episcopus, et Giseburnensis chronici author. De legatis etiam, per quos missæ sunt literæ, in libello antiquo: De primo statu Landavensis Ecclesiæ ita legimus: "Anno ab incarnatione Domini CLVI. Lucius Britannorum rex, ad Eleutherum duodecimum apostolicæ sedis papam, legatos suos, scilicet Eluanum et Medwinum misit, implorans ut juxta ejus admonitionem Christianus fieret: quod ab eo impetravit. Nam gratias agens Deo suo, quod cum illa gens a primo regionis inhabitatore Bruto gentilis fuerat, tam ardenter ad fidem Christi festinabat; consilio seniorum urbis Romæ placuit eosdem legatos baptizari, et Catholica fide suscepta ordinari, Eluanum in episcopum, Medwinum autem in doctorem. Et propter eloquentiam et scientiam quam in sacris habebant scripturis, prædicatores ad Lucium in Britanniam reversi sunt: quorum sancta prædicatione Lucius et totius Britanniæ primates baptismum susceperunt, et secundum jussum beati Eleutherii papæ ecclesiasticum ordinem constituit, episcopos ordinavit, et bene vivendi normam docuit.” Eadem habent in vita S. Dubricii, Johannes Tinmuthensis et Johannes Capgravius: nisi quod illud de Bruto ac nonnulla alia minoris momenti omittant; et postremam periodum pluraliter proponant hunc in modum; “Lucius et totius Britanniæ primates baptismum susceperunt, episcopos ordinarunt, et bene vivendi normam docuerunt.”

**Final:** Ralph de Baldock, bishop of London, and the author of the Guisborough chronicle, write that, when these letters were received, the pope, giving thanks, for joy sang the angelic hymn, Gloria in excelsis Deo. Concerning the legates too, through whom the letters were sent, we read as follows in an old treatise, On the First State of the Church of Llandaff: "In the year 156 from the Lord's incarnation, Lucius, king of the Britons, sent his legates — namely Elvanus and Medwinus — to Eleutherius, the twelfth pope of the apostolic see, imploring that, in accordance with his admonition, he might become a Christian; which he obtained from him. For the pope gave thanks to his God that, although that people had been heathen since Brutus, the first inhabitant of the region, it was nonetheless hastening so ardently to the faith of Christ; and so, by the counsel of the elders of the city of Rome, it was resolved that these same legates should be baptized and, having received the catholic faith, be ordained — Elvanus as bishop, and Medwinus as teacher. And on account of the eloquence and knowledge they possessed in the sacred Scriptures, they returned as preachers to Lucius in Britain; by whose holy preaching Lucius and the leading men of all Britain received baptism, and, according to the command of blessed Pope Eleutherius, he established the ecclesiastical order, ordained bishops, and taught the rule of good living." John of Tynemouth and John Capgrave have the same account in the Life of St. Dubricius, except that they omit the point about Brutus and some other matters of lesser moment, and set out the last sentence in the plural, in this manner: "Lucius and the leading men of all Britain received baptism, ordained bishops, and taught the rule of good living."

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: Based on B (closest diction: plural 'these letters'/'the letters' for his literis/literæ, 'First State' for primo statu, Elvanus/Medwinus matching the chapter's naming, 'leading men' for primates, and the hymn preserved as printed). Minimal fixes: corrected B's 'I read' to 'we read' (legimus is first-person plural), and resolved the Latin anacoluthon 'Nam gratias agens Deo suo ... placuit' by making the pope's thanks a finite clause ('the pope gave thanks ... and so ... it was resolved'), since the dangling participle is a genuine infelicity in scholarly English. I kept Gloria in excelsis Deo in Latin (the named angelic hymn, no quotes in the Latin so none added) and did not put quotation marks around the work-title, which the Latin also leaves unquoted.
- Issue on opus48 `For, giving thanks to his God that, although that people had been heathen from Brutus, the first inhabitant of the region, it was nonetheless hastening so ardently to the faith of Christ, it was resolved` → **accept** [judge severity: minor]: Genuine dangle: the understood subject of 'giving thanks' (the pope) is not the impersonal 'it was resolved.' The Latin's 'gratias agens ... placuit' is anacoluthic, but modern scholarly English should make the pope the explicit finite subject; fixed accordingly.
- Issue on gemini31 `For giving thanks to his God, that although that people had been gentile since Brutus, the first inhabitant of the region, they were hastening so ardently to the faith of Christ; by the counsel of the elders of the city of Rome it was decided` → **accept** [judge severity: minor]: Same dangling participle, aggravated by a semicolon wrongly separating the participial phrase from the main clause. Restructured to a finite 'the pope gave thanks ... and so ... it was resolved,' tracking Nam gratias agens ... placuit.

## seg_p0091_fn_001

**Latin:** Bal. centur. 1. cap. 27, 28.

**Final:** Bale, century 1, chapters 27, 28.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin 'Bal. centur. 1. cap. 27, 28.' expands to 'Bale, century 1, chapters 27, 28' — 'centur.' is a century (Bale organized his catalogue of British writers into centuriae), not a book, and 'cap. 27, 28' lists two chapters separated by a comma. Candidate C reproduces this exactly.
- Issue on opus48 `book` → **accept** [judge severity: minor]: 'centur.' is 'century', not 'book'; 'book 1' misnames the division.
- Issue on opus48 `book 1` → **accept** [judge severity: minor]: Same error: 'centur. 1' = 'century 1', a grouping of one hundred, not a book.
- Issue on gpt61sol `chapters 27–28` → **reject**: Not flagged by a judge, but the Latin prints 'cap. 27, 28' with a comma listing two chapters; an en-dash range alters the numerals' presentation, so C's comma form is preferred.

## seg_p0091_fn_002

**Latin:** Dempster. Histor. ecclesiast. Scotor. lib. 5. num. 490.

**Final:** Dempster, Ecclesiastical History of the Scots, book 5, no. 490.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin "Dempster. Histor. ecclesiast. Scotor. lib. 5. num. 490." is a bibliographic citation of a book title with no quotation marks; C correctly renders the title as a title (unquoted) with the standard abbreviation "no." for num., matching lib. 5 = book 5 and num. 490 = no. 490. A and B wrongly add double quotation marks the Latin does not have.

## seg_p0091_fn_003

**Latin:** Cai. de antiquit. Cantabrig. lib. 1. pag. 77.

**Final:** Caius, On the Antiquity of Cambridge, book 1, p. 77.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin "Cai. de antiquit. Cantabrig. lib. 1. pag. 77." is a bibliographic citation of John Caius's De antiquitate Cantabrigiensis academiae; B renders the title plainly with no quotation marks, matching the Latin, which has none, and abbreviates "pag." as "p." per scholarly convention.
- Issue on gemini31 `"On the Antiquity of Cambridge"` → **accept**: Adds double quotation marks the Latin does not have; a work title should not be quote-enclosed when the Latin has no quotation marks.
- Issue on gpt61sol `“On the Antiquity of Cambridge,”` → **accept**: Same unwarranted added quotation marks (plus comma inside), not present in the Latin.

## seg_p0091_s0001

**Latin:** Johannes^q Balæus, quem hic secuti sunt complures alii, et inter eos Harpsfeldius quoque et Pitsius, legatis istis cognomenta apponit, Eluano quidem Avalonii, Medwino Belgii: quod “ex paludoso discipulorum collegio, quod Avaloniæ Josephus Arimathæensis plantaverit,” utrumque processisse existimet; Avalonia vero, sive Glastonia, in Wellensium agro sita sit, quem olim Belgæ incolebant.

**Final:** John Bale, whom many others have followed here, including Harpsfield and Pits, gives these envoys surnames, calling Elvan Avalonius and Medwin Belgius, because he thinks that both came “from the marshy college of disciples which Joseph of Arimathea planted at Avalon,” and that Avalon, or Glastonbury, lies in the territory of Wells, which the Belgae formerly inhabited.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: C alone renders the cognomina correctly: “Eluano Avalonii, Medwino Belgii” are genitives of the Latinized surnames Avalonius and Belgius (the place-name would require Avalon-iae, not Avalon-ii; Belgii parallels it as the surname Belgius, not the country), so C's “calling Elvan Avalonius and Medwin Belgius” is right. I took C as base, restored the literal “marshy college of disciples” (paludoso... collegio) inside the quotation, and added “that” before “Avalon... lies” because the subjunctive “sita sit” is still governed by “existimet,” making the Wells location part of Bale's reasoning.
- Issue on opus48 `that of Belgium` → **accept** [judge severity: major/minor]: Belgii here is the cognomen, parallel to Avalonii (= surname Avalonius); it is the Latinized surname Belgius, not the country Belgium; Ussher explains it via the Belgae of the Wells district.
- Issue on opus48 `that of Avalonia` → **accept** [judge severity: minor]: Avalonii is genitive of the surname Avalonius; the place-name Avalonia would be Avaloniae (as indeed printed later in 'quod Avaloniae... plantaverit').
- Issue on opus48 `to Elvanus that of Avalonia, to Medwinus that of Belgium` → **accept** [judge severity: major/minor]: Both genitives name the assigned surnames (Avalonius, Belgius); rendering them as geographical names obscures the cognomina, 'Belgium' misleadingly suggesting the country.

## seg_p0091_s0002

**Latin:** Thomas Dempsterus^r Elvanum quidem Avallonium cognominat, sed Scotum tamen fuisse sibi persuadet: imo et “primum fuisse qui ad res Scoticas illustrandas accesserit, ejusque fidem Veremundum et alios vetustissimos annalium Scoticorum authores impensius extulisse;” atque scripsisse illum “veteri lingua Scotica, hoc est, (ut ipse quoque agnoscit) Hibernica, historiam Scotiæ libro uno, et descriptionem Scotiæ libro altero;” mira quidlibet fingendi assumpta sibi licentia, affirmare non erubescit.

**Final:** Thomas Dempster does indeed surname Elvanus Avallonius, yet persuades himself that he was nonetheless a Scot; indeed, assuming to himself a remarkable license to invent whatever he pleases, he does not blush to affirm that he was “the first to undertake the illustration of Scottish affairs, and that Veremundus and the other most ancient authors of the Scottish annals extolled his credibility quite lavishly,” and that he wrote “in the old Scottish tongue — that is (as he himself also acknowledges) Irish — a history of Scotland in one book, and a description of Scotland in another.”

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: B is the most faithful and natural: it keeps 'res Scoticas' as 'Scottish affairs' (not narrowed to 'history'), preserves the names Elvanus and Veremundus, renders 'fidem' as 'credibility' and 'impensius' as 'quite lavishly,' and places the two verbatim quotations exactly where the Latin opens and closes them. My only edit removes the quotation marks B had added around the cognomen ('of Avallonia'); the Latin 'Avallonium cognominat' has no quotation marks there and is simply the byname Avallonius, which the quote-preservation rule forbids introducing.
- Issue on gemini31 `having assumed to himself a wondrous license of inventing whatever he pleases` → **reject** [judge severity: minor]: Accurate to 'mira quidlibet fingendi assumpta sibi licentia'; the complaint is style only, and the rules forbid paraphrasing for style alone.
- Issue on gpt61sol `the elucidation of Scottish history` → **accept** [judge severity: minor]: 'ad res Scoticas illustrandas' = illustrating Scottish affairs/matters; 'history' wrongly narrows 'res Scoticas.'

## seg_p0091_s0003

**Latin:** Johannes Caius^s doctores istos Cantabrigienses fuisse conjicit, ex commentitio quodam regis Arthuri diplomate, in quo “rex Britanniæ Lucius Christianitatem amplexus esse dicitur, prædicatione doctorum Cantabrigiæ;” et ex Burtonensibus annalibus, in quibus scriptum esse notat.

**Final:** John Caius conjectures that those teachers were men of Cambridge, on the basis of a certain fabricated charter of King Arthur, in which “Lucius, king of Britain, is said to have embraced Christianity through the preaching of the teachers of Cambridge;” and of the Burton annals, in which he notes that it is written.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C is the cleanest, most accurate rendering: it keeps "istos" as "those," renders "commentitio" as "fabricated," and preserves the curly quotation marks around the charter extract. I restored the semicolon inside the closing quote to match the Latin "...Cantabrigiæ;" (C had silently reduced it to a comma).
- Issue on gpt61sol `that the following is written` → **accept** [judge severity: minor]: 'in quibus scriptum esse notat' has no cataphoric 'haec'/'sequens'; 'the following' adds a forward-pointing object not in the Latin. 'that it is written' (as in C) is the faithful rendering.

## seg_p0092_fn_001

**Latin:** Harrison. descript. Britan. lib. 1. cap. 9.

**Final:** Harrison, *Description of Britain*, book 1, chapter 9.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: This is an abbreviated marginal citation: "Harrison. descript. Britan. lib. 1. cap. 9." All candidates correctly expand "descript. Britan." to "Description of Britain", "lib. 1" to "book 1", and "cap. 9" to "chapter 9". A italicizes the work title per modern scholarly convention; B wrongly adds quotation marks the Latin does not have; C leaves the title unmarked.

## seg_p0092_fn_002

**Latin:** Ἤδη δὲ λαμπροτάτων δίκην φωστήρων τῶν ἀνὰ τὴν οἰκουμένην ἀποσ-
τιλβουσῶν ἐκκλησιῶν, ἀκμαζούσης τε εἰς ἅπαν τὸ τῶν ἀνθρώπων γένος
τῆς εἰς τὸν σωτῆρα καὶ κύριον ἡμῶν Ἰησοῦν Χριστὸν πίστεως. Euseb.
lib. 4. histor. eccles. cap. 7.

**Final:** Ἤδη δὲ λαμπροτάτων δίκην φωστήρων τῶν ἀνὰ τὴν οἰκουμένην ἀποστιλβουσῶν ἐκκλησιῶν, ἀκμαζούσης τε εἰς ἅπαν τὸ τῶν ἀνθρώπων γένος τῆς εἰς τὸν σωτῆρα καὶ κύριον ἡμῶν Ἰησοῦν Χριστὸν πίστεως. [By now the churches throughout the inhabited world were shining like the most brilliant luminaries, and faith in our Saviour and Lord Jesus Christ was flourishing among the whole human race.] Eusebius, Ecclesiastical History, book 4, chapter 7.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: Based on A, which alone renders both οἰκουμένην as 'inhabited world' and εἰς ἅπαν τὸ τῶν ἀνθρώπων γένος as 'among the whole human race'; I only added the superlative force of λαμπροτάτων ('most brilliant', which A flattened to 'brilliant') and used 'luminaries' for φωστήρων. The Greek is a genitive absolute, but since this is an isolated excerpt I keep A's clean independent-clause rendering. The verbatim Greek and the citation are preserved; I added no quotation marks since the Latin prints none.

## seg_p0092_fn_003

**Latin:** Ruffin. ecclesiast. hist. lib. 4. cap. 8.

**Final:** Rufinus, Ecclesiastical History, book 4, chapter 8.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin is a plain abbreviated citation with no quotation marks or emphasis markup; A expands the abbreviations correctly (Ruffin.=Rufinus, ecclesiast. hist.=Ecclesiastical History, lib. 4=book 4, cap. 8=chapter 8) without adding punctuation the Latin lacks. B wrongly inserts double quotation marks and C inserts markdown italics, neither of which is in the source.

## seg_p0092_s0001

**Latin:** “Anno Domini CXLI. hic baptizati sunt novem ex doctoribus et scholaribus Cantabrigiæ.” Unde colligit, “fuisse gymnasium Cantabrigiæ ante Lucii tempora, et receptum evangelium ante Lucii regnum, etsi non publice.” Guilielmus Harrisonus^t ex iisdem annalibus narrat, “anno gratiæ CXLI. tempore Hadriani imperatoris, novem scholares sive clericos Grantæ baptizatos esse in Britannia, et evangelium ibidem prædicavisse.” Atqui, annus CXLI. non in Hadriani, sed in Antonini Pii imperium incidit: et illis temporibus gymnasium aliquod Grantæ aut Cantabrigiæ extitisse somnium est, quod viris eruditis miror placere potuisse. In Burtonensibus vero annalibus id tantum legimus: “Anno CLXXXVIII. Eleutherus papa; a quo Lucius Britannorum rex per epistolam Christianum se fieri impetravit; et mox effectum piæ petitionis consecutus est.” Sed in codice MS. quem in collegii S. Benedicti bibliotheca habent Cantabrigienses, ab alio notula est apposita, quæ “anno Domini CXXXVII.” hoc factum fuisse monet: adjectis quoque ab eadem manu duabus annotatiunculis sequentibus: “Anno CXXXVII. hic primo venit Christianitas in Britanniam; anno CXLI. hic baptizati sunt novem ex doctoribus et scholaribus Cantabrigiæ.” Ut etiam ex ipsius annalium interpolatoris mente, non ante, sed sub Lucii regno Cantabrigienses isti baptismum susceperint.

**Final:** “In the year of our Lord 141, nine of the doctors and scholars of Cambridge were baptized here.” From which he infers, “that there was a school at Cambridge before the times of Lucius, and that the gospel was received before the reign of Lucius, although not publicly.” William Harrison relates from the same annals, “in the year of grace 141, in the time of the emperor Hadrian, nine scholars or clerics of Granta were baptized in Britain, and preached the gospel there.” But the year 141 falls not in the reign of Hadrian, but of Antoninus Pius: and that any school existed at Granta or Cambridge in those times is a dream, which I am surprised could have pleased learned men. But in the Burton annals we read only this: “In the year 188, Pope Eleutherus; from whom Lucius king of the Britons obtained by letter that he should be made a Christian; and soon attained the effect of his pious petition.” But in the manuscript codex which the Cambridge men have in the library of St. Benedict’s College, a small note is added by another hand, which advises that this was done “in the year of our Lord 137”: with the two following short notes also added by the same hand: “In the year 137, Christianity first came here into Britain; in the year 141, nine of the doctors and scholars of Cambridge were baptized here.” So that even on the very understanding of the interpolator of the annals himself, those Cambridge men received baptism not before, but under the reign of Lucius.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: C is the most literal accurate base: it renders the adverbial "hic" as "here" (not A's "In this year"), "gymnasium" as "school" (not B's anachronistic "university"), keeps "doctoribus" as "doctors," and preserves "collegii S. Benedicti" as St Benedict's College. I made minimal edits to bring the impetravit clause and the "ex ipsius... mente" phrase into scholarly register without altering sense.
- Issue on gpt61sol `sought by letter to be made a Christian` → **accept** [judge severity: minor]: impetravit = obtained/secured by petition; "sought" wrongly reports an unfulfilled attempt.
- Issue on gpt61sol `Corpus Christi College` → **accept** [judge severity: minor]: Latin prints 'collegii S. Benedicti'; proper names must match what Ussher writes, so render St Benedict's College.
- Issue on opus48 `even by the mind of the interpolator of the annals himself` → **accept** [judge severity: minor]: 'ex... mente' is correct in sense but "by the mind of" is unidiomatic; smoothed to "on the very understanding of."
- Issue on gemini31 `obtained by letter to be made a Christian; and soon obtained the effect of his pious petition` → **accept** [judge severity: minor]: Accurate to impetravit/consecutus est but repetitive and Latinate; lightly smoothed for register without changing meaning.

## seg_p0092_s0002

**Latin:** Nec tamen idcirco vel Hadriani vel Antonini temporibus rem Christianam, ut in reliquo ita etiam in Britannico nostro orbe, incrementa cepisse negaverim. Hadriano imperante, “Ecclesias^u tanquam clarissima quædam lumina suum splendorem per totum orbem terrarum diffudisse, et fidem in Servatorem ac Dominum nostrum Jesum Christum in universo hominum genere magnopere viguisse,” confirmat Eusebius. Addit Ruffinus^w, “ad Romanos et Græcos, ad Scythas ac Barbaros, et ad ipsas pene in ultimis orbis partibus reconditas nationes, in tantum felicem Christianorum famam pervectam esse; ut omne hominum genus, legibus et superstitionibus patriis dere lictis se ad fidem Christi converteret, omnisque barbaries genuina feritate deposita ad Jesum concurreret.” Sub Antonino autem hoc ipso argumento adversus Tryphonem Judæum ita pugnat Justinus martyr: “ Οὐδὲ νῦν ἀπὸ ἀνατολῶν ἡλίου ἕως δυσμῶν ἐστὶν ὑμῶν τὸ γένος, ἀλλ᾽ ἐστὶ τὰ ἔθνη ἐν οἷς οὐδέπω οὐδεὶς ὑμῶν τοῦ γένους ᾤκησεν· Οὐδὲ ἓν γὰρ ὅλως ἐστὶ τὸ γένος ἀνθρώπων, εἴτε βαρβάρων, εἴτε Ἑλλήνων, εἴτε ἁπλῶς ᾡτινιοῦν ὀνόματι προσαγορευομένων, ἢ ἁμαξοβίων ἢ ἀοίκων καλουμένων, ἢ ἐν σκηναῖς κτηνοτρόφων ὀικούντων, ἐν οἷς μὴ διὰ του ὀνόματος τοῦ σταυρωθέντος Ἰησοῦ εὐχαὶ καὶ εὐχαριστίαι τῷ Πατρὶ καὶ ποιητῇ τῶν ὅλων γίνονται. Ne nunc quidem, ab oriente sole ad occasum usque gens vestra est: sed sunt gentes quædam ubi nondum vestri generis quisquam habitavit. Atqui ne unum quidem est genus mortalium, sive barbarorum sive Græ corum, seu etiam aliorum omnium, quocunque appellentur nomine, ne eorum quidem qui pro domibus plaustris utuntur ac tentoriis, agentes vitam pastoriciam; inter quos per nomen crucifixi Jesu, supplicationes et gratiarum actiones Patri et fabricatori rerum omnium non fiant.”

**Final:** Nevertheless I would not on that account deny that the Christian cause gained ground in the times of either Hadrian or Antoninus, in our British world as well as in the rest. Eusebius confirms that, under Hadrian’s rule, “the Churches, like certain most brilliant lights, spread their splendor throughout the whole world, and that faith in our Savior and Lord Jesus Christ flourished greatly among the entire human race.” Rufinus adds “that the happy renown of the Christians was carried so far—to the Romans and Greeks, to the Scythians and barbarians, and to the very nations hidden away in the almost remotest parts of the world—that the whole human race, abandoning their ancestral laws and superstitions, turned to the faith of Christ, and all barbarism, laying aside its native ferocity, ran together to Jesus.” And under Antoninus, Justin Martyr contends against Trypho the Jew by this very argument, as follows: “Οὐδὲ νῦν ἀπὸ ἀνατολῶν ἡλίου ἕως δυσμῶν ἐστὶν ὑμῶν τὸ γένος, ἀλλ᾽ ἐστὶ τὰ ἔθνη ἐν οἷς οὐδέπω οὐδεὶς ὑμῶν τοῦ γένους ᾤκησεν· Οὐδὲ ἓν γὰρ ὅλως ἐστὶ τὸ γένος ἀνθρώπων, εἴτε βαρβάρων, εἴτε Ἑλλήνων, εἴτε ἁπλῶς ᾡτινιοῦν ὀνόματι προσαγορευομένων, ἢ ἁμαξοβίων ἢ ἀοίκων καλουμένων, ἢ ἐν σκηναῖς κτηνοτρόφων ὀικούντων, ἐν οἷς μὴ διὰ του ὀνόματος τοῦ σταυρωθέντος Ἰησοῦ εὐχαὶ καὶ εὐχαριστίαι τῷ Πατρὶ καὶ ποιητῇ τῶν ὅλων γίνονται. [Not even now does your race extend from the rising of the sun to its setting; but there are certain nations where no one of your race has yet dwelt. And yet there is not even a single race of mortals—whether of barbarians or of Greeks, or even of all others, by whatever name they are called, nor even of those who use wagons and tents for their homes, leading a pastoral life—among whom prayers and thanksgivings are not offered to the Father and maker of all things through the name of the crucified Jesus.]”

- Base: opus48 · confidence: medium · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the most literal and accurate base (“certain most brilliant lights” keeps clarissima + quædam; “all barbarism” keeps barbaries abstract; no unflagged errors). I kept A’s main prose and the verbatim Greek, but rewrote the bracketed rendering to follow Ussher’s own Latin crib (the governing authority) rather than the Greek: the Latin reads ne unum quidem genus mortalium … ne eorum quidem qui pro domibus plaustris utuntur ac tentoriis, agentes vitam pastoriciam, with aliorum omnium but no ἄοικοι, so I render “a single race of mortals … of all others … who use wagons and tents for their homes, leading a pastoral life” and drop the Greek-only “homeless.”
- Issue on gemini31 `the Christian cause received increases` → **accept** [judge severity: minor]: incrementa cepisse means grew/gained ground; 'received increases' is an unnatural collocation—genuine (minor) awkwardness, so I did not base on C.
- Issue on gemini31 `like certain brightest lights` → **accept** [judge severity: minor]: clarissima quædam lumina is awkward as 'certain brightest lights'; but the judge's fix 'brilliant lights' drops the superlative and quædam. A's 'certain most brilliant lights' resolves the awkwardness while staying faithful.
- Issue on gemini31 `the Christian cause received increases` → **accept** [judge severity: minor]: Same span, same minor style issue; meaning is preserved but the phrasing is over-literal for scholarly English.

## seg_p0093_fn_001

**Latin:** Magdeburg. centur. 2. cap. 2. col. 8, 9.

**Final:** Magdeburg Centuries, century 2, chapter 2, columns 8, 9.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin is a bibliographic citation with no quotation marks and 'col. 8, 9' listing two columns; A (identical to C) expands the abbreviations faithfully and keeps the comma-separated 'columns 8, 9'. B is rejected because it adds double quotation marks the Latin lacks and collapses '8, 9' into a range '8–9'.
- Issue on gpt61sol `"Magdeburg Centuries"` → **accept**: Latin has no quotation marks; adding them violates the rule to keep only the marks the Latin has.
- Issue on gpt61sol `cols. 8–9` → **accept**: Latin reads 'col. 8, 9' (two enumerated columns), not a range; '8–9' alters the numerals' presentation.

## seg_p0093_s0001

**Latin:** Gildas denique licet in primo exortu evangelii præcepta Christi a Britannis, suis tepide suscepta esse affirmet; “ apud quosdam tamen integre, et alios minus usque ad persecutionem Diocletiani,” permansisse asserit: ne quis ante Lucii conversionem, religionem Christianam ab apos tolis et eorum discipulis huc inductam, interiisse et ex tinctam fuisse existimet.

**Final:** Finally, although Gildas affirms that at the first dawn of the gospel the precepts of Christ were received lukewarmly by his own Britons, he asserts that they remained "among some, however, wholly, and among others less, until the persecution of Diocletian": lest anyone should think that, before the conversion of Lucius, the Christian religion introduced here by the apostles and their disciples had perished and been extinguished.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: Built on B, which is the only fully literal candidate that keeps the verb permansisse ("they remained") OUTSIDE the quotation — matching the Latin, where the opening quote stands before "apud quosdam" and the close after "Diocletiani," while "permansisse asserit" lies outside. I restored "tamen" INSIDE the quote in its Latin position ("apud quosdam tamen integre" = "among some, however, wholly"), since B had pulled it out as "nevertheless"; I also rendered integre adverbially as "wholly." C is wrong because it moves the verb ("they persisted") inside the quotation marks, altering the quoted content.
- Issue on gpt61sol `he asserts that they persisted` → **reject** [judge severity: minor]: Not a genuine error: the subject of permansisse is neuter plural præcepta Christi, so "they" correctly refers to the precepts, and the sense is recoverable from "among some... among others." The judge itself rates it minor/recoverable.

## seg_p0093_s0002

**Latin:** Publice vero primum sub Lucio et Eleuthero receptum hic fuisse evangelium, consentiens nostrorum historicorum est sententia. Et quidem ad opus hoc perficiendum, ipsum quoque Eleutherum in Britanniam venisse, in historia Timothei scriptum esse referunt Magdeburgenses^x historici: qui mihi tamen illud, non ex historia aliqua Timothei, sed ex verbis Naucleri minus recte perceptis hausisse videntur. Ille enim hanc Lucii et Eleutheri historiam pertractans, verba illa subjicit, quæ de Timotheo isto agentes superius^y apposuimus. “Invenio^z tamen in legenda sancti Timothei apostoli, quod venerit in Britanniam, et Lucium ejus gentis regem cum tota insula ad fidem Christi converterit. Et illud magis concordat legendæ sancti Lucii, quæ habetur in ecclesia Curiensi.”

**Final:** But that the gospel was first publicly received here under Lucius and Eleutherus is the unanimous opinion of our historians. And indeed, the Magdeburg historians report that it is written in the history of Timothy that Eleutherus himself also came to Britain to accomplish this work. They, however, seem to me to have drawn this not from any history of Timothy, but from the words of Nauclerus imperfectly understood. For he, treating this history of Lucius and Eleutherus, appends those words which I have set down above when discussing that Timothy. “I find however in the legend of the apostle Saint Timothy, that he came to Britain, and converted Lucius, the king of that people, along with the whole island, to the faith of Christ. And this agrees better with the legend of Saint Lucius, which is kept in the church of Chur.”

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: C is the most faithful to the Latin's clause order and keeps the definite/indefinite contrast of 'historia Timothei' (the history of Timothy) vs. 'historia aliqua Timothei' (any history of Timothy); I made two minimal edits: breaking the awkward colon+relative 'who, however, seem to me' into a new sentence ('They, however...') for 'qui... videntur' (subject = the Magdeburg historians), and rendering 'minus recte perceptis' as 'imperfectly understood' rather than 'incorrectly understood' ('minus recte' = less correctly, not wholly wrong). I preferred C over B chiefly because B spells the name 'Eleutherius', whereas the Latin is Eleutherus (Eleuthero/Eleutherum), and proper names must match.

## seg_p0094_fn_001

**Latin:** Vid. supr. cap. 3. pag. 49.

**Final:** See above, chapter 3, page 49.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin "Vid. supr. cap. 3. pag. 49." is a cross-reference: "Vid." = vide (see), "supr." = supra (above), "cap. 3" = chapter 3, "pag. 49" = page 49. Candidates A and C are identical and correctly expand the abbreviations into modern scholarly English with the numerals matching the Latin exactly.

## seg_p0094_fn_002

**Latin:** Naucler. chronograph. volum. 2. generat. 6.

**Final:** Nauclerus, Chronographia, volume 2, generation 6.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: A bibliographic citation of Johannes Nauclerus. The Latin abbreviations expand to Chronographia (title), volumen 2, generatio 6 (Nauclerus's work is organized into numbered 'generations'). The Latin prints no quotation marks, so C's rendering—which sets the title plain rather than in quotes (A/B)—correctly preserves the punctuation of the source.

## seg_p0094_fn_003

**Latin:** Demochar. de Missa, tom. 2. cap. 37.

**Final:** Demochares, On the Mass, volume 2, chapter 37.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin 'Demochar. de Missa, tom. 2. cap. 37.' is a bibliographic citation: author (Demochares, expanded from the abbreviation 'Demochar.'), title 'de Missa' = On the Mass, 'tom. 2' = volume 2, 'cap. 37' = chapter 37. B is preferred because the Latin contains no quotation marks, so none should be added around the title; a work title set off by nothing is the cleanest scholarly rendering here. 'volume 2' spells out 'tom.' more transparently than C's 'vol. 2'.

## seg_p0094_s0001

**Latin:** Ubi Timotheum, non Eleutherum in Britanniam venisse significare voluit Nauclerus: quod Curiensis ecclesiæ annalibus magis convenit, in quibus Lucius Timothei discipulus statuitur. “Hic beati Timothei D. Pauli discipuli instructione ad fidem religionemque Christi inductus est: ut videas quam mature illud regnum ad Christum concesserit.” inquit Petrus Cratepolius, in libello de sanctis Germaniæ, et author antiquior, Notkerus Balbulus, in martyrologio, ad VIII. Kalend. Junii: “Romæ, Eleutherii papæ, qui sedit in episcopatu annis quindecim, et accepit epistolas a Lucio Britannorum rege, ut per ejus mandatum fieret Christianus. Quod et factum refertur per Timotheum virum sanctum.” Sed quisnam ille Timotheus fuerit, Notkerus non explicat: an diaconus, cujus memoriam in Britannia ad XII. Kalendas Junii celebrari, idem author est; an vero presbyter, cujus ipse ad XII. Kalendas Julii ita meminit: “Romæ depositio beati Novati, fratris Timothei presbyteri; qui a beatis apostolis eruditi sunt:” de quo in superioribus satis multa diximus.

**Final:** Here Nauclerus meant to indicate that it was Timothy, not Eleutherus, who came to Britain — which agrees better with the annals of the church of Chur, in which Lucius is set down as a disciple of Timothy. "He was brought to the faith and religion of Christ by the instruction of blessed Timothy, the disciple of St. Paul: so that you may see how early that kingdom went over to Christ," says Peter Cratepolius, in his tract on the saints of Germany; and an older author, Notker Balbulus, in his martyrology, at the eighth of the Kalends of June (25 May): "At Rome, of Eleutherius the pope, who sat in the episcopate fifteen years, and received letters from Lucius, king of the Britons, that by his command he might become a Christian. And this is reported to have been accomplished through Timothy, a holy man." But just who that Timothy was, Notker does not explain: whether the deacon, whose memory the same author attests is celebrated in Britain at the twelfth of the Kalends of June (21 May); or indeed the presbyter, whom he himself mentions thus at the twelfth of the Kalends of July (20 June): "At Rome, the deposition of blessed Novatus, brother of Timothy the presbyter; who were taught by the blessed apostles" — concerning whom I have said a good deal above.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: C is the most faithful: it keeps the Latin calendar reckoning (VIII/XII Kal.) while adding the modern equivalents (25 May = VIII Kal. Jun., 21 May = XII Kal. Jun., 20 June = XII Kal. Jul., all correct by inclusive counting), renders 'depositio' as the technical 'deposition', and preserves the plural 'eruditi sunt' ('who were taught'). My one edit restores the name as the Latin spells it: Ussher writes 'Eleutherum' (= Eleutherus) in his own prose, but the Notker martyrology he quotes reads 'Eleutherii papæ' (= Eleutherius), so the form inside the quotation is corrected to 'Eleutherius' to match the source exactly.

## seg_p0094_s0002

**Latin:** Marcellum, qui ab anno salutis CXCI. usque ad CCXX. Tungrorum episcopus fuisse dicitur, “Lucium^a Britanniæ principem tota cum gente prædicatione sua permovisse,” in Tungrensium episcoporum indiculo refert Antonius Monchiacenus Demochares. De eodem Marcello, ex chronicis Tungrensium, similia refert Nussiensis monachus in magno chronico Belgico a Johanne Pistorio edito: “Iste prædicavit ultra mare: et obtinuit ut Lucius rex Britanniæ mandarit Eleutherio papæ, quod cum gente sua vellet baptiſari. Ex eo tempore proventus eccleſiarum Tungrenſium putatur proveniſſe ex Anglia.” In Trevirenſium vero archiepiſcoporum catalogo, quem Petrus Cratepolius concinnavit, idem “ Lucius Britanniæ rex, sancti Timothei apostoli Pauli discipuli eruditione ad religionem Christi inductus; et jam factus Christianus, ab hoc Marcello,” sive Marcellino, Tungrorum æque ac Trevirorum episcopo, baptizatus fuisse scribitur.

**Final:** Antonius Monchiacenus Demochares reports, in his short list of the bishops of Tongeren, that Marcellus, who is said to have been bishop of Tongeren from the year of salvation 191 up to 220, "moved Lucius, prince of Britain, together with his whole people, by his preaching." Concerning the same Marcellus, drawing on the chronicles of Tongeren, the monk of Neuss reports similar things in the Great Belgic Chronicle edited by Johannes Pistorius: "He preached beyond the sea, and brought it about that Lucius, king of Britain, sent word to Pope Eleutherius that he, together with his people, wished to be baptized. From that time the revenues of the churches of Tongeren are thought to have come from England." But in the catalogue of the archbishops of Trier, which Petrus Cratepolius compiled, the same "Lucius, king of Britain, led to the religion of Christ by the instruction of Saint Timothy, a disciple of the apostle Paul; and already made a Christian, by this Marcellus," or Marcellinus, bishop of Tongeren as well as of Trier, is recorded to have been baptized.

- Base: composite · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin closes the third quotation after "ab hoc Marcello," so "by this Marcellus," must stay inside the quote while the reporting verb "baptizatus fuisse scribitur" stays outside it — A wrongly splits the one quote into two pairs, C closes the quote too early (before "ab hoc Marcello"), and B traps the main verb inside the quote, leaving its clause without a predicate; I took B's accurate quote boundary and moved the verb out as C's structure allows. I also dropped the double quotes A and B add around the chronicle title, which the Latin does not print, and used C's clean rendering of "obtinuit ut ... mandarit ... quod ... vellet baptizari."
- Issue on gemini31 `by the instruction of Saint Timothy, a disciple of the apostle Paul; and already made a Christian, is written to have been baptized` → **reject** [judge severity: minor]: The Latin prints a semicolon after 'inductus'; retaining it is faithful. The real fault is not the semicolon but that B keeps the predicate inside the quote; once the verb is moved outside, the semicolon cleanly separates two coordinate modifiers of Lucius.
- Issue on gemini31 `is written to have been baptized by this Marcellus` → **accept** [judge severity: minor]: Genuine: 'baptizatus fuisse scribitur' sits outside the closing quote in the Latin, so this verb must not be inside the quotation; I moved it out and rendered 'scribitur' as the smoother 'is recorded to have been baptized.'
- Issue on gpt61sol `already a Christian," is said to have been baptized "by this Marcellus,"` → **accept**: Unflagged but real: the Latin has a single quotation pair from 'Lucius' to 'ab hoc Marcello,'; A invents a second pair, adding quotation marks the Latin does not have.
- Issue on opus48 `and now become a Christian," was baptized by this Marcellus` → **accept**: Unflagged but real: C closes the quote before 'ab hoc Marcello,' pushing 'by this Marcellus' outside the quotation, whereas the Latin's closing mark comes after 'Marcello.'

## seg_p0095_fn_001

**Latin:** Rad. Nig. chron. ann. Mund. 5358.

**Final:** Ralph Niger, Chronicle, year of the world 5358.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin is a marginal source citation: "Rad. Nig. chron. ann. Mund. 5358." = Ralph (Radulphus) Niger, Chronicle (chron.), anno Mundi 5358. I capitalize the work title "Chronicle" (A) but lowercase "year of the world" since anno Mundi is a dating formula, not a proper title; the numeral 5358 and name are preserved exactly.
- Issue on gpt61sol `"Chronicle"` → **reject**: No judge claim, but C adds quotation marks the Latin does not have around 'chron.'; per the quotation rule only marks present in the Latin may appear, so the added quotes are wrong.

## seg_p0095_fn_002

**Latin:** Chronic. Holland. lib. 2. cap. 1.

**Final:** Chronicle of Holland, book 2, chapter 1.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Chronic. Holland. lib. 2. cap. 1." is a source citation: abbreviated "Chronicon Hollandiae" plus "liber 2, caput 1". Candidates A and C render it correctly; I chose A (identical to C). Candidate B wrongly adds quotation marks the Latin does not have.
- Issue on gpt61sol `"Chronicle of Holland"` → **reject**: No judge flagged this, but the Latin has no quotation marks; added quotes violate the rule to keep punctuation matching the Latin.

## seg_p0095_s0001

**Latin:** Radulphus Niger in chronico^b, ait Eleutherium “ misisse prædicatores in Angliam, Dinan et Fagan atque Aaron, petente rege Britonum Lucio.” Johannes Castorius, et chronica Britonum abbreviata; “ Papam misisse in Britanniam duos religiosos doctores, Faganum et Dimianum (sive Dumianum) et plures alios.” In magna etiam Wintoniensis ecclesiæ tabula, ex Gilda, Beda et Moracio refertur; “ a Fagano et Damiano pontificibus, doctoribus et monachis, qui missi erant a Romano sanctissimo patriarcha Eleutherio in totius Albionis provinciam, regem illius prænominatum Lucium cum tota sibi subjecta familia baptismatis unda salutifera aspersum esse.” Petrus Equilinus^c in sanctorum catalogo, ait “ Papam misisse duos religiosos viros, videlicet Faganum et Damianum; qui regem prædictum et populum converterunt.”

**Final:** Ralph Niger, in his chronicle, says that Eleutherius “sent preachers into England—Dinan and Fagan and Aaron—at the request of Lucius, king of the Britons.” John Castorius, and the abridged chronicle of the Britons, say “that the Pope sent into Britain two religious teachers, Faganus and Dimianus (or Dumianus) and several others.” Likewise, in the great tablet of the church of Winchester, it is reported from Gildas, Bede, and Moracius “that by Faganus and Damianus—bishops, teachers, and monks who had been sent by the most holy Roman patriarch Eleutherius into the province of all Albion—the aforesaid king of that land, Lucius, together with the whole household subject to him, was sprinkled with the saving water of baptism.” Peter of Equilio, in his catalogue of the saints, says “that the Pope sent two religious men, namely Faganus and Damianus, who converted the aforesaid king and people.”

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: Candidate B is accurate throughout: it keeps the Latinate forms the Latin inflects (Faganus/Damianus for Faganum/Damiano) while preserving the indeclinable “Dinan and Fagan and Aaron,” renders “pontificibus” as bishops, “totius Albionis provinciam” as province of all Albion, and the baptism clause faithfully. The only flaw was its rendering of “Petrus Equilinus” as “Peter de Natalibus (of Equilio)”—a byname not in the Latin—so I replaced it with “Peter of Equilio,” matching the Latin “Equilinus.”
- Issue on gpt61sol `Peter de Natalibus` → **accept** [judge severity: minor]: Latin prints “Petrus Equilinus”; “de Natalibus” is a substitute byname not in Ussher's text, so the name form does not match.
- Issue on gemini31 `John Castor` → **accept** [judge severity: minor]: Latin reads “Johannes Castorius”; dropping the -ius to “Castor” alters the proper name as printed.

## seg_p0095_s0002

**Latin:** Novum quoque martyrologium Romanum; (in aliis enim martyrologiis, quæ bene multa tum impressa tum manuscripta consului, illud non invenio :) ad VII. Kalendas Junii, in Eleuthero horum memoriam ita celebrat. “ Sanctos Damianum et Fugatium in Britanniam misit; qui Lucium regem una cum uxore ac toto fere populo baptizarunt:” vel, ut Petri Galesinii editio habet: “ Britanniam insulam, Lucii regis rogatu, per Fugatium et Damianum legatos, fidei sacris instituit.” Et istis duobus opus hoc attribuunt etiam Johannes Gerbandus Leydensis^d, Platina, Philippus Bergomensis, Sabellicus, Nauclerus, Hector Boethius, Polydorus Vergilius, Johannes Lelandus, Nicolaus Harpsfeldius, et alii recentiores.

**Final:** The new Roman martyrology too—for in other martyrologies, a good many of which I have consulted, both printed and manuscript, I do not find it—at the seventh of the Kalends of June, under Eleutherius, celebrates their memory thus: “He sent Saints Damianus and Fugatius into Britain, who baptized King Lucius together with his wife and almost the whole people”; or, as the edition of Pietro Galesini has it: “At the request of King Lucius, he instructed the island of Britain in the sacred rites of the faith through the legates Fugatius and Damianus.” And this work is likewise attributed to these two by Johannes Gerbandus of Leyden, Platina, Philippus of Bergamo, Sabellicus, Nauclerus, Hector Boece, Polydore Vergil, John Leland, Nicholas Harpsfield, and other more recent writers.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C is the cleanest faithful rendering: it keeps the Latin name-forms 'Damianus'/'Fugatius' in the order each quote prints them ('Damianum et Fugatium' vs. 'Fugatium et Damianum'), preserves the Roman date formula 'ad VII. Kalendas Junii', and keeps Ussher's curly quotation marks. I made two minimal fixes: 'Gerbrandus'→'Gerbandus' to match the printed 'Gerbandus Leydensis', and 'the other'→'other' for 'in aliis enim martyrologiis'.
- Issue on gemini31 `at the seventh of the Kalends of June` → **reject** [judge severity: minor]: Faithful to 'ad VII. Kalendas Junii'; the Roman date formula is standard scholarly English and the rule requires matching the Latin, not converting to '26 May'.
- Issue on gemini31 `Johannes Gerbrandus of Leiden` → **accept** [judge severity: minor]: Latin prints 'Gerbandus'; inserting 'r' to make 'Gerbrandus' alters the proper name as Ussher set it. Same error unflagged in C, which I corrected.
- Issue on gemini31 `Johannes Gerbrandus of Leiden` → **accept** [judge severity: minor]: Duplicate of the Gerbandus/Gerbrandus point; proper name must match the printed Latin.

## seg_p0095_s0003

**Latin:** Guilielmus Malmesburiensis, in libro de antiquitate Glastoniensis monasterii: “ Venerunt Eleutherio mittente prædicatores Britanniam duo viri sanctissimi, Phaganus videlicet atque Deruvianus; prout charta sancti Patricii gestaque Britannorum testantur.” Et ita quidem in epistola B. Patricio attributa appellantur isti: sicut etiam in magna Glastoniensis ecclesiæ tabula, et Glastoniensis monasterii libris a Johanne Tinmuthensi et Jo. Capgravio in vita B. Patricii citatis. In gestis vero Britannorum a Galfrido Monemuthensi editis, quem etiam sequuntur Rogerus de Wendover, Ponticus Virunnius, et alii: “ Faganus^e et Duuianus, (sive Dwianus)” nominantur. “ Dwywan et Fagan” vocat vetus chronicon, lingua Cambro-Britannica conscriptum: “ Dunyanum et Figinum,” Petrus de Langetofte, in chronico Britanniæ quod carmine Gallico exaravit: “ Fagan et Diman,” Robertus Glocestrensis in historia regum Angliæ Henrici III. temporibus edita: “ Dunian et Fagan episcopos,” Lazimonus in historia Britonum quæ antiquissima lingua Anglicana scripta legitur: “ Euganum^f et Dumanum flamines,” chronicon S. Martini de Dover: “ Fagatium et Dumianum (vel Dunmanum) presbyteros,” Thomas Rudburnus senior in minore chronico.

**Final:** William of Malmesbury, in his book on the antiquity of Glastonbury monastery: “At the sending of Eleutherius there came into Britain as preachers two most holy men, namely Phaganus and Deruvianus, as the charter of Saint Patrick and the deeds of the Britons attest.” And they are indeed so named in the epistle attributed to Blessed Patrick, as also in the great tablet of the church of Glastonbury and in the books of Glastonbury monastery cited by John of Tynemouth and John Capgrave in the life of Blessed Patrick. But in the deeds of the Britons published by Geoffrey of Monmouth—whom Roger of Wendover, Ponticus Virunnius, and others also follow—they are named “Faganus and Duvianus (or Dwianus).” An old chronicle written in the Cambro-British tongue calls them “Dwywan and Fagan”; “Dunyanus and Figinus,” Peter de Langtoft, in the chronicle of Britain which he composed in French verse; “Fagan and Diman,” Robert of Gloucester in his history of the kings of England published in the time of Henry III; “the bishops Dunian and Fagan,” Layamon in his history of the Britons, which is read as written in the most ancient English tongue; “the flamens Euganus and Dumanus,” the chronicle of St Martin of Dover; “the presbyters Fagatius and Dumianus (or Dunmanus),” Thomas Rudborne the elder in his lesser chronicle.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: B is the only candidate that is both accurate and complete: it keeps 'in vita B. Patricii' singular ('the life of Blessed Patrick'), preserves the Latin distinction between 'sancti' Patricii (Saint) and 'B.' Patricio (Blessed), renders 'lingua Cambro-Britannica' literally, and keeps each source's name-form distinct. C was rejected because it anglicizes the quoted variants (Phaganus→Phagan, Faganus→Fagan), which destroys the onomastic point of the passage, since Robert of Gloucester actually reads 'Fagan.'
- Issue on gpt61sol `in their lives of Saint Patrick` → **accept** [judge severity: minor]: 'in vita B. Patricii' is singular; A wrongly pluralizes to 'lives,' and also flattens 'B.' (Beatus/Blessed) to 'Saint.'
- Issue on gemini31 `which is read written in the most ancient English language` → **accept** [judge severity: minor]: 'read written' is a genuinely stilted literal of 'scripta legitur'; minor, sense preserved, but B's 'read as written' is the better scholarly rendering.

## seg_p0096_fn_001

**Latin:** Fugianus et Damianus ab oratoribus regis Angliæ in concilio Basiliensi appellantur.

**Final:** They are called Fugianus and Damianus by the envoys of the king of England at the Council of Basel.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The verb is passive 'appellantur' with 'Fugianus et Damianus' as predicate names, so the implied subject (the preachers earlier named Faganus/Duvianus) 'are called Fugianus and Damianus'; B preserves this passive structure correctly, needing only 'orators' changed to 'envoys'. A recasts it loosely ('are the names used by') and C inverts the voice to active, neither matching the Latin as closely as the minimally-edited B.
- Issue on gemini31 `orators` → **accept** [judge severity: minor]: 'oratoribus regis Angliæ' are the king's diplomatic representatives at a council; 'envoys'/'ambassadors' conveys this in modern scholarly English, 'orators' is archaic and misleading here.

## seg_p0096_fn_002

**Latin:** Fugatium et Damianum Robertus Antissioderensis monachus, fol. 39. b.

**Final:** Robert, monk of Auxerre, [calls them] Fugatius and Damianus, fol. 39. b.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin has no finite verb — the accusatives 'Fugatium et Damianum' depend on an elided verb of naming — so B's bracketed editorial supply '[calls them]' is the most honest rendering; A supplies 'names them' unbracketed and C drops the bracket. I restored the folio reference to the exact printed form 'fol. 39. b.', which B compressed to '39b' and C silently reinterpreted as '39v'.
- Issue on opus48 `fol. 39b` → **accept**: Latin prints 'fol. 39. b.'; numerals/references must match exactly, so the compressed form is edited back.
- Issue on gpt61sol `fol. 39v` → **accept**: 'v' (verso) silently reinterprets the printed 'b'; the exact form must be preserved.

## seg_p0096_fn_003

**Latin:** In chartis abbatiæ B. Mariæ juxta Dublin, an. 1312. conspicitur sigillum
Radulphi de sancto Fagano.

**Final:** In the charters of the abbey of Blessed Mary near Dublin, in the year 1312, the seal of Ralph of St. Fagan is seen.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: Candidate A is cleanest and most literal in word order and voice ('conspicitur sigillum' = 'the seal... is seen'); I made the single needed fix, 'B. Mariæ' = 'Beatæ Mariæ' = 'Blessed Mary', not 'St. Mary' (which would render Sanctæ). The name is consistently anglicized ('Radulphi de sancto Fagano' → 'Ralph of St. Fagan'), avoiding C's half-translated 'Ralph de Sancto Fagano' and B's untranslated 'Radulphus'.

## seg_p0096_fn_004

**Latin:** Baron. ann. 185. sec. 4.

**Final:** Baronius, Annals, year 185, section 4.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin is a bare citation: 'Baron.' = Baronius (the standard expansion of the author of the Annales Ecclesiastici), 'ann. 185' = year 185 of the annal, 'sec. 4' = section 4. Candidate B expands the abbreviations cleanly into modern scholarly form without the unneeded quotation marks of A or the untranslated abbreviations of C.

## seg_p0096_s0001

**Latin:** Nos alterum, (quem ab aliis Fugatium, Fagatium, Fagaunum, Foganum, Fuganum, Euganum, Figinum appellatum invenimus) plurimorum authorum consensum secuti, Faganum^g nominamus: alterum vero (quem, majori adhuc varietate, Damianum, Dumianum, Dunanum, Dumanum, Duuianum, Divianum, Dunianum, Dimianum, Diwanum, Dimanum, Diunamum, Divinianum, et Donatianum^h etiam vocatum comperimus) Britannica nomenclatura Dwywan sive Duvianum appellandum censemus, quomodo et Wintoniensem quendam episcopum Arthuri regis temporibus nuncupatum fuisse Britannica^i refert historia. Quod enim Johannes Stowæus in Anglicis suis annalibus mihi persuaserat apud Somersettenses in decanatu de Dunstor ecclesiam parochialem adhuc manere S. Deruviani nomine insignitam: re diligentius exquisita falsum esse comperi; atque a S. Decumano Britanno, cujus apud Johannem Tinmuthensem et Capgravium vita extat, et ædem illam, et ad quem ea spectat viculum^k, communem appellationem accepisse. Nec quod audivisse se scribit Nicolaus^l Harpsfeldius, in Cambria quoque extare templum Fugacii et Damiani memoriæ dicatum majorem fidem mereri arbitror.

**Final:** Following the consensus of most authors, I name the one Faganus (whom I find called by others Fugatius, Fagatius, Fagaunus, Foganus, Fuganus, Euganus, Figinus); but the other (whom I find called, with even greater variety, Damianus, Dumianus, Dunanus, Dumanus, Duuianus, Divianus, Dunianus, Dimianus, Diwanus, Dimanus, Diunamus, Divinianus, and even Donatianus) I consider should be called by the British nomenclature Dwywan or Duvianus, just as the British history records that a certain bishop of Winchester was so named in the time of King Arthur. For as to what John Stow had persuaded me in his English annals, that a parish church still remains in Somerset in the deanery of Dunstor distinguished by the name of St. Deruvianus: having investigated the matter more diligently, I found it to be false, and that both that church and the village to which it belongs received their common name from the British St. Decumanus, whose life is extant in John of Tynemouth and Capgrave. Nor do I think that what Nicholas Harpsfield writes he had heard, that there is also a church in Wales dedicated to the memory of Fugacius and Damianus, deserves greater credit.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: A is the cleanest base: it keeps Ussher's parentheses, renders both full variant-name lists exactly (7 and 13 names, accusative→nominative), and adds nothing not in the Latin. I made two minimal fixes: 'Dunster'→'Dunstor' to match the Latin spelling 'de Dunstor', and 'was named'→'was so named' to make 'nuncupatum fuisse' clearly refer back to the name Dwywan/Duvianus.
- Issue on gpt61sol `was also named in King Arthur's time` → **accept** [judge severity: minor]: Genuine minor ambiguity: 'nuncupatum fuisse' means the Winchester bishop was *so* called (i.e. Dwywan/Duvianus); 'named' without 'so' can read as 'appointed'. Also B wrongly adds quotation marks around 'Annals' that the Latin ('annalibus') does not have.

## seg_p0097_fn_002

**Latin:** Histor. ecclesiast. Anglican. lib. 1. cap. 3.

**Final:** "Ecclesiastical History of England", book 1, chapter 3.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Histor. ecclesiast. Anglican." expands to "Historia ecclesiastica Anglicana"; "Anglicana" is a territorial adjective best rendered "of England" (candidates B/C) rather than "of the English" (A), which imports the "gentis Anglorum / people" sense Ussher's adjective does not carry. The numerals lib. 1 / cap. 3 are preserved as book 1, chapter 3.

## seg_p0097_fn_003

**Latin:** Histor. Britan. lib. 2. cap. 1.

**Final:** British History, book 2, chapter 1.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin "Histor. Britan." expands to Historia Britannica, with Britannica an adjective agreeing with Historia, so the literal "British History" (candidate A) is the right rendering; "lib. 2. cap. 1." = book 2, chapter 1. I dropped the quotation marks all candidates added because the Latin citation contains none, and the rule forbids introducing quotation marks the Latin does not have.
- Issue on gpt61sol `History of the Britons` → **reject**: No judge claim, but noted: "Britan." is the adjective Britannica, not the genitive plural Britonum ("of the Britons"); A/C render the adjective correctly.

## seg_p0097_fn_004

**Latin:** Supra, pag. 53.

**Final:** Above, p. 53.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Supra, pag. 53." is a cross-reference; "Supra" = "Above", "pag." = the abbreviated "p.", and the numeral 53 matches exactly. A and B render it identically with the conventional scholarly abbreviation; C spells out "page", which is acceptable but less idiomatic for this abbreviated Latin citation.

## seg_p0097_s0001

**Latin:** Res ab his in Britannia gestas, Galfridus^m Monemuthensis sic exposuit. " Beatus pontifex comperta regis devotione, duos religiosissimos doctores Faganum et Duvianum ad illum misit: qui verbi Dei incarnationem prædicantes, ipsum baptismate sacro abluerunt et ad Christum converterunt. Nec mora, concurrentes undique nationum populi, regis exemplum insequuntur; eodemque lavacro mundati cœlesti regno restituuntur. Beati igitur doctores cum per totam fere insulam paganismum delevissent; templa quæ in honore plurimorum Deorum fundata fuerant, uni Deo ejusque sanctis dedicaverunt, diversisque cœtibus ordinatorum repleverunt." Galfridum hic præter alios sequitur Rogerus de Wendover, ut Rogerum Matthæus uterque Parisiensis et Westmonasteriensis; in quibus tamen illud concoquere non possumus; quod " concurrerint ad baptismum nationes diversæ, regis exemplum sequentes, ita ut in brevi nullus infidelis remaneret:" et quod dicti " Doctores per totam Britanniam paganismum deleverint:" quanquam id ipsum longe ante a Ninio Britanno traditum ostenderimus; " Lucium^n Britannicum regem, cum omnibus regulis totius Britannicæ gentis, baptismum suscepisse."

**Final:** Geoffrey of Monmouth set forth the deeds done by these men in Britain as follows: "The blessed pontiff, having learned of the king's devotion, sent to him two most religious teachers, Faganus and Duvianus, who, preaching the incarnation of the Word of God, washed him in holy baptism and converted him to Christ. Without delay, the peoples of the nations, flocking together from every side, followed the king's example; and, cleansed by the same washing, they were restored to the heavenly kingdom. The blessed teachers, therefore, when they had destroyed paganism throughout almost the whole island, dedicated to the one God and his saints the temples that had been founded in honour of a great many gods, and filled them with various companies of ordained men." Here Roger of Wendover follows Geoffrey above others, as both Matthews—of Paris and of Westminster—follow Roger; yet in them I cannot accept this: that "diverse nations flocked to baptism, following the king's example, so that in a short time no unbeliever remained," and that the said "teachers destroyed paganism throughout all Britain"—although I have shown that this very thing was recorded long before by Nennius the Briton, namely that "Lucius, the British king, together with all the petty kings of the whole British people, received baptism."

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C is the most literal and complete rendering (keeps 'peoples of the nations'/'nationum populi', 'throughout almost the whole island', and the correct quotation structure); I made one minimal accuracy edit, 'many gods' → 'a great many gods', because 'plurimorum Deorum' is the superlative of multus and 'many' understates it. I retained C's 'above others' for 'præter alios', which idiomatically means 'beyond/above the rest'.
- Issue on gemini31 `many gods` → **accept** [judge severity: minor]: 'plurimorum' is the superlative of multus ('very many / a great many'); 'many' understates it. The same miss is in A and C, so I corrected it in the final text.
- Issue on opus48 `follows Geoffrey above others` → **reject** [judge severity: minor]: 'præter alios' is the standard idiom 'beyond/above the rest, more than the others'; 'above others' captures this comparative emphasis correctly, whereas 'among others' loses it.

## seg_p0097_s0002

**Latin:** Similiter historiæ archiepiscoporum Eboracensium author: “ Lucius^o cum universis regulis Britanniæ fidem Christi suscepit et baptismi sacramentum, per ministerium doctorum venerabilium Fagani et Dimiani.” Ponticus Virunnius, historiæ Britannicæ libro quarto: “Lucium baptizarunt, et omnes gentes Britanniæ: et diversis cœtibus ordinatorum insulam replevere, Diis gentilium expulsis et superstitionibus multis.” Hector Boethius, Scotorum historiæ libro quinto: “ Regem cum tota domo et populo pene universo baptismatis sacramento insigniverunt.”

**Final:** Similarly the author of the "History of the Archbishops of York": "Lucius, together with all the petty kings of Britain, received the faith of Christ and the sacrament of baptism, through the ministry of the venerable teachers Faganus and Dimianus." Ponticus Virunnius, in the fourth book of his "British History": "They baptized Lucius, and all the peoples of Britain; and they filled the island with various companies of ordained men, once the gods of the gentiles and many superstitions had been driven out." Hector Boece, in the fifth book of his "History of the Scots": "They marked the king, together with his whole household and almost the entire people, with the sacrament of baptism."

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C is the most faithful: it renders the ablative absolute "Diis gentilium expulsis et superstitionibus multis" passively ("once... had been driven out"), whereas A ("expelling") and B ("having expelled") wrongly make it an active participle with the baptizers as subject. C also keeps the Latin names "Faganus and Dimianus" (matching "Fagani et Dimiani") rather than B's anglicized "Fagan and Dimian," and renders "ordinatorum" as "ordained men" rather than A's interpretive "clergy."

## seg_p0098_fn_001

**Latin:** Petrus Merssæus Cratepolius, in Trevirensium archiepiscoporum catalogo,
de Lucio. “Ejus opera Britannia magna ex parte fidem Christi profiteri cœpit.”

**Final:** Petrus Merssæus Cratepolius, in the catalogue of the archbishops of Trier, concerning Lucius: "By his effort, Britain in large part began to profess the faith of Christ."

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: A is the most faithful: it treats "magna ex parte" as the adverbial phrase it is ("in large part," modifying how Britain began to profess), and renders "Ejus opera" and "fidem Christi profiteri cœpit" exactly. B wrongly makes "magna ex parte" partitive of Britannia ("a large part of Britain") and dresses the descriptive phrase up as a quoted work-title; C adds "his" (not in the Latin) before catalogue.

## seg_p0098_s0001

**Latin:** Pseudo-Gildas poeta: Namque duos misit Præsul sanctissimus illuc Doctores fidei; qui sacri gurgitis unda Devotum mundent regem, regisque ministros.

**Final:** The poet Pseudo-Gildas: For the most holy prelate sent there two teachers of the faith, to cleanse with the water of the sacred stream the devout king and the king's ministers.

- Base: composite · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: I take C's accurate body — 'Præsul' as 'prelate', 'sacri gurgitis unda' as 'the water of the sacred stream' (gurges = flood/flowing water, not the vessel 'font'), and the full object 'regisque ministros' = 'and the king's ministers' — and restore the 'Pseudo-Gildas poeta:' attribution that C drops. The Latin prints no quotation marks, so none are added.
- Issue on gpt61sol `the sacred font` → **accept** [judge severity: minor]: 'gurges' is a flood/whirling flowing water, not 'fons'; 'font' narrows the image, though it is defensible in a baptismal sense.
- Issue on opus48 `For the most holy prelate` → **accept** [judge severity: major/minor]: C genuinely omits the attribution 'Pseudo-Gildas poeta:', leaving the verse's source unidentified; this must be restored.
- Issue on opus48 `For the most holy prelate` → **accept** [judge severity: major/minor]: Same genuine omission of 'Pseudo-Gildas poeta:'; confirmed against the Latin.

## seg_p0098_s0002

**Latin:** Exemplo verboque vocant ad præmia vitæ Totius regni populum; verique lavacri Unda purificant: et fana profana Deorum Sancta Deo sanctisque dicant; traduntque probatis Illa colenda viris, Christumque fidemque professis.

**Final:** By example and word they call the people of the whole kingdom to the rewards of life, and purify them with the water of the true laver; and they dedicate the profane shrines of the gods as holy to God and to the saints, and hand them over to be tended by approved men who have professed Christ and the faith.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: Base A, which renders every element faithfully: the proleptic "Sancta" as "as holy" (object of "dicant" with datives "Deo sanctisque"), the gerundive "colenda viris" as "to be tended by... men," and the perfect "professis" as "have professed." I changed A's "font" to "laver" for "lavacri," the more precise rendering of the baptismal lavacrum (the washing, not the basin). I rejected C because it adds opening and closing quotation marks absent from the printed Latin, drops "Sancta" entirely, and weakens the perfect "professis" to present "profess."

## seg_p0098_s0003

**Latin:** Brevius in libri argumento tota res hoc disticho comprehenditur: Lucius in Christum credit, Christoque dicatas Ecclesias dotat, distinctas ordinat urbes.

**Final:** More briefly, in the argument of the book the whole matter is comprised in this distich: Lucius believes in Christ, and endows the churches dedicated to Christ, and orders the distinct cities.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the closest literal rendering; I kept it but changed its ending 'establishes the cities as distinct sees' to 'orders the distinct cities,' since 'distinctas ordinat urbes' is literally 'orders/arranges the distinct cities' with no word for 'sees.' The printed Latin has no quotation marks around the distich (it simply follows a colon), so I added none, unlike B and C.
- Issue on gpt61sol `orders the cities in their several ranks` → **accept** [judge severity: minor]: 'distinctas' means distinct/separate; 'in their several ranks' imports a hierarchical ranking not in the adjective. Also B adds quotation marks the Latin lacks.
- Issue on opus48 `establishes the cities as distinct sees` → **accept**: 'urbes' is 'cities,' not 'sees'; 'sees' is an unwarranted interpolation, which is why I edited it out.
- Issue on gemini31 `"Lucius believes in Christ..."` → **accept**: C renders 'distinctas ordinat urbes' well but adds opening/closing quotation marks absent from the printed Latin.

## seg_p0098_s0004

**Latin:** Et in prosaica Galfridi epitome: “ Lucius baptisma sacrum recepit una cum suis subditis; quo facto templa idolorum soli Deo viventi dedicavit, ea ampliando ut decebat.” Radulphus de Diceto: “ Eleuther ergo misit Faganum et Diwanum, qui regem Lucium baptizaverunt, templa etiam quæ in honore plurimorum Deorum fundata erant, uni Deo dedicaverunt.” Johannes de Garlandia, libro quarto de triumphis Ecclesiæ: Lucius accivit rex ad baptisma Britannos Primitus, et patrios fecit abire Deos.

**Final:** And in Geoffrey's prose epitome: "Lucius received holy baptism together with his subjects; and when this was done, he dedicated the temples of the idols to the one living God, enlarging them as was fitting." Ralph de Diceto: "Eleutherus therefore sent Faganus and Diwanus, who baptized King Lucius, and also dedicated to the one God the temples that had been founded in honour of a great many gods." John of Garland, in book four of "On the Triumphs of the Church": King Lucius first summoned the Britons to baptism, and made the ancestral gods depart.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: B is the only clean candidate that keeps 'etiam' ('also') and correctly leaves the John of Garland verse WITHOUT quotation marks, since the Latin prints no quotes around 'Lucius accivit rex...' (C wrongly adds them). I edited B minimally: name forms to the Latin nominatives (Faganum/Diwanum/Eleuther -> Faganus/Diwanus/Eleutherus) to match the Latin, and 'many gods' -> 'a great many gods' to render the superlative 'plurimorum'.
- Issue on gemini31 `and dedicated to the one God the temples which had been founded` → **accept** [judge severity: minor]: Latin 'templa etiam quae' has 'etiam' ('also'); A drops it, B/C keep it correctly.
- Issue on gemini31 `in honor of many gods` → **accept** [judge severity: minor]: 'plurimorum' is superlative of 'multus'; 'many' understates it, so 'a great many gods' is more exact. Minor.

## seg_p0098_s0005

**Latin:** Regis Eleutherio festinat epistola papæ, Ut legatus ei dogmata sacra ferat.

**Final:** The king's letter hastens to Pope Eleutherius, that a legate might bring him the sacred doctrines.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin is an elegiac couplet with no quotation marks, so A is correct to carry none; B and C wrongly add quotes the Latin lacks. A faithfully renders 'Regis... epistola festinat' (the king's letter hastens), the dative 'Eleutherio papæ' (to Pope Eleutherius), and the purpose clause 'Ut legatus ei dogmata sacra ferat' (that a legate might bring him the sacred doctrines).
- Issue on gemini31 `"...doctrines."` → **reject**: No judge claim, but note: the Latin has no quotation marks, so B's added quotes are not warranted.
- Issue on gpt61sol `asking that a legate bring` → **reject**: No judge claim, but 'asking' over-interprets and C adds quotes absent from the Latin; 'ut... ferat' is a plain purpose clause.

## seg_p0098_s0006

**Latin:** Anno centeno nonagenoque beati Partus, templa Dei per sua regna novat.

**Final:** In the one hundred and ninetieth year of the blessed Nativity, he renews the temples of God throughout his realms.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: Started from B (correct number 'centeno nonageno' = 190, 'templa Dei per sua regna novat' = renews God's temples through his realms, and no quotation marks since the Latin prints none). Changed 'from the blessed Nativity' to 'of the blessed Nativity': 'beati Partus' is a genitive dating formula ('of the blessed Birth/Nativity'), so 'of' renders the case precisely while 'from'/'after' silently interpret it.
- Issue on gpt61sol `In the one hundred and ninetieth year after the blessed Nativity` → **reject**: No judge claim, but note: A adds quotation marks absent from the Latin and reads the genitive 'beati Partus' as 'after', an interpretive shift.
- Issue on gemini31 `of the blessed birth` → **reject**: 'Of' correctly renders the genitive, but 'birth' (lowercase) obscures the referent and C adds quotation marks the Latin lacks.

## seg_p0099_s0001

**Latin:** Prænominatos etiam antistites “in cathedralibus ecclesiis monachos cœlesti conversatione præditos introduxisse,” ex Girardo Cornubiensi de gestis Britonum libro primo capitulo octavo refert Wintoniensis ecclesiæ historiola.

**Final:** The short history of the church of Winchester also records, from Girard of Cornwall's "On the Deeds of the Britons," book 1, chapter 8, that the aforementioned bishops "introduced into the cathedral churches monks endowed with a heavenly way of life."

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: B is correct and complete: it renders the additive 'etiam' ('also'), keeps 'in cathedralibus ecclesiis' as 'the cathedral churches' without inserting a possessive, and retains the Latin name-form 'Girard of Cornwall' (Girardo Cornubiensi). I only lightly repositioned the attribution so 'from Girard of Cornwall ... book 1, chapter 8' reads as the single source citation it is in the Latin.
- Issue on opus48 `the aforementioned bishops` → **accept** [judge severity: minor]: 'etiam' is genuinely untranslated in A; it means 'also/furthermore' and links this report to the preceding account, so its omission is a real (minor) loss. B and C preserve it.
- Issue on gpt61sol `their cathedral churches` → **accept**: Though unflagged, C inserts a possessive 'their' with no basis in 'in cathedralibus ecclesiis' (no pronoun in the Latin); this is why I did not base on C.

## seg_p0099_s0002

**Latin:** Johannes Castorius sive Fiber, et chronica Britonum abbreviata, “in urbe Trinovantum (Londinensi sc.) baptizatum esse regem” tradunt, et “totam familiam suam, et postea majorem partem regni.” Et “de templis Deorum (inquit Fiber) statuerunt ecclesias unius Dei, id est, Jesu Christi: statuerunt etiam episcopos et presbyteros per omnes partes Britanniæ.”

**Final:** John Castorius, or Fiber, and the abridged chronicle of the Britons record that "the king was baptized in the city of Trinovantum (that is, London)," and "his whole household, and afterwards the greater part of the kingdom." And "from the temples of the gods (says Fiber) they established churches of the one God, that is, of Jesus Christ: they also appointed bishops and presbyters throughout all parts of Britain."

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: B is the only candidate that keeps the third quotation as the single span the Latin marks, with "(inquit Fiber)" inside it — A and C split that span and shift "says Fiber" outside the quotes, adding marks the Latin lacks. B also renders "de templis Deorum statuerunt ecclesias" literally ("from the temples of the gods they established churches") rather than A's interpretive "converted ... into," and keeps the genitive "Jesu Christi" as "of Jesus Christ" (A drops the "of"). I made two minimal edits to B: restored the printed proper name "Trinovantum" (B's "the Trinovantes" imports the tribe reading), and the colon before "they also" to match the Latin "Christi: statuerunt."
