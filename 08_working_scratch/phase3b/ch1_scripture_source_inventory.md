# Ussher *Antiquitates* ch. 1 — Scripture-quotation source inventory

**Purpose.** Test the whitepaper's claim (draft.md:21, :165; `glossary_ussher.jsonl`
lines 33/35/36; `translation_prompts.py:355`) that "Ussher quotes the Vulgate."
This file records which Latin Bible each of Ussher's ch. 1 scripture quotations
actually follows, with the discriminating evidence.

**Scope / status.** Chapters 1–2 (Antiquitates pp. 32–68 = annotation pages
`page_p0032`–`page_p0068`). Chapter 1 quotations adjudicated one-by-one (§2);
chapter 2 swept and found to contain **no own-voice scripture quotations** (§5).
Chapter 3 not yet examined. This is a source-attribution inventory, not a claim
about the whole work.

**Method & provenance.** Ussher's Latin is quoted from the human-locked
`regions.body[].text_gold` in the page annotation JSONs (line refs given).
Reference readings were adjudicated by Paul Boys against first-hand sources:
- **Beza** — `00_source_pdf/Novum_Testamentum_..._TheodoreBeza.pdf`
- **Tremellius–Junius** — `00_source_pdf/00_source_pdf/Biblia_sacra_..._Tremellius_Junius.pdf`
- **Vulgate** — vulgate.org, cross-checked at Blue Letter Bible (VUL) and Bible Study Tools (VUL)
- **Jerome, *De viris illustribus* 5** — Migne *PL* 23 text

**Claim discipline (per CLAUDE.md).** n = 4 own-voice quotations examined in ch. 1.
This establishes the pattern *for those four*, not "always." What would change the
conclusion: examining ch. 2–3 own-voice quotations; a critical-edition check on the
Jerome variant noted below.

---

## 1. Denominator — every ch. 1 scripture reference, classified

Ussher's own-voice quotations (where *he* prints the verse to make his own point)
are the only testable set. Verses embedded inside a quoted Church Father reflect
*that Father's* Bible, not Ussher's choice; marginal citations with no verse text
are untestable.

### A. Quoted by Ussher in his own voice — testable (n = 4)

| # | Verse | Page / body lines | Source | Verdict |
|---|-------|-------------------|--------|---------|
| 1 | Eph 2:12 | p0032 L11–14 | **Beza** (from the Greek/TR) | adapted |
| 2 | Rom 16:25–26 | p0033 L30–32 (→p0034 L01) | **Beza** (from the Greek/TR) | adapted |
| 3 | Isa 49:6 / Acts 13:47 | p0034 L02–04 | **Tremellius–Junius** (OT) | adapted |
| 4 | 2 Tim 4:16–17 | p0040 L13–17 | **Vulgate** (independent of Jerome) | adapted |

### B. Quoted but embedded in a Church Father — NOT a clean test of Ussher's Bible

| Verse | Page / lines | Embedded in | Note |
|-------|--------------|-------------|------|
| Ps 19:6 ("A summo cælo egressio ejus…") | p0040 L08–09 | Jerome, *In Amos* 5 (marg. marker `u`) | Ussher: "de quo legimus" — it is Jerome's lemma, not Ussher's selection |
| Ps 19:5 / Rom 10:18 ("In omnem terram exivit sonus eorum…") | p0035 L26–28 | Eusebius/Rufinus | inside the quoted patristic block |

> Correction logged: Ps 19:6 was earlier floated as a clean "Item 4 discriminator."
> It is **not** clean — the Latin there is Jerome's, quoted by Ussher.

### C. Cited only (marginal reference, no verse text) — untestable

| Verse | Page | How it appears |
|-------|------|----------------|
| Acts 17:30 | p0032 | alluded ("priscæ … ignorantiæ temporibus"), not quoted |
| Mark 16:15,20 + Col 1:23 | p0034 | marginal cross-reference |
| Isa 66:19 | p0034 | marginal (with Lyra reference) |
| Rom 16:10 | p0041 | "cujus ipse in epistola ad Romanos meminit" |
| 2 Tim 4:21 | p0042 | paraphrase: "commemorantur simul … Pudens, et Linus, et Claudia" |

