# MQM annotation drill — Greek unit (ch1)  ·  for Paul

Practice unit for building the annotation method you'll hand to Justin. Read the
rubric, study the worked example (it shows the *format* and the two governing
tests), then annotate the drill unit at the bottom in the blank fields. Nothing
here is the answer key — fill it in, then we review it together against the LLM
judge's verdict and a source-first read.

---

## 1. The rubric

### Two numbers come out of every unit — don't conflate them
- **Issue-based penalty** = the **sum of the severity weights** of the issues you
  log. This is the primary, auditable output. minor = **1**, major = **5**,
  critical = **25**. Three minors + one major = 3 + 5 = **8**.
- **0–100 scalar score** = a holistic quality rating for the unit. A clean unit is
  ~98–100; each real issue pulls it down roughly in proportion to severity. The
  scalar is secondary — the *issue list with per-issue severities* is what matters
  and what we adjudicate.
- Also give a **one-word quality label**: excellent / good / fair / poor / bad.

### Four dimensions (where the error lives)
| Dimension | Question it answers | Typical case here |
|---|---|---|
| **Accuracy** | Does the English *mean* what the Latin means? | almost everything real |
| **Terminology** | Is a domain/technical term rendered wrong? | a theological term flattened |
| **Fluency** | Is the *English itself* broken (grammar, agreement, punctuation), regardless of the Latin? | rare in this corpus |
| **Style** | Awkward or wrong register / emphasis, but not *wrong*? | over-literal phrasing, softened emphasis |

### Accuracy error types (sub-type of an Accuracy issue)
- **Mistranslation** — wrong meaning.
- **Omission** — content in the source dropped from the translation.
- **Addition** — content invented that isn't in the source.
- **Untranslated** — left in the source language when it should have been rendered.
- **Entity** — a name / person / place / number / citation rendered as the wrong one.

### Severity — and the single gate that decides it
Assign severity by asking **one controlling question**:

> **THE MEANING-MISLED TEST:** Would a reader of the English *alone* — no Latin in
> hand — come away believing something **false**, or **missing something Ussher
> asserted**?

- **minor (1)** — noticeable, but the reader is **not** misled; meaning survives.
  (Softened emphasis, a defensible-but-loose word, a voice-swap that keeps the facts.)
- **major (5)** — the reader **is** misled on a point; a real meaning change or loss.
- **critical (25)** — meaning destroyed or reversed, a hallucination, or a corrupted
  name / number / citation that seriously misleads.

If the reader is **not** misled, it **cannot** be major or critical — it is minor,
or it is nothing.

### The over-flag guard (as important as catching errors)
These are **NOT errors** — do not log them:
- a defensible synonym or faithful paraphrase;
- a reordering or voice-swap (active↔passive, subject↔object) that **preserves the
  facts**;
- a legitimate register choice;
- **anything you only know is "incomplete" from outside knowledge of the source
  Ussher was quoting.** You judge the English against **Ussher's Latin as printed**,
  not against the fuller original (the real Augustine, the real Jerome) that Ussher
  chose to quote in part. Importing "but the original says more" manufactures false
  positives — and a classicist is *more* prone to this than the machine is.

### The Greek rules (this unit's whole point)
1. **Preserved Greek verbatim is CORRECT.** Ussher quotes Greek and leaves it in
   Greek; the translation should too. **Never** flag preserved Greek as
   "Untranslated."
2. **An added English gloss in brackets is fine** — a helpful aid, not an Addition
   error, as long as it doesn't distort.
3. **A dropped Latin gloss is a judgment call — run the meaning-misled test.** When
   Ussher gives *Greek + his own Latin translation of it*, and the machine keeps the
   Greek but replaces the Latin gloss with an English one, ask: does the English
   reader lose any *meaning* Ussher supplied? Usually the English bracket does the
   same work the Latin gloss did → **not an omission of meaning** (the judge tends to
   over-flag this). Log it only if something Ussher asserted actually goes missing.

### How to score, end to end
1. Read clause by clause against the Latin.
2. For each candidate problem, run the **meaning-misled test** *before* writing it
   down. If the reader isn't misled and it's not a defensible-rendering waive,
   decide minor-Style-or-nothing.
3. Log each real issue: **span · dimension · error type · severity · one-line why.**
4. Sum severities → **penalty**. Set the **0–100 scalar** and the **label**.

---

## 2. Worked example (format model — from an earlier case)

