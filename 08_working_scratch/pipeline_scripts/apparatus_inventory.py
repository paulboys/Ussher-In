#!/usr/bin/env python3
"""Build or refresh the apparatus reference log (Step 1 of the apparatus plan).

See ``07_documentation/APPARATUS_PLAN.md``. The script lists every reference a
person has to check in the chosen chapters of the *Antiquitates*:

* each footnote with text;
* each quotation in the body text (between quote marks, joined across line
  and page breaks);
* each run of verse lines that is not already inside a quotation;
* each body passage whose wording suggests a citation ("libro secundo …
  capite tertio", "lib. 2. cap. 4.").

Some columns are pre-filled as proposals for a person to confirm (type, kind
of work, an edition Ussher names). No model is called.

The log is ``04_translation_work/apparatus/reference_log.csv``, written as
UTF-8 with BOM so Excel shows Greek and æ. Re-running never changes hand work:

* rows are keyed by ``ref_id``. A row already in the log keeps every working
  column; only the helper columns (chapter, page, location, segment, line ids,
  context, source check) are refreshed;
* a footnote split by hand into ``<ref_id>.1``, ``.2`` … counts as present;
* new references are appended;
* nothing is deleted. If a row's source has gone, ``source_check`` says
  ``source_missing``; if its Latin changed, ``latin_changed``. Clearing
  ``source_sha`` accepts the change on the next run.

The locked annotation pages are read, never written.

Usage::

    python apparatus_inventory.py                 # chapters 1-4
    python apparatus_inventory.py --chapters 1    # one chapter
    python apparatus_inventory.py --dry-run       # report only
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Iterable, Sequence

_HERE = Path(__file__).resolve().parent
WORKSPACE_ROOT = _HERE.parent.parent
ANNOTATIONS_DIR = WORKSPACE_ROOT / "08_working_scratch" / "phase3b" / "annotations"
SEGMENTS_DIR = WORKSPACE_ROOT / "03_segmented_text" / "part1"
SCRIPTURE_INVENTORY = (WORKSPACE_ROOT / "08_working_scratch" / "phase3b"
                       / "ch1_scripture_source_inventory.md")
DEFAULT_LOG = WORKSPACE_ROOT / "04_translation_work" / "apparatus" / "reference_log.csv"

# Annotation page ranges per chapter (Elrington vol. v; scan page = printed + 21).
CHAPTERS: dict[int, tuple[int, int]] = {
    1: (32, 45),
    2: (46, 68),
    3: (69, 84),
    4: (85, 99),
}

# The reconciled segment file of each chapter (ch2's has no suffix).
SEGMENT_FILES: dict[int, str] = {
    1: "segments_sentences_xpage_reconciled_ch1.jsonl",
    2: "segments_sentences_xpage_reconciled.jsonl",
    3: "segments_sentences_xpage_reconciled_ch3.jsonl",
    4: "segments_sentences_xpage_reconciled_ch4.jsonl",
}

# Working columns first (what a person fills in), helper columns last.
COLUMNS = [
    "ref_id", "chapter", "et_vol_page", "location", "type",
    "ussher_citation", "ussher_1639", "work_class", "author_work", "locator",
    "modern_edition", "migne_ref", "ussher_edition", "evidence", "finding",
    "status", "checked_by", "checked_date", "notes",
    "segment_id", "line_ids", "context", "prefill", "source_sha", "source_check",
]
# Refreshed from the source on every run; every other column belongs to the reviewer.
HELPER_COLUMNS = ["chapter", "et_vol_page", "location", "segment_id", "line_ids",
                  "context", "source_check"]

CONTEXT_CHARS = 100
# Two quotations this close, with no sentence punctuation between them, are
# probably one quotation interrupted by "inquit" or a name.
CONTINUATION_GAP = 60

# --------------------------------------------------------------------------
# Pattern rules for proposals
# --------------------------------------------------------------------------

_VARIANT_RE = re.compile(r"^\s*al\.\s", re.IGNORECASE)
_GLOSS_RE = re.compile(r"^\s*(?:i\.\s*e\.|id est\b|scil\.|sc\.)", re.IGNORECASE)
_CROSS_REF_RE = re.compile(r"\b(?:supra|infra)\b|\bsupr\.", re.IGNORECASE)
_BACK_REF_RE = re.compile(r"^\s*(?:ibid|id|idem)\b\.?", re.IGNORECASE)
# Words a bare locator ("cap. 72.", "lib. 8. cap. 7.") may contain.
_LOCATOR_WORDS = {"cap", "lib", "pag", "col", "num", "ver", "tom", "fol", "sec",
                  "epist", "epigram", "et", "ult", "seq", "a", "b"}


def is_back_reference(text: str) -> bool:
    """Ibid./Id., or a bare locator that names no work (it points to one named elsewhere)."""
    if _BACK_REF_RE.search(text):
        return True
    words = re.findall(r"[^\W\d_]+", text)
    return bool(words) and all(w.lower() in _LOCATOR_WORDS for w in words)
_MANUSCRIPT_RE = re.compile(r"\bMSS?\b\.?")
_QUOTE_IN_TEXT_RE = re.compile(r"[“”\"„]")

# Bible books: citation_validate.py's stems, plus "Mar."/"Mark." and "Psalm.",
# which the footnotes also use.
_EXTRA_BIBLE_STEMS = ("mar", "mark", "psalm")
# A biblical reference has cap. or "<n>. ver." soon after the book.
_BIBLE_CONTEXT = r"\s*(?:cap\.|\d+\s*\.\s*ver\.|\d+\s*:\s*\d+)"


def _bible_start_re() -> re.Pattern:
    from citation_validate import _BIBLICAL_BOOKS
    stems = sorted({s for s, _, _ in _BIBLICAL_BOOKS} | set(_EXTRA_BIBLE_STEMS),
                   key=len, reverse=True)
    return re.compile(
        r"^\s*(?:vid\.\s*)?(?:[12]\s*)?(?:" + "|".join(stems) + r")\." + _BIBLE_CONTEXT,
        re.IGNORECASE)


_BIBLE_START_RE: re.Pattern | None = None


def is_scripture_reference(text: str) -> bool:
    """True when a footnote opens with a Bible book and a chapter or verse."""
    global _BIBLE_START_RE
    if _BIBLE_START_RE is None:
        _BIBLE_START_RE = _bible_start_re()
    return bool(_BIBLE_START_RE.search(text))


# An edition Ussher names: "edit. Londini ann. 1607", "ed. Coteler.",
# "a Molorio edit.", "Latin. edit. Paris. ann. 1546. et Basil. ann. 1558",
# "excus. Francofurti", "in prima editione, quæ prodiit Augustæ Vindelic. anno 1534".
_WORD = r"[A-ZÆŒ][\wæœſ]*\.?"
_YEAR = r"(?:ann?\.|anno)\s*1[4-7]\d\d\.?"
_EDITION_RE = re.compile(
    r"(?:\ba\s+[A-ZÆ][\wæœſ]*\s+)?"
    r"\b(?:edit|ed|excus)\."
    r"(?:\s+" + _WORD + r"){0,2}"                    # place or editor
    r"(?:\s*(?:" + _YEAR + r"|1[4-7]\d\d\.?))?"       # year, then stop
    r"(?:\s*,?\s*et\s+" + _WORD + r"\s*" + _YEAR + r")*"
    r"|\b(?:editione|editionis)\b(?:[^;]{0,50}?" + _YEAR + r")?"
)


def named_editions(text: str) -> list[str]:
    """Edition statements printed in a footnote, in order."""
    out = []
    for m in _EDITION_RE.finditer(text):
        s = m.group(0).strip().rstrip(",;")
        if s and s not in out:
            out.append(s)
    return out


# Body wording that suggests a citation.
_BODY_CITATION_RE = re.compile(
    r"\b(?:lib|cap|pag|tom|epist|fol|col|sec|num)\.\s*\d"
    r"|\b(?:libr[oiu]m?|capite|capitulo|epistol(?:a|am|æ|is)|editione|editionis"
    r"|pagina|homili(?:a|is)|chronic(?:o|on|is)|annal(?:ibus|es|ium)"
    r"|martyrologi(?:o|um)|catalog(?:o|um)|commentari(?:o|is|um)|speculo)\b",
    re.IGNORECASE)


# --------------------------------------------------------------------------
# Reading the annotation pages
# --------------------------------------------------------------------------

def _text(item: dict) -> str:
    return (item.get("text_gold") or item.get("text_ocr_original") or "").strip()


def printed_page(page: dict) -> int | None:
    """Elrington vol. v page number from the running header, if printed."""
    for h in (page.get("regions") or {}).get("header") or []:
        m = re.search(r"\b(\d{1,3})\b", h.get("text_gold") or "")
        if m:
            return int(m.group(1))
    return None


def load_pages(start: int, end: int, *, ann_dir: Path = ANNOTATIONS_DIR) -> list[dict]:
    pages = []
    for n in range(start, end + 1):
        path = ann_dir / f"page_p{n:04d}.json"
        if path.exists():
            pages.append(json.loads(path.read_text(encoding="utf-8")))
    # Fill pages without a printed number (chapter openings) from a neighbour.
    nums = {p["page_id"]: printed_page(p) for p in pages}
    known = [(int(pid[1:]), v) for pid, v in nums.items() if v is not None]
    for p in pages:
        v = nums[p["page_id"]]
        if v is None and known:
            n = int(p["page_id"][1:])
            kn, kv = min(known, key=lambda t: abs(t[0] - n))
            v = kv + (n - kn)
        p["_printed"] = v
    return pages


def body_lines(page: dict, exclude: set[str]) -> list[dict]:
    body = (page.get("regions") or {}).get("body") or []
    return sorted((ln for ln in body if ln.get("line_id") not in exclude),
                  key=lambda ln: ln.get("seq") or 0)


def join_with_offsets(lines: Sequence[tuple[str, str]]) -> tuple[str, list[tuple[int, int, str]]]:
    """Join ``(line_id, text)`` pairs as ``corpus_phrase_mine._join_lines`` does
    (a line-end hyphen joins the word), recording each line's span in the result."""
    text = ""
    spans: list[tuple[int, int, str]] = []
    for line_id, raw in lines:
        p = raw.strip()
        if not p:
            continue
        if not text:
            start = 0
            text = p
        elif text[-1] in "-¬—­":
            text = text[:-1]
            s0, _e0, lid0 = spans[-1]
            spans[-1] = (s0, len(text), lid0)     # the hyphen is gone
            start = len(text)
            text += p
        else:
            text += " "
            start = len(text)
            text += p
        spans.append((start, len(text), line_id))
    return text, spans


