"""reconcile_ch2.py - reconcile several machine translations of ch2 into one final English text.

Per sentence/footnote unit the reconciler is shown the LATIN and the competing English renderings
(Opus 4.8, Fable 5, Gemini 3.1 Pro, GPT-6.1-Sol), the MQM issues the judges raised against each
(from ``merge_mqm_issues.py`` output), and, where aligned, Baker (1930) as a *reference*, never
as ground truth. It returns the final English, which candidate it was based on, a short
translation note explaining the decision, a ruling on each judge issue, and a ``needs_human`` flag.

Design choices (so the output can be audited):
- Candidates are shown as blind labels (A, B, C, D) in a per-unit shuffled order (seeded by the
  segment id), so neither model prestige nor position is a fixed advantage. The label -> model map
  is stored in every output record.
- Judge issues are attached to the candidate they were raised against, tagged by judge. They are
  CANDIDATE ERRORS: the reconciler must check each against the Latin (judges have measured false
  positives and misses; there is no human key).
- Units where every candidate is textually identical and no judge raised an issue are copied
  through without a model call (``decision: "identical, no issues"``).
- Output is appended per unit and the run is resumable (units already in --output are skipped).
- Footnote-marker carets are stripped in the model's view; marker placement for the final text is a
  separate downstream step (``place_markers.py``).

Usage (Opus 4.8 through the Claude CLI needs the sandbox disabled / your own terminal):
    python reconcile_ch2.py --provider anthropic --model claude-opus-4-8 \\
        --output 04_translation_work/ab/antiquitates_ch2/reconciled/reconciled_opus48.jsonl
    python reconcile_ch2.py --dry-run --limit 3          # prompt sizes + one sample prompt

Another chapter (e.g. ch1; needs candidate files for the models you want to compare):
    python reconcile_ch2.py --start-unit seg_p0032 --end-unit seg_p0046 \
        --candidate opus48=03_segmented_text/part1/segments_sentences_xpage.jsonl \
        --candidate gemini31=03_segmented_text/part1/segments_sentences_xpage_gemini31_ch1.jsonl \
        --context "ch. I: the Apostles and the first preaching in Britain" --no-baker \
        --output <path> [--dry-run]

REQUIRED AFTER ANY RECONCILE RUN (the prompt rule lowers, not removes, the risk of dropped
quotation marks): structural_validate.py on the reconciled file, then restore_quotes.py for
what it flags, then rebuild the PDF (export_latex_facing.py warns on any remaining shortfall).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import sys
import time
from dataclasses import replace
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mqm_judge import _strip_carets, english_for  # noqa: E402
from provider_config import default_config, load_config  # noqa: E402
from translation_adapters import (  # noqa: E402
    AnthropicTranslationAdapter,
    GeminiTranslationAdapter,
    ModelMismatchError,
    OpenAITranslationAdapter,
    _extract_json_object,
    complete_with_usage,
)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[2]
SEG = ROOT / "03_segmented_text" / "part1"
CH2 = ROOT / "04_translation_work" / "ab" / "antiquitates_ch2"

# candidate key -> segments file. Fable 5's ch2 output lives in the combined ch1+ch2 file.
CANDIDATE_FILES = {
    "opus48": SEG / "segments_sentences_xpage_opus48.jsonl",
    "fable5": SEG / "segments_sentences_xpage.jsonl",
    "gemini31": SEG / "segments_sentences_xpage_gemini31.jsonl",
    "gpt61sol": SEG / "segments_sentences_xpage_gpt61sol.jsonl",
}
# candidate key -> merged-issue file (merge_mqm_issues.py). Fable 5 has no judge runs.
MERGED_DIR = CH2 / "mqm" / "merged"
BAKER_ALIGNMENT = CH2 / "baker_benchmark" / "baker_alignment.jsonl"
START_UNIT = "seg_p0046"  # ch2 starts at p. 46; the Fable file also holds ch1
CH2_CONTEXT = "ch. II: Glastonbury traditions about Joseph of Arimathea"

_SEV_ORDER = {"critical": 3, "major": 2, "minor": 1}

_PROMPT = """You are the final editor for an English translation of early-modern scholarly Latin \
(James Ussher's 'Britannicarum Ecclesiarum Antiquitates', 1639, __CONTEXT__). Several independent machine translations of ONE unit are shown below, \
together with errors that automated judges claimed to find in them. Produce the best final English \
for this unit and explain your decision.

RULES:
- The LATIN is the authority. Every decision must be justified against the Latin wording.
- Judge issues are CLAIMS, not facts. Judges have false positives (flagging correct renderings) and \
misses (the same error can be in several candidates and go unflagged). Check each claim against the \
Latin: accept it only if it is a genuine error.
- Prefer a minimal edit of the best candidate; compose from several only when no single candidate \
is right. Do not paraphrase for style alone. Required register: modern scholarly English.
- Embedded Greek quoted verbatim must be kept, never "translated away".
- A remembered English Bible verse substituted for the Latin scripture Ussher prints is a \
mistranslation; render the Latin wording.
- Keep every double quotation mark and square bracket the Latin has, at the corresponding place. A \
quotation may open or close in a neighbouring unit, so a unit can correctly contain only an opening \
or only a closing quotation mark: never balance, move or drop it.
- Numerals, dates and proper names must match the Latin exactly.
- If the Latin is genuinely ambiguous and defensible readings differ, choose one, say so, and set \
needs_human true.
- The BAKER (1930) reference, when given, is one human translator's rendering, not ground truth: \
he can be wrong, free, or paraphrastic. Use it only to help resolve an ambiguity or to corroborate; \
do not copy its wording or reward similarity to it. If you rely on it, say so in baker_note.
- Candidates are labelled A-D in arbitrary order; their order and source carry no meaning.

Output a SINGLE valid JSON object, no markdown, no prose, EXACTLY this schema:
{"final_english": "<the final English for this unit>", "base": "<A|B|C|D|composite>", \
"decision": "<1-3 sentences: what you chose and why, referring to the Latin>", \
"issue_rulings": [{"candidate": "<A-D>", "span": "<span from the issue>", \
"verdict": "accept|reject", "reason": "<short, against the Latin>"}], \
"baker_note": "<empty string unless the Baker reference changed or confirmed your choice>", \
"needs_human": <true|false>, "confidence": "high|medium|low"}

LATIN:
__LATIN__

__BAKER__CANDIDATES:
__CANDIDATES__
"""


# ---------------------------------------------------------------- loading


def _read_jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def load_candidates(files: dict[str, Path] | None = None, start_unit: str = START_UNIT,
                    end_unit: str | None = None) -> tuple[dict[str, str], dict[str, dict[str, str]]]:
    """Return (latin_by_unit, english_by_unit_by_candidate) for units in
    [start_unit, end_unit) (default: ch2 onward)."""
    files = files or CANDIDATE_FILES
    latin: dict[str, str] = {}
    english: dict[str, dict[str, str]] = {}
    for cand, path in files.items():
        for r in _read_jsonl(path):
            sid = r.get("segment_id", "")
            if sid < start_unit or (end_unit and sid >= end_unit):
                continue
            text = _strip_carets(english_for(r)).strip()
            if text:
                english.setdefault(sid, {})[cand] = text
            lt = _strip_carets(str(r.get("latin_text") or "")).strip()
            if lt:
                latin.setdefault(sid, lt)
    return latin, english


def load_issues(merged_dir: Path | None = None, candidates: tuple[str, ...] = ("opus48", "gemini31", "gpt61sol")
                ) -> dict[str, dict[str, dict[str, list[dict]]]]:
    """unit -> candidate -> judge -> issues, from merge_mqm_issues.py output."""
    merged_dir = merged_dir or MERGED_DIR
    out: dict[str, dict[str, dict[str, list[dict]]]] = {}
    for cand in candidates:
        path = merged_dir / f"merged_{cand}.jsonl"
        if not path.exists():
            continue
        for m in _read_jsonl(path):
            if m.get("issues"):
                out.setdefault(m["segment_id"], {})[cand] = m["issues"]
    return out


def load_baker(path: Path | None = None) -> dict[str, str]:
    path = path or BAKER_ALIGNMENT
    if not path.exists():
        return {}
    return {r["unit_id"]: r["baker_ref"].strip() for r in _read_jsonl(path) if (r.get("baker_ref") or "").strip()}


# ---------------------------------------------------------------- prompt


def blind_order(segment_id: str, cands: list[str]) -> list[str]:
    """Deterministic per-unit shuffle so label order is not a fixed advantage."""
    seed = int(hashlib.sha256(segment_id.encode("utf-8")).hexdigest()[:8], 16)
    order = sorted(cands)
    random.Random(seed).shuffle(order)
    return order


def _norm(s: str) -> str:
    return " ".join(s.lower().split())


def is_trivial(english: dict[str, str], issues: dict[str, dict[str, list[dict]]]) -> bool:
    return len({_norm(t) for t in english.values()}) == 1 and not issues


def build_prompt(segment_id: str, latin: str, english: dict[str, str],
                 issues: dict[str, dict[str, list[dict]]], baker: str | None,
                 context: str = CH2_CONTEXT) -> tuple[str, dict[str, str]]:
    """Return (prompt, label_map) where label_map maps 'A'.. -> candidate key."""
    order = blind_order(segment_id, list(english))
    labels = {chr(ord("A") + i): c for i, c in enumerate(order)}
    blocks = []
    for lab, cand in labels.items():
        lines = [f"[{lab}] {english[cand]}"]
        cand_issues = issues.get(cand, {})
        if cand_issues:
            lines.append("    Judge claims against this candidate:")
            for judge, lst in sorted(cand_issues.items()):
                for i in sorted(lst, key=lambda x: -_SEV_ORDER.get(x.get("severity", ""), 0)):
                    lines.append(f"    - ({judge}) {i.get('severity','?')} {i.get('dimension','')}/"
                                 f"{i.get('error_type','')}: \"{i.get('span','')}\" - {i.get('description','')}")
        else:
            lines.append("    (no judge claims against this candidate)")
        blocks.append("\n".join(lines))
    baker_block = f"BAKER (1930) REFERENCE (a reference, not ground truth):\n{baker}\n\n" if baker else ""
    prompt = (_PROMPT.replace("__CONTEXT__", context)
              .replace("__LATIN__", latin)
              .replace("__BAKER__", baker_block)
              .replace("__CANDIDATES__", "\n\n".join(blocks)))
    return prompt, labels


def parse_result(raw: str, labels: dict[str, str]) -> dict[str, Any]:
    obj = _extract_json_object(raw)
    final = str(obj.get("final_english") or "").strip()
    if not final:
        raise ValueError("model returned no final_english")
    base = str(obj.get("base") or "").strip()
    rulings = []
    for r in obj.get("issue_rulings") or []:
        if isinstance(r, dict):
            lab = str(r.get("candidate", "")).strip()
            rulings.append({
                "candidate": labels.get(lab, lab),
                "span": str(r.get("span", "")),
                "verdict": str(r.get("verdict", "")).lower(),
                "reason": str(r.get("reason", "")),
            })
    return {
        "final_english": final,
        "base": labels.get(base, base.lower() or "composite"),
        "decision": str(obj.get("decision", "")),
        "issue_rulings": rulings,
        "baker_note": str(obj.get("baker_note", "")),
        "needs_human": bool(obj.get("needs_human", False)),
        "confidence": str(obj.get("confidence", "")).lower(),
    }


# ---------------------------------------------------------------- run


def _build_adapter(provider_name: str, model: str | None):
    if provider_name == "openai":
        provider = load_config().get("openai")
        adapter_cls = OpenAITranslationAdapter
    elif provider_name == "gemini":
        provider = load_config().get("gemini")
        adapter_cls = lambda p: GeminiTranslationAdapter(p, temperature=0.0)  # noqa: E731
    else:
        provider = default_config().get("anthropic")
        adapter_cls = AnthropicTranslationAdapter
    if model:
        provider = replace(provider, model=model)
    return adapter_cls(provider), provider.model


def reconcile_unit(adapter, segment_id: str, latin: str, english: dict[str, str],
                   issues: dict[str, dict[str, list[dict]]], baker: str | None,
                   context: str = CH2_CONTEXT, expected_model: str | None = None) -> dict[str, Any]:
    """Reconcile one unit; the adapter only needs ``complete_text(prompt) -> str``."""
    base_rec = {"segment_id": segment_id, "candidates": sorted(english)}
    if is_trivial(english, issues):
        cand = sorted(english)[0]
        return {**base_rec, "final_english": english[cand], "base": "all-identical",
                "decision": "identical, no issues", "issue_rulings": [], "baker_note": "",
                "needs_human": False, "confidence": "high", "model_called": False,
                "baker_used": False, "candidate_order": None}
    prompt, labels = build_prompt(segment_id, latin, english, issues, baker, context)
    t0 = time.perf_counter()
    raw, usage = complete_with_usage(adapter, prompt, expected_model=expected_model)
    parsed = parse_result(raw, labels)
    return {**base_rec, **parsed, "model_called": True, "baker_used": bool(baker),
            "candidate_order": labels, "latency_s": round(time.perf_counter() - t0, 3),
            "usage": usage}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--provider", choices=["anthropic", "gemini", "openai"], default="anthropic")
    ap.add_argument("--model", default=None)
    ap.add_argument("--output", type=Path, default=CH2 / "reconciled" / "reconciled.jsonl")
    ap.add_argument("--no-baker", action="store_true", help="do not show the Baker reference")
    ap.add_argument("--slim", action="store_true",
                    help="Claude only: slim CLI session (no tools/MCP/skills/settings). OFF by default "
                         "so conditions match the ch2 reconcile run.")
    ap.add_argument("--start-unit", default=START_UNIT, help="first segment id included (default: ch2)")
    ap.add_argument("--end-unit", default=None, help="segment ids >= this are excluded (ch1: seg_p0046)")
    ap.add_argument("--candidate", action="append", default=None, metavar="NAME=PATH",
                    help="candidate translation file, repeatable; replaces the ch2 defaults "
                         "(NAME is the judge-file key, e.g. opus48)")
    ap.add_argument("--merged-dir", type=Path, default=None, help="merged MQM issue dir (default: ch2's)")
    ap.add_argument("--baker-file", type=Path, default=None, help="Baker alignment jsonl (default: ch2's)")
    ap.add_argument("--context", default=CH2_CONTEXT,
                    help="chapter description inserted in the prompt, e.g. 'ch. I: the Apostles in Britain'")
    ap.add_argument("--only", nargs="+", default=None, help="restrict to these segment ids")
    ap.add_argument("--limit", type=int, default=None, help="first N units only (smoke test)")
    ap.add_argument("--dry-run", action="store_true", help="build prompts, print sizes and one sample; no model call")
    args = ap.parse_args(argv)
    if args.provider == "anthropic" and not args.model and not args.dry_run:
        ap.error("--model is required for the anthropic reconciler (the configured default is "
                 "claude-fable-5; ch2 was reconciled with claude-opus-4-8)")

    files = None
    if args.candidate:
        files = {}
        for spec in args.candidate:
            name, _, path = spec.partition("=")
            files[name] = Path(path) if Path(path).is_absolute() else ROOT / path
    latin, english = load_candidates(files, args.start_unit, args.end_unit)
    issues = load_issues(args.merged_dir, tuple(files) if files else ("opus48", "gemini31", "gpt61sol"))
    baker = {} if args.no_baker else load_baker(args.baker_file)
    units = sorted(u for u in english if u in latin)
    if args.only:
        units = [u for u in units if u in set(args.only)]
    if args.limit:
        units = units[:args.limit]

    if args.dry_run:
        n_call = 0
        chars = 0
        sample = None
        for u in units:
            if is_trivial(english[u], issues.get(u, {})):
                continue
            p, _ = build_prompt(u, latin[u], english[u], issues.get(u, {}), baker.get(u), args.context)
            n_call += 1
            chars += len(p)
            sample = sample or (u, p)
        print(f"units: {len(units)}; model calls: {n_call}; trivial copy-through: {len(units) - n_call}; "
              f"prompt chars: {chars}; baker refs available: {sum(1 for u in units if u in baker)}")
        if sample:
            print(f"\n--- sample prompt ({sample[0]}) ---\n{sample[1]}")
        return 0

    adapter, model = _build_adapter(args.provider, args.model)
    if args.slim and args.provider == "anthropic":
        from translation_adapters import SLIM_CLI_ARGS
        adapter.extra_cli_args = SLIM_CLI_ARGS
    expected_model = args.model if args.provider == "anthropic" else None
    done: dict[str, dict] = {}
    if args.output.exists():
        for r in _read_jsonl(args.output):
            if r.get("final_english"):
                done[r["segment_id"]] = r
    if done:
        print(f"resuming: {len(done)} units already reconciled in {args.output}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in done.values()),
                           encoding="utf-8", newline="\n")
    out = args.output.open("a", encoding="utf-8", newline="\n")
    n_fail = 0
    for i, u in enumerate(units, 1):
        if u in done:
            continue
        try:
            rec = reconcile_unit(adapter, u, latin[u], english[u], issues.get(u, {}), baker.get(u),
                                 args.context, expected_model)
        except ModelMismatchError:
            raise          # wrong model: stop the run rather than record its output
        except Exception as exc:  # noqa: BLE001 - recorded, run continues; rerun retries it
            n_fail += 1
            print(f"  {u}: reconcile error: {type(exc).__name__}: {str(exc)[:120]}", file=sys.stderr)
            continue
        rec["reconciler"] = {"provider": args.provider, "model": model}
        out.write(json.dumps(rec, ensure_ascii=False) + "\n")
        out.flush()
        print(f"[{i}/{len(units)}] {u}: base={rec['base']} needs_human={rec['needs_human']} "
              f"conf={rec['confidence']} called={rec['model_called']}")
    out.close()
    print(f"\nfinished; failures this run: {n_fail} (rerun to retry them)")
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
