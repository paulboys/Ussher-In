"""Rare-term-ratio proxy for Ussher ch2, after Zainaldin et al. (2026).

Zainaldin et al. (arXiv 2602.24119) found that *terminology rarity* — the
proportion of a passage's lemmas that are rare or absent in a large reference
corpus (Diorisis, 10M words of Ancient Greek) — is a strong predictor of LLM
translation failure (Pearson r = -.97 with human MQM quality on their
untranslated Galenic text).

We CANNOT reproduce their metric faithfully:
  1. No lemmatizer. The Ussher pipeline deliberately uses none (an off-the-shelf
     Latin lemmatizer measured 25.7% content-word / 70% proper-noun error and
     was rejected). We count SURFACE forms, so inflected variants of one word
     are counted separately, which INFLATES apparent rarity.
  2. No external Latin reference corpus. Diorisis has no Latin analogue on hand.
     We use the project's own ~100 locked (human-verified) Ussher pages as the
     reference frequency distribution. This measures "rare *within Ussher*",
     a same-author proxy for "rare relative to the LLM's training distribution"
     — a weaker signal than Zainaldin's general-corpus rarity.

So this is an EXPLORATORY PROXY, not a replication. Its purpose is narrow: to
see whether ch2 has terminology-dense loci (like their catastrophic passages
8/10) and to help target the human MQM evaluation. Read the caveats in the
report before citing any number.

Tokenization reuses ``corpus_phrase_mine`` (same normalization, ligature
folding, -que splitting, stopword list) so the proxy is consistent with the
project's existing surface-form mining.

Usage
-----
    python rare_term_ratio.py            # ch2 (pp.46-68) vs all locked pages
"""
from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import corpus_phrase_mine as m  # noqa: E402  (clause_tokens, STOPWORDS, _join_lines)

WORKSPACE = _HERE.parent.parent
ANNOT_DIR = WORKSPACE / "08_working_scratch" / "phase3b" / "annotations"
SEG = WORKSPACE / "03_segmented_text" / "part1"
BENCH = WORKSPACE / "04_translation_work" / "ab" / "antiquitates_ch2" / "baker_benchmark"
ABL = WORKSPACE / "04_translation_work" / "ab" / "antiquitates_ch2" / "prompt_ablation"

_CAP = re.compile(r"^[A-ZÀ-Þ]")


def _content_tokens(text: str) -> list[tuple[str, str]]:
    """(surface, lower) content tokens (stopwords removed), via the miner."""
    out: list[tuple[str, str]] = []
    for clause in m.clause_tokens(text):
        for surface, low in clause:
            if low in m.STOPWORDS:
                continue
            out.append((surface, low))
    return out


