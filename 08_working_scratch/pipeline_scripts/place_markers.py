"""Marker-placement pass for the sentence pipeline.

``translate_sentences.py`` produces English without ``^x`` footnote-anchor
superscripts (the model is told by Rule 6 not to echo the carets it sees in
the Latin). The line-by-line runner closes this with an in-flow placement
step; the sentence runner does not. This script is that pass, decoupled so it
can run over an already-translated artifact without re-translating:

  for each body sentence carrying footnote markers, insert ``^<symbol>`` into
  its English at the position equivalent to the Latin caret, reusing the
  proven per-marker placement from ``translate_segments`` (LLM placement with
  an end-of-line fallback).

It is idempotent: a marker whose ``^<symbol>`` is already in the English is
skipped, and a record is only rewritten (new ``translation_history`` version,
stage ``marker_placement``) when something actually changed.

The marker→symbol lookup is built RANGE-WIDE from the annotation footnotes, so
a cross-page sentence resolves markers whose footnotes live on the
continuation page. (Render-time forward-linking of such a marker to a footnote
on a *different* page is a separate cross-page edge, out of scope here.)

Usage
-----
    python place_markers.py --part part1 \\
        --segments-name segments_sentences_xpage.jsonl \\
        [--start-page 32 --end-page 45] [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path
from typing import Any

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

from provider_config import default_config                      # noqa: E402
from translation_adapters import AnthropicTranslationAdapter, SLIM_CLI_ARGS    # noqa: E402
from translation_prompts import _build_marker_lookup            # noqa: E402
from translate_segments import (                                # noqa: E402
    load_phase3b_page,
    extract_units,
    _resolve_page_path,
    _place_markers_in_english,
)

WORKSPACE_ROOT = _HERE.parent.parent
ARTIFACTS_DIR = WORKSPACE_ROOT / "03_segmented_text"


def _page_num(seg: dict) -> int | None:
    m = re.search(r"(\d+)", str(seg.get("page_id") or ""))
    return int(m.group(1)) if m else None


def _latest_english(rec: dict) -> str:
    hist = rec.get("translation_history") or []
    if hist:
        t = (hist[-1] or {}).get("english") or ""
        if t.strip():
            return t
    return rec.get("final_english") or ""


def _placement_markers(rec_markers: list[dict], lookup: dict[str, str],
                       english: str) -> list[dict]:
    """Resolve a sentence's markers to ``[{"marker_id": symbol}, ...]`` in
    order, dropping any whose ``^<symbol>`` is already present (idempotency)."""
    out: list[dict] = []
    for m in rec_markers or []:
        fn_id = m.get("footnote_id")
        sym = lookup.get(str(fn_id)) if fn_id else None
        if not sym:
            continue
        if f"^{sym}" in english:
            continue
        out.append({"marker_id": sym})
    return out


DEFAULT_PLACEMENT_MODEL = "claude-sonnet-5-5"
# Slim CLI session args: single definition in translation_adapters (re-exported here).


def build_batch_prompt(*, english: str, latin_with_caret: str, marker_ids: list[str]) -> str:
    """One prompt that places ALL of a sentence's markers at once."""
    toks = ", ".join(f"'^{m}'" for m in marker_ids)
    return (
        "You are inserting footnote-anchor sentinels into an English translation. "
        f"The Latin source contains the sentinels {toks} at the exact positions where "
        "printed superscript footnote letters attach. Insert each of these sentinels "
        "exactly once into the English, at the position that corresponds idiomatically "
        "to the same anchor in the Latin (immediately after the equivalent word, phrase, "
        "or punctuation boundary), keeping them in reading order. Do NOT change any other "
        "character of the English. Do NOT add quotation marks, code fences, or commentary. "
        "Output exactly the English sentence with every sentinel inserted once.\n\n"
        f"Latin (with sentinels): {latin_with_caret}\n"
        f"English (no sentinels): {english}\n\n"
        "English (with sentinels inserted):"
    )


def validate_batch_placement(response: str, *, input_english: str,
                             marker_ids: list[str]) -> str | None:
    """Accept only if each token appears exactly once and removing all tokens
    reproduces the input English (modulo whitespace)."""
    if not response:
        return None
    resp = response.strip()
    stripped = resp
    for m in marker_ids:
        if resp.count(f"^{m}") != 1:
            return None
        stripped = stripped.replace(f"^{m}", "")
    norm = lambda s: " ".join((s or "").split())  # noqa: E731
    return resp if norm(stripped) == norm(input_english) else None