def find_quotes(text: str) -> list[tuple[int, int, bool]]:
    """Return ``(open_index, close_index, balanced)`` for each quotation.

    “ and „ open, ” closes, and a straight " closes when a quotation is open
    and opens otherwise (the OCR mixes them: “Interea … mansere."). An opening
    mark inside an open quotation, or the end of the text, closes the open one
    and marks it unbalanced.
    """
    out = []
    open_at: int | None = None
    for i, ch in enumerate(text):
        if ch in "“„" or (ch == '"' and open_at is None):
            if open_at is not None:
                out.append((open_at, i, False))
            open_at = i
        elif ch == "”" or ch == '"':
            if open_at is None:
                continue          # stray closing mark
            out.append((open_at, i, True))
            open_at = None
    if open_at is not None:
        out.append((open_at, len(text), False))
    return out


def _lines_in(spans: list[tuple[int, int, str]], a: int, b: int) -> list[str]:
    return [lid for s, e, lid in spans if s < b and e > a]


def _sha(text: str) -> str:
    return hashlib.sha256(" ".join(text.split()).encode("utf-8")).hexdigest()[:12]


def _empty_row(**kw) -> dict:
    row = {c: "" for c in COLUMNS}
    row.update({k: ("" if v is None else str(v)) for k, v in kw.items()})
    return row