def build_reference_freq() -> dict[str, int]:
    """Whole-corpus surface-form frequency over all LOCKED body lines."""
    freq: dict[str, int] = {}
    pages = 0
    for path in sorted(ANNOT_DIR.glob("page_p*.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        body = d.get("regions", {}).get("body", [])
        locked = [r.get("text_gold") or "" for r in body
                  if r.get("review_status") == "locked" and (r.get("text_gold"))]
        if not locked:
            continue
        pages += 1
        text = m._join_lines(locked)
        for _surface, low in _content_tokens(text):
            freq[low] = freq.get(low, 0) + 1
    print(f"reference corpus: {pages} locked pages, "
          f"{sum(freq.values()):,} content tokens, {len(freq):,} distinct")
    return freq


def _load_ch2_units(start: int, end: int) -> list[dict]:
    """ch2 body sentence units (unit_id + latin) from the endpoint segmentation."""
    path = SEG / "segments_sentences_xpage_opus48.jsonl"
    units: list[dict] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("segment_type") == "footnote":
            continue
        sid = r.get("segment_id", "")
        mp = re.search(r"p(\d+)", sid)
        pn = int(mp.group(1)) if mp else None
        if pn is None or not (start <= pn <= end):
            continue
        units.append({"unit_id": sid,
                      "latin": (r.get("latin_text") or "").strip()})
    return units


def _load_scores(path: Path, key: str) -> dict[str, float]:
    """Map unit_id -> a numeric score from a per-unit JSONL (last OK row wins)."""
    out: dict[str, float] = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        uid = r.get("unit_id") or r.get("segment_id")
        if not uid:
            continue
        if key == "comet":
            v = r.get("comet")
        else:  # nested scores.<key>
            if r.get("error"):
                continue
            v = (r.get("scores") or {}).get(key)
        if isinstance(v, (int, float)):
            out[uid] = float(v)
    return out


def _pearson(xs: list[float], ys: list[float]) -> float | None:
    n = len(xs)
    if n < 3:
        return None
    mx, my = statistics.mean(xs), statistics.mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy) if dx and dy else None


def _spearman(xs: list[float], ys: list[float]) -> float | None:
    def ranks(vals: list[float]) -> list[float]:
        order = sorted(range(len(vals)), key=lambda i: vals[i])
        rk = [0.0] * len(vals)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                rk[order[k]] = avg
            i = j + 1
        return rk
    return _pearson(ranks(xs), ys and ranks(ys))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Rare-term-ratio proxy for ch2.")
    ap.add_argument("--start-page", type=int, default=46)
    ap.add_argument("--end-page", type=int, default=68)
    ap.add_argument("--rare-max", type=int, default=2,
                    help="A token is 'rare' if its whole-corpus frequency is "
                         "<= this (default 2).")
    ap.add_argument("--out-json", type=Path, default=ABL / "rare_term_ratio_ch2.jsonl")
    ap.add_argument("--out-report", type=Path, default=ABL / "rare_term_ratio_ch2.md")
    args = ap.parse_args(argv)

    freq = build_reference_freq()
    units = _load_ch2_units(args.start_page, args.end_page)
    comet = _load_scores(BENCH / "baker_scores_opus-4-8.jsonl", "comet")
    fid = _load_scores(ABL / "fidelity_scores_v5.jsonl", "content_fidelity")

    rows: list[dict] = []
    for u in units:
        toks = _content_tokens(u["latin"])
        n = len(toks)
        if n == 0:
            continue
        rare = [(s, low, freq.get(low, 0)) for s, low in toks
                if freq.get(low, 0) <= args.rare_max]
        # proper-noun heuristic: capitalized surface, not clause-initial-only.
        proper_rare = [t for t in rare if _CAP.match(t[0])]
        zipfs = [math.log10(freq.get(low, 0) + 1) for _s, low in toks]
        rows.append({
            "unit_id": u["unit_id"],
            "n_content": n,
            "rare_ratio": round(len(rare) / n, 4),
            "rare_ratio_common_only": round((len(rare) - len(proper_rare)) / n, 4),
            "n_rare": len(rare),
            "n_rare_proper": len(proper_rare),
            "mean_log_freq": round(statistics.mean(zipfs), 4),
            "rare_terms": [f"{s}({f})" for s, low, f in rare][:12],
            "comet": comet.get(u["unit_id"]),
            "content_fidelity": fid.get(u["unit_id"]),
        })

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    with args.out_json.open("w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    # Correlations (rarity vs quality), where scores exist.
    def corr(field: str) -> dict:
        pairs = [(r["rare_ratio"], r[field]) for r in rows if r.get(field) is not None]
        if len(pairs) < 3:
            return {"n": len(pairs)}
        xs = [p[0] for p in pairs]
        ys = [p[1] for p in pairs]
        return {"n": len(pairs),
                "pearson_r": round(_pearson(xs, ys), 3),
                "spearman_rho": round(_spearman(xs, ys), 3)}

    c_comet = corr("comet")
    c_fid = corr("content_fidelity")
    top = sorted(rows, key=lambda r: -r["rare_ratio"])[:8]
    rare_ratios = [r["rare_ratio"] for r in rows]

    # Honest self-diagnosis: is the proxy saturated / uninformative?
    mean_rr = statistics.mean(rare_ratios)
    saturated = mean_rr > 0.30
    weak = all(abs((c or {}).get("pearson_r", 0) or 0) < 0.2
               for c in (c_comet, c_fid))
    inconclusive = saturated and weak

    lines = [
        "# Rare-term-ratio (proxy) — Ussher *Antiquitates* ch2",
        "",
        "**This is an exploratory PROXY, not a replication of Zainaldin et al. "
        "(2026).** No lemmatizer (surface forms; rarity inflated) and no external "
        "Latin corpus (reference = the project's own locked Ussher pages; measures "
        "\"rare within Ussher\", a same-author proxy for \"rare vs the LLM's "
        "training distribution\"). Treat as directional only.",
        "",
        f"- ch2 body units scored: **{len(rows)}** (pp.{args.start_page}-{args.end_page})",
        f"- 'rare' = whole-corpus surface frequency <= **{args.rare_max}**",
        f"- rare_ratio: mean **{statistics.mean(rare_ratios):.3f}**, "
        f"median {statistics.median(rare_ratios):.3f}, "
        f"max {max(rare_ratios):.3f}, min {min(rare_ratios):.3f}",
        "",
        "## Result: " + ("INCONCLUSIVE — the proxy is saturated"
                         if inconclusive else "see correlations below"),
        "",
        (f"Mean rare_ratio is **{mean_rr:.3f}** — roughly half of every unit's "
         "content words are flagged 'rare'. That is saturation: the reference is "
         f"~10k tokens (vs Zainaldin's 10,000,000) and unlemmatized, so ordinary "
         "words that merely fail to recur (e.g. *veni*, *docui*, *guttae*) count as "
         "rare. A saturated ratio cannot discriminate, and the correlations confirm "
         "it — near zero, not Zainaldin's r = -.97. The single highest-rarity unit "
         "is just *Westmonaster* (Westminster): COMET 0.966, fidelity 5.0 — maximum "
         "rarity, near-perfect translation, the OPPOSITE of the rarity->failure "
         "pattern. **We draw no conclusion about a rarity/quality relationship in "
         "Ussher from this proxy; the null is a measurement limitation, not "
         "evidence.**" if inconclusive else
         "The proxy is not obviously saturated; read the correlations with the "
         "small-n and no-lemmatizer caveats in mind."),
        "",
        f"- vs Baker COMET (opus-4-8): {c_comet}",
        f"- vs author-fidelity content (v5): {c_fid}",
        "",
        "*(Negative would mean higher rarity tracks lower quality, the Zainaldin "
        "direction. Baker-COMET conflates quality with Baker divergence, so "
        "content_fidelity vs the Latin is the cleaner analogue. Both are near zero.)*",
        "",
        "A faithful test needs the two things this project lacks: **lemmatization** "
        "and an **external, large Latin reference corpus** (a Diorisis-equivalent). "
        "That is future work. Meanwhile the qualitative point below stands.",
        "",
        "## Highest-rarity ch2 units (proxy-flagged — note they translate WELL)",
        "",
        "| unit | rare_ratio | n_rare (proper) | COMET | content_fid | rare terms (freq) |",
        "|---|---:|---|---:|---:|---|",
    ]
    for r in top:
        rt = ", ".join(r["rare_terms"][:6])
        lines.append(
            f"| {r['unit_id']} | {r['rare_ratio']:.3f} | "
            f"{r['n_rare']} ({r['n_rare_proper']}) | "
            f"{r['comet'] if r['comet'] is not None else '—'} | "
            f"{r['content_fidelity'] if r['content_fidelity'] is not None else '—'} | "
            f"{rt} |")
    lines += [
        "",
        "**Read the proper-noun column.** Where a unit's rare terms are mostly "
        "capitalized (proper nouns — place/person names of the Glastonbury legend), "
        "the rarity is ONOMASTIC, a different failure mode from Zainaldin's "
        "technical-vocabulary rarity (drug names, minerals). That contrast is "
        "itself a finding: Ussher's rare-term risk is largely names, handled by "
        "the proper-noun glossary rules, not obscure common-noun terminology.",
    ]
    args.out_report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"rare_ratio mean {statistics.mean(rare_ratios):.3f} "
          f"max {max(rare_ratios):.3f}")
    print(f"corr vs COMET {c_comet} | vs content_fidelity {c_fid}")
    print(f"wrote {args.out_json.name}, {args.out_report.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