**Source (Latin):** … *Non enim separat mare eum, qui fecerat mare.*
**Machine (English):** … "For the sea does not separate **them from** him who had made the sea."

**Issue log:**
| # | span | dimension | error type | severity | why |
|---|---|---|---|---|---|
| 1 | "them from him" | Accuracy | Mistranslation (+Addition) | **major (5)** | `eum` is the accusative object = "him" (God). The English invents "them" (would need `eos`) and a "from," flipping the claim from *the sea can't exclude God himself* to *the sea doesn't cut the people off from God*. **Reader is misled about what the sentence asserts** → major. |

**A flag that was correctly NOT logged (over-flag guard):** the same unit kept a
Greek quote and put an English rendering in brackets while dropping Ussher's Latin
gloss `non insulas, non continentem…`. The LLM judge logged this as a minor
Omission. **Reject it:** the English bracket carries the same meaning the Latin
gloss did — the reader loses nothing. Not an error.

**Penalty:** 5.  **Scalar:** ~92.  **Label:** good.

---

## 3. THE DRILL  ·  unit `seg_p0043_s0009`

*Below are **two** machine translations of the same Latin, produced by **two
different frontier models** — **not labelled**. One of the two was scored **95/100**
by an LLM judge, with **one** logged issue; the other was produced by a different
model. Annotate **both**, then use the divergences between them to separate **model
variation** (where the two models differ) from **prompt influence** (where they
behave identically because the instructions drove it).*

Context: Ussher is mocking Thomas Dempster's careless scholarship about Pudens and
his wife Claudia, and correcting Dempster's claim that Plutarch mentioned *this*
Claudia. Two things to rule on explicitly, plus an open hunt:

- **(A) The Greek / Latin-gloss handling** — likely **prompt influence**, so check
  whether it's identical across both. Source: *…cum is **Κλαυδίας τῆς παλαιᾶς
  Claudiæ illius priscæ**, Vestalis utique illius nominatissimæ … mentionem faciat.*
  Both renderings keep the Greek `Κλαυδίας τῆς παλαιᾶς`, bracket it in English, and
  drop Ussher's Latin gloss `Claudiæ illius priscæ`. Apply Greek rule 1 (preserved
  Greek) and rule 3 (dropped Latin gloss). Error or not, in each? Run the
  meaning-misled test and say why.
- **(B) Open hunt + divergence.** Read every clause of **each** translation against
  the Latin. Where do the two **diverge**? For each divergence, decide which reading
  (if either) is faithful to the Latin, and whether the difference rises to a logged
  issue. **Track who-did-what-to-whom and every proper name back to its antecedent**
  — that is where the sharpest divergence hides. Then say which of the two you'd
  score higher, and why.

### Source (Latin)
> Quod epigramma cum ad Rufum de Pudente scriptum fuerit: Thomas Dempsterus, homo multæ lectionis, sed nullius plane judicii, ipsi Pudenti nomen etiam Rufi apposuit, ut inde fortasse disceremus, quare uxor illius "Claudia Romano cognomento assumpto Rufina dicta" fuerit: pari nempe acumine, quo eandem Claudiam "inter matronas laude continentiæ clarissimas numerare Plutarchum" idem asserit: cum is Κλαυδίας τῆς παλαιᾶς Claudiæ illius priscæ, Vestalis utique illius nominatissimæ, Quæ contra satis Albulam tumentem Duxit virgineo ratem capillo: Non hujus, quæ eodem cum illo vixit seculo, mentionem faciat. Et quo Pudentem maritum, centurionem aut primipilarem in Britannia vel Germania militantem, exulem in Scotiam, ob Christianæ pietatis professionem, extra Romani imperii fines, relegatum fuisse colligit, ex illo Martialis carmine: Cernere Parrhasios dum te juvat, Aule, triones Cominus et Scythici sidera ferre poli.

### Translation A
> Since this epigram was written to Rufus concerning Pudens: Thomas Dempster, a man of much reading but clearly of no judgment, applied the name of Rufus to Pudens himself, so that from this we might perhaps learn why his wife 'was called Claudia Rufina, having assumed a Roman surname': with the same acumen, to be sure, by which he asserts that Plutarch numbers this same Claudia 'among the matrons most famous for the praise of continence': when he (Plutarch) makes mention of Κλαυδίας τῆς παλαιᾶς [that ancient Claudia], that most renowned Vestal Virgin, Who drew the ship against the swelling currents of the Albula with her maiden hair: not of this one, who lived in the same century as him. And by which he infers that her husband Pudens, a centurion or chief centurion serving in Britain or Germany, was banished as an exile to Scotland, beyond the borders of the Roman empire, on account of his profession of Christian piety, from that poem of Martial: While it pleases you, Aulus, to see the Parrhasian bears close at hand, and to endure the stars of the Scythian sky.