# --------------------------------------------------------------------------
# Building the rows of one chapter
# --------------------------------------------------------------------------

def segment_map(seg_path: Path) -> tuple[dict[str, str], set[str]]:
    """``line_id -> segment_id`` for body units, and the set of all unit ids."""
    by_line: dict[str, str] = {}
    ids: set[str] = set()
    if not seg_path.exists():
        return by_line, ids
    for raw in seg_path.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        rec = json.loads(raw)
        ids.add(rec["segment_id"])
        for lid in rec.get("source_line_ids") or []:
            by_line.setdefault(lid, rec["segment_id"])
    return by_line, ids


def _segments_for(line_ids: Iterable[str], by_line: dict[str, str]) -> str:
    out: list[str] = []
    for lid in line_ids:
        sid = by_line.get(lid)
        if sid and sid not in out:
            out.append(sid)
    return " ".join(out)


def _footnote_type(fn: dict, text: str, kind_informative: bool) -> tuple[str, list[str]]:
    notes = []
    kind = fn.get("kind") or ""
    if kind_informative and kind in ("citation", "gloss", "cross_ref"):
        typ = kind
        notes.append(f"type from annotator kind '{kind}'")
    elif kind_informative:
        typ = ""
        notes.append(f"annotator kind '{kind}'; type left for a person")
    else:
        typ = "citation"
        if _VARIANT_RE.search(text):
            typ = "variant"
        elif _GLOSS_RE.search(text):
            typ = "gloss"
        elif _CROSS_REF_RE.search(text):
            typ = "cross_ref"
        notes.append(f"type proposed by pattern ({typ})")
    # Refinements that also apply where the annotator sorted the footnote.
    if typ in ("gloss", "") and _VARIANT_RE.search(text):
        typ = "variant"
        notes.append("refined to variant ('al.')")
    if typ == "citation" and is_back_reference(text):
        typ = "back_ref"
        notes.append("refined to back_ref (Ibid./Id. or a bare locator)")
    return typ, notes