def place_markers_batched(*, english: str, latin_with_caret: str,
                          markers: list[dict], adapter) -> tuple[str | None, list[str], dict | None]:
    """Single LLM call per sentence. Returns (english_or_None, warnings, usage).

    On call failure or failed validation returns ``None`` for the english: the
    caller leaves the sentence UNTOUCHED (no end-of-line fallback is written),
    so a rerun retries it. (A written fallback caret would look "already
    placed" to the idempotency check and never be retried.)
    """
    ids = [m["marker_id"] for m in markers if m.get("marker_id")]
    warnings: list[str] = []
    usage = None
    placed = None
    if adapter is not None and ids:
        prompt = build_batch_prompt(english=english, latin_with_caret=latin_with_caret,
                                    marker_ids=ids)
        try:
            raw, usage = adapter.complete_text_with_usage(prompt)
        except Exception as exc:  # noqa: BLE001 - fallback by design
            warnings.append(f"batch placement call failed: {exc.__class__.__name__}: "
                            f"{str(exc)[:200]}")
            raw = ""
        placed = validate_batch_placement(raw, input_english=english, marker_ids=ids)
        if placed is None and raw:
            warnings.append("batch placement validation failed (reply altered text or "
                            "token count wrong)")
    return placed, warnings, usage


MAX_CONSECUTIVE_FAILURES = 3
DEFAULT_TIMEOUT_SECONDS = 180.0  # per call; 0/None would let a hung CLI block forever


def _write_records(records: list[dict], path: Path) -> None:
    """Atomic rewrite preserving record order."""
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    tmp.replace(path)


def build_range_lookup(part: str, page_ids: list[str]) -> dict[str, str]:
    """Range-wide footnote_id -> symbol lookup from annotation footnotes."""
    all_fns: list[dict] = []
    for pid in page_ids:
        pp = _resolve_page_path(part, pid)
        if pp is not None and pp.exists():
            _, fns = extract_units(load_phase3b_page(pp))
            all_fns.extend(fns)
    return _build_marker_lookup(all_fns)