### Translation B
> Although this epigram was written to Rufus about Pudens, Thomas Dempster — a man of much reading but plainly of no judgement — even assigned the name Rufus to Pudens himself, so that from this we might perhaps learn why his wife "Claudia, having taken on the Roman cognomen, was called Rufina": with that same acumen, indeed, by which he likewise asserts that "Plutarch numbers this same Claudia among the matrons most renowned for the praise of continence" — although Plutarch makes mention of Κλαυδίας τῆς παλαιᾶς [that ancient Claudia], that most celebrated Vestal, of course, "Who, against the swelling Albula, well enough / Drew the vessel with her maiden's hair," and not of this Claudia, who lived in the same age as Pudens. And [it is with the like acumen] that he gathers, from that poem of Martial, that the husband Pudens, a centurion or primipilus serving in Britain or Germany, was banished as an exile into Scotland, beyond the bounds of the Roman empire, on account of his profession of Christian piety: "While it delights you, Aulus, to behold the Parrhasian / oxen at close range, and to bear the stars of the Scythian pole."

---

### Your annotation

**(A) Greek / Latin-gloss ruling** — same in both? Error or not, + why via meaning-misled test: no error. Both translations render the Latin gloss accurately rather than translating the Greek.

>

**(B) Divergences between A and B** — list each place the two translations differ, and which (if either) is faithful to the Latin:

>

**Issue log — Translation A:**

| # | span | dimension | error type | severity (min/maj/crit) | why (meaning-misled test) |
|---|------|-----------|------------|-------------------------|---------------------------|
| 1 |against the swelling currents of the Albula|Accuracy|Omission|Minor|dropped the word satis (quite / sufficiently / considerably)|
| 2 |And by which he infers that her husband Pudens, a centurion... was banished as an exile to Scotland... from that poem of Martial:|Fluency|Syntax (Clause distance)|Minor|By mirroring the Latin syntax too closely this creates a 26-word clause between the verb "infers" and the phrase "from that poem of Martial."|
| 3|applied the name of Rufus|Accuracy|Omission|Minor|etiam is untranslated. It is load-bearing for the sarcasm: the point is that Dempster tacked Rufus's name on top of Pudens's own name. Dropping it loses the "as well/even" force that sets up the mockery.*
| 4|that most renowned Vestal Virgin|Accuracy |Omission |Minor |utique ("at any rate, in any case") is dropped. It signals the author conceding/fixing the identification of the ancient Claudia as the Vestal; the concessive nuance disappears. 
|5 |when he (Plutarch) makes mention |Accuracy |Mistranslation|Minor|The cum + subjunctive here is adversative/causal ("whereas / seeing that Plutarch mentions…"), which is the hinge of the argument: Plutarch's Claudia is the ancient one, not this contemporary one. "When" reads temporally and flattens the contrast the sentence exists to draw.


**A — penalty:** 5   **B — scalar (0–100):** 95   **B — label:** ____
| # | span | dimension | error type | severity (min/maj/crit) | why (meaning-misled test) |
|---|------|-----------|------------|-------------------------|---------------------------|
| 1 |Although this epigram was written to Rufus about Pudens..|Accuracy|Mistranslation|Major|Logical Relationship (cum translated as "Although" instead of "Since"): Major (5)|
| 2 |Who, against the swelling Albula, well enough / Drew the vessA|Accuracy|Mistranslation|Minor|Modifier Attachment (satis modifying "Drew" instead of "swelling"): Minor (1). 
| 3 |.and not of this Claudia, who lived in the same age as Pudens.| Accuracy|Mistranslation|Major.|Pronoun Resolution (cum illo translated as "Pudens"): Major (5)


**B — penalty:** 11   **B — scalar (0–100):** 89   **B — label:** ____

**Which of the two would you score higher, and why? I score A higher due to no major accuracy errors and overall clearer transmission of Latin meaning.**

>

**The one flag you were most tempted to write and then talked yourself out of, and why you let it stand:**

>
