"""One-time fix-up: merge split footnote lines in already-seeded annotation pages.

Gemini OCR returns one entry per printed footnote line; only the first line has
a marker, so older seeded pages carry extra unanchored footnotes (continuation
lines). This script merges them into the footnote they continue, using the
printed (marginalia ``seq``) order: an unmarked line continues the nearest
preceding marked line. Lines are joined with "\\n" (hyphens kept).

Also: signature orphans ("VOL. V. H") go to ``regions.catchword``; unmarked
lines at the top of a page's footnote block (cross-page continuations) are
appended to the previous page's last footnote.

Safety: dry-run by default; locked pages and locked footnotes are never
changed; idempotent; every applied change is logged to the page's
``edits.jsonl`` with reviewer ``auto:merge_footnote_continuations``.
Close the annotation UI before ``--apply`` (a stale browser tab can
overwrite the files on save).

Usage:
    python merge_footnote_continuations.py --start-page 120 --end-page 567
    python merge_footnote_continuations.py --start-page 120 --end-page 567 --apply
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "08_working_scratch" / "pipeline_scripts"))

from pilot_to_phase3b import (  # noqa: E402
    group_footnote_lines,
    is_gathering_mark,
    is_signature_line,
    marker_order_anomaly,
)

# annotation_ui opens "annotation_ui.log" relative to the CWD at import time;
# import it from a scratch directory so no tracked log file is touched.
_cwd = os.getcwd()
os.chdir(tempfile.gettempdir())
try:
    sys.path.insert(0, str(HERE))
    import annotation_ui as ui  # noqa: E402
finally:
    os.chdir(_cwd)

REVIEWER = "auto:merge_footnote_continuations"
EDITION = "1847_elrington_todd"
_INLINE_RE = re.compile(r"\^[A-Za-z0-9*†‡§]")


def _marg(payload: dict) -> list[dict]:
    return sorted(payload.get("regions", {}).get("marginalia", []) or [],
                  key=lambda m: m.get("seq", 0))


def _src_map(payload: dict) -> dict:
    m: dict = {}
    for fn in payload.get("footnotes", []):
        srcs = fn.get("source_marginalia_line_ids") or []
        for i, sid in enumerate(srcs):
            if sid not in m or i == 0:
                m[sid] = fn
    return m


def _is_orphan(fn: dict, marg_by_id: dict) -> bool:
    srcs = fn.get("source_marginalia_line_ids") or []
    return (
        not (fn.get("marker_id") or "").strip()
        and not (fn.get("body_line_id") or "")
        and fn.get("review_status") != "locked"
        and bool(srcs)
        and all(not (marg_by_id.get(s, {}).get("marker_id") or "").strip() for s in srcs)
    )


def _append(target: dict, orphan: dict) -> None:
    for field in ("text_gold", "text_ocr_original"):
        a, b = target.get(field) or "", orphan.get(field) or ""
        target[field] = f"{a}\n{b}" if a else b
    target.setdefault("source_marginalia_line_ids", []).extend(
        s for s in orphan.get("source_marginalia_line_ids", [])
        if s not in target["source_marginalia_line_ids"]
    )


def renumber(payload: dict) -> None:
    """Mirror annotation_ui.js renumberFootnotes (anchored by body position, then orphans)."""
    body = payload["regions"].get("body", [])
    idx = {l["line_id"]: i for i, l in enumerate(body)}
    offsets = {m["footnote_id"]: m.get("char_offset")
               for l in body for m in (l.get("markers") or []) if m.get("footnote_id")}
    fns = payload.get("footnotes", [])
    order = {id(f): i for i, f in enumerate(fns)}
    fns.sort(key=lambda f: (0, idx[f["body_line_id"]]) if f.get("body_line_id") in idx
             else (1, order[id(f)]))
    for l in body:
        l["markers"] = []
    for i, f in enumerate(fns, start=1):
        f["marker_number"] = i
        if f.get("body_line_id") in idx:
            body[idx[f["body_line_id"]]]["markers"].append(
                {"number": i, "footnote_id": f["footnote_id"],
                 "char_offset": offsets.get(f["footnote_id"])})
    ui._stamp_seq(payload)


def _add_signature(payload: dict, text: str, report: dict) -> bool:
    cw = payload["regions"].setdefault("catchword", [])
    sig = text.strip()
    if not cw:
        cw.append({"page_id": payload["page_id"], "region": "catchword",
                   "line_id": f"{payload['page_id']}_catchword_l0001",
                   "text_gold": sig, "text_ocr_original": sig, "marker_id": "",
                   "review_status": "draft", "reviewer": "", "notes": "", "seq": 1})
        return True
    cur = (cw[0].get("text_gold") or "").strip()
    if is_signature_line(cur) or cur.startswith(sig) or sig.endswith(cur) and cur:
        if is_gathering_mark(cur) and not sig.endswith(cur):
            cw[0]["text_gold"] = f"{sig} {cur}"
            return True
        return False
    if is_gathering_mark(cur):
        cw[0]["text_gold"] = sig if sig.endswith(cur) else f"{sig} {cur}"
        return True
    report["flags"].append(f"catchword already holds {cur!r}; signature {sig!r} not placed")
    return False


def process_page(pid, cache, order, report, changed) -> None:
    payload = cache[pid]
    prow = {"page": pid, "merges": 0, "signature": 0, "cross_page": 0, "flags": []}
    if payload.get("meta", {}).get("review_status") == "locked":
        return
    if payload.get("edition") != EDITION:
        return
    marg = _marg(payload)
    by_id = {m["line_id"]: m for m in marg}
    smap = _src_map(payload)
    fns = payload.get("footnotes", [])
    deleted: set = set()

    groups = group_footnote_lines(marg)
    markers = [g["fragments"][0].get("marker_id", "") for g in groups if not g["leading"]]
    if marker_order_anomaly(markers):
        prow["flags"].append(f"markers out of order: {''.join(markers)}")
    for m in marg:
        if _INLINE_RE.search(m.get("text_gold") or ""):
            prow["flags"].append(f"inline ^x on {m['line_id']} (two notes on one OCR line?); left as is")

    leading_orphans: list[dict] = []
    for g in groups:
        frags = g["fragments"]
        if g["leading"]:
            for fr in frags:
                o = smap.get(fr["line_id"])
                if o and _is_orphan(o, by_id) and o["footnote_id"] not in deleted:
                    leading_orphans.append(o)
                elif o is None and (fr.get("text_gold") or "").strip():
                    prow["flags"].append(
                        f"leading line {fr['line_id']} has no footnote entry: "
                        f"{(fr.get('text_gold') or '')[:40]!r}")
            continue
        target = smap.get(frags[0]["line_id"])
        if target is None:
            prow["flags"].append(f"no footnote found for marked line {frags[0]['line_id']}")
            continue
        for fr in frags[1:]:
            o = smap.get(fr["line_id"])
            if o is None or o is target or o["footnote_id"] in deleted or not _is_orphan(o, by_id):
                continue
            if target.get("review_status") == "locked":
                prow["flags"].append(f"{target['footnote_id']} locked; continuation left")
                continue
            _append(target, o)
            deleted.add(o["footnote_id"])
            prow["merges"] += 1

    # signatures
    for m in marg:
        t = m.get("text_gold") or ""
        if (m.get("marker_id") or "").strip() or not is_signature_line(t):
            continue
        o = smap.get(m["line_id"])
        if o and _is_orphan(o, by_id) and o["footnote_id"] not in deleted:
            _add_signature(payload, t, prow)
            prow["signature"] += 1  # orphan removed (moved or duplicate of catchword)
            deleted.add(o["footnote_id"])

    # cross-page continuation
    if leading_orphans:
        i = order.index(pid)
        prev_pid = order[i - 1] if i > 0 else None
        prev = cache.get(prev_pid) if prev_pid else None
        tgt = None
        if prev and prev.get("edition") == EDITION and prev.get("meta", {}).get("review_status") != "locked":
            pg = [g for g in group_footnote_lines(_marg(prev)) if not g["leading"]]
            if pg:
                cand = _src_map(prev).get(pg[-1]["fragments"][0]["line_id"])
                if cand and cand.get("review_status") != "locked":
                    tgt = cand
        if tgt is not None:
            before_end = (tgt.get("text_gold") or "")[-40:]
            for o in leading_orphans:
                _append(tgt, o)
                deleted.add(o["footnote_id"])
            note = f"Continued from {pid} (auto-merged)."
            tgt["notes"] = (tgt.get("notes") + " " if tgt.get("notes") else "") + note
            changed.add(prev_pid)
            prow["cross_page"] = len(leading_orphans)
            first = leading_orphans[0].get("text_gold") or ""
            report["cross_page"].append({"from": pid, "into": prev_pid, "note": tgt["footnote_id"],
                                         "prev_ends": before_end, "continuation_starts": first[:40],
                                         "short_first_line": len(first) < 15})
        else:
            first = leading_orphans[0]
            for o in leading_orphans[1:]:
                _append(first, o)
                deleted.add(o["footnote_id"])
            first["notes"] = ("Continues the last footnote of the previous page; "
                              "previous page unavailable or locked.")
            prow["flags"].append("leading continuation kept as one unanchored note")

    if deleted:
        payload["footnotes"] = [f for f in fns if f["footnote_id"] not in deleted]
    if deleted or prow["signature"]:
        changed.add(pid)
    if prow["merges"] or prow["signature"] or prow["cross_page"] or prow["flags"]:
        report["pages"].append(prow)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--start-page", type=int, required=True)
    ap.add_argument("--end-page", type=int, required=True)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--report", type=Path,
                    default=ROOT / "08_working_scratch" / "phase3b" / "footnote_merge_report")
    args = ap.parse_args()

    paths = ui._annotation_paths()
    order = [p.stem.replace("page_", "") for p in paths]
    cache = {pid: json.loads(p.read_text(encoding="utf-8")) for pid, p in zip(order, paths)}
    originals = copy.deepcopy(cache)
    report = {"applied": args.apply, "pages": [], "cross_page": [], "flags": [], "totals": {}}
    changed: set = set()

    for pid in order:
        n = int(pid[1:])
        if args.start_page <= n <= args.end_page:
            process_page(pid, cache, order, report, changed)

    for pid in changed:
        renumber(cache[pid])
    t = {k: sum(p[k] for p in report["pages"]) for k in ("merges", "signature", "cross_page")}
    t["pages_changed"] = len(changed)
    t["pages_flagged"] = sum(1 for p in report["pages"] if p["flags"])
    report["totals"] = t

    if args.apply:
        for pid in sorted(changed):
            path = ui._annotation_path(pid)
            entries = ui._diff_payloads(originals[pid], cache[pid])
            for e in entries:
                e["reviewer"] = REVIEWER
            ui._write_payload_atomic(path, cache[pid])
            ui._append_edit_log(pid, entries)

    rp = args.report
    rp.with_suffix(".json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    md = [f"# Footnote continuation merge ({'APPLIED' if args.apply else 'dry run'})", "",
          f"Totals: {t}", "", "## Cross-page merges", ""]
    for c in report["cross_page"]:
        md.append(f"- {c['from']} -> {c['into']}/{c['note']}{' (SHORT first line)' if c['short_first_line'] else ''}: "
                  f"...{c['prev_ends']!r} + {c['continuation_starts']!r}...")
    md += ["", "## Flagged pages", ""]
    for p in report["pages"]:
        for f in p["flags"]:
            md.append(f"- {p['page']}: {f}")
    rp.with_suffix(".md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(("APPLIED " if args.apply else "DRY RUN ") + json.dumps(t))
    print(f"report: {rp.with_suffix('.md')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
