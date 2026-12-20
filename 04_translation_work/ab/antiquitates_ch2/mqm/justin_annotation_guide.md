# MQM annotation guide — for Justin

**What you're doing.** For each unit in the worklist you have Ussher's **Latin
(source)** and an **English machine translation** of unknown quality. Read them
side by side and log where the English fails to carry the Latin — *and* confirm
where it doesn't fail. Some units are flawless; some carry errors. We are testing
two things at once: whether the machine's own errors are real, **and** whether it
*missed* things a human catches. Both matter equally, so a unit with **no** issues
is a real and useful result — don't hunt for errors that aren't there.

**Work blind.** Don't consult any machine "score" or flags; your read is the
independent human anchor the whole experiment turns on.

---

## The rubric

**Two numbers per unit** (keep them separate):
- **Issue penalty** = sum of severity weights of the issues you log. **minor = 1,
  major = 5, critical = 25.** (Two minors + one major = 7.) This is the primary output.
- **0–100 scalar** = holistic quality. Clean ≈ 98–100; each real issue pulls it down.
- Plus a **one-word label**: excellent / good / fair / poor / bad.

**Dimension** (where the fault is):
- **Accuracy** — the English doesn't *mean* what the Latin means. *(Almost everything real.)*
- **Terminology** — a domain/technical term rendered wrong.
- **Fluency** — the *English itself* is broken (grammar, agreement, punctuation), regardless of the Latin.
- **Style** — awkward or wrong register/emphasis, but not *wrong*.

**Accuracy error types:** Mistranslation · Omission · Addition · Untranslated · **Entity** (wrong name/place/number/citation).

**Severity — decide it with one question, every time:**
> **THE MEANING-MISLED TEST — would a reader of the English *alone*, no Latin in
> hand, believe something *false*, or miss something Ussher *asserted*?**
- **minor (1)** — noticeable, but the reader is **not** misled; meaning survives.
- **major (5)** — the reader **is** misled on a point; real meaning changed or lost.
- **critical (25)** — meaning destroyed/reversed, hallucination, or a corrupted name/number/citation.

If the reader isn't misled, it **cannot** be major/critical — it's minor, or nothing.

---

## Two guards — please read these twice; they're where a classicist's instinct misfires

**1. The over-flag guard.** These are **NOT** errors — do not log them:
- a defensible synonym, faithful paraphrase, or reordering/voice-swap that **keeps the facts**;
- a legitimate register choice;
- **anything you only know is "incomplete" from your own knowledge of the source Ussher quoted.**
  You judge the English against **Ussher's Latin as printed** — *not* against the
  fuller original (the real Augustine, the real Jerome, the real Martial) that Ussher
  chose to quote in part. "But the original says more" is the single most common way
  a learned reader manufactures false positives. If it's not in Ussher's Latin, it's
  not in scope.

**2. The Greek rules.** Many units quote Greek.
- **Preserved Greek verbatim is CORRECT** — never flag it as "Untranslated."
- An **added English gloss in brackets is fine** (a helpful aid), as long as it doesn't distort.
- If Ussher gives *Greek + his own Latin translation of it* and the English keeps the
  Greek but replaces the Latin with an English gloss, **run the meaning-misled test.**
  Usually the English bracket carries the same meaning → **not an omission.** Log it
  only if something Ussher actually asserted goes missing.

**One confidence rule.** Where a call turns on a genuinely arbitrable point of Latin
(mood of a `cum`-clause, an ambiguous referent in verse), log your reading but keep
the severity honest — don't stamp **major** on a reading you hold only tentatively.
Note it "verify" and rate it minor unless the reader is clearly misled.

---

## Worked examples (the model to copy)

**① A real error — log it.**
Latin *…Non enim separat mare eum, qui fecerat mare.* → English *"…the sea does not
separate **them from** him who had made the sea."*
`eum` is the object = "him" (God). The English invents "them" and a "from," flipping
the claim from *the sea can't shut out God himself* to *the sea doesn't cut the people
off from God.* Reader misled →
**span "them from him" · Accuracy · Mistranslation · major (5).**

**② A restructuring that keeps the facts — do NOT log.**
Latin *…cunctarum gentium et voces et literæ sonant* ("the voices and writings of all
nations proclaim [the passion and resurrection]") → English *"the passion… and his
resurrection resound in the voices and writings of all peoples."* Subject and object
are swapped, but a reader still correctly grasps *universal proclamation.* Not misled
→ **no issue** (at most minor Style). Notice the grammar changed; flag only if the
*meaning* did.

**③ Out-of-scope knowledge — do NOT log.**
Latin *…et ipsæ plenæ Christianis* → English *"and these too are full of Christians."*
Tempting to say "the reader won't know Augustine means the islands" — but "these"
plainly refers to the islands named one clause earlier in **Ussher's own Latin.** The
completeness of Augustine's original is not in scope → **no issue.**

**④ Dropped Latin gloss of a Greek quote — usually NOT an error.**
Latin *…Κλαυδίας τῆς παλαιᾶς **Claudiæ illius priscæ**…* → English *"…mention of
Κλαυδίας τῆς παλαιᾶς **[that ancient Claudia]**…"* The Latin gloss string is dropped,
but the English bracket carries its exact meaning; the reader loses nothing →
**no issue.**

**⑤ A wrong referent — log it, and weigh the argument.**
Latin *Non hujus, quæ eodem cum **illo** vixit seculo…* (`illo` = Plutarch, the subject)
→ English *"…not of this Claudia, who lived in the same age as **Pudens**."* Wrong
person: Ussher's point is that this Claudia was **Plutarch's** contemporary (which is
why his silence about her signifies). Rendered "Pudens," the argument collapses into a
triviality. Reader misled on the point →
**span "as Pudens" · Accuracy · Entity · major (5).**

*(Track every "he / him / same ___ as ___" back to its antecedent in the Latin —
that's where the sharpest errors hide.)*

---

## How to fill in a unit

For each unit in the worklist, in the blank fields:
1. Read clause by clause against the Latin.
2. For each candidate problem, run the **meaning-misled test before writing it down.**
3. Log each real issue as: **span | dimension | error type | severity | one-line why.**
4. Sum severities → **penalty**; set the **0–100 scalar** and the **label**.
5. If the unit is clean, say so — an empty issue list is a valid, valuable answer.

Take your time; ~20–30 units. Accuracy of judgment matters far more than speed.
