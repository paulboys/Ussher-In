"""Reproduces the CLTK-lemmatizer error rate on Antiquitates page p0058.

Motivation
----------
The pipeline deliberately uses no lemmatizer; the whitepaper (§6.3) justifies
that by a one-page spot-check in which an off-the-shelf classical-Latin
lemmatizer failed badly on this 17th-century ecclesiastical / medieval-quotation
Latin. That spot-check was never scripted. This file re-executes it against a
documented gold standard so the reported rates are reproducible.

Method (explicit, so the number is defensible)
----------------------------------------------
* Lemmatizer: CLTK ``LatinBackoffLemmatizer`` (cltk 1.5.0, ``lat_models_cltk``).
* Text: the human-locked ``text_gold`` body lines of page p0058, de-hyphenated
  across line breaks. One page-final fragment ("tem", a cut-off "tempus") is
  excluded.
* Tokenisation: Unicode letter runs; a token is clause-initial if it follows
  sentence punctuation (. ; : ! ?). Categories come from a hand-adjudicated gold
  file (``p0058_lemma_gold.json``): C = content word, P = proper noun, S =
  function word (excluded from the rates), X = excluded fragment. Every token
  must be present in the gold, or the script aborts (no silent gaps).
* Error criterion (mechanical, no per-run judgement):
  - Content words: ERROR iff ``norm(cltk_lemma) != norm(gold_lemma)``. ``norm``
    lower-cases, strips a trailing homograph digit (``varius1`` -> ``varius``),
    maps j->i and v->u, and ae/oe ligatures and combining diacritics to their
    base (``memoriæ`` -> ``memoriae``). A lemmatiser that echoes an inflected
    form unchanged (a failed self-return) therefore already counts as an error,
    as does a wrong-lexeme lemma (``altissimum`` -> ``alo``).
  - Proper nouns: the same mismatch test, PLUS a **self-return is a failure**
    even when it coincides with the lemma. CLTK returns an unknown token
    unchanged, so an echo of a name (``Capgravius`` -> ``capgravius``) is a
    non-answer, not real lexical knowledge — the fact that the surface happened
    to be printed in the nominative does not mean the lemmatiser recognised it.
    This is the stricter of two defensible rules (the lenient one, echo==lemma
    counts correct, gives a lower proper-noun rate); it reflects the experiment's
    actual question — whether the lemmatiser can handle these names at all.
  The only human judgement is the gold lemma; the comparison is deterministic.
* Rates are reported both by token (every occurrence on the page) and by type
  (distinct surface forms), for content words and proper nouns separately.

Usage:  python lemmatizer_error_p0058.py
"""

from __future__ import annotations

import json
import os
import re
import unicodedata
import warnings

warnings.filterwarnings("ignore")

_HERE = os.path.dirname(__file__)
PAGE = os.path.join(_HERE, "..", "phase3b", "annotations", "page_p0058.json")
GOLD = os.path.join(_HERE, "..", "phase3b", "p0058_lemma_gold.json")
OUT = os.path.join(_HERE, "..", "phase3b", "lemmatizer_error_p0058_report")


def norm(s: str) -> str:
    s = (s or "").lower()
    s = re.sub(r"\d+$", "", s)                      # strip trailing homograph digit
    s = s.replace("æ", "ae").replace("œ", "oe")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("j", "i").replace("v", "u")
    return s


def tokenize(text: str):
    """Yield (surface, clause_initial) in reading order."""
    text = re.sub(r"-\s+", "", text)               # join hyphenated line breaks
    prev_end = True
    for m in re.finditer(r"([^\W\d_]+)|([.;:!?])", text, re.UNICODE):
        if m.group(2):
            prev_end = True
            continue
        yield m.group(1), prev_end
        prev_end = False


