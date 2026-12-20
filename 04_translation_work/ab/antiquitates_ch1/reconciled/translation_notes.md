# Antiquitates ch. 1 (pp. 32-45): reconciliation translation notes

103 units. Reconciler: Claude Opus 4.8 (slim session), shown three blind-labelled candidates (Opus 4.8, Gemini 3.1 Pro, GPT-6.1-Sol) and the other two judge families' issue lists for each. Decision text refers to the blind letters; the legend under each unit maps letters to models. Issue rulings are the reconciler's verdicts on judge claims, not independent verification.

## seg_p0032_fn_001

**Latin:** Act. cap. 17. ver. 30.

**Final:** Acts 17:30.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0032_fn_002

**Latin:** Apud Hieronymum ad Ctesiphontem advers. Pelag.

**Final:** In Jerome, to Ctesiphon against the Pelagians.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin "Apud Hieronymum ad Ctesiphontem advers. Pelag." is a citation: "In Jerome, to Ctesiphon against the Pelagians"; "advers. Pelag." abbreviates "adversus Pelagianos" (the standard title of Jerome's Ep. 133), so the plural "the Pelagians" is correct, not "Pelagius" (C). I took B but dropped its interpolated "Letter," which has no warrant in the Latin, and I added no quotation marks since the Latin prints none (A, C).
- Issue on gemini31 `Against Pelagius` → **reject**: No judge claim, but noting: "Pelag." = adversus Pelagianos (plural, the Pelagians), not the singular Pelagius; C is the weaker reading.

## seg_p0032_fn_003

**Latin:** Camden. Britann. pag. 47, 48. edit. Londini ann. 1607. Fr. Godwin. de convers. Britann. cap. 3. part. 23. apud quem Origenes pro Tertulliano est reponendus.

**Final:** Camden, "Britannia," pp. 47, 48, London edition, 1607. Francis Godwin, "On the Conversion of Britain," chapter 3, part 23, where Origen should be substituted for Tertullian.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: C is the cleanest scholarly rendering: it renders "apud quem" as "where" (natural for a bibliographical reference) and expands "Fr." to Francis. I keep the Latin's "pag. 47, 48" as "pp. 47, 48" rather than C's range "47–48" to match the Latin's listed pages, and keep "part. 23" as literal "part 23" and "reponendus" as "should be substituted."
- Issue on gemini31 `in whom` → **accept** [judge severity: minor]: "apud quem" here means "in whose work / where"; "in whom" is an awkward literal rendering avoided by C's "where."

## seg_p0032_fn_006

**Latin:** Ephes. cap. 2. ver. 12.

**Final:** Ephesians 2:12.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Ephes. cap. 2. ver. 12." is a scripture citation of Ephesians chapter 2, verse 12; all candidates render it correctly, but the fully expanded book name of A best fits modern scholarly English while preserving the exact numerals.

## seg_p0032_s0001

**Latin:** BRITANNICARUM ECCLESIARUM ANTIQUITATES.

**Final:** ANTIQUITIES OF THE BRITISH CHURCHES.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin title "Britannicarum Ecclesiarum Antiquitates" is "Antiquities of the British Churches" (genitive plural Britannicarum Ecclesiarum governed by Antiquitates); Latin has no articles, so the cleaner titular form without a leading "The" (A/B) is preferred over C's added "THE". The internal "the" before "British Churches" is required by English for the genitive phrase.

## seg_p0032_s0002

**Latin:** CAPUT I. Britanni ante acceptam fidem Christianam idololatræ. De apostolis, qui in Britannicis insulis evangelium primi prædicasse dicuntur : Jacobo Zebedæi, Simone Zelota, Simone Petro, et B. Paulo. De Aristobulo item, et Claudia Britanna.

**Final:** CHAPTER I. The Britons idolaters before they received the Christian faith. Concerning the apostles who are said to have first preached the gospel in the British Isles: James the son of Zebedee, Simon the Zealot, Simon Peter, and the blessed Paul. Likewise concerning Aristobulus and Claudia the British woman.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: B is the most faithful: it keeps both governing 'De' phrases as 'Concerning', renders 'B. Paulo' as 'the blessed Paul' (Beatus, not Sanctus/'St.' as C has), handles 'item' as 'Likewise', and preserves the verbless title structure of 'Britanni ... idololatræ' rather than supplying 'were' as A/C do. No edit needed.

## seg_p0032_s0003

**Latin:** PRISCÆ illius ignorantiæ^a temporibus, quæ salutarem Christi adventum præcesserunt, Britannos et Hibernos nostros communem reliquarum gentium sortem subiisse, id est, “fuisse^b absque Christo, alienos a republica Israelis, et extraneos quod ad fœdera promissionis attinet, spem non habentes, et sine Deo in mundo:” non est quod quisquam dubitet. “Neque enim Britannia fertilis provincia tyrannorum,” inquiebat olim impius Porphyrius^c, “et Scoticæ gentes omnesque usque ad oceanum per circuitum barbaræ nationes Moysen prophetasque cognoverant.” Neque minus falluntur viri^d docti, qui Britannos a Druydibus suis in unius Dei cultu semper institutos fuisse tradunt, quam nugatus est Postellus, quum ab Hebræis^e Hibernorum originem conatus est arcessere. Nam et Origenes^f, quem illi authorem citant, plane contrarium indicat, “terram Britanniæ ante adventum Christi in unius dei religionem” minime consensisse: nominatim vero Andrasten sive Andaten, Victoriæ deam, Dio Cassius^g, Apollinem et Dianam alii a Britannis coli consuevisse prodiderunt: et de eorum idolomania gentilis ipsorum Gildas tam clarum perhibet testimonium, ut res in quæstionem vocari non debeat. Sic enim ille: “Igitur omittens priscos illos communesquc cum omnibus gentibus errores, quibus ante adventum Christi in carne omne humanum genus obligabatur adstrictum; nec enumerans patriæ portenta ipsa diabolica, pene numero Egyptiaca vincentia, quorum nonnulla lineamentis adhuc deformibus intra vel extra deserta mœnia, solito more rigentia torvis vultibus intuemur: neque nominatim inclamitans montes ipsos, aut colles, vel fluvios, olim exitiales, nunc vero humanis usibus utiles, quibus divinus honor a cæco tunc populo cumulabatur, &c.” Ut de illorum temporum miserrima, et subsequentium felicissima conditione, in epitaphio Nepotiani B. Hieronymus pronuntiare non dubitaverit. “Ubi^h tunc totius orbis homines, ab India usque ad Britanniam, a rigida septentrionis plaga usque ad fervores Atlantici oceani tam innumerabiles populi, et tantarum gentium multitudines; Quam^i variæ linguis, habitu tam vestis et armis?

**Final:** No one should doubt that in the times of that ancient ignorance which preceded the saving advent of Christ, our Britons and Irish suffered the common lot of the rest of the nations, that is, "they were without Christ, alienated from the commonwealth of Israel, and strangers as regards the covenants of promise, having no hope, and without God in the world." "For neither Britain, a province fertile in tyrants," as the impious Porphyry once said, "nor the Scottish peoples, nor all the barbarous nations round about as far as the ocean, had known Moses and the prophets." And learned men who relate that the Britons were always instructed by their Druids in the worship of one God are no less mistaken than Postel was when he attempted to derive the origin of the Irish from the Hebrews. For Origen, whom they cite as an authority, indicates the exact opposite, that "the land of Britain before the advent of Christ" did not consent "to the religion of one God": but Dio Cassius specifically recorded that Andraste or Andate, the goddess of Victory, and others recorded that Apollo and Diana, were customarily worshipped by the Britons; and their own countryman Gildas provides such clear testimony concerning their idolatry that the matter ought not to be called into question. For he speaks thus: "Therefore, omitting those ancient errors common to all nations, by which all the human race was bound fast before the advent of Christ in the flesh; and not enumerating the diabolical monstrosities of my country, almost surpassing the Egyptian in number, some of which we still see with their deformed features within or without deserted walls, stiff with fierce expressions in their usual manner; nor specifically crying out against the mountains themselves, or the hills, or the rivers, once deadly but now useful for human needs, upon which divine honor was heaped by a then blind people, etc." So that the blessed Jerome did not hesitate to declare concerning the most wretched condition of those times, and the most happy condition of the subsequent ones, in the epitaph of Nepotian: "Where then were the men of the whole world, from India even to Britain, from the freezing region of the north even to the heat of the Atlantic ocean, such innumerable peoples, and multitudes of such great nations; however varied in languages, and in the style of their dress and arms?

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: Built on B, the only candidate that preserves the Latin's two-pair Porphyry quotation (quote, attribution outside, quote resumes) and that renders 'Scoticæ'/'Dio Cassius' faithfully. I removed B's spurious final closing quote: the Jerome quotation opens here ("Ubi tunc...") but the Latin prints no closing quote after 'armis?', so the unit must close with none. I also restored 'blessed' for 'B. Hieronymus' and adopted A's 'strangers as regards the covenants of promise' to capture 'extraneos quod ad fœdera promissionis attinet' literally.
- Issue on opus48 `the rigid region of the north` → **accept** [judge severity: minor]: 'rigida' is set against 'fervores Atlantici oceani'; it is climatic (cold/frozen), so 'rigid region' undertranslates. Final uses 'freezing region.'
- Issue on gpt61sol `the peoples of Ireland` → **accept** [judge severity: minor]: Latin is 'Scoticæ gentes'; the surface ethnonym should be rendered ('Scottish peoples'), not silently replaced with 'Ireland', per the proper-name rule. Also note C and A wrongly merge the two-part Porphyry quote and C drops/the-end handling aside, 'Cassius Dio' inverts the Latin 'Dio Cassius.'

## seg_p0033_fn_001

**Latin:** Camden. Hibern. pag. 726.

**Final:** Camden, Hibernia, p. 726.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin is a bibliographic citation; "Hibern." is an abbreviation of the proper title/section name Hibernia (Camden's part on Ireland), a proper name that must not be translated away into "Ireland" (rejecting A). The Latin has no quotation marks, so none should be added (rejecting C's added quotes); B renders the proper name and abbreviated "pag." as "p." correctly.

## seg_p0033_fn_002

**Latin:** Orig. in Ezechiel. homil. 4.

**Final:** Origen, on Ezekiel, homily 4.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin is a bare marginal citation with no quotation marks; "in Ezechiel." is simply the work-title formula "on Ezekiel," and "homil. 4" is the homily number. Candidate A renders this exactly without introducing punctuation the Latin lacks.
- Issue on gpt61sol `“Homilies on Ezekiel,”` → **reject**: No judge claim, but note: the Latin has no quotation marks, so adding them (and expanding 'in Ezechiel' to a quoted title) departs from the source; A is preferred.
- Issue on gemini31 `"Homilies on Ezekiel"` → **reject**: Same issue: quotation marks are not present in the Latin and should not be introduced.

## seg_p0033_fn_003

**Latin:** Xiphilin. epitom. in Neron. Vid. Cambden. in Somersetshire, pag. 170. et in Yorkshire, pag. 563. et Jo. Selden. ad marmora Arundelliana, pag. 176. Vid. Laurent. Pignor. Symbol. epistolic. cap. 23. pag. 77, 78.

**Final:** Xiphilinus, Epitome, on Nero. See Camden, on Somersetshire, p. 170, and on Yorkshire, p. 563; and John Selden, on the Arundel Marbles, p. 176. See Laurentius Pignorius, Symbolae epistolicae, chapter 23, pp. 77, 78.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin is a bare scholarly citation string with NO double quotation marks; B is the only candidate that adds none, correctly expands the abbreviations (Vid.=See, pag.=p., cap.=chapter), keeps the Latin work title Symbolae epistolicae in the nominative, and preserves the Latin's discrete page citation "77, 78" rather than collapsing it to a range. A and C wrongly inject quotation marks absent from the Latin, A changes "77, 78" to a range "77–78", and C mis-cases the title as genitive "Symbolarum Epistolicarum".

## seg_p0033_fn_004

**Latin:** Hieron. ad Heliodor. epist. 3.

**Final:** Jerome, to Heliodorus, letter 3.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin "Hieron. ad Heliodor. epist. 3." is a citation: author (Jerome), addressee (ad Heliodorum), work-type and number (epistola 3). C renders it in the Latin's own order with no added punctuation; B introduces double quotation marks the Latin does not have, and A reorders the addressee after the letter number.

## seg_p0033_fn_005

**Latin:** Æneid. lib. 8. ver. 723.

**Final:** Aeneid, book 8, line 723.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin is a bare citation ("Æneid. lib. 8. ver. 723.") with no quotation marks; candidate C renders it faithfully, expanding the abbreviations lib. and ver. to "book" and "line". Candidates A and B introduce double quotation marks around the title that the Latin does not have.

## seg_p0033_fn_006

**Latin:** Rom. cap. 16. ver. 25, 26.

**Final:** Rom. 16:25–26.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin prints an abbreviated scripture citation "Rom. cap. 16. ver. 25, 26."; keeping the abbreviated book name "Rom." (not expanding to "Romans") matches the Latin, and the consecutive verses 25, 26 are correctly given as the range 25–26 with a scholarly en-dash.

## seg_p0033_s0001

**Latin:** Piscium ritu ac locustarum, et velut muscæ et culices conterebantur; absque notitia enim sui Creatoris, omnis homo pecus est. Nunc vero passionem Christi, et resurrectionem ejus, cunctarum gentium et voces et literæ sonant.”

**Final:** They were being crushed in the manner of fish and locusts, and like flies and gnats; for without knowledge of his Creator, every man is a beast. But now the voices and writings of all peoples sound forth the passion of Christ and his resurrection.”

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: A is the strongest base: it alone keeps the imperfect/durative force of conterebantur ("were being crushed") and renders ritu as "in the manner of." I made one minimal edit to the final sentence: in the Latin "cunctarum gentium et voces et literæ sonant," the subject is voces et literæ and passionem/resurrectionem are the objects of sonant, so I restored that subject–object order (A had inverted it to "the passion... resound in the voices") and rendered sonant as "sound forth." Preserved the closing ” and ejus ("his resurrection").

## seg_p0033_s0002

**Latin:** Nam quum temporum plenitudo advenisset, “mysterium^k quod a temporibus seculorum tacitum fuit, factum est manifestum, et per Scripturas propheticas ex imperio æterni Dei ad obedientiam fidei omnibus gentibus declaratum.” Indeque iis qui in tenebris et umbra mortis erant positi, lumen illud gentibus patefaciendum aﬀulsit: de quo apud prophetam Deus; “Constitui^l te ut sis lux gentium, ut sis saluti usque ad ﬁnes terræ.” Christo enim apostolis suis imperante, ut^m profecti in mundum universum, prædicarent evangelium omni creaturæ; egressi illi prædicarunt ubique, ita ut nullum locum cœlesti doctrinæ occultum esse sinerent; “μὴ νήσους, μὴ ἤπειρον, μηδ' εἴτινα τρίτην ἀνθρώποις κατοικίαν ἡ φύσις ἐδίδου, non insulas, non continentem, non si quam tertiam habitationem hominibus natura concessit:” quemadmodum Gregorius^n Nyssenus loquitur. Atque ita completum est quod per Esaiam olim Deus prædixerat: “Mittam^o ex eis ad gentes in oceano, insulasque remotissimas, quæ non audiverant famam meam, neque viderant gloriam meam, ut indicent gloriam meam in gentibus.” Nam “verbum Dei,” Augustini verba hæc sunt^p, “non in sola continenti terra prædicatum est; sed etiam in insulis, quæ constitutæ sunt in medio mari: et ipsæ plenæ Christianis, plenæ sunt servis Dei. Non enim separat mare eum, qui fecerat mare.

**Final:** For when the fullness of time had come, “the mystery which had been kept silent for ages was made manifest and, through the prophetic Scriptures, by the command of the eternal God, was declared to all peoples to bring about the obedience of faith.” Thus that light, destined to be revealed to the Gentiles, shone upon those who had been placed in darkness and the shadow of death. God speaks of it through the prophet: “I have appointed you to be a light to the Gentiles, to bring salvation to the ends of the earth.” For when Christ commanded his apostles to go into all the world and preach the gospel to every creature, they went out and preached everywhere, allowing no place to remain untouched by the heavenly doctrine: “μὴ νήσους, μὴ ἤπειρον, μηδ' εἴτινα τρίτην ἀνθρώποις κατοικίαν ἡ φύσις ἐδίδου [neither islands nor mainland, nor any third dwelling place that nature might have granted humanity],” as Gregory of Nyssa puts it. Thus was fulfilled what God had foretold long before through Isaiah: “I will send some of them to the peoples in the ocean and to the most distant islands, which had not heard of my fame or seen my glory, to declare my glory among the peoples.” For “the word of God”—these are Augustine’s words—“has been preached not only on the mainland, but also on the islands situated in the midst of the sea; these too are full of Christians, full of servants of God. For the sea does not separate him who made the sea.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: A is the only candidate that correctly leaves the Augustine quotation open (the Latin prints no closing quote after 'qui fecerat mare'; B and C wrongly add one) and renders 'eum' as a simple singular object. I made one minimal fix—'sat' → 'had been placed' to match Ussher's actual verb 'erant positi' rather than the KJV echo—plus 'have not heard' → 'had not heard' for the pluperfect 'audiverant'.
- Issue on gpt61sol `those who sat in darkness and the shadow of death` → **accept** [judge severity: minor]: 'erant positi' = 'had been placed/set'; 'sat' imports KJV Luke 1:79. Corrected to 'had been placed'.
- Issue on gemini31 `to every creature; they went forth` → **reject** [judge severity: minor]: Ussher's Latin itself uses a semicolon ('omni creaturæ; egressi'); the rendering mirrors it and is not an error.
- Issue on gemini31 `nor if nature has granted any third habitation to men` → **reject** [judge severity: minor]: Clunky but an accurate literal rendering of the conditional 'non si quam... natura concessit'; no meaning error.
- Issue on opus48 `them from him` → **accept** [judge severity: major]: 'Non enim separat mare eum' has 'eum' as sole singular object; 'them from' invents extra syntax. Genuine mistranslation.
- Issue on opus48 `[neither the islands, nor the mainland, nor any third dwelling-place that nature had granted to humankind]` → **reject** [judge severity: minor]: The Latin 'non insulas... concessit' is Ussher's own Latin, which is to be translated into English; the bracketed English is that translation, not an omission. Only the Greek must be kept verbatim.

## seg_p0034_fn_001

**Latin:** Esai. cap. 49. ver. 6. Act. cap. 13. ver. 47.

**Final:** Isa. 49:6; Acts 13:47.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin is a bare scripture citation, 'Esai. cap. 49. ver. 6. Act. cap. 13. ver. 47.' = Isaiah 49:6 and Acts 13:47. The chapter/verse numerals match exactly; I keep the abbreviated book names ('Isa.', 'Acts') since the Latin itself abbreviates ('Esai.', 'Act.') and abbreviated sigla are standard in modern scholarly citation. A and C are identical and both correct; B's fully spelled 'Isaiah' is also defensible but less faithful to the abbreviated source.

## seg_p0034_fn_002

**Latin:** Marc. cap. 16. ver. 15, 20. cum Coloss. cap. 1. ver. 23.

**Final:** Mark 16:15, 20, with Col. 1:23.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin 'cum' is the preposition 'with', so A's 'with Col. 1:23' renders it exactly; B's 'compare' paraphrases 'cum' (which would be 'cf.' only by free interpretation) and is less literal. A and C are equivalent; I keep A's standard abbreviation, matching the abbreviated 'Coloss.' of the Latin.

## seg_p0034_fn_003

**Latin:** Orat. in Petrum et Paulum, edit. Ingolstad. 1620.

**Final:** Oration on Peter and Paul, Ingolstadt edition, 1620.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin "Orat. in Petrum et Paulum, edit. Ingolstad. 1620." is a bibliographic citation with no quotation marks; candidate A renders the title, place-of-edition and date faithfully without adding punctuation the Latin lacks. B and C insert double quotation marks around the title that are absent from the Latin, violating the rule to keep only the marks the Latin has.

## seg_p0034_fn_004

**Latin:** Esai. cap. 66. ver. 19. Vid. Lyran. in Psal. 97. ver. 1. multitudo insularum, de Anglia et Hibernia.

**Final:** Isa. 66:19. See Lyra on Ps. 97:1, the multitude of islands, concerning England and Ireland.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin "multitudo insularum" is a Latin (not Greek) phrase cited from the Psalm and so is translated, and the Latin contains NO quotation marks; candidate A renders the citation faithfully and, unlike B and C, does not invent double quotes the Latin lacks. "Lyran." is the standard abbreviation for Lyra, which A preserves without the unneeded expansion to "Nicholas of Lyra"; all numerals (66:19, 97:1) and names (England, Ireland) match.

## seg_p0034_fn_005

**Latin:** in expositione Psal. 96. op. tom. 4. pag. 1043.

**Final:** In the exposition of Ps. 96, Works, vol. 4, p. 1043.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: Candidate A renders the citation faithfully, matching the Latin's abbreviated style (Psal.→Ps., tom.→vol., pag.→p.); I only capitalize "Works" since "op."=Opera is the title of the collected works. I reject "his" (C) as having no basis in "in expositione" and the quotation marks (B) as absent from the Latin.
- Issue on gpt61sol `"Exposition of Psalm 96", "Works"` → **accept**: The Latin prints no quotation marks; added marks violate the quotation-preservation rule.
- Issue on opus48 `In his exposition` → **accept**: "in expositione" has no possessive pronoun; "his" is an unwarranted interpolation.

## seg_p0034_fn_006

**Latin:** al. Sol.

**Final:** Others read Sol.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin 'al. Sol.' is an apparatus note: 'al.' = alii ('others [read]') and 'Sol.' is the variant word itself. I keep A's accurate 'Others read' but drop the bracketed gloss '[the sun]', since the variant reading is the word 'Sol', which must be preserved verbatim, not glossed or translated.
- Issue on gemini31 `[the sun]` → **accept** [judge severity: minor]: Not in the Latin; 'Sol' is the variant reading to be reproduced, not explained, so the gloss is an addition and is removed.
- Issue on gpt61sol `“Sun.”` → **accept**: C translates the variant word 'Sol' into 'Sun' and adds quotation marks the Latin lacks, translating away the reading that should be kept verbatim.

## seg_p0034_fn_007

**Latin:** Tiberio scil.

**Final:** namely, Tiberius.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: "scil." = scilicet, standard for "namely/to wit"; "Tiberio" is the name, matched exactly. A and B are identical and both correct; C's "That is" is also defensible but "namely" is the more idiomatic rendering of scilicet in a glossing phrase. Lowercased the initial since this fragment continues a preceding unit (ablative Tiberio glossing a prior date).

## seg_p0034_fn_008

**Latin:** i. e. accusatoribus Christianorum.

**Final:** That is, the accusers of the Christians.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "i. e. accusatoribus Christianorum" is an explanatory gloss (accusatoribus in the case of the word it explains); "the accusers of the Christians" renders accusatoribus + genitive Christianorum naturally, and "the Christians" is idiomatic for the definite group of believers. A and C are identical and correct; I take A.

## seg_p0034_s0001

**Latin:** Quo naves possunt accedere, verba Dei non possunt?”

**Final:** Where ships can reach, can the words of God not reach?”

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin is a rhetorical question: 'Quo' (whither) governs 'naves possunt accedere' as the place ships can reach, and asks whether 'verba Dei non possunt [accedere]' — i.e. whether God's words cannot reach there too. A/B render this exactly; C inverts subject and predicate ('Can ships reach places that the words of God cannot?'), reversing the sense of the Latin.
- Issue on gpt61sol `Can ships reach places that the words of God cannot?` → **accept**: Reverses the Latin: 'Quo naves possunt accedere' is the relative clause ('where ships can reach'), and the question is whether God's words cannot reach there — not the other way round.

## seg_p0034_s0002

**Latin:** Et quidem a primo exortu Evangelii suscepisse Britanglaciali frigore rigenti insulæ, et velut longiore terrarum secessu soli visibili non proximæ verus ille non de ﬁrmamento solum^q temporali, sed de summa etiam cœlorum arce tempora cuncta excedente, universo orbi præfulgidum sui coruscum ostendens tempore, ut scimus, summo Tiberii Cæsaris (quo absque ullo impedimento ejus propagabatur religio comminata, senatu nolente, a principe^r morte delatoribus^s militum ejusdem) radios suos primum indulget, id est, sua præcepta Christus. Quæ licet ab incolis tepide suscepta sunt; apud quosdam tamen integre, et alios minus, usque ad persecutionem Diocletiani permansere." Hæc Gildas; ubi quod de tempore summo Tiberii dicit, ex Eusebii chronico exponendum est: in quo ad annum vel ultimum, vel penultimum Tiberii annotatum est, "Pilato de Christianorum dogmate ad Tiberium referente, Tiberius retulit ad senatum, ut inter cætera sacra reciperetur. Verum quum ex consulto patrum, Christianos eliminari urbe placuisset; Tiberius per edictum accusatoribus Christianorum comminatus est mortem.

**Final:** And indeed, that Britain received the Gospel from its very first rising — that to this island stiff with glacial cold and, as though lying in some remoter recess of the lands and not near to the visible sun, that true Sun, shining not from the temporal firmament alone but also from the highest citadel of the heavens that surpasses all times, displaying to the whole world the radiant gleam of himself, first granted his rays in time, as we know, at the close of Tiberius Caesar's reign (when his religion was being propagated without any hindrance — the senate unwilling, but the emperor threatening death against the informers who denounced the soldiers of that same religion) — that is, Christ granted his precepts. And although these were received tepidly by the inhabitants, yet among some entirely and among others less so, they remained until the persecution of Diocletian." So Gildas; and what he here says about the close of Tiberius's reign must be explained from Eusebius's chronicle, in which, at either the last or the next-to-last year of Tiberius, it is noted: "When Pilate had reported to Tiberius concerning the doctrine of the Christians, Tiberius referred the matter to the senate, that it might be received among the other sacred rites. But when, by the deliberation of the fathers, it had been resolved that the Christians be expelled from the city, Tiberius by edict threatened death to the accusers of the Christians.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: Base B: the most literal rendering and the only candidate that reproduces the Latin's quotation structure exactly — the Gildas material has NO opening quote here (none is printed in the Latin), a closing quote stands after 'permansere,' and an opening quote stands before 'Pilato' with no closing at the unit's end. A and C wrongly insert an opening quote plus an ellipsis that the Latin lacks. I made two accuracy edits to B: added 'also' to carry 'sed ... etiam,' and restored 'soldiers' for 'militum ejusdem' (B had reduced it to 'adherents'), and removed B's editorial brackets around Britain, which is present in the Latin ('Britanniam').
- Issue on gpt61sol `from the temporal firmament and also from the highest citadel of the heavens` → **accept** [judge severity: minor]: Genuine minor loss: the Latin 'non ... solum ... sed etiam' is the correlative 'not ... alone ... but also'; A's 'and also' drops the contrastive 'not ... alone.' My base B preserves it ('not ... alone but also').

## seg_p0035_fn_001

**Latin:** Tertul. apol. cap. 5. op. pag. 6.

**Final:** Tertullian, Apology, chapter 5; Works, p. 6.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: Minimal edit of A: the Latin "apol." is best given as the familiar English title "Apology," "cap. 5" = chapter 5, "op." = Works, and the abbreviated "pag." = "p." (so B's spelled-out "page" is less faithful). The Latin carries no quotation marks, so A's double quotes around "Apology" are removed per the quotation-mark rule.

## seg_p0035_fn_002

**Latin:** Psal. 94. ver. 4. Rom. cap. 10. ver. 19.

**Final:** Ps. 94:4; Rom. 10:19.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin is a bare scripture citation, 'Psal. 94. ver. 4. Rom. cap. 10. ver. 19.'; the numerals (94:4, 10:19) and book names are reproduced exactly, and A/C's abbreviated forms mirror the Latin's own abbreviations ('Psal.', 'Rom.') better than B's spelled-out 'Psalm'/'Romans'.

## seg_p0035_fn_003

**Latin:** Hegesippus vel Ambrosius potius, lib. 2. de Excid. Hierosol. cap. 12.

**Final:** Hegesippus — or rather Ambrose — On the Destruction of Jerusalem, book 2, chapter 12.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin 'Hegesippus vel Ambrosius potius, lib. 2. de Excid. Hierosol. cap. 12.' contains no quotation marks, so the work title should not be set in double quotes; A renders the citation faithfully (vel...potius = 'or rather', lib. 2 = book 2, cap. 12 = chapter 12) without adding punctuation the Latin lacks. B and C introduce quotation marks around the title that are absent in the Latin.

## seg_p0035_fn_004

**Latin:** Interpolator epistolæ Ignatii ad Philadelph. ed. Coteler. tom. 2. pag. 77.

**Final:** The interpolator of Ignatius's Epistle to the Philadelphians, in Cotelier's edition, volume 2, page 77.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: A renders the citation faithfully: "Interpolator epistolæ Ignatii ad Philadelph." = the interpolator of Ignatius's Epistle to the Philadelphians, with "ed. Coteler. tom. 2. pag. 77" as Cotelier's edition, vol. 2, p. 77. The Latin contains no quotation marks, so C's quoting of the title is rejected.
- Issue on gpt61sol `"Epistle to the Philadelphians,"` → **accept**: The Latin has no quotation marks; C introduces them, violating the rule to keep only the marks the Latin has.

## seg_p0035_s0001

**Latin:** Scribit Tertullianus in apologetico."

**Final:** Tertullian writes in his Apologeticus."

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin "in apologetico" names Tertullian's work, whose title is the Apologeticus; I keep the Latin title form as the more faithful scholarly rendering. I took candidate B because it correctly carries the single closing quotation mark that the Latin prints at the very end and adds no quote marks of its own; I only substituted the title word.
- Issue on gemini31 `"Apologeticus"."` → **reject**: Correct title form, but A invents an opening and extra closing quote around the title; the Latin has only one double quote, the closing one at the end.
- Issue on gpt61sol `"Apology."` → **reject**: Introduces an opening quote not present in the Latin, which prints only a closing quote after the final stop.

## seg_p0035_s0002

**Latin:** Verba Tertulliani^t hæc sunt; "Tiberius, cujus tempore nomen Christianum in sæculum introivit, annunciatum sibi ex Syria Palæstina, quod illic veritatem illius divinitatis revelaverat, detulit ad senatum cum prærogativa suffragii sui. Senatus, quia non in se probaverat, respuit.

**Final:** Tertullian's words are these: "Tiberius, in whose time the Christian name entered the world, brought before the senate, with the prerogative of his own vote, the report made to him from Syria Palaestina, which had there revealed the truth of that divinity. The senate, because it had not itself approved it, rejected it.

- Base: composite · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: I take "annunciatum sibi ex Syria Palæstina, quod ... revelaverat, detulit" with quod as a relative pronoun whose antecedent is the neuter participle annunciatum (the report), which actively "revelaverat" the truth — hence "the report ..., which had there revealed the truth of that divinity." I render "cum prærogativa suffragii sui" as "with the prerogative of his own vote" (praerogativa = the privileged first/weighted vote), kept the literal "illius divinitatis" as "that divinity" rather than supplying "Christ," and preserved the open quotation mark with no closing mark (the quote continues past this unit).
- Issue on gpt61sol `giving his own vote in its favour` → **accept** [judge severity: minor]: Flattens 'praerogativa suffragii sui'; the prerogative/privileged weight of the emperor's vote is lost. (B also silently renders 'illius divinitatis' as 'Christ's divinity', an unflagged addition.)
- Issue on gemini31 `of the events that had revealed the truth of his divinity there` → **accept** [judge severity: minor]: 'events' is supplied; the Latin has only the relative clause 'quod ... revelaverat' with the report itself as subject, no noun 'events'.

## seg_p0035_s0003

**Latin:** Cæsar in sententia mansit, comminatus periculum accusatoribus Christianorum." Subdit Eusebius libro secundo historiæ ecclesiasticæ, capite tertio, Ruffino interprete.

**Final:** Caesar remained of the same opinion, threatening danger to the accusers of the Christians." Eusebius adds, in the second book of the Ecclesiastical History, chapter three, in Rufinus's translation:

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: B renders 'periculum' correctly as 'danger' (not the narrowing 'punishment'), keeps the single closing quotation mark after 'Christianorum.' in place, and faithfully mirrors the Latin's spelled-out ordinals 'secundo'/'tertio' as 'second'/'chapter three' without adding quotation marks around the title that the Latin does not supply.
- Issue on gpt61sol `punishment` → **accept** [judge severity: minor]: Latin 'periculum' = danger/peril (the jeopardy the accusers would face); 'punishment' narrows it to an imposed penalty, shifting the sense.
- Issue on gpt61sol `threatening punishment` → **accept** [judge severity: minor]: 'comminatus periculum' is 'threatening danger'; 'punishment' is a defensible but inexact dynamic equivalent, and 'danger' is the accurate literal rendering here.

## seg_p0035_s0004

**Latin:** "Quod profecto divina providentia ita tunc Cæsaris sensibus ingessit, ut absque ullo obstaculo, in ipsis duntaxat initiis Evangelii sermo usquequaque percurreret. Unde et factum est, ut repente quasi cœlitus lumen ostensum, aut radius quidam solis erumpens, totum orbem claritate superni luminis illustraret: ut compleretur illa prophetia quæ dixerat, In^u omnem terram exivit sonus eorum, evangelistarum scilicet et apostolorum, et in fines orbis terræ verba eorum. Ex quo et per omnes civitates ac vicos, immensæ multitudines, velut messium tempore frumenta ad areas, ita ad Ecclesias populi congregabantur." "Congregatio^w Christianorum in omne hominum penetravit genus; nec ulla natio Romani orbis remansit, quæ cultus ejus expers relinqueretur." Μία^x ἡ ἐκκλησία, ἣν ἱδρύσαντο οἱ ἅγιοι ἀπόστολοι ἀπὸ περάτων ἕως περάτων ἐν τῷ αἵματι τοῦ Χριστοῦ, οἰκείοις ἱδρῶσι καὶ πόνοις.

**Final:** "Divine providence surely instilled this disposition in Caesar's mind at that time, so that, at least in its very beginnings, the word of the Gospel might run everywhere without any obstacle. Hence it also came about that suddenly, as if a light revealed from heaven or a ray of the sun breaking forth illumined the whole world with the brightness of that light from on high: so that the prophecy might be fulfilled which had said, Their sound has gone out into all the earth—namely, that of the evangelists and apostles—and their words to the ends of the world. From that time, throughout every city and village, immense multitudes of people were gathered to the churches, just as grain is brought to the threshing floors at harvest time." "The congregation of Christians penetrated every kind of humankind; nor did any nation of the Roman world remain which was left without a share in its worship." Μία ἡ ἐκκλησία, ἣν ἱδρύσαντο οἱ ἅγιοι ἀπόστολοι ἀπὸ περάτων ἕως περάτων ἐν τῷ αἵματι τοῦ Χριστοῦ, οἰκείοις ἱδρῶσι καὶ πόνοις. [The Church is one, which the holy apostles established from one end of the earth to the other in the blood of Christ, by their own sweat and toil.]

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: B is the strongest base: it renders 'duntaxat' ('at least/only'), handles 'cultus ejus expers' as 'without a share in its worship', and reads as scholarly English. I kept the two outer double quotations straight to match the Latin and removed B's internal single quotes around the scripture (the Latin punctuates it only with commas), restored the Latin word-order gloss 'namely, that of the evangelists and apostles' right after the first clause, and recast the illumination clause so that 'lumen'/'radius' function as the subjects of 'illustraret' rather than an added 'it'. 'immensæ multitudines ... populi' is rendered 'immense multitudes of people'.
- Issue on gemini31 `penetrated into every kind of men` → **accept** [judge severity: minor]: Minor style: 'every kind of men' is awkward for 'in omne hominum genus'; preferred B's smoother rendering, though not a meaning error.
- Issue on gemini31 `at the very beginnings of the Gospel` → **accept** [judge severity: minor]: 'duntaxat' in 'in ipsis duntaxat initiis' is dropped; the restrictive 'only/at least' nuance is lost. Minor but genuine; retained via 'at least in its very beginnings'.
- Issue on opus48 `as a people` → **accept** [judge severity: minor]: 'populi' with 'immensæ multitudines ... congregabantur' means 'multitudes of people', not an adverbial 'as a people'; a real mistranslation.
- Issue on opus48 `that suddenly, as though a light shown from heaven or a certain ray of the sun bursting forth, illumined the whole world` → **accept** [judge severity: minor]: Genuine grammar fault: 'lumen ostensum' and 'radius ... erumpens' are the subjects of 'illustraret'; C's 'as though' construction leaves the 'that' clause without a clear subject.

## seg_p0036_fn_001

**Latin:** in Psalm. 147.

**Final:** on Psalm 147.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin 'in Psalm. 147' is a bare citation using the 'in + accusative' idiom meaning 'on Psalm 147'; candidate C renders it minimally and faithfully. 'in Psalm.' abbreviates 'in Psalmum', standard for a commentary/exposition reference, and no extra word is warranted.
- Issue on gpt61sol `Commentary on` → **accept** [judge severity: minor]: 'Commentary' is not in the Latin; 'in Psalm. 147' says only 'on Psalm 147'. The addition over-specifies the source.

## seg_p0036_s0001

**Latin:** Hinc Arnobius^y “ Tam velociter currit sermo ejus ut, cum per tot millia annorum in sola Judæa notus fuerit Deus, nunc intra paucos annos, nec ipsos Iɴᴅᴏs lateat a parte orientis, nec ipsos Bʀɪᴛᴏɴᴇs a parte occidentis.

**Final:** Hence Arnobius says: "His word runs so swiftly that, although for so many thousands of years God was known in Judaea alone, now within a few years, he is hidden from neither the Indians themselves in the east, nor the Britons themselves in the west.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: C alone is accurate and fluent: 'lateat' (takes acc.) = 'lies hidden from', and the antithesis of the cum-clause 'notus fuerit Deus' (God was known only in Judaea) fixes the subject of 'lateat' as Deus, giving 'he is hidden from neither...nor'. Only edit is 'Judea'→'Judaea' to match the Latin 'Judæa'; the single opening quotation mark (no close) is preserved as the Latin prints it.
- Issue on gpt61sol `he is unknown neither to the Indians themselves in the east nor to the Britons themselves in the west` → **accept** [judge severity: minor]: 'is unknown neither...nor' stacks negatives awkwardly; sense is right but C's 'is hidden from neither' reads cleanly against 'lateat'.
- Issue on opus48 `it is hidden neither` → **accept** [judge severity: major]: Subject of 'lateat' is Deus, the antithesis to 'notus fuerit Deus'; 'it' (sermo) misassigns the subject of the geographical contrast.

## seg_p0036_s0002

**Latin:** Ubique cucurrit velociter sermo ejus.” Gildas vero inter tempus hoc summum Tiberii Cæsariis, quo lumen Evangelii per universum terrarum orbem spargi cœptum est, et rem a Romanis, (post acceptam a Boadicia regina, quam Leænam ille appellat dolosam, cladem illam maximam) adversus Britannos gestam, de qua proxime verba fecerat; hoc est, inter XXXVI. vulgatæ nostræ æræ Christianæ annum, et LXI. (quo a Paulino Suetonio recuperata iterum provincia est, cæsis Britannorum octoginta millibus) veritatis suæ radios Britanniæ primum indulsisse Christum significat.

**Final:** Everywhere his word has run swiftly." But Gildas indicates that Christ first granted the rays of his truth to Britain between this final period of Tiberius Caesar, when the light of the Gospel began to be spread throughout the whole world, and the campaign waged by the Romans against the Britons (after suffering that massive defeat from Queen Boadicia, whom he calls a deceitful lioness), concerning which he had just spoken; that is, between the 36th year of our common Christian era and the 61st (in which the province was recovered again by Paulinus Suetonius, with eighty thousand Britons slain).

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: A is the cleanest: it fronts 'Ubique' ('Everywhere'), keeps only the closing quotation mark the Latin has after 'ejus', renders 'XXXVI...annum/LXI' as '36th year...61st', preserves 'iterum' ('again'), and keeps the name order 'Paulinus Suetonius' = Latin 'a Paulino Suetonio'. Its sole flaw was spelling the queen 'Boadicea' where the Latin prints 'Boadicia', which I corrected per the exact-name rule.
- Issue on gpt61sol `when Suetonius Paulinus recovered the province` → **accept** [judge severity: minor]: Latin 'recuperata iterum provincia est' contains 'iterum' (again); B drops it, A/C keep 'again/once again'. Genuine minor omission. B also deviates on proper names ('Boudicca', reordered 'Suetonius Paulinus') and reframes 'XXXVI...annum' as 'AD 36', so it is not the base.
- Issue on opus48 `"the treacherous Lioness"` → **reject-as-base**: Not a judge claim, but C adds double quotation marks around 'the treacherous Lioness' that the Latin ('quam Leænam ille appellat dolosam') does not have; adding quotes violates the quotation-mark rule, so C cannot be the base despite matching the spelling 'Boadicia'.

## seg_p0036_s0003

**Latin:** Unde inter gentes apostolorum ministerio ad fidem conversas, Britannos quoque connumerat Theodoretus libro nono Ἑλλήνων παθημάτων θεραπευτικῆς. Οἱ δὲ ἡμέτεροι ἁλιεῖς, inquit, καὶ οἱ τελώναι, καὶ ὁ σκυτοτόμος ἅπασιν ἀνθρώποις τοὺς εὐαγγελικοὺς προσενηνόχασι νόμους· καὶ οὐ μονον ῾Ρωμαίους καὶ ὑπὸ τούτοις τελοῦντας, ἀλλὰ καὶ τὰ Σκυθικὰ καὶ τὰ Σαυροματικὰ ἔθνη, καὶ Ἰνδοὺς καὶ Αἰθίοπας, καὶ Πέρσας καὶ Σῆρας, καὶ Ὑρκανοὺς, καὶ Βακτριανοὺς, καὶ Βρεττανοὺς, καὶ Κίμβρους, καὶ Γερμανοὺς, καὶ ἁπαξαπλῶς πᾶν ἔθνος καὶ γένος ἀνθρώπων, δέξασθαι τοῦ σταυρωθέντος τοὺς νόμους ἀνέπεισαν. Nostri illi piscatores ac publicani, sutorque ille noster, cunctis nationibus legem evangelicam detulerunt. Neque solum Romanos, quique sub Romano vivunt imperio, sed Scythas quoque ac Sauromatas, Indos præterea, Æthiopas, Persas, Seras, Hyrcanos, Bʀɪᴛᴀɴɴᴏs, Cimmerios et Germanos, utque semel dicatur, omne hominum genus, nationesque omnes induxerunt crucifixi leges accipere.” Sed quisnam ex illo apostolorum choro ad Britannicas nostras insulas accesserit; non eadem est omnium authorum sententia.

**Final:** Hence Theodoret too numbers the Britons among the nations converted to the faith by the ministry of the apostles, in the ninth book of his Ἑλλήνων παθημάτων θεραπευτικῆς ["The Cure of the Greek Maladies"]: Οἱ δὲ ἡμέτεροι ἁλιεῖς, inquit, καὶ οἱ τελώναι, καὶ ὁ σκυτοτόμος ἅπασιν ἀνθρώποις τοὺς εὐαγγελικοὺς προσενηνόχασι νόμους· καὶ οὐ μονον ῾Ρωμαίους καὶ ὑπὸ τούτοις τελοῦντας, ἀλλὰ καὶ τὰ Σκυθικὰ καὶ τὰ Σαυροματικὰ ἔθνη, καὶ Ἰνδοὺς καὶ Αἰθίοπας, καὶ Πέρσας καὶ Σῆρας, καὶ Ὑρκανοὺς, καὶ Βακτριανοὺς, καὶ Βρεττανοὺς, καὶ Κίμβρους, καὶ Γερμανοὺς, καὶ ἁπαξαπλῶς πᾶν ἔθνος καὶ γένος ἀνθρώπων, δέξασθαι τοῦ σταυρωθέντος τοὺς νόμους ἀνέπεισαν. Those fishermen and tax-gatherers of ours, and that cobbler of ours, delivered the evangelical law to all nations; and not only the Romans, and those who live under the Roman empire, but also the Scythians and Sauromatae, the Indians besides, the Ethiopians, Persians, Seres, Hyrcanians, Britons, Cimmerians, and Germans—and, to say it once for all, every race of men and all nations—they induced to accept the laws of the crucified one.” But as to which member of that company of apostles came to our British isles, authors are not all of one opinion.

- Base: composite · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: I kept Theodoret's Greek verbatim exactly as Ussher printed it (including his interjected "inquit" and the forms Βακτριανοὺς and Κίμβρους), then rendered Ussher's own Latin translation—the authority—into English; since that Latin reads "Hyrcanos, BRITANNOS, Cimmerios et Germanos" it drops the Bactrians and gives Cimmerians (not Cimbri), and legem/leges is "law(s)," not "teachings." The single closing quotation mark after "accipere" is preserved with no added opening mark.
- Issue on opus48 `the Cimbri` → **accept** [judge severity: major]: A's English stands in for the quotation but follows Greek Κίμβρους; the authoritative Latin prints Cimmerios (Cimmerians).
- Issue on gemini31 `inquit` → **reject** [judge severity: minor]: Ussher inserted "inquit" into the Greek; reproducing it within the verbatim Greek is faithful, not an untranslated error.
- Issue on gemini31 `But exactly who from that choir of apostles approached our British isles, authors do not all share the same opinion.` → **reject** [judge severity: minor]: This mirrors the Latin's own parataxis (Sed quisnam...; non eadem est...); it reads acceptably in scholarly English.
- Issue on gemini31 `have brought the evangelical teachings to all men` → **accept** [judge severity: minor]: Latin 'legem evangelicam' = 'the evangelical law' (singular); 'teachings' softens the 'law' sense.
- Issue on gemini31 `to receive the teachings of the crucified one` → **accept** [judge severity: minor]: Latin 'crucifixi leges accipere' = 'to accept the laws of the crucified one', not 'teachings'.
- Issue on gpt61sol `[Our fishermen, tax collectors, and leatherworker...to accept the precepts of the crucified one.]` → **accept**: C translates only the Greek and omits Ussher's Latin, so its list wrongly imports Greek-only ethnonyms against the authoritative Latin.
- Issue on gpt61sol `Cimbri` → **accept** [judge severity: major]: Latin prints Cimmerios (Cimmerians), a distinct people from the Greek Κίμβρους.
- Issue on gpt61sol `Bactrians` → **accept** [judge severity: major]: The Latin list (Hyrcanos, BRITANNOS, Cimmerios et Germanos) contains no Bactrians.

## seg_p0036_s0004

**Latin:** S. Jᴀᴄᴏʙᴜᴍ Zebedæi filium, fratrem Johannis, abiisse in occidentem, multaque iis locis fecisse miracula; ex Anastasii patriarchæ Antiocheni libro de passionibus martyrum, Arabice scripto, quidam^z referunt. Eundem “Hispaniæ et occidentalium locorum populis evangelium prædicavisse, et in occasum mundi lucem prædicationis infudisse” tradit etiam Isidorus in libro de patribus utriusque Testamenti^a et eum secutus Freculphus Lexoviensis^b, “Primum^c omnium apostolorum prædicavisse in oris occidentalibus” asserit quoque author chronici, quod Maximi Cæsaraugustani episcopi circumfertur nomine. Britannis, ille qui Flavii Lucii Dextri larvam induit, Hibernis Vincentius Bellovacensis prædicavisse illum affirmat. Sic enim prior in chronico, ad annum Christi XLI. “Rediens Jacobus Gallias invisit, ac Britannias, ac Venetiarum^d oppida, ubi prædicat; ac Hierosolymam revertitur, de rebus gravissimis consulturus beatam Virginem et Petrum.” Posterior, in speculo historiali^e, (in Basileensi etiam concilio, ab Alphonso Garsia de sancta Maria, Castellani regis oratore, productus) ita: “Apostolis diversa cosmi climata adeuntibus, nutu Dei Jacobus Hiberniæ oris appulsus, verbum Dei prædicavit intrepidus, ubi septem discipulos elegisse fertur: scilicet Torquatum, Secundum, Indalecium, Tisephontem, Eufrasium, Cecilium, Isichium, quorum collogio lolium extirparet, ac telluri aridæ et diu sterili semina verbi Dei committeret. Cumque dies immineret supremus, Hierosolymam cum eis perrexit, ibique martyrium subiit.”

**Final:** Some report, on the authority of a book written in Arabic by Anastasius, patriarch of Antioch, on the sufferings of the martyrs, that St James, the son of Zebedee and brother of John, went west and performed many miracles in those regions. Isidore, too, in his book on the fathers of both Testaments, and Freculph of Lisieux, following him, relate that James "preached the Gospel to the peoples of Spain and the western regions, and shed the light of preaching upon the western reaches of the world." The author of the chronicle circulating under the name of Maximus, bishop of Saragossa, likewise asserts that he "was the first of all the apostles to preach on the western shores." The writer who assumes the guise of Flavius Lucius Dexter affirms that James preached to the Britons; Vincent of Beauvais, that he preached to the Irish. The former writes as follows in his chronicle under the year of Christ 41: "On his return James visits Gaul, the Britains, and the towns of Venetia, where he preaches; he then returns to Jerusalem to consult the blessed Virgin and Peter on matters of the greatest importance." The latter, in his Historical Mirror—also cited at the Council of Basel by Alfonso García de Santa María, the king of Castile's ambassador—writes as follows: "As the apostles travelled to the various regions of the world, James, brought by God's will to the shores of Ireland, fearlessly preached the word of God there, where he is said to have chosen seven disciples, namely Torquatus, Secundus, Indalecius, Tisephon, Eufrasius, Cecilius, and Isichius, so that with their assistance he might uproot the tares and entrust the seeds of God's word to soil that was dry and had long been barren. When his last day was approaching, he travelled with them to Jerusalem and suffered martyrdom there."

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: Based on C, which is clean, accurate, and (crucially) keeps the printed Latin name-forms (Tisephon, Cecilius) rather than normalizing them, and renders 'in occasum mundi' sensibly ('western reaches') without the archaism flagged in A/B. Minimal edits: 'oris occidentalibus' corrected to 'western shores' (not 'regions'); 'Britannias' to 'the Britains' (C's 'British Isles' adds specificity the Latin lacks); C's stray accusative 'Isichium' regularized to nominative 'Isichius' and 'Eufrasium' kept in its printed orthography ('Eufrasius') to match the Latin spelling per the names rule; and the editorial quotation marks C placed around book titles (not quoted in the Latin) removed so only Ussher's own four quotations carry double quotes.
- Issue on gemini31 `into the setting of the world` → **accept** [judge severity: minor]: 'in occasum mundi' here is geographical (the west/western reaches); 'setting of the world' is obscure in modern scholarly English, though the sunset/light wordplay is real.
- Issue on gemini31 `the diverse climates of the world` → **accept** [judge severity: minor]: 'diversa cosmi climata' means the world's various regions/zones; 'climates' in this sense is archaic and misleading.
- Issue on gemini31 `Ctesiphon` → **accept** [judge severity: minor]: Latin prints 'Tisephontem'; normalizing to the canonical 'Ctesiphon' alters the printed name, contrary to the names rule.
- Issue on opus48 `into the setting of the world` → **accept** [judge severity: minor]: Same as A: 'in occasum mundi' denotes the west; the literal rendering is obscure here.

## seg_p0037_fn_001

**Latin:** Johan. Mariana, de adventu Jacobi in Hispaniam, cap. 7.

**Final:** Juan de Mariana, On the Coming of James into Spain, chapter 7.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin contains no quotation marks, so A and B wrongly add them around the title; C alone keeps the punctuation the Latin has. 'in Hispaniam' is accusative of motion, best rendered 'into Spain', and 'adventu' as 'Coming' is accurate.

## seg_p0037_fn_002

**Latin:** cap. 72.

**Final:** chapter 72.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0037_fn_003

**Latin:** Chronicorum tom. 2. lib. 2. cap. 4.

**Final:** Chronicles, volume 2, book 2, chapter 4.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: This is a marginal citation: 'Chronicorum' (gen. pl., the title Chronica) + 'tom. 2. lib. 2. cap. 4.' = volume/book/chapter. The Latin contains no quotation marks, so candidate B, which renders the title plainly without added quotes, is correct; A and C introduce quotation marks the source does not have.
- Issue on gemini31 `"Chronicles"` → **reject** [judge severity: minor]: 'Chronicorum' is a genitive plural and 'Chronicles' is a defensible rendering of the title; but A's added quotation marks/italics are the real defect, since the Latin has none.

## seg_p0037_fn_004

**Latin:** Maxim. chronic. ad annum Christi 583.

**Final:** Maximus, Chronicle, at the year of Christ 583.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin "Maxim. chronic. ad annum Christi 583." is a marginal source citation: Maximus (Chronicle), at the year of Christ 583. The Latin contains no quotation marks, so A—which adds none—is correct against the wording; "ad annum Christi" is rendered literally.
- Issue on gpt61sol `"Chronicle"` → **reject**: The Latin 'chronic.' has no quotation marks; adding them violates the quotation-mark rule.
- Issue on gemini31 `*"Chronicle"*` → **reject**: Adds both quotation marks and italic markup absent from the Latin.

## seg_p0037_fn_005

**Latin:** Vannes in Britannia Armorica. Vid. infra cap. 16.

**Final:** Vannes in Armorican Brittany. See below, chapter 16.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin "Vannes in Britannia Armorica" is a place-name gloss: Vannes situated in Armorican Brittany; "Vid. infra cap. 16" = "See below, chapter 16." A (identical to B) renders this cleanly and correctly; C's parenthetical "(Brittany)" is a redundant gloss not in the Latin.

## seg_p0037_fn_006

**Latin:** lib. 8. cap. 7.

**Final:** book 8, chapter 7.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0037_fn_007

**Latin:** Turpin. de gestis Caroli magni cap. 1.

**Final:** Turpin, On the Deeds of Charlemagne, chapter 1.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: A bibliographic citation; the Latin 'de gestis Caroli magni' = 'On the Deeds of Charlemagne' (Pseudo-Turpin), 'cap. 1' = 'chapter 1'. I chose B because the Latin contains no quotation marks, so adding them (A) or markdown emphasis (C) introduces punctuation the source does not have.

## seg_p0037_fn_008

**Latin:** Vid. Baronium, annal. tom. 1. ann. 44. sec. 1. cap. 14.

**Final:** See Baronius, Annals, volume 1, year 44, section 1, chapter 14.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin "Vid. Baronium, annal. tom. 1. ann. 44. sec. 1. cap. 14." is a bare bibliographic citation with no quotation marks or italics in the source; B renders it accurately without adding any. "Vid." = See, "annal." = Annales/Annals, "tom. 1" = volume 1, "ann. 44" = year 44, "sec. 1" = section 1, "cap. 14" = chapter 14.
- Issue on gemini31 `*"Annals"*` → **accept**: Latin has no quotation marks (and no italics); A invents both around Annals, violating the rule to keep only the marks the Latin has.
- Issue on gpt61sol `"Annals"` → **accept**: Latin "annal." carries no quotation marks; C adds a pair not present in the source.

## seg_p0037_s0001

**Latin:** Verum Jacobum ab Herode occisum, priusquam apostoli divisi essent in “diversa cosmi climata” (ut cum Turpino^f loquitur Vincentius) ostendunt alii^g: et quos ipse Vincentius secutus est authores. Turpinus in vita Caroli Magni, et Calixtus II. in libro de miraculis S. Jacobi apostoli, et translatione corporis ejus (si tamen idem utriusque operis author non fuerit) non in Hibernia, sed in Galæcia ista facta referunt. “ Novem discipulos in Galæcia,” ait in præfatione sua Calixtus^h, “ dum adhuc viveret, apostolus elegisse dicitur: quorum septem, aliis duobus in Galæcia prædicandi causa remanentibus, cum eo Hierosolymis perrexerunt, ejusque corpus post passionem per mare ad Galæciam deportaverunt. De quibus beatus Hieronymus in suo martyrologio sic dixit, ac beato Chromatio scripsit : quod sepulto in Galæcia beati Jacobi corpore, ab apostolis Petro et Paulo infulis episcopalibus apud Romam ordinantur, et ad prædicandum Dei verbum ad Hispanias, adhuc gentili errore implicatas, diriguntur.

**Final:** But others, and the authors whom Vincent himself followed, show that James was killed by Herod before the apostles were divided into "different regions of the world" (as Vincent says, along with Turpin). Turpin in the Life of Charlemagne, and Calixtus II in his book on the miracles of St. James the apostle and the translation of his body (if indeed the same man was not the author of both works), relate that these things were done not in Ireland, but in Galicia. "The apostle is said to have chosen nine disciples in Galicia," says Calixtus in his preface, "while he was still living: seven of whom, while the other two remained in Galicia to preach, proceeded with him to Jerusalem, and after his passion transported his body by sea to Galicia. Concerning whom the blessed Jerome spoke thus in his martyrology, and wrote to the blessed Chromatius: that after the body of the blessed James was buried in Galicia, they were ordained with episcopal insignia at Rome by the apostles Peter and Paul, and directed to preach the word of God to the Spains, which were still entangled in pagan error.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: B is the most faithful: it keeps the compound subject of 'ostendunt' (alii et authores), the quotation break at the Latin's split after 'Galæcia' ("...in Galicia," says Calixtus, "while he was still living..."), and renders 'infulis episcopalibus' literally as 'episcopal insignia' (vs C's interpretive 'mitres', A's 'ordained bishops'). I made minimal edits: converted B's single quotes to the double quotation marks the Latin prints; left the Calixtus speech unclosed at unit end, since the Latin shows an opening quote at 'dum adhuc viveret' with no closing mark in this unit; corrected 'Callixtus' to 'Calixtus' to match the Latin spelling; and dropped the added quotes around work-titles, which the Latin does not mark.

## seg_p0038_fn_001

**Latin:** MS. in bibliotheca Collegii Benedicti Cantabrig. et Coll. Baliol. Oxon. et D. Roberti Cotton.

**Final:** A manuscript in the library of Bene't (Corpus Christi) College, Cambridge, and of Balliol College, Oxford, and of Sir Robert Cotton.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin has singular 'MS.' and 'in bibliotheca', an index note of where one manuscript/text is held, with three genitive holders joined by 'et'; A renders this faithfully with consistent 'of ... and of ... and of ...' and correctly glosses 'Collegii Benedicti' as Bene't (Corpus Christi) College, Cambridge. I kept A unchanged as the cleanest match; the parenthetical identifies the proper name rather than paraphrasing.
- Issue on gpt61sol `Manuscript copies in the libraries` → **accept** [judge severity: minor]: Latin 'MS. in bibliotheca' is singular in both nouns; C pluralizes to 'copies' and 'libraries', overspecifying beyond the Latin.

## seg_p0038_fn_002

**Latin:** al. Ctesiphon.

**Final:** Variant reading: Ctesiphon.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin "al." is the standard critical abbreviation (alii/aliter) introducing a variant marginal reading of the name, and "Ctesiphon" is a proper name reproduced exactly; "Variant reading: Ctesiphon." renders this in explicit modern scholarly register. B's "otherwise Ctesiphon" is defensible but less transparent as an apparatus note.

## seg_p0038_fn_003

**Latin:** al. Hesychius.

**Final:** otherwise Hesychius.

- Base: gemini31 · confidence: medium · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin "al." is the standard scholarly abbreviation for alias/aliter ("otherwise, elsewhere, otherwise called"), introducing an alternative name/reading; "otherwise Hesychius" renders this literally, whereas B/C's "Variant reading" is an interpretive expansion of a two-letter abbreviation. The proper name Hesychius matches the Latin exactly.

## seg_p0038_fn_004

**Latin:** Baron. de Martyrolog. Rom. cap. 9.

**Final:** Baronius, On the Roman Martyrology, chapter 9.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: A bibliographic citation: "Baron. de Martyrolog. Rom. cap. 9." = Baronius, on the Roman Martyrology, chapter 9. The Latin contains no quotation marks or emphasis markup, so B's plain rendering is correct; A adds quotation marks and C adds markdown italics, neither warranted by the Latin.

## seg_p0038_fn_005

**Latin:** Ibid. cap. 5, 6, 7.

**Final:** Ibid., chapters 5, 6, 7.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin "Ibid. cap. 5, 6, 7." is a citation: "cap." expands to "chapters" and the three numerals are listed exactly as in the Latin. Candidates B and C render this precisely; A adds "and" (an Oxford comma) not present in the Latin's bare comma series, so I take B as the minimal faithful rendering.

## seg_p0038_fn_006

**Latin:** Petro, sc. et Paulo, ut habet Gregorius VII. lib. 1. Registr. epist. 64.

**Final:** By Peter, that is, and Paul, as Gregory VII has it in his Register, book 1, letter 64.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin 'Petro ... et Paulo' is dative, continuing a verb from the preceding unit (something attributed/dedicated to these apostles); only candidate C preserves the dative ('By Peter ... and Paul'), while A and B flatten it to nominative and lose the grammatical link. 'sc.' = scilicet rendered 'that is', 'ut habet' = 'as ... has it', and the citation matches the Latin exactly.

## seg_p0038_fn_007

**Latin:** Habetur MS. in bibliotheca D. Guil. Bedelli Kilmorensis apud nos episcopi.

**Final:** A manuscript is held in the library of Master William Bedell, our bishop of Kilmore.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: B is already clean; I restore the honorific 'D.' (Domini) that the Latin has before 'Guil. Bedelli', rendering it 'Master'. 'Habetur MS.' = 'a manuscript is held', and the genitive chain 'Kilmorensis apud nos episcopi' is captured by 'our bishop of Kilmore'.
- Issue on gpt61sol `William Bedell` → **accept** [judge severity: minor]: 'D.' (Domini) stands in the Latin and A drops it; restored as 'Master'. Minor but genuine.
- Issue on gpt61sol `A manuscript copy` → **accept** [judge severity: minor]: 'MS.' = a manuscript; 'copy' is not in the Latin, a slight addition.
- Issue on gemini31 `in the library of William Bedell, our bishop of Kilmore` → **reject** [judge severity: minor]: 'apud nos episcopi' = 'bishop among us'; 'our bishop' adequately renders 'apud nos' in scholarly English, no real error.

## seg_p0038_s0001

**Latin:** Tandem vero prædicatione sua innumeris gentibus illustratis, Torquatus Acci, Tisephon^k Vergi, Secundus Abulæ, Indalecius Ursi, Cæcilius Eliberri, Esicius^l Carsecæ, Eufrasius Eliturgi, scilicet Idibus Maii quieverunt.”

**Final:** But at length, having enlightened countless peoples by their preaching, Torquatus rested at Acci, Tisephon at Vergi, Secundus at Abula, Indalecius at Ursi, Caecilius at Eliberri, Esicius at Carseca, and Eufrasius at Eliturgi, namely on the Ides of May."

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: A is correct as written: it renders 'quieverunt' as 'rested' (the martyrological idiom, not 'died'), keeps 'scilicet' as 'namely', preserves 'Idibus Maii' as 'the Ides of May' rather than converting to 'May 15', treats each place as a locative of where each man rested ('at Acci', etc.), and preserves all names and places exactly as the Latin prints them, including the closing quotation mark.
- Issue on gpt61sol `died on May 15` → **accept** [judge severity: minor]: 'scilicet' (namely) is genuinely dropped; separately 'quieverunt' = 'rested' not 'died', and 'Idibus Maii' = 'Ides of May' not 'May 15'.
- Issue on gpt61sol `died on May 15` → **accept** [judge severity: minor]: Same omission of the discourse marker 'scilicet'; it should be rendered.
- Issue on opus48 `Indaletius of Urci` → **accept** [judge severity: critical/major]: The Latin prints 'Indalecius Ursi'; normalizing to historical 'Indaletius'/'Urci' (and 'Vergium') violates exact name preservation.
- Issue on opus48 `Torquatus of Acci, Tisephon of Vergium, Secundus of Abula, Indaletius of Urci, Caecilius of Eliberri, Esicius of Carseca, and Eufrasius of Eliturgi` → **accept** [judge severity: critical/major]: With 'quieverunt' these place-names function as locatives of where each rested/died; 'of' wrongly recasts them as marks of origin or affiliation.

## seg_p0038_s0002

**Latin:** Et ita sane in martyrologio Romano (quod Hieronymi^m nomine olim editum, supposita^n quoque ejusdem ad Chromatium et Heliodorum epistola, confirmat Baronius) ut et in Bedæ, Usuardi, Notkeri et Adonis martyrologiis, ad Idus Maii, legimus; “ Romæ hos a sanctis apostolis episcopos ordinatos, et ad prædicandum verbum Dei in Hispanias directos esse: cumque diversis urbibus evangelizassent, et innumeras multitudines Christi fidei subjugassent ;” tandem in dictis Hispaniæ locis quievisse. In vetere Romanæ Ecclesiæ martyrologio, quod suo præfixit Ado, non aliud de illis dicitur, quam quod “ Romæ ab apostolis^o ordinati sunt.” In Britannico vero^p, quod describendum curavit Ricemarchus Sulgeni Menevensis episcopi filius, ne nominantur quidem. In apostolorum tamen catalogo, qui epistolæ ad Chromatium et Heliodorum ibi subjicitur, de Jacobo legitur: “ Hic Hispaniæ, et in occidentalia loca prædicavit: et sub Herode gladio cæsus occubuit.” Addit Ordericus Vitalis Uticensis monachus, libro secundo ecclesiasticæ historiæ, septem ipsius discipulos cadaver ejus in Hispaniam detulisse, “ et a rege Galliciæ susceptos, primum fidem et religionem Hiberis prædicavisse.” An pro Hiberis Vincentius alicubi Hibernis exaratum repererit, aliis conjiciendum relinquo : certe hujusmodi aliquo errore dictos Jacobi discipulos ad Hiberniam translatos esse, a vero non est absimile.

**Final:** And so indeed in the Roman Martyrology (which Baronius confirms was once published under Jerome's name, together with a likewise supposititious letter of the same Jerome to Chromatius and Heliodorus), as also in the martyrologies of Bede, Usuard, Notker, and Ado, at the Ides of May, we read that “these men were ordained bishops at Rome by the holy apostles, and were sent into Spain to preach the word of God; and when they had evangelized in various cities, and had brought countless multitudes under the faith of Christ,” they at last rested in the said places of Spain. In the old martyrology of the Roman Church, which Ado prefixed to his own, nothing else is said of them than that “they were ordained at Rome by the apostles.” But in the British martyrology, which Ricemarchus, son of Sulgenus bishop of Menevia, saw to be transcribed, they are not even named. Yet in the catalogue of the apostles, which is there appended to the letter to Chromatius and Heliodorus, it is recorded of James: “He preached to Spain and to the western regions, and under Herod he fell, slain by the sword.” Orderic Vitalis, the monk of Uticum, adds, in the second book of his Ecclesiastical History, that seven of his disciples carried his body into Spain, “and, being received by the king of Galicia, first preached the faith and religion to the Iberians.” Whether Vincent somewhere found “Hiberni” (the Irish) written in place of “Hiberi” (the Iberians), I leave for others to conjecture; certainly it is not far from the truth that, through some error of this kind, the said disciples of James were transferred to Ireland.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: B best tracks the Latin: it keeps "ad Idus Maii" as "at the Ides of May," "Menevia," the plural first-person "legimus," and correctly treats the ablative absolute "supposita quoque ... epistola" as a circumstantial note that the letter was likewise forged, not as an independent attestation (A's error). I made one minimal edit, changing "monk of Ouche" to "monk of Uticum," since the Latin proper name is "Uticensis" and should be rendered by its Latin place-name rather than the modern region.
- Issue on gpt61sol `and as the spurious letter attributed to Jerome and addressed to Chromatius and Heliodorus also attests` → **accept** [judge severity: major]: "supposita quoque ejusdem ... epistola" is an ablative absolute noting the letter was also forged; A invents a verb of attesting and recasts the forged letter as a second corroborating witness, which the Latin does not say.
- Issue on gemini31 `I read thus` → **accept** [judge severity: minor]: "legimus" is first-person plural "we read"; "I read" shifts the person. Real but minor—meaning preserved—so B's "we read" is preferred.

## seg_p0039_fn_001

**Latin:** Niceph. hist. ecclesiast. lib. 2. cap. 40.

**Final:** Nicephorus, Ecclesiastical History, book 2, chapter 40.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin is an abbreviated citation ('Niceph. hist. ecclesiast. lib. 2. cap. 40.') with no quotation marks; candidate A expands it correctly without adding punctuation the Latin lacks, whereas B and C wrongly wrap the work title in double quotes that have no basis in the Latin.

## seg_p0039_fn_002

**Latin:** Menolog. tom. 2. Antiqu. lect. Henr. Canisii. Antholog. Græc. edit. Rom. ann. 1598. pag. 406. et Menæis edit. Venet. ann. 1588.

**Final:** Menologion, in volume 2 of the Antiquae Lectiones of Henricus Canisius; the Greek Anthology, Roman edition of 1598, page 406; and in the Menaea, Venice edition of 1588.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: Minimal edit of B. The Latin is a chain of abbreviated citations; "Menolog. tom. 2. Antiqu. lect. Henr. Canisii" places the Menologion in volume 2 of Canisius's work, whose actual title "Antiquae Lectiones" must stay untranslated (A's "Ancient Readings" wrongly translates a book title). The Latin carries no quotation marks, so none are added (C's added quotes are unwarranted). I keep the liturgical book-name as "Menologion" rather than B's anglicized "Menology" for consistency with the untranslated "Antiquae Lectiones" and "Menaea" (Latin "Menæis"); numerals, editions and dates (1598, p. 406, 1588) match the Latin exactly.

## seg_p0039_fn_003

**Latin:** Metaphrast. commentar. de Petro et Paulo, ad diem 29. Junii, de quo vid. Baron. annal. tom. 1. an. 61. sec. 4.

**Final:** Metaphrastes, Commentary on Peter and Paul, under the 29th of June; on which see Baronius, Annals, volume 1, year 61, section 4.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin contains no quotation marks, so A and C err by adding them around titles; B renders every element faithfully ('commentar.' = Commentary, 'de Petro et Paulo' = on Peter and Paul, 'ad diem 29. Junii' = under the 29th of June, 'de quo vid.' = on which see, the Baronius citation verbatim) with no quotes added. Chosen unchanged.
- Issue on gemini31 `at the 29th day of June` → **accept** [judge severity: minor]: Genuine minor awkwardness for 'ad diem 29. Junii'; 'under the 29th of June' is idiomatic. Rejected anyway for adding quotes around 'Annales' absent in the Latin.

## seg_p0039_s0001

**Latin:** Simonem Zelotem evangelii doctrinam “ ad occidentalem oceanum, Britannicasque insulas” pertulisse, author est Nicephorus^q Callisti. Eundem “ in Britannia crucifixum, occisum et sepultum esse,” tradit in synopsi Dorotheus: astipulantibus etiam Græcorum menologiis^r.

**Final:** It is on the authority of Nicephorus Callistus that Simon the Zealot carried the teaching of the Gospel “to the western ocean and the British Isles”; and Dorotheus, in his synopsis, records that the same man “was crucified, slain, and buried in Britain,” the Greek menologies likewise concurring.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is faithful at every point: “Nicephorus Callistus” correctly resolves the genitive name (not C's “Nicephorus Callisti”), “the same man” renders Eundem (not B's interpretive “Simon”), both quoted spans are kept exactly where the Latin opens and closes them, and nothing is added. B wrongly inserts quotation marks around “Synopsis” that the Latin (in synopsi) lacks.

## seg_p0039_s0002

**Latin:** In quibus ad Maii diem decimum de Simone ita scriptum legimus. Ὕστερον δὲ ἐν Βρετανίᾳ γενόμενος, καὶ πολλοὺς τῷ λόγῳ τοῦ εὐαγγελίου φωτίσας, ὑπὸ τῶν ἀπίστων σταυρωθεὶς καὶ τεθεὶς θάπτεται ἐκεῖ. Postremo in Britanniam profectus, cum multos evangelii verbo illustrasset, ab infidelibus crucifixus, illic sepultus est.” In martyrologio tamen et breviario Romano, ut et in Bedæ, Usuardi, atque Adonis martyrologiis, ad Octobris diem octavum et vigesimum in Perside martyrium subiisse legitur.

**Final:** In them, under the tenth day of May, we read the following written concerning Simon: Ὕστερον δὲ ἐν Βρετανίᾳ γενόμενος, καὶ πολλοὺς τῷ λόγῳ τοῦ εὐαγγελίου φωτίσας, ὑπὸ τῶν ἀπίστων σταυρωθεὶς καὶ τεθεὶς θάπτεται ἐκεῖ [Finally, having set out to Britain, when he had enlightened many with the word of the gospel, he was crucified by unbelievers and there buried]." Yet in the Roman Martyrology and Breviary, as also in the martyrologies of Bede, Usuard, and Ado, he is recorded under the twenty-eighth day of October to have suffered martyrdom in Persia.

- Base: composite · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: Only C handles the punctuation correctly: the Latin shows a single closing quote (…sepultus est.”) and no opening quote, so I keep one closing mark and add none — A wrongly inserts an opening quote and B drops the closing quote. But the bracketed English must render the authoritative running Latin (Postremo … sepultus est), not the Greek; so I took A's Latin-faithful gloss ("Finally"=Postremo, "was buried"=sepultus est) over C's Greek-tracking "Afterward … is buried," and used "we read" for legimus (1st pl., misrendered "I read" in A, dropped in C).
- Issue on gemini31 `"Ὕστερον … buried there]."` → **accept**: A adds an opening quotation mark before the Greek; the Latin has no opening quote in this unit (only the closing ” after sepultus est). Flagged on review though no judge raised it.
- Issue on gpt61sol `…laid to rest there.] The Roman Martyrology` → **accept**: B omits the closing quotation mark that the Latin prints after sepultus est.”; the quote must be kept.
- Issue on opus48 `Afterward … is buried there` → **accept**: C renders the Greek (Ὕστερον, present θάπτεται) rather than the authoritative Latin (Postremo, perfect sepultus est) that the bracketed gloss stands in for.

## seg_p0039_s0003

**Latin:** Simonem Petrum, “ duodecim quidem annos esse versatum in oriente, viginti autem et tres annos transegisse Romæ, et in Britannia, et in civitatibus quæ sunt in occidente,” retulit alicubi Eusebius Pamphili; siquidem Simeoni Metaphrastæ credimus. Apud^s quem etiam legimus, Petrum in Britannia “ longo tempore fuisse moratum, et multas gentes non nominatas attraxisse ad fidem Christi;” ad extremum vero, cum “ verbo gratiæ multos illuminasset, et ecclesias constituisset, episcopos et presbyteros et diaconos ordinasset, XII. anno Cæsaris Neronis rursus Romam reversam esse.”

**Final:** Eusebius Pamphili reports somewhere that Simon Peter “spent twelve years in the East, but passed twenty-three years at Rome, and in Britain, and in the cities which are in the West”—if indeed we believe Simeon Metaphrastes; for in him we also read that Peter “remained a long time in Britain, and drew many unnamed peoples to the faith of Christ,” but at the last, when he had “enlightened many by the word of grace, and established churches, and ordained bishops and presbyters and deacons, in the twelfth year of Caesar Nero returned again to Rome.”

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the cleanest base: it keeps the epithet 'Eusebius Pamphili', preserves the repeated 'et...et' ('and in Britain, and in the cities'), renders 'quidem...autem' ('but passed twenty-three'), keeps 'rursus' ('returned again'), and matches 'Cæsaris Neronis' order ('Caesar Nero'). I corrected A's unflagged person shift: 'legimus' and 'credimus' are first-person plural, so 'I also read' becomes 'we also read' and the passive 'is to be believed' becomes active 'we believe'; and 'quæ sunt' is rendered 'which are' rather than 'which lie'.
- Issue on gpt61sol `he returned to Rome in the twelfth year of Nero Caesar` → **accept** [judge severity: minor]: Latin 'rursus Romam reversam esse' marks 'rursus' (again); B drops it. (B also reorders to 'Nero Caesar' vs Latin 'Cæsaris Neronis', another reason to prefer A.)
- Issue on gemini31 `Eusebius of Caesarea` → **accept** [judge severity: minor]: Latin prints 'Eusebius Pamphili'; the name Ussher gives must be matched, not swapped for the conventional epithet.
- Issue on gemini31 `if indeed I believe Simeon Metaphrastes` → **accept** [judge severity: minor]: 'credimus' is first-person plural; 'I believe' wrongly makes it singular.
- Issue on gemini31 `I also read` → **accept** [judge severity: minor]: 'legimus' is first-person plural; 'I also read' wrongly makes it singular. The same miss is present in A and is corrected in the final text.

## seg_p0040_fn_001

**Latin:** Terræ habitabilis stadia percurrentem, et cursu pro fide suscepto mundi an gustias demonstrantem. Basil. Seleuc. orat. 2. (sive de Adamo I.)

**Final:** Running through the furlongs of the habitable earth, and, by the course undertaken for the faith, displaying the narrow confines of the world. Basil of Seleucia, Oration 2 (or On Adam, I).

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C is the most literal: 'stadia percurrentem' = 'running through the furlongs' (stadium = the distance unit/race-length), 'cursu pro fide suscepto' = 'by the course undertaken for the faith', and 'mundi angustias demonstrantem' (OCR 'an gustias' = angustias) = 'displaying the narrow confines of the world'. I only removed the quotation marks C added around 'On Adam, I', which the Latin ('sive de Adamo I.') does not have.
- Issue on gpt61sol `` → **accept**: A renders only the citation and drops the whole participial clause 'Terræ habitabilis stadia percurrentem... demonstrantem'; genuine critical omission.
- Issue on gpt61sol `Basil of Seleucia, Oration 2 (or “On Adam,” 1).` → **accept** [judge severity: critical]: Confirms the same omission: all propositional content of the Latin main clause is lost.

## seg_p0040_fn_002

**Latin:** Hieron. com. in Amos, cap. 5.

**Final:** Jerome, Commentary on Amos, chapter 5.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin is a bare source citation, 'Hieron. com. in Amos, cap. 5.' A renders it accurately in scholarly register, treating the work-title 'Commentary on Amos' as a title (capitalized). B wrongly adds quotation marks the Latin does not have; C lowercases the title.

## seg_p0040_fn_003

**Latin:** Psal. 19. ver. 6.

**Final:** Ps. 19:6.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin is a bare scripture citation, "Psal. 19. ver. 6."; the abbreviated "Ps. 19:6." preserves Ussher's abbreviated reference style and the exact numerals 19 and 6. Candidate B's "Psalm 19:6" spells out the abbreviation unnecessarily and drops the terminal period.

## seg_p0040_fn_004

**Latin:** Hier. in catal. Script. eccl. in Paulo, et Hilduinus in Areopag. et Ado in libello de festiv. apost.

**Final:** Jerome, in his catalogue of ecclesiastical writers, on Paul, and Hilduin in his Areopagitica, and Ado in his little book on the festivals of the apostles.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A renders every element of the citation faithfully: 'in catal. Script. eccl. in Paulo' = 'in his catalogue of ecclesiastical writers, on Paul', 'in Areopag.' as Hilduin's 'Areopagitica' (his actual work on Dionysius the Areopagite), and 'in libello de festiv. apost.' keeping 'libello' as 'little book'. The Latin prints no double quotation marks, so I avoid B/C's inserted title quotes.
- Issue on gpt61sol `Ado, "On the Feasts of the Apostles."` → **accept** [judge severity: minor]: C drops 'libello'; the Latin 'in libello de festiv. apost.' characterizes the source as a little book/treatise, which should be rendered.

## seg_p0040_fn_005

**Latin:** 2 Tim. cap. 4. ver. 16, 17.

**Final:** 2 Tim. 4:16–17.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin "2 Tim. cap. 4. ver. 16, 17." is a scripture citation: Second Timothy, chapter 4, verses 16–17. Candidate B best matches the Latin's abbreviated "Tim." (not the expanded "Timothy" of C) and uses the scholarly en-dash for the verse range; the verses 16 and 17 are contiguous, so a range is correct.

## seg_p0040_fn_006

**Latin:** Theodoret. in Psal. 116.

**Final:** Theodoret, on Psalm 116.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin is a bare marginal citation "Theodoret. in Psal. 116." where "in Psal." means "on Psalm"; A renders this exactly, expanding the abbreviation "Psal." to "Psalm" without adding anything. C invents a work-title ("Commentary on the Psalms") the Latin does not print, and B's "Ps." is an unnecessary further abbreviation where A's full "Psalm" is cleaner scholarly form.

## seg_p0040_fn_007

**Latin:** libro 3. de vita Martini.

**Final:** book 3 on the Life of Martin.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin "libro 3. de vita Martini" is a work-citation: "libro 3" = book 3, "de vita Martini" = on the Life of Martin (Sulpicius Severus). B preserves the Latin word order and the "de" (= "on/concerning"); I only capitalize the work-title per scholarly convention. The Latin has no quotation marks, so I add none.
- Issue on gpt61sol `“Life of Martin,” book 3.` → **reject**: No judge claim, but adds quotation marks the Latin lacks and drops "de"; order inverted.
- Issue on opus48 `Book 3 of the "Life of Martin."` → **reject**: No judge claim, but adds quotation marks absent from the Latin.

## seg_p0040_fn_008

**Latin:** Madgeburgens. Centur. 1. lib. 2. cap. 2. Rob. Person. de 3. convers. Angliæ, part. 1. cap. 1. sec. 22. Jo. Pits. tom. 1. relat. Anglic. pag. 11.

**Final:** The Magdeburg Centuriators, Century 1, book 2, chapter 2; Robert Persons, On the Three Conversions of England, part 1, chapter 1, section 22; John Pits, Accounts of English Affairs, volume 1, page 11.

- Base: composite · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: This is a marginal source citation; I expanded Ussher's abbreviations consistently into English (lib.=book, cap.=chapter, sec.=section, tom.=volume, pag.=page) and separated the three distinct works with semicolons. I kept 'Person.' as 'Persons' (faithful to the Latin, against A's 'Parsons'), rendered 'de 3. convers. Angliæ' as 'On the Three Conversions of England' (de = on), and translated 'relat. Anglic.' as 'Accounts of English Affairs' for internal consistency rather than retaining/expanding Latin (B) — the Latin gives only the abbreviation, not the full 'Relationes Historicae de Rebus Anglicis', so B over-adds. I render 'Madgeburgens.' (Magdeburgenses) as the Centuriators (the authors) with 'Centur. 1' as Century 1, avoiding the 'Centuries, Century 1' redundancy. No quotation marks are added because the Latin has none.

## seg_p0040_s0001

**Latin:** S. PAULUM doctorem Gentium τὸν^t τὴν οἰκουμένην σταδεύσαντα, καὶ τῷ περὶ πίστεως δρόμῳ τὸν κόσμον μικρὸν ἀποφήναντα, (ut de eo loquitur Basilius Seleuciensis) “ ab oceano usque ad oceanum cucurrisse,” affirmat Hieronymus^u: “ imitantem Dominum suum et solem justitiæ, de quo legimus; A^w summo cælo egressio ejus, et occursus ejus, usque ad summum ejus, ut ante eum terra deficeret quam studium prædicandi:” et post primam apologiam, cujus ipse in posteriore ad Timotheum epistola meminit, a Nerone dimissum, evangelium^x Christi in occidentis quoque partibus prædicavisse. Verba apostoli^y sunt : “ In prima mea defensione nemo mihi adfuit; sed omnes me dereliqueruut. Non illis imputetur. Dominus autem mihi adstitit, et confortavit; ut per me prædicatio impleatur, et audiant omnes gentes.” In quem locum Theodoretus: “ Quando,” inquit, “ appellatione usus, Romam a Festo missus est, defensione audita fuit absolutus, et in Hispaniam profectus est, et ad alias gentes excurrens, eis doctrinæ lucem attulit;” atque, ut alibi addit idem^z, “ Insulis quæ in mari jacent, utilitatem attulit.” Unde de eo Venantius Fortunatus^a : Transiit Oceanum, vel qua facit insula portum, Quasque Britannus habet terras, quasque ultima Thule.

**Final:** Jerome affirms that St. Paul, the teacher of the Gentiles, τὸν τὴν οἰκουμένην σταδεύσαντα, καὶ τῷ περὶ πίστεως δρόμῳ τὸν κόσμον μικρὸν ἀποφήναντα [who traversed the inhabited world, and by his race for the faith made the world seem small] (as Basil of Seleucia speaks of him), "ran from ocean to ocean," "imitating his Lord and the sun of righteousness, of whom we read: His going forth is from the highest heaven, and his circuit reaches to the highest part of it, so that the earth would sooner fail than his zeal for preaching"; and that, after his first defense — which he himself mentions in the later epistle to Timothy — having been released by Nero, he preached the gospel of Christ in the regions of the West as well. The words of the apostle are: "At my first defense no one stood with me, but all forsook me. May it not be charged against them. But the Lord stood by me and strengthened me, so that through me the preaching might be fulfilled, and all the Gentiles might hear." On which passage Theodoret says: "When," he says, "having made his appeal, he was sent to Rome by Festus, his defense was heard and he was acquitted, and he set out for Spain, and, running out to other peoples, brought them the light of doctrine"; and, as the same author adds elsewhere, "He brought benefit to the islands that lie in the sea." Whence Venantius Fortunatus says of him: He crossed the Ocean, even where the island makes a harbor, and the lands the Briton holds, and those of farthest Thule.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: B is the only candidate that both renders 'A summo cælo ... usque ad summum ejus' correctly as 'highest heaven ... highest part' (not the KJV 'end/ends') and adds no quotation marks the Latin lacks; the Venantius verse 'Transiit Oceanum...' has no quotes in the Latin, so A and C wrongly supply them, and C also invents inner quotes around the Psalm. I made one minimal fix: 'a Festo missus est' is agent (sent BY Festus), so B's 'sent from Festus to Rome' becomes 'sent to Rome by Festus.'
- Issue on gemini31 `His going out is from the end of heaven, and his circuit unto the ends of it` → **accept** [judge severity: major]: Ussher prints 'A summo cælo ... usque ad summum ejus' (highest/top), but A substitutes remembered KJV Ps. 19:6 'end ... ends,' mistranslating 'summo/summum.'
- Issue on gemini31 `He crossed the Ocean, ...` → **accept**: Unflagged: Latin 'Transiit Oceanum...' has no quotation marks; A adds them, so its wording is kept but the added quotes are dropped in the final (B's form).
- Issue on gpt61sol `“He crossed the Ocean, ... furthest Thule.”` → **accept**: Unflagged quote-fidelity error: the Venantius verse carries no quotation marks in the Latin; C adds a double-quoted span (and inner quotes around the Psalm) that the source lacks.

## seg_p0040_s0002

**Latin:** Et Sophronius patriarcha Hierosolymitanus, in sermone de natali apostolorum, Paulum Hispanis et Britannis evangelium prædicasse significat: quod tamen ex aliorum^b fide refero, mihi enim ipsi auctorem videre nondum contigit. Vetus quoque interpres sermonis Chrysostomi^c de Pentecoste, ab Hispaniis “ in ultimas partes” terræ eum cucurrisse innuit. Denique “ tanquam^d cœlestis quædam volucris orbem habitabilem circumcirca peragrans; triginta^e et quinque annis evangelico pro Christo certamine peracto,” ut scribit Nicephorus, Romæ demum sub Nerone martyrio cursum consummavit.

**Final:** And Sophronius, patriarch of Jerusalem, in his sermon on the feast of the apostles, indicates that Paul preached the gospel to the Spaniards and the Britons; this, however, I report on the credit of others, for I have not yet myself managed to see the author. The old translator of Chrysostom's sermon on Pentecost likewise hints that he ran from Spain "to the farthest parts" of the earth. Finally, "like some heavenly bird traversing the habitable world round about; his evangelical contest for Christ accomplished over thirty-five years," as Nicephorus writes, he at last completed his course by martyrdom at Rome under Nero.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the most faithful and adds no quotation marks the Latin lacks (B wrongly encloses the sermon titles in quotes and capitalizes them); it also correctly renders 'de natali apostolorum' as the apostles' feast. I made three minimal fidelity fixes to A: removed 'whole' (not in Latin; 'circumcirca' is already 'round about'), restored the semicolon inside the Nicephorus quote ('peragrans; triginta'), and changed 'the source' to 'the author' for 'auctorem'.
- Issue on gemini31 `on the nativity of the apostles` → **accept** [judge severity: minor]: In ecclesiastical Latin 'natalis' is the commemorative feast/martyrdom day, not physical birth; 'feast of the apostles' is the correct sense, which is why I based on A.

## seg_p0041_fn_001

**Latin:** Tom. 3. Latin. edit. Paris. ann. 1546. et Basil. ann. 1558.

**Final:** Volume 3 of the Latin edition, Paris, 1546, and Basel, 1558.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin is a bibliographic citation: 'Tom. 3' = Volume 3, 'Latin. edit.' = Latin edition, 'Paris. ann. 1546' and 'Basil. ann. 1558' = Paris, year 1546 and Basel, year 1558. B/C render this faithfully with a natural genitive ('Volume 3 of the Latin edition'); A spells it the same but uses the abbreviation 'Vol.' — B's fully written form reads better in scholarly prose. All numerals, dates, and place names match the Latin.

## seg_p0041_fn_002

**Latin:** Οἷά τις πτηνὸς αἰθέριος ὁ Παῦλος διέθει, κύκλῳ διατρέχων τὴν οἰκουμένην. Nicephor. Callist. ecclesiast. histor. lib. 3. cap. 1. καθάπερ ὑποπτερός τις πᾶσαν διαδραμὼν τὴν οἰκουμένην ἐσαγήνευσε. Menæa Græc. Jun. 29.

**Final:** Οἷά τις πτηνὸς αἰθέριος ὁ Παῦλος διέθει, κύκλῳ διατρέχων τὴν οἰκουμένην [Paul sped about like some winged creature of the air, coursing in a circuit through the inhabited world]. Nicephorus Callistus, Ecclesiastical History, book 3, chapter 1. καθάπερ ὑποπτερός τις πᾶσαν διαδραμὼν τὴν οἰκουμένην ἐσαγήνευσε [like some winged being, he ran through the whole inhabited world and caught it as in a net]. Menaia of the Greeks, June 29.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: B best renders both Greek words of πτηνὸς αἰθέριος ('winged creature of the air') and captures κύκλῳ διατρέχων as 'coursing in a circuit', unlike A's loose 'in every direction' and C's flattening of αἰθέριος to 'bird'; I made minimal fidelity edits to translate οἰκουμένην as 'inhabited world' (removing B's unwarranted 'whole' in the first gloss, where πᾶσαν is absent, and precising it in the second, where πᾶσαν is present). The Latin prints no quotation marks, so I retained B's title styling with none rather than A/C's added double quotes.

## seg_p0041_fn_003

**Latin:** Πᾶσαν σχεδὸν τὴν γῆν διελθὼν, καὶ ἐπὶ πέντε καὶ τριάκοντα ὑπὲρ Χριστοῦ τῷ εὐαγγελίῳ διαθλεύσας ἐνιαυτοῖς. Niceph. hist. eccles. lib. 12. cap. 34. Vix triginta annorum spatio et Romanos, et Persas, et Parthos, et Medos, et Indos, et Scythas, et Sauromatas, et Sarracenos, et omne prorsus humanum genus sub jugum mitteret veritatis, &c. Chrysost. homil. 4. de laudib. Pauli. Clemens in epistola ad Corinthios pag. 8. de eodem: Κῆρυξ γενόμενος ἐν τῇ ἀνατολῇ καὶ ἐν τῇ δύσει, τὸ γενναῖον τῆς πίστεως αὑτοῦ κλέος ἔλαβεν δικαιοσύνην διδάξαι ὅλον τὸν κόσμον, καὶ ἐπὶ τὸ τέρμα τῆς δύσεως ἐλθὼν, καὶ μαρτυρήσας ἐπὶ τῶν ἡγουμένων, οὕτως ἀπηλλάγη τοῦ κόσμου. In oriente ac occidente verbi præco factus, illustrem fidei suæ fainam sortitus est, in justitia mundum universum instruens, et ad occidentis terminos veniens, et sub imperatoribus martyrium subiens, sic e mundo migravit.

**Final:** Πᾶσαν σχεδὸν τὴν γῆν διελθὼν, καὶ ἐπὶ πέντε καὶ τριάκοντα ὑπὲρ Χριστοῦ τῷ εὐαγγελίῳ διαθλεύσας ἐνιαυτοῖς. Nicephorus, Ecclesiastical History, book 12, chapter 34. In scarcely the space of thirty years he brought the Romans, the Persians, the Parthians, the Medes, the Indians, the Scythians, the Sauromatae, the Saracens, and indeed the whole human race under the yoke of truth, etc. Chrysostom, Homily 4, On the Praises of Paul. Clement, in his Epistle to the Corinthians, page 8, concerning the same: Κῆρυξ γενόμενος ἐν τῇ ἀνατολῇ καὶ ἐν τῇ δύσει, τὸ γενναῖον τῆς πίστεως αὑτοῦ κλέος ἔλαβεν δικαιοσύνην διδάξαι ὅλον τὸν κόσμον, καὶ ἐπὶ τὸ τέρμα τῆς δύσεως ἐλθὼν, καὶ μαρτυρήσας ἐπὶ τῶν ἡγουμένων, οὕτως ἀπηλλάγη τοῦ κόσμου. Having become a herald of the word in the East and the West, he obtained the illustrious renown of his faith, instructing the whole world in righteousness; and coming to the limits of the West and undergoing martyrdom under the emperors, he thus departed from the world.

- Base: composite · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: The Latin source presents each Greek quotation differently: the Nicephorus passage stands alone in Greek with no Latin rendering, whereas the Clement quotation is followed by Ussher's own Latin translation ('In oriente ac occidente verbi præco factus... sic e mundo migravit'). I keep both Greek quotations verbatim, drop the bracketed English additions (nothing in the Latin corresponds to them for Nicephorus), and render Ussher's Latin version of Clement, which all candidates omitted; this correctly yields 'herald of the word' (verbi, absent from the Greek) and 'undergoing martyrdom under the emperors' (sub imperatoribus martyrium subiens).
- Issue on gpt61sol `[Having traversed almost the whole earth and laboured in the Gospel for Christ for thirty-five years.]` → **accept** [judge severity: minor]: The Nicephorus Greek has no Latin counterpart in the source; a bracketed English rendering is an addition not present in the Latin.
- Issue on gpt61sol `[Having become a herald in the East and the West... he thus departed from the world.]` → **accept**: Ussher's Latin 'In oriente ac occidente... sic e mundo migravit' is in the source and must be rendered; A translated the Greek instead and left the Latin untranslated.
- Issue on opus48 `[Having become a herald in the East and in the West... he thus departed from the world]` → **accept**: Same omission: the Latin clause following the Greek is not rendered.
- Issue on opus48 `bearing witness before the rulers` → **accept** [judge severity: major]: The Latin to render is 'sub imperatoribus martyrium subiens' = 'undergoing martyrdom under the emperors'; B's rendering of the Greek drops the explicit martyrdom and the 'emperors'.
- Issue on gemini31 `bearing witness before the rulers` → **accept** [judge severity: major]: Same: Ussher's Latin specifies martyrdom 'under the emperors', more specific than the Greek, and must be preserved.
- Issue on gemini31 `[Having become a herald in the east and in the west ... he thus departed from the world]` → **accept** [judge severity: minor]: The Latin sentence rendering Clement's Greek is present in the source but left untranslated.

## seg_p0041_fn_004

**Latin:** Rom. cap. 16. ver. 10.

**Final:** Rom. 16:10.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin "Rom. cap. 16. ver. 10." is an abbreviated scripture citation; "Rom. 16:10." preserves the abbreviated book name matching the Latin "Rom." and renders chapter/verse in standard modern form. C's expansion to "Romans" needlessly departs from the Latin's abbreviation.

## seg_p0041_s0001

**Latin:** Aristobulum quoque cujus ipse in epistola ad Romanos^f meminit, Britannorum episcopum a Paulo ordinatum, in Menæis Græcorum invenio: ubi Aristobuli ad decimum quintum diem Martii, hujusmodi fit commemoratio: “ Οὗτος ἦν εἷς τῶν ἑβδομήκοντα μαθητῶν, ἠκολούθησε δὲ τῷ ἁγίῳ ἀποστόλῳ Παύλῳ, κηρύττων τὸ εὐαγγέλιον εἰς πᾶσαν τὴν οἰκουμένην διακονῶν αὐτῷ· ὑφ᾽ οὗ καὶ χειροτονεῖται ἐπίσκοπος εἰς τὴν τῶν Βρετανῶν χώραν, ἀγρίων ἀνδρῶν καὶ ὠμοτάτων· παρ᾽ ὧν ποτὲ μὲν τυπτόμενος, ποτὲ δὲ καὶ κατὰ τῆς ἀγορᾶς συρόμενος, πολλοὺς ἔπεισε τῷ Χριστῷ προσελθεῖν· ὅθεν καὶ ἐκκλησίας συστησάμενος, καὶ πρεσβυτέρους καὶ διακόνους ἐν αὐτῇ καταστήσας, ἐτελειώθη. E septuaginta discipulis erat hic unus, sequutus est autem S. Paulum, prædicans evangelium, et ubique terrarum ministrans illi. A quo et episcopus ordinatus est in Britannorum regionem, ferorum et sævissimorum hominum. A quibus aliquando quidem verberibus affectus, aliquando etiam per forum tractus, multis persuasit ut Christo se adjungerent. Unde et ecclesiis constitutis, et presbyteris et diaconis in ea ordinatis, vitam consummavit."

**Final:** I also find in the Greek Menaia that Aristobulus, whom Paul himself mentions in his epistle to the Romans, was ordained by Paul as bishop of the Britons; there, on the fifteenth day of March, Aristobulus is commemorated as follows: “Οὗτος ἦν εἷς τῶν ἑβδομήκοντα μαθητῶν, ἠκολούθησε δὲ τῷ ἁγίῳ ἀποστόλῳ Παύλῳ, κηρύττων τὸ εὐαγγέλιον εἰς πᾶσαν τὴν οἰκουμένην διακονῶν αὐτῷ· ὑφ᾽ οὗ καὶ χειροτονεῖται ἐπίσκοπος εἰς τὴν τῶν Βρετανῶν χώραν, ἀγρίων ἀνδρῶν καὶ ὠμοτάτων· παρ᾽ ὧν ποτὲ μὲν τυπτόμενος, ποτὲ δὲ καὶ κατὰ τῆς ἀγορᾶς συρόμενος, πολλοὺς ἔπεισε τῷ Χριστῷ προσελθεῖν· ὅθεν καὶ ἐκκλησίας συστησάμενος, καὶ πρεσβυτέρους καὶ διακόνους ἐν αὐτῇ καταστήσας, ἐτελειώθη. [He was one of the seventy disciples and followed the holy apostle Paul, preaching the Gospel throughout the inhabited world and ministering to him. Paul also ordained him bishop for the country of the Britons, a savage and most cruel people. Although they sometimes beat him and sometimes even dragged him through the marketplace, he persuaded many to come to Christ. Thus, after establishing churches and appointing presbyters and deacons in that country, he ended his life.]”

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: C is the only error-free candidate and alone renders the singular 'in ea' / 'ἐν αὐτῇ' correctly as the region ('in that country'), since 'in ea' cannot agree with the plural 'ecclesiis'/'ἐκκλησίας'. I made two minimal edits: removed the extra double quotes C put around 'Menaia' (the Latin's only double-quote pair wraps the whole Menaea citation), and restored the spelled-out date 'the fifteenth day of March' to match the Latin 'ad decimum quintum diem Martii'.
- Issue on gemini31 `ordained presbyters and deacons in them` → **accept** [judge severity: minor]: Latin 'in ea' and Greek 'ἐν αὐτῇ' are singular and refer back to 'regionem'/'χώραν'; 'in them' wrongly agrees with the plural 'ecclesiis'.
- Issue on opus48 `in them` → **accept** [judge severity: minor]: Same error: singular 'in ea'/'ἐν αὐτῇ' points to the region, not the plural churches.

## seg_p0042_fn_001

**Latin:** 2 Tim. cap. 4. ver. 21.

**Final:** 2 Tim. 4:21.

- Base: gpt61sol · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: The Latin is a bare scripture citation, "2 Tim. cap. 4. ver. 21."; candidates A and B render it in standard modern scholarly short form matching the Latin's own abbreviated book name (2 Tim.), with chapter and verse as 4:21, and the trailing period preserved.

## seg_p0042_fn_002

**Latin:** lib. 7. Constitutionum apostolicarum, cap. 47.

**Final:** Apostolic Constitutions, book 7, chapter 47.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin 'lib. 7. Constitutionum apostolicarum, cap. 47.' is a bare citation = book 7 of the Apostolic Constitutions, chapter 47; A/B render it exactly with no added punctuation. C wrongly wraps the title in quotation marks the Latin does not have, so I use A.
- Issue on gpt61sol `"Apostolic Constitutions"` → **accept**: No double quotation marks are present in the Latin; adding them violates the quote-preservation rule.

## seg_p0042_s0001

**Latin:** Similiter et apud Dorotheum in synopsi, Aristobulum episcopum Britanniæ factum fuisse legimus : et in fragmento, quod Helecæ Cæsaraugustani episcopi nomine habetur editum : " Britannis celebris est memoria multorum martyrum, præcipue S. Aristobuli unius de LXXII. discipulis, qui dictus est etiam Zebedæus (Pater Jacobi, et Joannis martyris, Mariæ Salome) qui cum Petro Romam petivit. Inde relictis domesticis suis, missus in Angliam episcopus, occubuit martyr in secundo anno imperatoris Neronis sævissimi." Ita enim pagina 108. editionis Cæsaraugustanæ habetur. Verum quæ parenthesi inclusimus, sic sunt corrigenda : " Pater Jacobi et Joannis, maritus Mariæ Salomes." In sequente enim pagina, Concordia Petri apostoli uxor, Aristobuli et Salomes filia fuisse perhibetur. " S. Petrus," inquit author, " in honore habetur in Hispaniis, et ejus uxor Concordia passa Romæ sub Nerone, non multo prius quam ipse pateretur. Fuit hæc, ut docet M. Maximus in commentariis ad epistolam S. Petri, filia Aristobuli vel Zebedæi, et Salomes; socrus etiam Andreæ, qui duxit alteram sororem Concordiæ, et Jacobi et Joannis. Fuit autem Aristobulus cognomento Zebedæus, frater Barnabæ apostoli Domini." Hæc ille : cui de Petro, ducente in uxorem filiam Aristobuli, fratris Barnabæ apostoli, astipulantur etiam Græci apud Metaphrastam in commentario de Petro et Paulo, et in Menæis, ad XXIX. Junii diem.

**Final:** Similarly, in Dorotheus's Synopsis as well, we read that Aristobulus was made bishop of Britain; and in the fragment which is published under the name of Heleca, bishop of Saragossa: "Among the Britons the memory of many martyrs is celebrated, especially of St. Aristobulus, one of the seventy-two disciples, who was also called Zebedee (father of James, and of John the martyr, of Mary Salome), who went to Rome with Peter. Then, leaving his household behind, sent into England as bishop, he died a martyr in the second year of the most savage emperor Nero." For so it stands on page 108 of the Saragossa edition. But what we enclosed in the parenthesis must be corrected thus: "Father of James and John, husband of Mary Salome." For on the following page Concordia, the wife of the apostle Peter, is reported to have been the daughter of Aristobulus and Salome. "St. Peter," says the author, "is held in honour in Spain, and his wife Concordia suffered at Rome under Nero, not long before he himself suffered. She was, as M. Maximus teaches in his commentaries on the epistle of St. Peter, the daughter of Aristobulus, or Zebedee, and of Salome—who was also the mother-in-law of Andrew, who married the other sister of Concordia, and of James and John. Now Aristobulus, surnamed Zebedee, was the brother of Barnabas, the apostle of the Lord." Thus he writes; and with him, concerning Peter's taking to wife the daughter of Aristobulus, the brother of the apostle Barnabas, the Greeks too agree — in Metaphrastes, in his commentary on Peter and Paul, and in the Menaia, under the day of June 29.

- Base: opus48 · confidence: medium · needs human: True
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: Based on A (clean, literal, keeps all quotation marks/brackets and renders 'passa' as the main clause correctly). Minimal edits: 'I enclosed'→'we enclosed' to match the plural 'inclusimus' (and A's own 'we read' for 'legimus'); 'another'→'the other' for 'alteram'; and the key correction of 'socrus etiam Andreæ'. Since Andrew married Concordia's sister ('alteram sororem Concordiæ'), his mother-in-law can only be the sisters' mother, Salome—so 'socrus' construes with Salomes, not with Concordia (hæc). A, B, and C all wrongly made Concordia the mother-in-law of Andrew.
- Issue on gpt61sol `she was the daughter of Aristobulus, or Zebedee, and Salome; also the mother-in-law of Andrew` → **accept** [judge severity: major]: Correct: Andrew married 'alteram sororem Concordiæ', so his mother-in-law is the sisters' mother Salome; 'socrus' attaches to Salomes, not to Concordia. B (like A and C) misassigns it to Concordia.
- Issue on gpt61sol `I read` → **accept** [judge severity: minor]: 'legimus' is plural; a number mismatch, though the editorial singular is a defensible convention. I render the plural 'we'.
- Issue on gpt61sol `I have enclosed` → **accept** [judge severity: minor]: 'inclusimus' is plural; same number issue, rendered 'we enclosed'.
- Issue on gpt61sol `is held in honour in Spain, as is his wife Concordia, who suffered martyrdom at Rome` → **accept** [judge severity: minor]: Latin makes 'passa' the main predicate of Concordia; B extends 'held in honour' to her and demotes her martyrdom to a relative clause. A/C keep the correct structure.
- Issue on opus48 `the mother-in-law also of Andrew, who married another sister of Concordia` → **accept**: Uncaught by judges: same socrus misassignment; corrected to make Salome, not Concordia, Andrew's mother-in-law.
- Issue on gemini31 `also the mother-in-law of Andrew, who married the other sister of Concordia` → **accept**: Uncaught by judges: same socrus misassignment as A/B; corrected.

## seg_p0042_s0002

**Latin:** In fine posterioris^g ad Timotheum epistolæ, commemorantur simul ab apostolo Pudens, et Linus, et Claudia.

**Final:** At the end of the latter epistle to Timothy, Pudens, and Linus, and Claudia are mentioned together by the apostle.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C best matches the Latin: passive 'commemorantur ... ab apostolo' is rendered as a passive ('are mentioned ... by the apostle'), the polysyndeton 'et Linus, et Claudia' is preserved as 'and Linus, and Claudia', and 'posterioris' is given literally as 'latter' (Ussher chose 'posterioris', not 'secundæ').

## seg_p0042_s0003

**Latin:** Linum, primum Ecclesiæ Romanæ episcopum a Paulo ordinatum, Claudiæ filium fuisse innuit Pseudo-Clemens^h.

**Final:** Pseudo-Clement implies that Linus, the first bishop of the Roman Church ordained by Paul, was the son of Claudia.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: Candidate A renders the whole appositive phrase "primum Ecclesiæ Romanæ episcopum a Paulo ordinatum" as a single unbroken unit, matching the Latin where "a Paulo ordinatum" modifies "episcopum" without a break; B and C insert a comma before "ordained by Paul" that splits this appositive. "innuit" = implies, "Claudiæ filium" = son of Claudia, and "Pseudo-Clemens" = Pseudo-Clement are all rendered exactly.

## seg_p0042_s0004

**Latin:** Patrem vero Lini Herculanum quendam fuisse liber pontificalis asserit. Nostri Claudiam natione Britannam, et Pudentis uxorem fuisse, ex Martiale poeta colligunt: qui^i de Claudia ita cecinit: Claudia cœruleis cum sit Ruﬃna Britannis Edita, cur Latiæ pectora plebis habet?

**Final:** The Book of the Pontiffs, however, asserts that the father of Linus was a certain Herculanus. Our own writers gather from the poet Martial that Claudia was British by nationality and the wife of Pudens; for he sang of Claudia thus: Although Claudia Rufina is sprung from the woad-blue Britons, why does she possess the heart of the Latin common folk?

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: A is the strongest base: it has no quotation marks (the Latin prints none, so B's added quotes around the title and the verse are unwarranted), takes 'cum...sit edita' concessively as 'although' (fitting the epigram's British-origin-vs-Latin-heart contrast, unlike C's 'Since'), and renders 'habet' as 'possess' rather than C's 'hold the hearts.' I made one minimal edit, changing 'the Latin people' to 'the Latin common folk' to render 'Latiæ plebis' (the Latian commons), a nuance A otherwise flattened.
- Issue on gpt61sol `the heart of the Latin people` → **accept** [judge severity: minor]: 'plebis' is genitive 'of the common people/commons'; 'the Latin people' drops that sense. Genuine minor nuance, which I also corrected in the A base.
- Issue on gemini31 `why does she hold the hearts of the Latin people?` → **accept** [judge severity: major]: 'habet' means she has/possesses the Latian plebs' heart (Roman sensibility despite British birth); 'hold the hearts' instead suggests winning their affection, which the Latin does not say.

## seg_p0043_fn_001

**Latin:** Martial. lib. 11. epigram. 53.

**Final:** Martial, book 11, epigram 53.

- Base: all-identical · confidence: high · needs human: False
- Legend: n/a (no model call)
- Decision: identical, no issues

## seg_p0043_fn_002

**Latin:** Dempster. Historiæ ecclesiasticæ (quam vocat) lib. 3. num. 102.

**Final:** Dempster, Ecclesiastical History (as he calls it), book 3, number 102.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin ('Historiæ ecclesiasticæ (quam vocat) lib. 3. num. 102.') contains no quotation marks, so candidates A and C wrongly add them around the title; per the rule to keep only the quotation marks the Latin has, B — which uses no quotation marks — is correct. 'quam vocat' ('which he calls') is captured by '(as he calls it)', and the numerals/book reference match exactly.

## seg_p0043_fn_003

**Latin:** lib. de conjug. præcept. ad ﬁnem.

**Final:** In the book On the Precepts of Marriage, near the end.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: The Latin "lib. de conjug. praecept. ad finem" is a bare citation: "lib." (the book) + "de conjug. praecept." (On Conjugal/Marriage Precepts) + "ad finem" (near the end). A renders all three elements faithfully, adds no author's name, and introduces no quotation marks the Latin lacks.
- Issue on gpt61sol `Plutarch,` → **accept** [judge severity: minor]: The Latin names no author; 'Plutarch' is a correct identification of Coniugalia Praecepta but is not in the source text, so it is an addition.
- Issue on gpt61sol `“Precepts of Marriage,”` → **accept** [judge severity: minor]: The Latin 'lib.' (the book) is present and should be rendered; C drops it and also adds quotation marks the Latin does not have.

## seg_p0043_fn_004

**Latin:** Sidon. Apollinar. in Propemptico ad libellum. Carm. 24.

**Final:** Sidonius Apollinaris, in the Propempticon to his little book, Poem 24.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gemini31, C=gpt61sol
- Decision: A retains the technical genre term 'Propempticon' (Latin 'Propemptico', a send-off poem), correctly renders 'ad libellum' as 'to his little book', and adds no punctuation the Latin lacks. The Latin has no quotation marks, so B's and C's quotes are unwarranted insertions.
- Issue on gpt61sol `A Farewell` → **accept** [judge severity: minor]: Latin 'Propemptico' names a specific poetic genre (escort/send-off poem); 'A Farewell' softens the technical term, and C also adds quotation marks absent from the Latin.

## seg_p0043_fn_005

**Latin:** Id. lib. 4. epigram. 13.

**Final:** The same, book 4, epigram 13.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin "Id." abbreviates "Idem" (the same author), correctly rendered as "The same"; the numeral, book number, and epigram number match the Latin exactly.
- Issue on gemini31 `Ibid.` → **reject**: No judge flagged this, but "Id." = Idem (same author), not "Ibid." = Ibidem (same place/work); A mistranslates the abbreviation.
- Issue on gpt61sol `Martial` → **reject**: The Latin prints "Id." (the same author), not "Martialis"; supplying the author's name paraphrases beyond the Latin wording even if epigrams imply Martial.

## seg_p0043_s0001

**Latin:** Quale decus formæ? Romanam credere matres Italides possunt, Atthides esse suam.

**Final:** What grace of form? Italian mothers can believe her Roman, and the women of Attica their own.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: B is the most faithful: 'What grace of form' renders 'decus formæ' literally (keeping 'decus'='grace/honour', not collapsing to 'beauty'), and 'the women of Attica' renders the substantive 'Atthides' (Attic women) without importing 'mothers' from the first clause, while the elided '...their own' mirrors Latin 'esse suam'. I restored the interrogative '?' to match the Latin's printed 'Quale decus formæ?' and changed 'might' to 'can' for the present indicative 'possunt'.
- Issue on gpt61sol `Attic mothers` → **accept** [judge severity: minor]: 'Atthides' is the substantive for Attic/Athenian women; 'matres' belongs only to the first clause, so adding 'mothers' is a minor over-specification. Defensible by parallelism but genuine; avoided in the chosen rendering.

## seg_p0043_s0002

**Latin:** Dii bene, quod sancto peperit fœcunda marito Quot sperat generos, quotque puella nurus.

**Final:** The gods be praised that she, fruitful, has borne to her revered husband as many children as the young woman hopes for in sons-in-law and daughters-in-law.

- Base: gpt61sol · confidence: medium · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: A alone reads the Latin correctly: 'generos' and 'nurus' are objects of 'sperat', not of 'peperit' — she bore her husband as many children as she, a 'puella', hopes to gain sons-in-law and daughters-in-law (each daughter yields a son-in-law, each son a daughter-in-law). I trimmed A's added 'still', rendered 'sancto' as 'revered', and added 'to' to 'marito'.
- Issue on gpt61sol `as many children as she, still young, hopes for sons-in-law and daughters-in-law` → **reject** [judge severity: minor]: Collapsing the two 'quot' clauses preserves the correct sense (children counted against hoped-for in-laws); English cannot easily double the correlative without distortion, so this is stylistic, not an error.
- Issue on gpt61sol `still young` → **accept** [judge severity: minor]: 'puella' means girl/young woman; 'still' adds a temporal nuance not in the Latin. Removed.
- Issue on opus48 `she has borne to her devoted husband as many sons-in-law, and as many daughters-in-law` → **accept** [judge severity: major]: Makes 'generos'/'nurus' the things borne; but they govern 'sperat' — the implied object of 'peperit' is children. Genuine major error.
- Issue on gemini31 `borne to her revered husband as many sons-in-law and daughters-in-law as the young woman hopes for` → **accept** [judge severity: major]: Same error as B: 'generos'/'nurus' are what she hopes for, not what she bore. Major.

## seg_p0043_s0003

**Latin:** Sic placeat superis, ut conjuge gaudeat uno, Et semper natis gaudeat illa tribus.

**Final:** So may it please the gods above that she rejoice in one husband alone, and that she rejoice always in her three children.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: B is the most literal faithful rendering: 'Sic'='So', 'placeat superis'='may it please the gods above', the emphatic 'conjuge uno'='one husband alone' (the univira ideal), 'semper'='always', and 'natis tribus'='three children' with 'illa' as subject. A drops 'superis'=above and the force of 'uno'; C is close but loses 'uno's emphasis.
- Issue on gemini31 `the gods above` → **reject** [judge severity: minor]: 'superi' conventionally denotes the gods above (the celestial powers); glossing the substantivized adjective as 'gods above' is standard and correct, not an addition.

## seg_p0043_s0004

**Latin:** Atque iterum^k de nuptiis Pudentis et Claudiæ: Claudia, Rufe, meo nubit peregrina Pudenti; Macte esto tædis, o Hymenæe, tuis.

**Final:** And again concerning the marriage of Pudens and Claudia: Claudia, Rufus, a foreigner, is marrying my Pudens; be blessed, O Hymenaeus, with your marriage torches.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: B best renders 'Macte esto tædis, o Hymenæe, tuis': the honorific 'macte esto' is addressed to the vocative 'o Hymenæe' with 'tædis tuis' as instrumental ('be blessed... with your torches'), and it keeps the full name Hymenaeus matching 'Hymenæe' and the nominative 'peregrina'. I removed B's single quotation marks because the printed Latin contains no quotation marks here, and the rule is to match the Latin's marks, not to supply them.
- Issue on gpt61sol `Hymenaeus, blessings upon your wedding torches!` → **accept** [judge severity: minor]: Genuine minor shift: 'macte esto... tædis tuis' honors Hymenaeus by his torches (instrumental ablative); 'blessings upon your wedding torches' redirects the blessing onto the torches.
- Issue on opus48 `blessing be upon your torches, O Hymen` → **accept** [judge severity: minor]: Same instrumental idiom shifted: the blessing is on Hymenaeus in respect of his torches, not bestowed on the torches; 'Hymen' also abbreviates the vocative 'Hymenæe'.

## seg_p0043_s0005

**Latin:** Tam bene rara suo miscentur cinnama nardo, Massica Thesæis tam bene vina favis.

**Final:** So well is rare cinnamon mixed with its nard, so well are Massic wines mixed with Thesean honeycombs.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=opus48, C=gemini31
- Decision: C is best: it renders the passive miscentur ("is/are mixed"), the plural Massica vina ("Massic wines"), favis as "honeycombs," and crucially keeps the proper epithet Thesæis as "Thesean." My only change is supplying the gapped verb in the second clause (which Latin leaves to the single miscentur) for modern readability.
- Issue on opus48 `Attic honeycombs` → **reject**: Unflagged error: the Latin is Thesæis ("Thesean"), a proper epithet that must match; "Attic" is an interpretive substitution, so B is disqualified as base despite otherwise strong grammar.
- Issue on gpt61sol `Thesean honey` → **reject**: Unflagged loosening: favis = honeycombs, not "honey"; A also makes miscentur active and vina singular.

## seg_p0043_s0006

**Latin:** Nec melius teneris junguntur vitibus ulmi, Nec plus lotos aquas, littora myrtus amat.

**Final:** Nor are elms better joined to tender vines, nor does the lotus love the waters more, or the myrtle the shores.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: A best mirrors the Latin: the two 'Nec'-clauses are rendered as 'Nor...nor', both comparatives are captured ('melius junguntur' = 'better joined', 'plus...amat' = 'love...more'), and the zeugma of 'amat' governing both 'lotos aquas' and 'littora myrtus' is preserved by letting 'or the myrtle the shores' depend on the shared verb. No edit is needed; register is modern scholarly.
- Issue on gpt61sol `or the myrtle the shores, any more` → **accept** [judge severity: minor]: Genuine minor awkwardness: suspending 'any more' to the very end after both clauses reads clumsily, though 'plus...amat' and the zeugma are semantically preserved; a style issue, not a meaning error.

## seg_p0043_s0007

**Latin:** Candida perpetuo reside Concordia lecto, Tamque pari semper sit Venus æqua jugo.

**Final:** Fair Concord, abide forever upon the couch, and may Venus ever be favourable to a yoke so evenly matched.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin has a vocative plus imperative ('Candida... Concordia reside') best rendered 'Fair Concord, abide', which B and C preserve better than A's jussive 'May fair Concord reside'; 'lecto' is plain 'couch/bed' with no possessive and no 'marriage', so I take B and change 'their couch' to 'the couch' and 'be kind' to 'be favourable' (for 'æqua'), keeping 'tam pari... jugo' as 'a yoke so evenly matched'.
- Issue on gpt61sol `their marriage bed` → **accept** [judge severity: minor]: 'lecto' is simply 'bed/couch'; both 'their' and 'marriage' are additions with no warrant in the Latin wording. The same 'their' is an unflagged addition in A and B, which I avoid by using 'the'.

## seg_p0043_s0008

**Latin:** Diligat ipsa senem quondam: sed et illa marito Tunc quoque cum fuerit, non videatur anus.

**Final:** May she herself love him when he is an old man: but may she also, even when she is old, not seem an old woman to her husband.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A is accurate and scholarly: it correctly construes the dative 'marito' with 'videatur' ('not seem an old woman to her husband'), renders 'senem' (an old man) and 'anus' (old woman) precisely, and captures 'Tunc quoque cum fuerit' as 'even when she is old'. C is close but weakens 'anus' to merely 'old'; B misreads the syntax.
- Issue on opus48 `grown old to her husband, then likewise not seem an old woman` → **accept** [judge severity: minor]: Correct: 'marito' is the dative of the person to whom she should 'non videatur anus', not an object of 'cum fuerit'; B mis-attaches it.
- Issue on opus48 `when she shall have grown old to her husband` → **accept** [judge severity: minor]: Same error: 'marito' belongs with 'non videatur' ('not seem... to her husband'), so B's placement misconstrues the Latin.

## seg_p0043_s0009

**Latin:** Quod epigramma cum ad Rufum de Pudente scriptum fuerit: Thomas Dempsterus^l, homo multæ lectionis, sed nullius plane judicii, ipsi Pudenti nomen etiam Rufi apposuit, ut inde fortasse disceremus, quare uxor illius “Claudia Romano cognomento assumpto Ruﬁna dicta” fuerit: pari nempe acumine, quo eandem Claudiam “inter matronas laude continentiæ clarissimas numerare Plutarchum^m” idem asserit: cum is Κλαυδίας τῆς παλαιᾶς Claudiæ illius priscæ, Vestalis utique illius nominatissimæ, Quæ^n contra satis Albulam tumentem Duxit virgineo ratem capillo: Non hujus, quæ eodem cum illo vixit seculo, mentionem faciat. Et quo Pudentem maritum, centurionem aut primipilarem in Britannia vel Germania militantem, exulem in Scotiam, ob Christianæ pietatis professionem, extra Romani imperii fines, relegatum fuisse colligit, ex illo Martialis carmine : Cernere^o Parrhasios dum te juvat, Aule, triones Cominus et Scythici sidera ferre poli.

**Final:** Although this epigram was written to Rufus about Pudens, Thomas Dempster, a man of much reading but plainly of no judgment, even assigned the name of Rufus to Pudens himself, so that from this we might perhaps learn why his wife "Claudia, having assumed a Roman cognomen, was called Rufina": with the same acumen, to be sure, by which he likewise asserts that "Plutarch numbers this same Claudia among the matrons most renowned for the praise of continence," whereas he (Plutarch) makes mention of Κλαυδίας τῆς παλαιᾶς, that ancient Claudia, that most renowned Vestal, assuredly, Who, against the Albula swollen enough, drew the vessel with her maiden hair—not of this one, who lived in the same age as Plutarch himself. And with the same acumen he infers that her husband Pudens, a centurion or former chief centurion serving in Britain or Germany, was banished as an exile into Scotland, beyond the borders of the Roman empire, on account of his profession of Christian piety, from that poem of Martial: While it pleases you, Aulus, to behold the Parrhasian Bears close at hand, and to bear the stars of the Scythian pole.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: Based on B, the only candidate that keeps the two verse citations unquoted as the Latin does; I restored 'satis' (modifying 'tumentem' → 'the Albula swollen enough') and 'utique' ('assuredly'), fixed the dangling 'Et quo' into 'And with the same acumen he infers', made 'cum illo' explicitly = Plutarch, and rendered Ussher's own Latin apposition 'Claudiæ illius priscæ' ('that ancient Claudia') as text rather than bracketing it as an editorial gloss.
- Issue on gpt61sol `who drew a ship with her virgin hair against the swollen current of the Albula` → **accept** [judge severity: minor]: 'satis' (qualifying 'tumentem') is genuinely unrendered; restored as 'swollen enough'.
- Issue on gpt61sol `the Parrhasian stars` → **accept** [judge severity: minor]: 'Parrhasios triones' = the Wain/Bears (Septentriones), a constellation; 'stars' generalizes.
- Issue on gemini31 `And by which he infers that her husband Pudens` → **accept** [judge severity: minor]: 'Et quo' continues 'pari acumine'; a relative with no main clause reads as a fragment. Fixed to 'And with the same acumen he infers'.
- Issue on gemini31 `Who drew the ship against the swelling currents of the Albula with her maiden hair` → **accept** [judge severity: minor]: 'satis' is dropped; restored attaching to 'tumentem'.
- Issue on gemini31 `that most renowned Vestal Virgin` → **accept** [judge severity: minor]: 'utique' ('assuredly/at any rate') is unrendered; restored.
- Issue on opus48 `as Pudens` → **accept** [judge severity: major/minor]: 'cum illo' refers to Plutarch, the subject of 'cum is... faciat', not Pudens.
- Issue on opus48 `who lived in the same age as Pudens` → **accept** [judge severity: major/minor]: Genuine major error: 'illo' = Plutarch; Ussher's point is that this Claudia was Plutarch's own contemporary, not the 'prisca' Vestal he names.
- Issue on opus48 `against the swelling Albula, well enough / Drew the vessel` → **accept** [judge severity: minor]: By word order 'satis' modifies 'tumentem' (the Albula considerably swollen), not 'Duxit'.

## seg_p0044_fn_001

**Latin:** Martial. lib. 6. Epigram. 58.

**Final:** Martial, book 6, epigram 58.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: The Latin is a bare citation—"Martial. lib. 6. Epigram. 58."—with no work-title; A/B render it faithfully by expanding the standard abbreviations (lib. = book, Epigram. 58 = epigram 58). C's inserted title "Epigrams" has no warrant in the Latin, which uses "Epigram." as the singular locator for epigram 58, not as a work title.

## seg_p0044_fn_002

**Latin:** Rob. Person. de convers. Ang. part. 1. cap. 1. sec. 18. Vid. Is. Pontani hist. Gelricæ lib. 1. pag. 72.

**Final:** Robert Persons, On the Conversion of England, part 1, chapter 1, section 18. See Isaac Pontanus, History of Guelders, book 1, page 72.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=opus48, B=gpt61sol, C=gemini31
- Decision: The Latin contains no double quotation marks, so candidate A is the only one that does not wrongly introduce them around the two work-titles; it correctly expands the abbreviations (Rob. Person.→Robert Persons, de convers. Ang.→On the Conversion of England, Vid.→See, Is. Pontani→Isaac Pontanus, hist. Gelricæ→History of Guelders) and keeps part/chapter/section/book/page numbers exactly.
- Issue on gpt61sol `“The Conversion of England,” / “History of Guelders”` → **reject**: Latin has no quotation marks; added quotes violate the no-add rule (not a flagged claim, but noting the divergence).
- Issue on gemini31 `"On the English Conversion" / "History of Guelders"` → **reject**: Latin has no quotation marks to reproduce; quotes are added, and 'English Conversion' is a stiffer rendering of de conversione Anglorum than 'Conversion of England'.

## seg_p0044_fn_003

**Latin:** Martial. lib. 11. epigram. 4.

Et qui purpureis jam tertia nomina fastis,
Iane, refers Nervæ.

Trajanus vero post adoptionem, Nerva etiam dictus est: ut apud Ælianum, in
Tacticorum proœmio ad Hadrian. Imp. Ἐπεὶ δὲ τῷ Θεῷ πατρί σου Νέρουᾳ
συμβαλὼν, &c.

**Final:** Martial, book 11, epigram 4: "And you, Janus, who now record in the purple fasti, for the third time, the name of Nerva." But Trajan, after his adoption, was also called Nerva — as in Aelian, in the preface to his "Tactics" addressed to the emperor Hadrian: Ἐπεὶ δὲ τῷ Θεῷ πατρί σου Νέρουᾳ συμβαλὼν, &c.

- Base: opus48 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: C renders "tertia nomina ... refers Nervæ" correctly as recording Nerva's name for the third time (his third consulship) in the fasti; I kept it with two minimal edits: "crimson" → "purple" for purpureis, and I dropped the bracketed English gloss of the Greek, since Ussher prints the Greek verbatim (ending &c.) with no translation and the Latin has no such addition.
- Issue on gemini31 `bring back the third names of Nerva to the purple fasti` → **accept** [judge severity: major]: "tertia nomina ... refers Nervæ" is the poetic idiom for Janus recording Nerva's name for the third time (third consulship); "the third names" + literal "bring back" obscures the chronological sense.
- Issue on gemini31 `[But since having met with your divine father Nerva, etc.]` → **accept** [judge severity: minor]: The Latin quotes the Greek verbatim with no translation; the bracketed gloss is an addition not in the source. (The same unflagged addition appears in A and C; I remove it in all.)

## seg_p0044_s0001

**Latin:** Ubi argutissimus criticus Scotici vocabulum, pro Scythici, reponendum esse conjicit: oblitus, apud Claudianum, Apollinarem Sidonium ac veteres illos, primam Scotici nominis syllabam semper productam legi; et in antiquis manuscriptis Scottos geminata litera passim exarari consuevisse. Neque sui dissimilis est, quum addit, Personium “probare^p in conversione Anglicana Claudiam non potuisse esse Anglam,” quasi quisquam eam Dempsteri insaniret insaniam, ut Claudiæ temporibus Angliam quæreret in Britannia: aut id argumentatione sua conficere non conaretur Personius, B. Claudiam cujus Paulus meminit, non fuisse Britannam illam, cujus formæ decus Trajano imperante Martialis laudaverit; et consequenter, absque ullo fundamento vel Scotam constitui vel Anglam. Quanquam argumentum illud, quo potissimum ille nititur, a temporis ratione deductum, non multum urgeat. Neque enim si in undecimo quem citavimus epigrammatum libello occurrrunt aliqua sub^q tertio vel Nervæ vel Trajani consulatu conscripta carmina; sequetur, et reliqua omnia eodem tempore fuisse composita. Et licet sub Trajano mortem poeta obierit: senem tamen decessisse cogitandum est, et prius familiariter usum esse Silio Italico, secundi belli Punici scriptore: quo consulatum gerente, Neronem interiisse, et alii authores confirmant, et ipse Martialis^r significat illis de Silio versiculis : Postquam bis senis ingentem fascibus annum Rexerat, asserto qui sacer orbe fuit : Emeritos Musis et Phœbo tradidit annos, Proque suo celebrat nunc Helicona foro.

**Final:** Here the most astute critic conjectures that the word Scoticus should be substituted for Scythicus, forgetting that in Claudian, Apollinaris Sidonius, and those ancients, the first syllable of the Scottish name is always read as long, and that in ancient manuscripts Scotti was everywhere customarily written with a double letter. Nor is he unlike himself when he adds that Persons "proves in The English Conversion that Claudia could not have been English," as if anyone would share that madness of Dempster, to seek England in Britain in the time of Claudia; or as if Persons did not attempt to establish by his argument that the blessed Claudia whom Paul mentions was not that British woman whose beauty Martial praised during the reign of Trajan, and consequently, that she is established as either Scottish or English without any foundation. And yet that argument on which he chiefly relies, drawn from chronology, is not very compelling. For even if in the eleventh book of epigrams which I cited there occur some poems written under the third consulship of either Nerva or Trajan, it will not follow that all the rest were composed at the same time. And although the poet died under Trajan, it must be considered that he died an old man, and had previously been on familiar terms with Silius Italicus, the writer on the Second Punic War: during whose consulship Nero perished, as other authors confirm, and as Martial himself indicates in those verses concerning Silius: After he had ruled the great year with twelve fasces, which was sacred because the world was freed, he handed over his retired years to the Muses and Phoebus, and now celebrates Helicon instead of his forum.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=opus48, C=gpt61sol
- Decision: A is the most faithful: it correctly refers 'qui sacer... fuit' to the year (not Silius), and uniquely matches the Latin's punctuation—keeping the single quotation pair of 'probare...Anglam', not quoting the book-title (conversione Anglicana has no quotes in the Latin), and leaving the verse unquoted as the Latin does. Two minimal edits: the dangling 'Quanquam... urgeat' is rendered as an independent concessive ('And yet... is not very compelling'), and 'scriptore' of 'secundi belli Punici' is given as 'the writer on the Second Punic War' to avoid implying Silius authored the war itself.
- Issue on gemini31 `Although that argument on which he chiefly relies, drawn from chronology, is not very pressing.` → **accept** [judge severity: minor]: 'Quanquam... non multum urgeat' here functions as an independent corrective concessive; 'Although...' leaves an English subordinate fragment, so 'And yet... is not very compelling' is needed.
- Issue on opus48 `he who was hallowed when the world had been set free` → **accept** [judge severity: major]: In 'ingentem... annum... qui sacer... fuit', the masculine 'qui' agrees with 'annum' and the sense (the year sacred because of the liberation) is the year, not Silius; attributing 'sacer' to the man is a genuine mistranslation.
- Issue on gpt61sol `that momentous year` → **reject** [judge severity: minor]: 'ingens' ranges over mighty/vast/great; for the consular year of the world's liberation 'momentous' is a defensible rendering, not an error—though 'great' (used in the final) stays closest to the Latin.

## seg_p0045_fn_001

**Latin:** Martial. lib. 7. Epigram. 63.

**Final:** Martial, book 7, epigram 63.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gemini31, B=gpt61sol, C=opus48
- Decision: The Latin "Martial. lib. 7. Epigram. 63." is an abbreviated citation: "lib. 7" = book 7 and "Epigram. 63" = epigram 63; the word is singular and points to the individual poem, not the work's title. A renders exactly this; B and C insert a work title ("Epigrams") that the Latin does not have, with B further adding quotation marks absent from the Latin.

## seg_p0045_s0001

**Latin:** Nerone vero summam rerum obtinente (et quidem, ut pluribus placet, sub finem imperii illius) a Paulo illa scripta est epistola, in qua Timotheum salutant Pudens et Linus et Claudia. Sed de his in capite tertio iterum etiam erit dicendi locus.

**Final:** But while Nero held supreme power (and indeed, as most hold, toward the end of his reign), that epistle was written by Paul in which Pudens, Linus, and Claudia greet Timothy. But there will again be an opportunity to speak of these in chapter three.

- Base: gemini31 · confidence: high · needs human: False
- Legend: A=gpt61sol, B=gemini31, C=opus48
- Decision: B is the only candidate that renders the opening connective 'vero' ('But'), keeps the Latin passive 'a Paulo illa scripta est epistola' (subject = the epistle), and preserves 'Sed' before the final clause; I made the single minimal edit of normalizing B's all-caps 'CHAPTER III' to 'chapter three' to match 'capite tertio' in modern scholarly register.
- Issue on gpt61sol `Paul wrote the epistle ... during Nero’s reign` → **accept**: Moving 'during Nero's reign' to the end makes it read as modifying the greetings; Latin fronts 'Nerone ... obtinente' governing the whole clause.
- Issue on gpt61sol `There will be occasion` → **accept** [judge severity: minor]: 'Sed' is dropped; Latin opens the sentence adversatively with 'Sed de his'.
- Issue on gpt61sol `There will be occasion to discuss them again in chapter 3.` → **accept** [judge severity: minor]: 'Sed' and the intensifying 'etiam' of 'iterum etiam' are unrendered; discourse nuance lost though sense preserved.
- Issue on gpt61sol `during Nero's reign` → **accept** [judge severity: minor]: 'vero' is unrendered and 'summam rerum obtinente' is flattened to 'reign'; a defensible compression but a real omission of the connective.
