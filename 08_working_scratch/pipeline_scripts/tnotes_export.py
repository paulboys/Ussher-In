"""tnotes_export.py - translator's notes for the facing-page exporter.

Translator's notes are numbered with numerals, continuously through the chapter (never restarted
per page). Ussher's own notes keep the print's letters (``\\fnx``); the two series do not mix.
Numbers are assigned at export time in document order, from a single counter, and written as
explicit ``\\footnoteT[N]{..}`` / ``\\footnotetextT[N]{..}`` so they do not depend on LaTeX counters.

Notes come from ``translator_notes_final_candidate.jsonl`` (freeze_translator_notes.py). A note is
printed only if it is not blocking and its ``english_sha256`` still equals the hash of the unit's
current printed English; otherwise it is skipped with a warning (the notes are provisional, but
never attached to wording they were not written for).
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

P_TN_O, P_TN_C = "", ""          # private-use placeholders (survive TeX escaping)
_CARET = r"\^[A-Za-z0-9]{1,2}"
_SKIP_ONE = rf"{_CARET}|⟦[^⟧]*⟧"           # a caret or a print-layout token
_SKIP = rf"(?:{_SKIP_ONE})*"                           # ... any number of them between characters


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_notes(path: Path, report: dict) -> dict[str, list[dict]]:
    """segment_id -> notes that may be printed (blocking notes are dropped with a warning)."""
    out: dict[str, list[dict]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        n = json.loads(line)
        if n.get("blocking"):
            report["warnings"].append(f"translator note on {n['segment_id']} is blocking "
                                      f"({', '.join(n['flags']['hard'])}); not printed")
            continue
        out.setdefault(n["segment_id"], []).append(n)
    return out


def is_current(note: dict, printed_english: str) -> bool:
    """True when the note was written for exactly this printed English."""
    return note.get("english_sha256") == sha(printed_english.strip())


def anchor_end(raw: str, anchor: str) -> int | None:
    """End offset of *anchor* in *raw* when it occurs exactly once; carets and layout tokens may
    sit between its characters (the anchor was taken from the caret-stripped English)."""
    if not anchor:
        return None
    parts = [rf"(?:\s|{_SKIP_ONE})+" if c.isspace() else re.escape(c) for c in anchor]
    pat = re.compile(_SKIP.join(parts))
    ms = list(pat.finditer(raw))
    return ms[0].end() if len(ms) == 1 else None


def mark_notes(raw: str, notes: list[dict], placed: set[str], numberer: "Numberer") -> tuple[str, list[dict]]:
    """Insert a placeholder (holding an integer index, which TeX escaping leaves alone) after each
    note's anchor. -> (marked text, notes placed in this text). *placed* holds note keys already
    placed in an earlier piece of the same unit and is updated."""
    hits = []
    for n in notes:
        key = f"{n['segment_id']}|{n.get('anchor')}"
        if key in placed:
            continue
        end = anchor_end(raw, n.get("anchor") or "")
        if end is not None:
            hits.append((end, n, key))
    for end, n, key in sorted(hits, key=lambda h: -h[0]):      # back to front: offsets stay valid
        raw = raw[:end] + P_TN_O + str(numberer.add(n)) + P_TN_C + raw[end:]
        placed.add(key)
    return raw, [n for _, n, _ in sorted(hits, key=lambda h: h[0])]


def note_tex(note: str, render_plain) -> str:
    """Note text -> TeX: ``*Latin*`` becomes ``\\emph{..}``; *render_plain* escapes and normalises."""
    parts = re.split(r"\*([^*]+)\*", note)
    return "".join(rf"\emph{{{render_plain(p)}}}" if i % 2 else render_plain(p) for i, p in enumerate(parts))


class Numberer:
    """One counter for the whole chapter, plus the notes behind each placeholder index."""

    def __init__(self) -> None:
        self.n = 0
        self.notes: list[dict] = []
        self.pending: list[str] = []   # footnotetextT for notes inside Ussher's footnotes
        self.printed: list[dict] = []  # {number, segment_id, anchor, note} in print order

    def add(self, note: dict) -> int:
        self.notes.append(note)
        return len(self.notes) - 1

    def take(self, idx: int) -> tuple[int, dict]:
        self.n += 1
        note = self.notes[idx]
        self.printed.append({"number": self.n, "segment_id": note["segment_id"],
                             "anchor": note.get("anchor"), "note": note["note"]})
        return self.n, note

    def drain(self) -> str:
        out, self.pending = "".join(self.pending), []
        return out