def main() -> None:
    from cltk.lemmatize.lat import LatinBackoffLemmatizer

    page = json.load(open(PAGE, encoding="utf-8"))
    gold = json.load(open(GOLD, encoding="utf-8"))
    body = [it for it in page["regions"]["body"] if it.get("review_status") == "locked"]
    text = " ".join(it.get("text_gold", "") for it in body)

    tokens = list(tokenize(text))
    surfaces = [w for w, _ in tokens]

    missing = sorted({w.lower() for w in surfaces} - set(gold))
    if missing:
        raise SystemExit(f"gold is missing {len(missing)} surface(s): {missing}")

    lem = LatinBackoffLemmatizer()
    cltk = dict(lem.lemmatize([s.lower() for s in surfaces]))

    rows = []
    for w in surfaces:
        g = gold[w.lower()]
        cat = g["category"]
        cl = cltk.get(w.lower(), "")
        mismatch = norm(cl) != norm(g["gold_lemma"])
        self_return = norm(cl) == norm(w)          # CLTK echoed the input
        if cat == "P":
            err = mismatch or self_return           # stricter no-entry rule
        else:
            err = mismatch
        rows.append((w, cat, g["gold_lemma"], cl, err))

    def rate(cat):
        toks = [r for r in rows if r[1] == cat]
        types = {}
        for w, c, gl, cl, err in toks:
            types.setdefault(w.lower(), err)
        tok_err = sum(1 for r in toks if r[4])
        typ_err = sum(1 for e in types.values() if e)
        return {
            "tokens": len(toks), "token_errors": tok_err,
            "token_error_rate": round(tok_err / len(toks), 4) if toks else 0.0,
            "types": len(types), "type_errors": typ_err,
            "type_error_rate": round(typ_err / len(types), 4) if types else 0.0,
        }

    result = {
        "page": "p0058",
        "lemmatizer": "CLTK LatinBackoffLemmatizer (cltk 1.5.0, lat_models_cltk)",
        "error_criterion": "content: norm(cltk)!=norm(gold); proper: that OR a self-return (echo=no real entry). norm = lower, strip trailing digit, ae/oe + diacritic fold, j->i, v->u",
        "content": rate("C"),
        "proper": rate("P"),
        "n_function_excluded": sum(1 for r in rows if r[1] == "S"),
        "n_fragment_excluded": sum(1 for r in rows if r[1] == "X"),
    }

    # write JSON + a human-readable error list
    json.dump(result, open(OUT + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    with open(OUT + ".md", "w", encoding="utf-8") as fh:
        c, p = result["content"], result["proper"]
        fh.write("# CLTK lemmatizer error on p0058 (reproducible)\n\n")
        fh.write(f"Lemmatizer: {result['lemmatizer']}. Criterion: {result['error_criterion']}.\n\n")
        fh.write("| Category | By token | By type |\n|---|---|---|\n")
        fh.write(f"| Content words | {c['token_errors']}/{c['tokens']} = {c['token_error_rate']:.1%} "
                 f"| {c['type_errors']}/{c['types']} = {c['type_error_rate']:.1%} |\n")
        fh.write(f"| Proper nouns | {p['token_errors']}/{p['tokens']} = {p['token_error_rate']:.1%} "
                 f"| {p['type_errors']}/{p['types']} = {p['type_error_rate']:.1%} |\n\n")
        fh.write(f"Function words excluded: {result['n_function_excluded']}; "
                 f"fragments excluded: {result['n_fragment_excluded']}.\n\n")
        fh.write("## Errors (surface -> CLTK lemma | gold)\n\n")
        for w, cat, gl, cl, err in rows:
            if err and cat in ("C", "P"):
                fh.write(f"- [{cat}] {w} -> `{cl}`  (gold `{gl}`)\n")

    c, p = result["content"], result["proper"]
    print(f"CONTENT: by-token {c['token_errors']}/{c['tokens']} = {c['token_error_rate']:.1%}"
          f" | by-type {c['type_errors']}/{c['types']} = {c['type_error_rate']:.1%}")
    print(f"PROPER : by-token {p['token_errors']}/{p['tokens']} = {p['token_error_rate']:.1%}"
          f" | by-type {p['type_errors']}/{p['types']} = {p['type_error_rate']:.1%}")
    print("wrote", os.path.abspath(OUT + ".json"), "and .md")


if __name__ == "__main__":
    main()
