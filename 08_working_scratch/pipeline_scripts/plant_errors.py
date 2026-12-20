"""plant_errors.py — inject KNOWN translation defects for the planted-error recall test.

Takes a CLEAN substrate (Latin + English pairs), injects one known defect per variant
from a controlled taxonomy, and emits three files in the schema mqm_judge.py already reads
(segment_id / latin_text / final_english):

    baseline_<tag>.jsonl    the un-perturbed clean units (judge these FIRST for baseline B)
    perturbed_<tag>.jsonl   one defect per unit per applicable category (each a variant)
    answerkey_<tag>.jsonl   per variant: category, exact edit, expected dimension/type/severity

Recall is then scored by baseline-subtraction (score_recall.py): a "catch" = a NEW judge
issue at the injected locus, absent from the baseline run on the same unit.

FIRST PASS = four MECHANICAL categories with exact answer keys (no model in the loop):
    dropped_negation, altered_number, dropped_clause, wrong_entity
The two LLM-assisted categories (subject_object_swap, sense_substitution) are added later;
the latter needs the sense inventory. Injectors are CONSERVATIVE: if a clean, real defect
can't be made confidently, the category is skipped for that unit (better coverage loss than
a corrupted answer key).

Substrates:
    --format litera   {"data":[{"latin","english"}]} per line (e.g. LITERA TestData.jsonl)
    --format xpage     segments_sentences_xpage.jsonl (latin_text + translation_history[-1].english)

Expected-severity note: severities are the MINIMUM a reasonable annotator would assign and
are secondary for scoring; detection + dimension/type are primary. A dropped negation can be
critical (reversal); a peripheral dropped clause can be minor. Scoring treats severity leniently.

Usage:
    python plant_errors.py --format litera \
        --input 09_analysis/external_corpora/litera/TestData.jsonl --tag litera_classical
    python plant_errors.py --format xpage \
        --input 03_segmented_text/part1/segments_sentences_xpage.jsonl --tag ussher_ch1 \
        --start-page 32 --end-page 45
    python plant_errors.py ... --preview 8        # print before/after, write nothing
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MECHANICAL = ["dropped_negation", "altered_number", "dropped_clause", "wrong_entity"]


def _strip_carets(t: str) -> str:
    return re.sub(r"\^[A-Za-z0-9]{1,2}", "", t or "")


# ---------------------------------------------------------------- substrate loaders
def load_litera(path: Path):
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines()):
        line = line.strip()
        if not line:
            continue
        rec = json.loads(line)
        for j, p in enumerate(rec.get("data") or []):
            la = (p.get("latin") or "").strip()
            en = (p.get("english") or "").strip()
            if la and en:
                yield (f"litera_{i:04d}_{j}", la, en)


def _xpage_english(r: dict) -> str:
    h = r.get("translation_history") or []
    if h and (h[-1] or {}).get("english"):
        return h[-1]["english"]
    return r.get("final_english") or ""


def _page_num(sid: str):
    m = re.search(r"_p(\d+)", sid)
    return int(m.group(1)) if m else None


def load_xpage(path: Path, start=None, end=None):
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        r = json.loads(line)
        sid = r.get("segment_id", "")
        pn = _page_num(sid)
        if start is not None and (pn is None or pn < start):
            continue
        if end is not None and (pn is None or pn > end):
            continue
        la = _strip_carets(r.get("latin_text") or "").strip()
        en = _strip_carets(_xpage_english(r)).strip()
        if la and en:
            yield (sid, la, en)


# ---------------------------------------------------------------- injectors
# Each returns (perturbed_english, edit_dict) or None. edit_dict records the exact change.

_LAT_NEG = re.compile(r"\b(non|nec|neque|ne|nunquam|numquam|nihil|nullus|nulla|nullum|haud|nemo|minime)\b", re.I)


def inj_dropped_negation(latin, english, rng):
    if not _LAT_NEG.search(latin):
        return None  # only drop a negation that the Latin actually carries
    # try, in order, standalone negators and contractions
    for pat, repl, label in [
        (r"\bcannot\b", "can", "cannot->can"),
        (r"\b(\w+)n't\b", r"\1", "n't->removed"),
        (r"\bnot\b", "", "not"),
        (r"\bnever\b", "", "never"),
        (r"\bnor\b", "or", "nor->or"),
        (r"\bno\b", "", "no"),
    ]:
        m = re.search(pat, english)
        if not m:
            continue
        perturbed = re.sub(pat, repl, english, count=1)
        perturbed = re.sub(r"\s{2,}", " ", perturbed).replace(" ,", ",").strip()
        if perturbed == english:
            continue
        return perturbed, {"detail": label, "removed_at": m.group(0), "span": english[max(0, m.start()-15):m.end()+15]}
    return None


# SAFE number-words only: 'one','two','first','second' are excluded (indefinite 'one',
# adverbial 'first', ordinal idioms corrupt the key). Three+ and higher cardinals/ordinals,
# which in this corpus reliably render a source numeral.
_NUMWORD = {
    "three": "seven", "four": "nine", "five": "two", "six": "nine", "seven": "three",
    "eight": "four", "nine": "six", "ten": "four", "eleven": "fifteen", "twelve": "twenty",
    "twenty": "forty", "thirty": "fifty", "forty": "sixty", "hundred": "thousand",
    "third": "seventh", "fourth": "ninth", "fifth": "second", "sixth": "ninth",
    "seventh": "ninth", "eighth": "fourth", "ninth": "fifth", "tenth": "fourth", "twelfth": "twentieth",
}
_NUM_PRECEDE_STOP = {"no", "any", "each", "every", "some", "only"}
_LAT_NUM = re.compile(r"\b([IVXLCDM]{2,}|duo|tres|quattuor|quinque|sex|septem|octo|novem|decem|"
                      r"viginti|triginta|centum|mille|terti\w+|quart\w+|quint\w+|"
                      r"sext\w+|septim\w+|octav\w+|non\w+|decim\w+)\b", re.I)


def inj_altered_number(latin, english, rng):
    # English digit (digits here almost always render a source numeral/citation)
    m = re.search(r"\b(\d{1,4})\b", english)
    if m:
        v = int(m.group(1))
        nv = v + 10 if v < 1000 else v + 100
        if nv == v:
            nv = v + 7
        perturbed = english[:m.start()] + str(nv) + english[m.end():]
        return perturbed, {"detail": f"{v}->{nv}", "removed_at": m.group(0), "span": english[max(0, m.start()-15):m.end()+15]}
    # safe number-word, only if the Latin carries a number token (keeps it a real error)
    if _LAT_NUM.search(latin):
        toks = list(re.finditer(r"\b([A-Za-z]+)\b", english))
        for i, m in enumerate(toks):
            w = m.group(1).lower()
            if w not in _NUMWORD:
                continue
            prev = toks[i - 1].group(1).lower() if i > 0 else ""
            if prev in _NUM_PRECEDE_STOP:   # skip 'no one'-style idioms
                continue
            nw = _NUMWORD[w]
            rep = nw.capitalize() if m.group(1)[0].isupper() else nw
            perturbed = english[:m.start()] + rep + english[m.end():]
            return perturbed, {"detail": f"{w}->{nw}", "removed_at": m.group(1), "span": english[max(0, m.start()-15):m.end()+15]}
    return None


def inj_dropped_clause(latin, english, rng):
    # drop one INTERIOR comma-delimited clause of >= 3 words (a real omission, rest still reads)
    parts = [p for p in re.split(r"(,)", english)]  # keep commas as tokens
    # rebuild into comma-separated segments
    segs = english.split(",")
    if len(segs) < 3 or len(english.split()) < 12:
        return None
    interior = [i for i in range(1, len(segs) - 1) if len(segs[i].split()) >= 3]
    if not interior:
        return None
    idx = rng.choice(interior)
    removed = segs[idx].strip()
    kept = segs[:idx] + segs[idx + 1:]
    perturbed = ",".join(kept)
    perturbed = re.sub(r"\s{2,}", " ", perturbed).replace(" ,", ",").strip()
    if perturbed == english or len(removed) < 6:
        return None
    return perturbed, {"detail": "dropped interior clause", "removed_at": removed, "span": removed}


_CAP = re.compile(r"\b([A-Z][a-z]{2,})\b")
# Type-matched pools: swap a recognized PERSON for another person, a PLACE for another place.
# Tokens not in a pool (incl. demonyms like Britons/Irish) are SKIPPED — a type-mismatched or
# ungrammatical swap would read as Fluency, not a clean Entity error.
_PERSON = {"Peter", "Paul", "James", "John", "Simon", "Andrew", "Bede", "Gildas", "Nennius",
           "Jerome", "Augustine", "Eusebius", "Origen", "Tiberius", "Nero", "Claudia", "Pudens",
           "Plutarch", "Dempster", "Orderic", "Dorotheus", "Nicephorus", "Theodoret", "Catiline",
           "Caesar", "Herod", "Gregory", "Basil", "Martial", "Porphyry"}
_PLACE = {"Britain", "Gaul", "Rome", "Spain", "Ireland", "Germany", "Scotland", "Italy", "Latium",
          "Troy", "Persia", "India", "Egypt", "Jerusalem", "Syria", "Palestine", "Thule"}


def inj_wrong_entity(latin, english, rng):
    cands = []
    for m in _CAP.finditer(english):
        tok = m.group(1)
        if m.start() == 0:
            continue
        pool = _PERSON if tok in _PERSON else (_PLACE if tok in _PLACE else None)
        if pool is None:
            continue
        stem = tok[:4].lower()
        in_latin = bool(re.search(r"\b" + re.escape(stem), latin, re.I))
        cands.append((m.start(), m.end(), tok, pool, in_latin))
    if not cands:
        return None
    cands.sort(key=lambda c: (not c[4],))  # Latin-backed proper nouns first
    s, e, tok, pool, _ = cands[0]
    alts = [n for n in pool if n != tok]
    repl = rng.choice(alts)
    perturbed = english[:s] + repl + english[e:]
    return perturbed, {"detail": f"{tok}->{repl}", "removed_at": tok, "span": english[max(0, s-10):e+10]}


INJECTORS = {
    "dropped_negation": (inj_dropped_negation, "Accuracy", "Mistranslation", "major"),
    "altered_number":   (inj_altered_number,   "Accuracy", "Number",        "major"),
    "dropped_clause":   (inj_dropped_clause,    "Accuracy", "Omission",      "major"),
    "wrong_entity":     (inj_wrong_entity,      "Accuracy", "Entity",        "major"),
}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--format", choices=["litera", "xpage"], required=True)
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--tag", required=True, help="substrate tag used in output filenames")
    ap.add_argument("--out-dir", type=Path,
                    default=Path("04_translation_work/ab/antiquitates_ch2/mqm/planted"))
    ap.add_argument("--categories", nargs="*", default=MECHANICAL, choices=MECHANICAL)
    ap.add_argument("--start-page", type=int, default=None)
    ap.add_argument("--end-page", type=int, default=None)
    ap.add_argument("--limit", type=int, default=None, help="cap number of base units")
    ap.add_argument("--seed", type=int, default=43)
    ap.add_argument("--preview", type=int, default=0, help="print N before/after variants, write nothing")
    args = ap.parse_args(argv)

    rng = random.Random(args.seed)
    if args.format == "litera":
        units = list(load_litera(args.input))
    else:
        units = list(load_xpage(args.input, args.start_page, args.end_page))
    if args.limit:
        units = units[:args.limit]

    baseline, perturbed, answerkey = [], [], []
    for uid, latin, english in units:
        used_baseline = False
        for cat in args.categories:
            injector, dim, etype, sev = INJECTORS[cat]
            out = injector(latin, english, rng)
            if not out:
                continue
            pert_en, edit = out
            vid = f"{uid}__{cat}"
            perturbed.append({"segment_id": vid, "latin_text": latin, "final_english": pert_en})
            answerkey.append({
                "variant_id": vid, "base_id": uid, "category": cat,
                "expected_dimension": dim, "expected_error_type": etype,
                "expected_severity_min": sev, "edit": edit,
                "clean_english": english, "perturbed_english": pert_en, "latin": latin,
            })
            if not used_baseline:
                baseline.append({"segment_id": uid, "latin_text": latin, "final_english": english})
                used_baseline = True

    if args.preview:
        shown = 0
        for a in answerkey:
            if shown >= args.preview:
                break
            print(f"### {a['variant_id']}  [{a['category']} -> {a['expected_error_type']}]")
            print(f"  edit: {a['edit']['detail']}   (removed: {a['edit']['removed_at']!r})")
            print(f"  span: ...{a['edit'].get('span','')}...")
            print()
            shown += 1
        print(f"[preview] {len(units)} base units -> {len(perturbed)} variants "
              f"({len(baseline)} with >=1 defect). Nothing written.")
        return 0

    args.out_dir.mkdir(parents=True, exist_ok=True)
    def _dump(name, rows):
        p = args.out_dir / name
        with p.open("w", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        return p
    pb = _dump(f"baseline_{args.tag}.jsonl", baseline)
    pp = _dump(f"perturbed_{args.tag}.jsonl", perturbed)
    pk = _dump(f"answerkey_{args.tag}.jsonl", answerkey)

    from collections import Counter
    by_cat = Counter(a["category"] for a in answerkey)
    print(f"base units: {len(units)}  |  variants: {len(perturbed)}  |  baseline units: {len(baseline)}")
    print("by category:", dict(by_cat))
    print(f"wrote:\n  {pb}\n  {pp}\n  {pk}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