---

## 2. The four testable quotations — evidence

  ### Item 1 — Ephesians 2:12 → Beza (parallel rendering; dependence unproven)

- **Ussher (p0032 L11–14):**  
  *fuisse absque Christo, alienos a republica Israelis, et extraneos quod ad fœdera promissionis attinet, spem non habentes, et sine Deo in mundo.*

- **Beza (1565, Eph 2:12):**  
  *Vos, inquit, illo tempore fuisse absque Christo, alienos à republica Israelis, & extraneos à pactis promissionis, spe non habentes, & Dei expertes in mundo.*

- **Textual correspondence:** Both renderings share several distinctive expressions:
  - *fuisse absque Christo*
  - *alienos a republica Israelis*
  - *extraneos ... promissionis*
  - *non habentes*
  - *in mundo*

- **Ussher's variations:**
  - *pactis promissionis* → *foedera promissionis*, replacing *pacta* with *foedera*.
  - *extraneos a pactis promissionis* → *extraneos quod ad foedera promissionis attinet*, recasting the construction as "strangers with respect to the covenants of promise."
  - *spe non habentes* → *spem non habentes*, adjusting the case of *spes*.
  - *Dei expertes* → *sine Deo*, using a different but equivalent expression.

- **Vulgate comparison (Clementine):**  
  *Quia eratis illo in tempore sine Christo, alienati a conversatione Israël, et hospites testamentorum, promissionis spem non habentes, et sine Deo in hoc mundo.*

  The Vulgate differs substantially in vocabulary and construction, particularly *sine Christo*, *alienati a conversatione Israël*, and *hospites testamentorum*. Ussher's wording is not characteristic of the Vulgate rendering.

- **Adjudication (PB):** Close textual parallel with Beza's Latin rendering (1565). Direct dependence on Beza cannot be established from this evidence alone. Independent translation from the Greek, dependence on a shared translation tradition, and direct use of Beza remain possible explanations. The evidence supports identifying Beza as a parallel, but not assigning him as Ussher's source.

### Item 2 — Rom 16:25–26 → Beza (adapted)
- **Ussher (p0033 L30–32):** "mysterium quod a temporibus seculorum tacitum fuit,
  factum est manifestum, et per Scripturas propheticas ex imperio…"
- **Beza (PB, verbatim):** "mysterii quod a temporibus secularibus tacitum fuit;
  Nunc vero factum est manifestum, et per Scripturas propheticas, ex imperio…"
  — Ussher adapts Beza: genitive→nominative (mysterii→mysterium), drops "Nunc vero,"
  seculorum/secularibus variant.