def _now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Sentence-pipeline marker-placement pass.")
    ap.add_argument("--part", default="part1")
    ap.add_argument("--segments-name", default="segments_sentences_xpage.jsonl")
    ap.add_argument("--start-page", type=int, default=None)
    ap.add_argument("--end-page", type=int, default=None)
    ap.add_argument("--dry-run", action="store_true",
                    help="Report which markers would be placed; no model calls, "
                         "no writes.")
    ap.add_argument("--timeout-seconds", type=float, default=None)
    ap.add_argument("--model", default=DEFAULT_PLACEMENT_MODEL,
                    help="Model for placement calls (default: %(default)s; "
                         "independent of the translation provider default).")
    ap.add_argument("--no-slim", action="store_true",
                    help="Disable the slim CLI session (no tools/MCP/skills/settings "
                         "sources) and use the full default session.")
    ap.add_argument("--usage-log", type=Path, default=None,
                    help="JSONL of per-call token usage (default: "
                         "<segments file>.place_markers_usage.jsonl).")
    args = ap.parse_args(argv)

    path = ARTIFACTS_DIR / args.part / args.segments_name
    if not path.exists():
        print(f"segments artifact not found: {path}", file=sys.stderr)
        return 2

    records = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

    # Page range filter (applies to which body records we touch).
    def in_range(rec: dict) -> bool:
        n = _page_num(rec)
        if n is None:
            return True
        if args.start_page is not None and n < args.start_page:
            return False
        if args.end_page is not None and n > args.end_page:
            return False
        return True

    page_ids = sorted({str(r.get("page_id")) for r in records if r.get("page_id")})
    lookup = build_range_lookup(args.part, page_ids)

    adapter: AnthropicTranslationAdapter | None = None
    if not args.dry_run:
        from dataclasses import replace
        provider = replace(default_config().translation_provider(), model=args.model)
        provider = replace(provider, timeout_seconds=float(
            args.timeout_seconds if args.timeout_seconds is not None else DEFAULT_TIMEOUT_SECONDS))
        adapter = AnthropicTranslationAdapter(provider)
        if not args.no_slim:
            adapter.extra_cli_args = SLIM_CLI_ARGS
    usage_log = args.usage_log or path.with_name(path.name + ".place_markers_usage.jsonl")
    totals = {"calls": 0, "input_tokens": 0, "output_tokens": 0,
              "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0,
              "total_cost_usd": 0.0}

    timestamp = _now_iso()
    model = adapter.provider.model if adapter else "(dry-run)"

    n_records = 0
    n_markers = 0
    n_changed = 0
    all_warnings: list[str] = []
    failed_ids: list[str] = []
    consecutive_failures = 0
    aborted = False

    for rec in records:
        if rec.get("segment_type") == "footnote" or not in_range(rec):
            continue
        eng = _latest_english(rec)
        if not eng.strip():
            continue
        to_place = _placement_markers(rec.get("markers") or [], lookup, eng)
        if not to_place:
            continue
        n_records += 1
        n_markers += len(to_place)
        syms = ", ".join("^" + m["marker_id"] for m in to_place)
        if args.dry_run:
            print(f"{rec.get('segment_id')}: would place {syms}")
            continue
        placed, warnings, usage = place_markers_batched(
            english=eng,
            latin_with_caret=rec.get("latin_text") or "",
            markers=to_place,
            adapter=adapter,
        )
        status = "ok" if placed is not None else "failed"
        if usage is not None:
            totals["calls"] += 1
            for k in ("input_tokens", "output_tokens",
                      "cache_creation_input_tokens", "cache_read_input_tokens"):
                totals[k] += int(usage.get(k) or 0)
            totals["total_cost_usd"] += float(usage.get("total_cost_usd") or 0.0)
        # Log EVERY attempt (including failures) so cost and failures are auditable.
        with usage_log.open("a", encoding="utf-8") as lf:
            lf.write(json.dumps({"segment_id": rec.get("segment_id"), "model": model,
                                 "status": status, "n_markers": len(to_place),
                                 "warnings": warnings, "timestamp": _now_iso(),
                                 **(usage or {})}, ensure_ascii=False) + "\n")
        for w in warnings:
            msg = f"{rec.get('segment_id')}: {w}"
            all_warnings.append(msg)
            print(f"  WARN: {msg}", flush=True)
        if placed is None:
            failed_ids.append(rec.get("segment_id"))
            consecutive_failures += 1
            if consecutive_failures >= MAX_CONSECUTIVE_FAILURES:
                print(f"ABORT: {consecutive_failures} consecutive failures "
                      "(rate/usage limit or CLI problem?). Progress so far is saved; "
                      "rerun resumes.", file=sys.stderr)
                aborted = True
                break
            continue
        consecutive_failures = 0
        if placed != eng:
            n_changed += 1
            hist = rec.setdefault("translation_history", [])
            next_ver = (hist[-1].get("version", 0) + 1) if hist else 1
            hist.append({
                "version": next_ver,
                "stage": "marker_placement",
                "timestamp": timestamp,
                "english": placed,
                "model": model,
            })
            print(f"{rec.get('segment_id')}: placed {syms}", flush=True)
            _write_records(records, path)  # checkpoint after every sentence

    if args.dry_run:
        print(f"\n[dry-run] {n_markers} marker(s) across {n_records} sentence(s) "
              f"would be placed.")
        return 0

    _write_records(records, path)

    print(f"\nPlaced {n_markers} marker(s) across {n_records} sentence(s); "
          f"{n_changed} record(s) updated.")
    print(f"Usage ({model}): {totals['calls']} call(s), "
          f"in={totals['input_tokens']} out={totals['output_tokens']} "
          f"cache_create={totals['cache_creation_input_tokens']} "
          f"cache_read={totals['cache_read_input_tokens']} "
          f"cost=${totals['total_cost_usd']:.4f}  log: {usage_log}")
    if failed_ids:
        print(f"FAILED (left untouched, rerun to retry): {', '.join(failed_ids)}")
    print(f"Wrote {path}")
    return 3 if aborted else (1 if failed_ids else 0)


if __name__ == "__main__":
    raise SystemExit(main())