def chapter_rows(chapter: int, *, ann_dir: Path = ANNOTATIONS_DIR,
                 seg_path: Path | None = None,
                 exclude_line_ids: set[str] | None = None) -> tuple[list[dict], list[str]]:
    """Fresh rows for one chapter, and warnings (unlocked lines and footnotes)."""
    start, end = CHAPTERS[chapter]
    exclude = exclude_line_ids or set()
    pages = load_pages(start, end, ann_dir=ann_dir)
    if seg_path is None:
        seg_path = SEGMENTS_DIR / SEGMENT_FILES[chapter]
    by_line, seg_ids = segment_map(seg_path)

    warnings: list[str] = []
    printed: dict[str, int | None] = {}
    flow: list[tuple[str, str]] = []          # running text, headings left out
    line_info: dict[str, dict] = {}           # line_id -> line record (locked)
    for page in pages:
        pid = page["page_id"]
        for ln in body_lines(page, exclude):
            lid = ln["line_id"]
            printed[lid] = page["_printed"]
            if not _text(ln):
                continue
            if ln.get("review_status") != "locked":
                warnings.append(f"{lid} is {ln.get('review_status') or 'unset'}: "
                                "left out (lock it in the annotator)")
                continue
            line_info[lid] = ln
            if ((ln.get("layout") or {}).get("block")) == "heading":
                continue
            flow.append((lid, _text(ln)))

    rows: list[dict] = []
    text, spans = join_with_offsets(flow)

    # Quotations.
    quoted_lines: set[str] = set()
    per_line_count: Counter = Counter()
    quotes = find_quotes(text)
    prev_close: int | None = None
    for a, b, balanced in quotes:
        inner = text[a + 1:b].strip()
        lids = _lines_in(spans, a, b + 1)
        if not inner or not lids:
            continue
        quoted_lines.update(lids)
        per_line_count[lids[0]] += 1
        ref_id = f"{lids[0]}.q{per_line_count[lids[0]]}"
        notes = ["quotation between quote marks"]
        if prev_close is not None:
            gap = text[prev_close + 1:a].strip()
            if len(gap) <= CONTINUATION_GAP and not re.search(r"[.;:?!]", gap):
                notes.append(f"may continue the previous quotation (between them: '{gap}')")
        prev_close = b
        if not balanced:
            notes.append("quote marks unbalanced: check where it ends")
        if any((line_info[lid].get("layout") or {}).get("block") == "verse" for lid in lids):
            notes.append("contains verse")
        before = text[max(0, a - CONTEXT_CHARS):a].lstrip()
        after = text[b + 1:b + 1 + CONTEXT_CHARS].rstrip()
        rows.append(_empty_row(
            ref_id=ref_id, chapter=chapter, et_vol_page=printed.get(lids[0]),
            location="body", type="quotation", ussher_citation=inner,
            status="todo", segment_id=_segments_for(lids, by_line),
            line_ids=" ".join(lids), context=f"{before} [...] {after}".strip(),
            prefill="; ".join(notes), source_sha=_sha(inner)))

    # Verse runs outside quotations.
    run: list[str] = []

    def _flush_run():
        if run and not all(lid in quoted_lines for lid in run):
            verse = " / ".join(_text(line_info[lid]) for lid in run)
            s = next(sp[0] for sp in spans if sp[2] == run[0])
            e = next(sp[1] for sp in spans if sp[2] == run[-1])
            before = text[max(0, s - CONTEXT_CHARS):s].lstrip()
            after = text[e:e + CONTEXT_CHARS].rstrip()
            rows.append(_empty_row(
                ref_id=f"{run[0]}.v", chapter=chapter, et_vol_page=printed.get(run[0]),
                location="body", type="quotation", ussher_citation=verse,
                status="todo", segment_id=_segments_for(run, by_line),
                line_ids=" ".join(run), context=f"{before} [...] {after}".strip(),
                prefill="verse lines (layout 'verse')", source_sha=_sha(verse)))
        run.clear()

    for lid, _t in flow:
        if (line_info[lid].get("layout") or {}).get("block") == "verse":
            run.append(lid)
        else:
            _flush_run()
    _flush_run()

    # Body wording that suggests a citation; consecutive lines form one row.
    group: list[tuple[str, list[str]]] = []

    def _flush_group():
        if group:
            lids = [g[0] for g in group]
            words = []
            for _lid, found in group:
                for w in found:
                    if w not in words:
                        words.append(w)
            cited = _join_lines_plain([_text(line_info[lid]) for lid in lids])
            rows.append(_empty_row(
                ref_id=f"{lids[0]}.c", chapter=chapter, et_vol_page=printed.get(lids[0]),
                location="body", type="citation", ussher_citation=cited,
                status="todo", segment_id=_segments_for(lids, by_line),
                line_ids=" ".join(lids),
                prefill="body wording suggests a citation: " + ", ".join(words),
                source_sha=_sha(cited)))
        group.clear()

    for lid, t in flow:
        found = [m.group(0) for m in _BODY_CITATION_RE.finditer(t)]
        if found and (line_info[lid].get("layout") or {}).get("block") != "verse":
            group.append((lid, found))
        else:
            _flush_group()
    _flush_group()

    # Footnotes.
    footnotes = []
    for page in pages:
        for fn in page.get("footnotes") or []:
            t = _text(fn)
            if not t:
                continue
            if fn.get("review_status") != "locked":
                warnings.append(f"{fn['footnote_id']} is {fn.get('review_status') or 'unset'}: "
                                "left out (lock it in the annotator)")
                continue
            footnotes.append((page, fn, t))
    kind_informative = len({fn.get("kind") for _p, fn, _t in footnotes}) > 1
    for page, fn, t in footnotes:
        fid = fn["footnote_id"]
        typ, notes = _footnote_type(fn, t, kind_informative)
        work_class = ""
        if is_scripture_reference(t):
            work_class = "scripture"
            notes.append("scripture: opens with a Bible book")
        elif _MANUSCRIPT_RE.search(t):
            work_class = "manuscript"
            notes.append("manuscript: 'MS.'")
        editions = named_editions(t)
        evidence = ""
        if editions:
            notes.append("edition named in footnote")
            evidence = "named in the footnote as printed by Elrington; check 1639"
        if _QUOTE_IN_TEXT_RE.search(t) or re.search(r"[Ͱ-Ͽἀ-῿]{4}", t):
            notes.append("footnote contains a quotation (Latin or Greek)")
        anchor = fn.get("body_line_id") or ""
        context = ""
        if anchor in line_info:
            line_text = _text(line_info[anchor])
            off = next((mk.get("char_offset") for mk in line_info[anchor].get("markers") or []
                        if mk.get("footnote_id") == fid), None)
            if isinstance(off, int) and 0 <= off <= len(line_text):
                line_text = line_text[:off] + "[^]" + line_text[off:]
            context = line_text
        sid = f"seg_{fid}"
        rows.append(_empty_row(
            ref_id=fid, chapter=chapter, et_vol_page=page["_printed"],
            location="footnote", type=typ, ussher_citation=t, work_class=work_class,
            ussher_edition="; ".join(editions), evidence=evidence, status="todo",
            segment_id=sid if sid in seg_ids else "", line_ids=anchor,
            context=context, prefill="; ".join(notes), source_sha=_sha(t)))
    return rows, warnings


