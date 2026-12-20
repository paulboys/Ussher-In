"""Translate hand-authored brace diagrams node by node.

Each diagram (``phase3b/diagrams/diagram_*.json``) is translated in ONE model
call, as an outline with node ids, so every node is rendered in the context of
its ancestors. A node's English is a *fragment* that reads naturally when its
parent's English leads into it (e.g. "the Mercians, who were divided by the
river Trent into" -> "Southern Mercians, in the counties of" -> "Lincoln").

Output: ``03_segmented_text/<part>/diagrams_translated.jsonl``, one record per
diagram: ``{diagram_id, pages, node_ids, english: {node_id: str},
translation_history: [...], translation_status}``. Resume-by-rerun: a diagram
whose record already covers every node id is skipped unless ``--force``.

Usage:
    python translate_diagrams.py --dry-run                 # print the prompt
    python translate_diagrams.py                           # Claude CLI provider
    python translate_diagrams.py --provider gemini --force
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import replace
from pathlib import Path
from typing import Sequence

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import diagram_io as dio                                         # noqa: E402
import translation_prompts_ussher_v5 as _PROMPT                  # noqa: E402
from translate_sentences import _parse_response                  # noqa: E402

ARTIFACTS_DIR = _HERE.parent.parent / "03_segmented_text"
OUTPUT_NAME = "diagrams_translated.jsonl"

_DIAGRAM_RULES = """\
This is a BRACE DIAGRAM from the printed page, flattened to an indented
outline. Each line is a node: [node_id] Latin. A trailing '{' means the
indented nodes beneath it are the braced items that node introduces or
classifies. The printed page reads parent -> child: a parent's text leads
into its children (often ending in 'in', 'qui ... tenuerunt', etc.).

Rules:
- Translate EVERY node. Each node's English is a fragment that reads
  naturally when its parent's English leads into it; do not repeat the
  parent's words inside the child.
- Keep the same grouping: one English string per node_id, no merging,
  splitting, or reordering of nodes.
- Place names: use the conventional English form where one exists
  (Lincolnshire, Kent), otherwise keep the Latin form.
- Do not add explanation; preserve the author's punctuation (final stops
  on leaf items may stay)."""

_OUTPUT_CONTRACT = """\
Return a single JSON object - no prose, no markdown, no code fences.
Keys are node_ids exactly as listed; values are the English fragments.
Omit no node_id."""


def build_prompt(diagram: dict, *, extra_context: str | None = None) -> str:
    ids = ", ".join(dio.node_ids(diagram))
    sections = [
        _PROMPT.TRANSLATOR_BRIEF,
        f"Diagram: {diagram['diagram_id']} (pages {', '.join(diagram.get('pages', []))})",
        _PROMPT.HARD_RULES,
        _DIAGRAM_RULES,
        "Diagram outline:\n\n" + dio.outline(diagram),
    ]
    if extra_context:
        sections.append("Additional context:\n" + extra_context.rstrip())
    sections.append(f"Requested node IDs: {ids}")
    sections.append(_OUTPUT_CONTRACT)
    return "\n\n".join(sections) + "\n"


def output_path(part: str) -> Path:
    return ARTIFACTS_DIR / part / OUTPUT_NAME


def load_existing(part: str) -> dict[str, dict]:
    p = output_path(part)
    if not p.exists():
        return {}
    recs = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    return {r["diagram_id"]: r for r in recs}


def write_all(part: str, records: dict[str, dict]) -> Path:
    p = output_path(part)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".jsonl.tmp")
    tmp.write_text("".join(json.dumps(records[k], ensure_ascii=False) + "\n" for k in sorted(records)),
                   encoding="utf-8")
    tmp.replace(p)
    return p


def latest_english(record: dict) -> dict[str, str]:
    """Reader-facing English: the human-edited ``final_english`` map when set,
    otherwise the newest history entry."""
    if record.get("final_english"):
        return record["final_english"]
    hist = record.get("translation_history") or []
    return hist[-1]["english"] if hist else {}


def load_translations(part: str = "part1") -> dict[str, dict[str, str]]:
    return {k: latest_english(r) for k, r in load_existing(part).items()}


def make_record(diagram: dict, english: dict[str, str], *, model: str, timestamp: str,
                prior: dict | None = None) -> dict:
    hist = list((prior or {}).get("translation_history", []))
    hist.append({"version": len(hist) + 1, "stage": "diagram_draft", "timestamp": timestamp,
                 "english": english, "model": model})
    return {"diagram_id": diagram["diagram_id"], "pages": diagram.get("pages", []),
            "node_ids": dio.node_ids(diagram), "translation_history": hist,
            "final_english": (prior or {}).get("final_english", {}),
            "translation_status": "diagram_draft"}


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--part", default="part1")
    p.add_argument("--diagram", default=None, help="diagram_id (default: all)")
    p.add_argument("--provider", choices=("anthropic", "gemini", "openai"), default="anthropic")
    p.add_argument("--model", default=None)
    p.add_argument("--temperature", type=float, default=0.2)
    p.add_argument("--timeout-seconds", type=float, default=None)
    p.add_argument("--force", action="store_true")
    p.add_argument("--dry-run", action="store_true", help="print the prompt; no model call")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    diagrams = [d for d in dio.load_diagrams() if not args.diagram or d["diagram_id"] == args.diagram]
    if not diagrams:
        print("no diagrams found", file=sys.stderr)
        return 1
    for d in diagrams:
        probs = dio.validate(d)
        if probs:
            print(f"{d['diagram_id']}: invalid: {probs}", file=sys.stderr)
            return 2
    if args.dry_run:
        for d in diagrams:
            print(build_prompt(d))
        return 0

    from provider_config import default_config, load_config
    from translation_adapters import (AnthropicTranslationAdapter, GeminiTranslationAdapter,
                                      OpenAITranslationAdapter, TranslationError)
    if args.provider in ("openai", "gemini"):
        provider = load_config().get(args.provider)
    else:
        provider = default_config().translation_provider()
    if args.timeout_seconds is not None:
        provider = replace(provider, timeout_seconds=float(args.timeout_seconds))
    if args.model:
        provider = replace(provider, model=args.model)
    adapter = {"openai": lambda: OpenAITranslationAdapter(provider),
               "gemini": lambda: GeminiTranslationAdapter(provider, temperature=args.temperature),
               "anthropic": lambda: AnthropicTranslationAdapter(provider)}[args.provider]()

    existing = load_existing(args.part)
    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    rc = 0
    for d in diagrams:
        prior = existing.get(d["diagram_id"])
        if prior and not args.force and set(dio.node_ids(d)) <= set(latest_english(prior)):
            print(f"{d['diagram_id']}: skipped (already translated)")
            continue
        try:
            english = _parse_response(adapter.complete_text(build_prompt(d)))
        except (TranslationError, ValueError) as exc:
            print(f"{d['diagram_id']}: FAILED: {exc}", file=sys.stderr)
            rc = 3
            continue
        missing = [i for i in dio.node_ids(d) if i not in english]
        if missing:
            print(f"{d['diagram_id']}: missing node ids: {missing}", file=sys.stderr)
            rc = 3
            continue
        existing[d["diagram_id"]] = make_record(d, english, model=provider.model, timestamp=ts, prior=prior)
        print(f"{d['diagram_id']}: translated {len(english)} nodes")
    if existing:
        print("wrote", write_all(args.part, existing))
    return rc


if __name__ == "__main__":
    sys.exit(main())