- **Vulgate** differs ("mysterii temporibus æternis taciti, quod nunc patefactum
  est per scripturas prophetarum…"). Ussher ≠ Vulgate.
- Adjudicated by PB: "Ussher's own reading of the TR."

### Item 3 — Isa 49:6 (with Acts 13:47) → Tremellius–Junius (adapted)
- **Ussher (p0034 L02–04):** "Constitui te ut sis lux gentium, ut sis saluti usque
  ad fines terræ."
- **Tremellius–Junius (PB, verbatim):** "ergo constituo te in lucem gentium, ut sis
  salus mea usque ad extremitatem terræ."
- **Vulgate:** Isa 49:6 "dedi te in lucem gentium…"; Acts 13:47 "posui te in lumen
  gentium…".
- **Discriminator = the verb.** T–J **constituo** → Ussher **Constitui** (present→
  perfect). The Vulgate has *dedi*/*posui* — so *constitu-* can only be T–J. Ussher
  further adapts: "in lucem gentium" → "ut sis lux gentium" (recast, harmonised
  toward the Acts 13:47 construction he cites); "salus mea" → "saluti";
  "extremitatem" → "fines terræ."

### Item 4 — 2 Tim 4:16–17 → Vulgate (independent of Jerome; adapted)
- **Ussher (p0040 L13–17):** "In prima mea defensione nemo mihi adfuit; sed omnes me
  dereliquerunt. Non illis imputetur. Dominus autem mihi adstitit, et confortavit;
  ut per me prædicatio impleatur, et audiant omnes gentes."
- Introduced in his own voice: **"Verba apostoli sunt."**

**Context.** The verse sits as a testimonial *lemma* in a Latin-patristic argument
(Paul released by Nero → preaches westward → toward Britain): Jerome precedes it,
Theodoret follows ("In quem locum Theodoretus…"). The narrative clause that
triggers it — "post primam apologiam, cujus ipse in posteriore ad Timotheum
epistola meminit, a Nerone dimissum…" (p0040 L10–13) — is footnoted (marker `x`)
to **Jerome, *De viris illustribus* 5**, where Jerome himself quotes 2 Tim 4:16–17.
This raised the hypothesis that Ussher was reproducing *Jerome's* citation rather
than choosing the Vulgate. **Tested and rejected** — see below.

**Discriminator table — where Jerome ≠ Vulgate, Ussher follows the Vulgate (5/5):**

| Point | Jerome *DVI* 5 | Vulgate | Ussher | Follows |
|-------|----------------|---------|--------|---------|
| "first ___" | in prima mea **satisfactione** | **defensione** | **defensione** | Vulgate |
| "the Lord ___ me" | Dominus mihi **affuit** | **adstitit** | **adstitit** | Vulgate |
| "not to ___" | non **eis** imputetur | non **illis** imputetur | non **illis** imputetur | Vulgate |
| purpose verb | praedicatio **compleretur** | **impleatur** | **impleatur** | Vulgate |
| "hear" | **audirent** omnes gentes | **audiant** omnes gentes | **audiant** omnes gentes | Vulgate |

- **Idiosyncrasy test (null for Jerome):** Ussher's one departure from the Vulgate —
  "confortavit" for Vg "confortavit **me**" — is *not* shared with Jerome, who also
  reads "confortavit **me**." So it is Ussher's own trimming, not a Jerome fingerprint.
- **vs Beza** (which is clearly different): Beza has *deseruerunt* (Ussher/Vg:
  dereliquerunt), *utinam ne hoc illis imputetur* (Ussher/Vg: Non illis imputetur),
  Dominus mihi *adfuit* (Ussher/Vg: adstitit), *corroboravit me* (Ussher/Vg:
  confortavit[me]), *certioraretur præconium quod audirent* (Ussher/Vg: prædicatio
  impleatur … audiant). Ussher ≠ Beza on every point.
- **Ussher's own adaptations:** drops "me" after *confortavit*; ends the quotation at
  "audiant omnes gentes," omitting the Vulgate tail "et liberatus sum de ore leonis."

**Conclusion (item 4):** Ussher quotes the **Vulgate** here, independently — not
Jerome's (older, pre-Vulgate) Latin, and not Beza. Earlier "leans toward the Jerome
hypothesis" framing is **withdrawn**; the Latin discriminators settle it against the
Jerome-gloss reading. The patristic-lemma *context* remains the plausible reason he
reached for the received Latin (Vulgate) register rather than Beza — but he used the
actual Vulgate text.

**Open (low-stakes):** confirm *satisfactione* is not a Migne (*PL* 23) variant
against Richardson's critical edition (TU 14.1). Five discriminators moving together
make this unlikely to matter.

---

## 3. Supporting datum — Ussher's own stance on the Vulgate (ch. 2, p0064)

Marginal note at Mark 15:43 (`page_p0064` marginalia `l0001`):
> "Mar. cap. 15. ver. 43. εὐσχήμων βουλευτής· quod **a vulgato interprete, nobilis
> decurio, redditur**, de quo videndus commentarius B. Hieronymi…"

Ussher (a) anchors on the **Greek** (εὐσχήμων βουλευτής, the TR reading) and
(b) attributes "nobilis decurio" explicitly to **"the Vulgate translator"** — naming
the Vulgate as a third party's rendering he comments on, not his own text. The many
"decurio" occurrences in ch. 2 (pp. 48–65) sit within the medieval Glastonbury
sources he quotes. This is a single note (establishes his stated method at that
point, not a proof about every quotation), but it is Ussher naming his sources
directly, not our inference.

---

## 4. Chapter 2 sweep — no own-voice scripture quotations

Chapter 2 (pp. 46–68, `page_p0046`–`page_p0068`) was swept by three scans:
marginal scripture citations, body quote-mark lines, and a tell-tale term scan
(Arimath / decurio / evangel* / prophet* / Greek βουλευτής·εὐσχ / "Verba").
Scan outputs: `ch2_scripture_inventory.txt`, `ch2_tell_scan.txt`.

**Result: zero own-voice scripture quotations by Ussher in chapter 2.** Every
biblical touchpoint is one of:
- **Inside a quoted source** — William of Malmesbury (*De antiquitate Glast.*),
  the Glastonbury charters, the *Graal* book (p0051), the **Melkin prophecy**
  (p0058, "cruore prophetiæ Jesu … perimpleta"), Glastonbury epitaphs/inscriptions
  (p0066–67). The recurrent "nobilis decurio" is the Vulgate-derived epithet
  **carried by these sources**, not Ussher quoting a Gospel.
- **Apparatus / reference, not verse text** — the p0064 Mark 15:43 note (Greek
  εὐσχήμων βουλευτής, "a vulgato interprete"; see §3); "teste Matthæo evangelista"
  (p0054, itself inside a quotation); "In evangelio Nicodemi" (p0061, the apocryphal
  Gospel of Nicodemus).
- **No marginal scripture citations at all** in ch2 (the `cap.` regex hits were
  Hardyng's *Chronicle* and Foxe's *Acts and Monuments*) — versus four in ch1.
  Since Ussher consistently margin-cites his own scripture quotations, this absence
  is itself structural evidence.

Method caveat (per CLAUDE.md): an unmarked, un-cited short quotation could evade all
three scans; but ch1's four quotations were all detectable this way, so coverage is
good. Chapter 2 is documentary/historical — a tissue of quoted charters, chronicles,
hagiography, and pseudo-prophecy — which is why it carries no doctrinal proof-texts.

**Consequence:** the ch1 set of **n=4 own-voice quotations is the full testable set
across chapters 1–2.** "Quotations cluster in chapter 1" is confirmed for ch1–2.

---

## 5. Bounded finding

Of Ussher's **four** own-voice verbatim scripture quotations in chapter 1:
**three follow the Reformed Latin (Beza NT ×2; Tremellius–Junius OT ×1) and one
follows the Vulgate (2 Tim 4:16–17), each adapted to his syntax.**

- The paper's "Ussher quotes the Vulgate" is wrong **as a uniform claim** — true for
  1 of 4, false for 3 of 4.
- "Always Reformed" is **equally unsupported** — falsified by item 4.
- The **operational rule is untouched and reinforced**: translate the Latin Ussher
  prints; do not recite a received English Bible and do not assume any single base
  version.
- Denominator: chapters 1–2 swept. Chapter 2 adds **no** own-voice quotations
  (§4), so n=4 is the full testable set for ch1–2. Chapter 3 not yet examined.

**Not yet done (pending user direction):** decide whether to inventory ch. 2–3
own-voice quotations before finalising wording; then correct draft.md:21 & :165,
`glossary_ussher.jsonl` (33/35/36), `translation_prompts.py:355`, and
`evidence_inventory.md:81`. Commit to the `private` remote only.