def _join_lines_plain(parts: list[str]) -> str:
    from corpus_phrase_mine import _join_lines
    return _join_lines(parts)


# --------------------------------------------------------------------------
# Scripture inventory import (ch1 precedent, adjudicated by hand)
# --------------------------------------------------------------------------

_INV_ROW_RE = re.compile(
    r"^\|\s*\d+\s*\|\s*(?P<verse>[^|]+?)\s*\|\s*(?P<page>p\d{4})\s+L(?P<a>\d+)"
    r"(?:[–-](?P<b>\d+))?(?:\s*\(→\s*(?P<page2>p\d{4})\s+L(?P<c>\d+)\))?\s*\|"
    r"\s*(?P<source>[^|]+?)\s*\|\s*(?P<verdict>[^|]+?)\s*\|\s*$")


def read_scripture_inventory(path: Path) -> list[dict]:
    """Rows of section "A" (Ussher's own-voice quotations) of the inventory."""
    if not path.exists():
        return []
    out, in_a = [], False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            in_a = line.startswith("### A.")
            continue
        m = _INV_ROW_RE.match(line) if in_a else None
        if not m:
            continue
        a, b = int(m["a"]), int(m["b"] or m["a"])
        lids = {f"{m['page']}_body_l{n:04d}" for n in range(a, b + 1)}
        if m["page2"]:
            lids |= {f"{m['page2']}_body_l{n:04d}" for n in range(1, int(m["c"]) + 1)}
        out.append({"verse": m["verse"].strip(), "line_ids": lids,
                    "source": m["source"].replace("**", "").strip(),
                    "verdict": m["verdict"].strip()})
    return out


