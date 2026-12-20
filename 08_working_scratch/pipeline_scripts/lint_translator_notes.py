"""lint_translator_notes.py - deterministic gate for reader-facing translator notes.

Checks every record of ``translator_notes.jsonl`` that carries a note:
  status          must be ``ok``
  banned_terms    no mention of candidates, drafts, judges, models, Baker, A/B/C/D labels, ...
  length          at most MAX_SENTENCES sentences and MAX_WORDS words
  anchor          occurs exactly once in the CURRENT printed English of the unit
  latin_anchor    occurs exactly once in the unit's Latin (carets stripped); required
  stale           english_sha256 still matches the current printed English
  latin_quote     every word inside *italics* occurs in the unit's Latin (normalised for
                  long s, ae/oe ligatures, u/v, i/j, case, diacritics)

It proves nothing about whether the philology is right: it catches leaks, edits made after
drafting, and quotations that are not in the Latin. Exit status 1 if anything fails.

A review file (``--review``, default ``translator_notes_review.jsonl`` beside the notes) can
approve a note and waive named problem codes for it. A waiver applies only while the note's
sha256 equals the ``note_sha256`` recorded in the approval, so a redrafted note is linted afresh.
Advisory problems (``ADVISORY``: latin_not_in_unit, too_many_sentences, too_long) are reported
by the freeze step but do not fail a note here. A waived code is a prefix: ``latin_not_in_unit`` waives every ``latin_not_in_unit:<word>``.

Usage:
    python lint_translator_notes.py [--notes PATH] [--segments PATH] [--review PATH] [--json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from draft_translator_notes import (  # noqa: E402
    DEFAULT_OUTPUT, DEFAULT_SEGMENTS, _read_jsonl, printed_english, sha,
)
from mqm_judge import _strip_carets  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Advisories are reported and carried on the note but never block it: the notes are a starting
# point for reviewers with Latin training, and these two rules produced fix-cycles without
# catching real errors. Everything else is a hard gate (leaks, anchors, stale English, status).
ADVISORY = ("latin_not_in_unit", "too_many_sentences", "too_long")

MAX_SENTENCES = 2
MAX_WORDS = 70

# labels are case-sensitive (A-D); the word list below is not
_LABELS = re.compile(r"\b[A-D]'s\b|\b[A-D] (?:and|or) [A-D]\b|\b(?:text|reading|version|draft|candidate)s? [A-D]\b")
_WORD_BANNED = re.compile(
    r"\b(?:candidates?|translators?|versions?|drafts?|judges?|reviewers?|MQM|Baker|Opus|Gemini|GPT|"
    r"Fable|Claude|models?|machine|software|other translations?|earlier translations?)\b", re.IGNORECASE)
_ITALIC = re.compile(r"\*([^*]+)\*")


def norm_latin(text: str) -> str:
    t = text.replace("ſ", "s").replace("æ", "ae").replace("Æ", "AE").replace("œ", "oe").replace("Œ", "OE")
    t = t.replace("ﬀ", "ff").replace("ﬁ", "fi").replace("ﬂ", "fl")
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return t.replace("j", "i").replace("v", "u")


def latin_tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z]+", norm_latin(text)))


def split_problems(probs: list[str]) -> tuple[list[str], list[str]]:
    """-> (hard, advisory). A problem is advisory when its code (before ':') is in ADVISORY."""
    soft = [p for p in probs if p.split(":")[0] in ADVISORY]
    return [p for p in probs if p not in soft], soft


def n_sentences(note: str) -> int:
    return max(1, len(re.findall(r"[.!?](?:[\"')\]*]*)(?=\s+[A-Z*\"'(\[]|\s*$)", note)))


def lint_record(rec: dict, latin: str | None, english: str | None) -> list[str]:
    """Return a list of problem codes (empty = passes). Records with no note are not linted."""
    if rec.get("status") == "null":
        return []
    probs: list[str] = []
    note = rec.get("note") or ""
    if rec.get("status") != "ok":
        probs.append(f"status:{rec.get('status')}")
    m = _WORD_BANNED.search(note) or _LABELS.search(note)
    if m:
        probs.append(f"banned_term:{m.group(0)}")
    if len(note.split()) > MAX_WORDS:
        probs.append(f"too_long:{len(note.split())} words")
    if n_sentences(note) > MAX_SENTENCES:
        probs.append(f"too_many_sentences:{n_sentences(note)}")
    if english is None:
        probs.append("unit_missing")
    else:
        anchor = rec.get("anchor") or ""
        n = english.count(anchor) if anchor else 0
        if n != 1:
            probs.append(f"anchor_count:{n}")
        if rec.get("english_sha256") != sha(english):
            probs.append("stale_english")
    if latin is not None:
        la = rec.get("latin_anchor") or ""
        if not la:
            probs.append("latin_anchor_missing")
        elif latin.count(la) != 1:
            probs.append(f"latin_anchor_count:{latin.count(la)}")
        toks = latin_tokens(latin)
        for chunk in _ITALIC.findall(note):
            for w in re.findall(r"[a-z]+", norm_latin(chunk)):
                if w not in toks:
                    probs.append(f"latin_not_in_unit:{w}")
    return probs


def load_waivers(path: Path | None) -> dict[str, dict]:
    """segment_id -> approval record (decision == "approved" with a ``waive`` list), else {}."""
    if not path or not path.exists():
        return {}
    return {r["segment_id"]: r for r in _read_jsonl(path)
            if r.get("decision") == "approved" and r.get("waive") and r.get("note_sha256")}


def apply_waiver(probs: list[str], rec: dict, waiver: dict | None) -> list[str]:
    if not waiver or waiver.get("note_sha256") != sha(rec.get("note") or ""):
        return probs
    return [p for p in probs if not any(p == w or p.startswith(w + ":") for w in waiver["waive"])]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--notes", type=Path, default=DEFAULT_OUTPUT)
    ap.add_argument("--segments", type=Path, default=DEFAULT_SEGMENTS)
    ap.add_argument("--review", type=Path, default=None,
                    help="review decisions (default: translator_notes_review.jsonl beside --notes)")
    ap.add_argument("--json", action="store_true", help="print failures as JSON lines")
    args = ap.parse_args(argv)
    waivers = load_waivers(args.review or args.notes.parent / "translator_notes_review.jsonl")
    segs = {s["segment_id"]: s for s in _read_jsonl(args.segments)}
    recs = _read_jsonl(args.notes)
    n_null = n_ok = n_adv = 0
    failures = []
    for r in recs:
        s = segs.get(r["segment_id"])
        latin = _strip_carets(s.get("latin_text", "")) if s else None
        english = printed_english(s) if s else None
        probs, soft = split_problems(apply_waiver(lint_record(r, latin, english), r, waivers.get(r["segment_id"])))
        n_adv += bool(soft and not probs)
        if r.get("status") == "null":
            n_null += 1
        elif probs:
            failures.append({"segment_id": r["segment_id"], "problems": probs, "note": r.get("note", "")})
        else:
            n_ok += 1
    for f in failures:
        print(json.dumps(f, ensure_ascii=False) if args.json else
              f"FAIL {f['segment_id']}: {', '.join(f['problems'])}\n     {f['note']}")
    print(f"records: {len(recs)}; pass: {n_ok} (of which {n_adv} with advisories only); "
          f"no note: {n_null}; fail (hard): {len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