def apply_scripture_inventory(rows: list[dict], inventory: list[dict]) -> list[str]:
    """Fill, for each inventory entry, the quotation row that best covers its lines.

    Best = most lines shared, then a row that starts inside the entry's lines.
    A row takes at most one entry, so a long quotation that merely touches an
    entry's first or last line can't take it from the right one.
    """
    unmatched = []
    used: set[str] = set()
    for entry in inventory:
        best, best_score = None, (0, False)
        for r in rows:
            if r["type"] != "quotation" or r["location"] != "body" or r["ref_id"] in used:
                continue
            lids = r["line_ids"].split()
            score = (len(entry["line_ids"] & set(lids)), lids[0] in entry["line_ids"])
            if score[0] and score > best_score:
                best, best_score = r, score
        target = best
        if target is None:
            unmatched.append(entry["verse"])
            continue
        used.add(target["ref_id"])
        target.update(
            work_class="scripture", author_work=f"Bible, {entry['verse']}",
            locator=entry["verse"], ussher_edition=entry["source"],
            evidence=("ch1_scripture_source_inventory.md section 1A; "
                      f"verdict: {entry['verdict']}"),
            status="verified", checked_by="Paul Boys")
        target["prefill"] += "; imported from the ch1 scripture inventory"
    return unmatched


# --------------------------------------------------------------------------
# Merging with the log on disk
# --------------------------------------------------------------------------

_SPLIT_SUFFIX_RE = re.compile(r"\.\d+$")


def base_id(ref_id: str) -> str:
    """``p0033_fn_003.2`` -> ``p0033_fn_003``; ids without a split suffix are unchanged."""
    return _SPLIT_SUFFIX_RE.sub("", ref_id)


def merge(existing: list[dict], fresh: list[dict], chapters: Iterable[int]) -> tuple[list[dict], dict]:
    """Keep every existing row and its working columns; refresh helpers; append new rows."""
    chapters = {str(c) for c in chapters}
    fresh_by_id = {r["ref_id"]: r for r in fresh}
    seen: set[str] = set()
    stats = Counter()
    out = []
    for row in existing:
        rid = row.get("ref_id", "")
        src = fresh_by_id.get(rid) or fresh_by_id.get(base_id(rid))
        row = {**{c: "" for c in COLUMNS}, **row}
        if src is not None:
            seen.update({rid, base_id(rid)})
            for c in HELPER_COLUMNS:
                if c != "source_check":
                    row[c] = src[c]
            if not row["source_sha"]:
                row["source_sha"] = src["source_sha"]
            row["source_check"] = "ok" if row["source_sha"] == src["source_sha"] else "latin_changed"
        elif row.get("chapter") in chapters:
            row["source_check"] = "source_missing"
        else:
            stats["other_chapter_kept"] += 1
            out.append(row)
            continue
        stats[row["source_check"]] += 1
        out.append(row)
    for rid, src in fresh_by_id.items():
        if rid not in seen:
            out.append({**src, "source_check": "ok"})
            stats["added"] += 1
    out.sort(key=_sort_key)
    return out, dict(stats)


def _sort_key(row: dict):
    rid = row.get("ref_id", "")
    m = re.match(r"p(\d{4})_", rid)
    if not m:
        return (9999, 9999, 9, rid)
    first = (row.get("line_ids") or "").split()
    lm = re.search(r"_body_l(\d{4})$", first[0]) if first else None
    line = int(lm.group(1)) if lm else 9999
    lpage = int(first[0][1:5]) if first and lm else int(m.group(1))
    order = 1 if "_fn_" in rid else 0
    return (lpage, line, order, rid)


def read_log(path: Path) -> tuple[list[dict], list[str]]:
    if not path.exists():
        return [], []
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = [dict(r) for r in reader]
        extra = [c for c in (reader.fieldnames or []) if c not in COLUMNS]
    return rows, extra


def write_log(path: Path, rows: list[dict], extra_columns: Sequence[str] = ()) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = COLUMNS + list(extra_columns)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore", lineterminator="\r\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in fields})


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _diagram_line_ids() -> set[str]:
    try:
        from diagram_io import diagram_line_ids
        return diagram_line_ids()
    except Exception as exc:  # pragma: no cover - diagrams are outside chs 1-4
        print(f"WARN: diagram lines not excluded ({exc})", file=sys.stderr)
        return set()


def build(chapters: Sequence[int], *, ann_dir: Path = ANNOTATIONS_DIR,
          segments_dir: Path = SEGMENTS_DIR, inventory_md: Path = SCRIPTURE_INVENTORY,
          exclude_line_ids: set[str] | None = None) -> tuple[list[dict], list[str]]:
    rows: list[dict] = []
    warnings: list[str] = []
    for ch in chapters:
        r, w = chapter_rows(ch, ann_dir=ann_dir, seg_path=segments_dir / SEGMENT_FILES[ch],
                            exclude_line_ids=exclude_line_ids)
        rows += r
        warnings += w
    if 1 in chapters:
        for verse in apply_scripture_inventory(rows, read_scripture_inventory(inventory_md)):
            warnings.append(f"scripture inventory entry not matched to a quotation: {verse}")
    return rows, warnings


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--chapters", type=int, nargs="+", default=sorted(CHAPTERS),
                    choices=sorted(CHAPTERS))
    ap.add_argument("--log", type=Path, default=DEFAULT_LOG)
    ap.add_argument("--dry-run", action="store_true", help="report only; write nothing")
    args = ap.parse_args(argv)

    fresh, warnings = build(args.chapters, ann_dir=ANNOTATIONS_DIR, segments_dir=SEGMENTS_DIR,
                            inventory_md=SCRIPTURE_INVENTORY,
                            exclude_line_ids=_diagram_line_ids())
    existing, extra = read_log(args.log)
    merged, stats = merge(existing, fresh, args.chapters)

    for w in warnings:
        print(f"WARN: {w}", file=sys.stderr)
    for ch in args.chapters:
        mine = [r for r in fresh if r["chapter"] == str(ch)]
        by = Counter((r["location"], r["type"] or "?") for r in mine)
        detail = ", ".join(f"{loc}/{t} {n}" for (loc, t), n in sorted(by.items()))
        print(f"ch{ch}: {len(mine)} references ({detail})")
    print("log: " + ", ".join(f"{k} {v}" for k, v in sorted(stats.items())))
    if args.dry_run:
        print("dry run: nothing written")
        return 0
    write_log(args.log, merged, extra)
    print(f"wrote {len(merged)} rows to {args.log}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
