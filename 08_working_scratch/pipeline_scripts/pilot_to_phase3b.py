"""Convert a pilot OCR JSON record into the Phase 3b annotation file format.

The pilot output (``01_raw_ocr_output/<part>/<part>_pilot_ocr.json``) is a
flat list of pages, each with a ``lines[]`` array spanning every region
(``header``, ``body``, ``marginalia``, ``catchword``).

The Phase 3b annotator expects one file per page at
``08_working_scratch/phase3b/annotations/page_pNNNN.json`` shaped roughly
as follows::

    {
      "page_id": "p0025",
      "part": "part1",
      "source_pdf": "00_source_pdf/...pdf",
      "page_num": 25,
      "regions": {
        "header":     [...],
        "body":       [...],     # body lines carry markers[] of footnote refs
        "marginalia": [...],     # raw OCR fragments preserved for provenance
        "catchword":  [...]
      },
      "footnotes": [...],        # auto-built from coalesced marginalia
      "meta": {...}
    }

Each body line whose anchor was used carries a ``markers`` array linking
into ``footnotes[]`` by ``footnote_id``. Marginalia coalescing groups
fragments that share an anchor (or attach to adjacent body lines and
appear to be a single OCR-split note) into one logical footnote.

Legacy Phase-3a æ-research fields (``contains_ae_target``,
``contains_marker``, ``uncertain_ae``, ``marker_uncertain``,
``glyph_counts``, ``marker_link_target``) are no longer written. The
loader in ``annotation_ui.py`` tolerates them on read for older files.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Iterable

PHASE3B_REGIONS = ("header", "body", "marginalia", "catchword")
FOOTNOTE_KIND_DEFAULT = "citation"

# Sentinel: caret followed by a single marker-symbol character, used by
# the OCR prompt to flag inline superscript footnote anchors in body text
# (e.g. "Arnobius^y" -> body text "Arnobius" + marker linked to footnote 'y').
_INLINE_MARKER_RE = re.compile(r"\^([A-Za-z0-9*†‡§])")


def _extract_inline_markers(text: str) -> tuple[str, list[dict]]:
    """Strip ``^X`` sentinels from ``text`` and return (clean_text, markers).

    Each entry in ``markers`` is ``{"symbol": str, "char_offset": int}``
    where ``char_offset`` is the index in ``clean_text`` immediately
    after the character the superscript was attached to.
    """
    if not text or "^" not in text:
        return text, []

    clean_parts: list[str] = []
    markers: list[dict] = []
    pos = 0
    clean_len = 0
    for match in _INLINE_MARKER_RE.finditer(text):
        # Append text up to (but not including) the caret.
        chunk = text[pos:match.start()]
        clean_parts.append(chunk)
        clean_len += len(chunk)
        markers.append({"symbol": match.group(1), "char_offset": clean_len})
        pos = match.end()
    clean_parts.append(text[pos:])
    return "".join(clean_parts), markers

ALLOWED_EDITIONS = ("1687_second", "1847_elrington_todd")
DEFAULT_EDITION = "1687_second"
# Editions whose layout has no marginalia rail (footnotes typeset at bottom
# of page). The converter still preserves any marginalia text the OCR
# returned so a later edition switch is non-destructive, but the editor
# hides the rail for these editions.
EDITIONS_WITHOUT_MARGINALIA = frozenset({"1847_elrington_todd"})


def _line_id(page_id: str, region: str, ordinal: int) -> str:
    return f"{page_id}_{region}_l{ordinal:04d}"


def _footnote_id(page_id: str, ordinal: int) -> str:
    return f"{page_id}_fn_{ordinal:03d}"


def _convert_line(
    page_id: str,
    region: str,
    ordinal: int,
    src: dict,
) -> dict:
    text_gold = str(src.get("text_raw_ocr") or src.get("normalized_form") or "")
    marker_id = str(src.get("marker_id") or "")
    anchor = src.get("marginalia_anchor_index")

    # Strip inline-superscript sentinels from body text only. Marginalia /
    # footnote / header / catchword text is left untouched (the leading
    # marker letter on marginalia is already carried in ``marker_id``).
    pending_inline_markers: list[dict] = []
    if region == "body":
        text_gold, pending_inline_markers = _extract_inline_markers(text_gold)

    line: dict = {
        "page_id": page_id,
        "region": region,
        "line_id": _line_id(page_id, region, ordinal),
        "seq": ordinal,
        "text_gold": text_gold,
        "text_ocr_original": text_gold,  # Frozen baseline for diff/edit log.
        "marker_id": marker_id,
        "reviewer": "",
        "review_status": "draft",
        "notes": "",
        # OCR provenance (preserved for QA, ignored by core editor).
        "ocr_confidence": src.get("confidence"),
        "ocr_illegible": bool(src.get("illegible", False)),
        "ocr_marginalia_anchor_index": anchor,
    }
    if region == "body":
        line["markers"] = []  # Populated when footnotes are built.
        # Private: drained by _build_footnotes, then deleted before output.
        line["_pending_inline_markers"] = pending_inline_markers
    return line


def _starts_with_continuation(text: str) -> bool:
    """Return True if ``text`` looks like an OCR-split continuation."""
    if not text:
        return False
    first = text[0]
    if first in ("-", "—", "–"):
        return True
    # Lowercase first letter (Latin alphabet) suggests mid-word/sentence split.
    if first.isalpha() and first.islower():
        return True
    return False


def _coalesce_marginalia_groups(
    marginalia_lines: list[dict],
    body_anchor_to_lineid: dict[int, str],
) -> list[dict]:
    """Group fragmented marginalia lines into logical notes.

    Same-anchor fragments are always coalesced. Adjacent-anchor fragments are
    coalesced only when the next fragment looks like a continuation (lowercase
    or hyphenated start). The returned groups preserve document order.
    """
    groups: list[dict] = []
    current: dict | None = None

    for src in marginalia_lines:
        anchor = src.get("ocr_marginalia_anchor_index")
        body_line_id = (
            body_anchor_to_lineid.get(anchor) if isinstance(anchor, int) else None
        )
        text = str(src.get("text_gold") or "")

        if current is None:
            current = {
                "anchor": anchor,
                "body_line_id": body_line_id,
                "fragments": [src],
                "text_parts": [text] if text else [],
            }
            continue

        same_anchor = (
            isinstance(anchor, int)
            and isinstance(current["anchor"], int)
            and anchor == current["anchor"]
        )
        adjacent_anchor = (
            isinstance(anchor, int)
            and isinstance(current["anchor"], int)
            and anchor - current["anchor"] in (0, 1)
        )
        is_continuation = adjacent_anchor and _starts_with_continuation(text)

        if same_anchor or is_continuation:
            current["fragments"].append(src)
            if text:
                current["text_parts"].append(text)
        else:
            groups.append(current)
            current = {
                "anchor": anchor,
                "body_line_id": body_line_id,
                "fragments": [src],
                "text_parts": [text] if text else [],
            }

    if current is not None:
        groups.append(current)
    return groups


# ---------------------------------------------------------------------------
# Marker-keyed footnote grouping (editions printed with footnotes at the page
# foot, e.g. the 1847 reissue). Gemini returns one entry per printed line and
# only the first line of a note carries the marker, so a line with an empty
# marker_id continues the note above it.
# ---------------------------------------------------------------------------
_SIGNATURE_RE = re.compile(r"^\s*VOL\.?\s*[IVXL]+\.?(\s+[A-Z](\s?[A-Z])?\s*\d*)?\s*$")
_GATHERING_RE = re.compile(r"^\s*[A-Z](\s?[A-Za-z])?(\s*\d+)?\s*$")
_FN_LETTER_WRAP = "xyz"


def is_signature_line(text: str) -> bool:
    """True for a printer's signature such as 'VOL. V.' or 'VOL. V. H'."""
    return bool(text and _SIGNATURE_RE.match(text))


def is_gathering_mark(text: str) -> bool:
    """True for a bare gathering letter such as 'H', 'C c' or 'B 2'."""
    return bool(text and _GATHERING_RE.match(text))


def group_footnote_lines(lines: list[dict]) -> list[dict]:
    """Group converted footnote lines (printed order) into logical notes.

    A line with a non-empty ``marker_id`` starts a group; an unmarked line
    joins the group above. Unmarked lines before the first marked line form
    one group flagged ``leading`` (they finish a note from the previous page).
    Empty lines and signature lines are skipped.
    """
    groups: list[dict] = []
    current: dict | None = None
    leading: dict | None = None
    for src in lines:
        text = str(src.get("text_gold") or "")
        marker = str(src.get("marker_id") or "").strip()
        if not marker and (not text.strip() or is_signature_line(text)):
            continue
        if marker:
            current = {
                "anchor": None,
                "body_line_id": None,
                "fragments": [src],
                "text_parts": [text] if text else [],
                "leading": False,
                "note": "",
            }
            if marker == "?":
                current["note"] = "OCR could not read this footnote's marker."
            groups.append(current)
            continue
        if current is None:
            if leading is None:
                leading = {
                    "anchor": None,
                    "body_line_id": None,
                    "fragments": [],
                    "text_parts": [],
                    "leading": True,
                    "note": (
                        "Continues the last footnote of the previous page "
                        "(auto-detected); run merge_footnote_continuations.py."
                    ),
                }
                groups.append(leading)
            leading["fragments"].append(src)
            leading["text_parts"].append(text)
            continue
        current["fragments"].append(src)
        current["text_parts"].append(text)
    return groups


def marker_order_anomaly(markers: list[str]) -> bool:
    """True when single-letter markers are not ascending (z -> a wrap allowed)."""
    letters = [m for m in markers if len(m) == 1 and m.isalpha()]
    for a, b in zip(letters, letters[1:]):
        if not (ord(b) > ord(a) or (a in _FN_LETTER_WRAP and b in "abc")):
            return True
    return False


def normalise_signatures(raw_lines: list[dict]) -> list[dict]:
    """Move printer's signatures out of the footnote stream into ``catchword``.

    Gemini may return 'VOL. V.' as a footnote line and the gathering letter as
    a separate catchword. Fold them into one catchword line 'VOL. V. H'.
    Returns a new list; input dicts are not mutated.
    """
    out = [dict(x) for x in raw_lines]
    sig_i = [
        i for i, x in enumerate(out)
        if x.get("region") in ("footnote", "marginalia")
        and not str(x.get("marker_id") or "").strip()
        and is_signature_line(str(x.get("text_raw_ocr") or ""))
    ]
    if not sig_i:
        return out
    sig = out[sig_i[0]]
    sig_text = str(sig.get("text_raw_ocr") or "").strip()
    cw_i = next(
        (i for i, x in enumerate(out)
         if x.get("region") == "catchword"
         and is_gathering_mark(str(x.get("text_raw_ocr") or ""))),
        None,
    )
    if cw_i is not None:
        cw_text = str(out[cw_i].get("text_raw_ocr") or "").strip()
        if not sig_text.endswith(cw_text):
            sig_text = f"{sig_text} {cw_text}"
        out[cw_i]["text_raw_ocr"] = sig_text
        out[cw_i]["normalized_form"] = sig_text
        drop = set(sig_i)
    else:
        sig["region"] = "catchword"
        sig["text_raw_ocr"] = sig_text
        drop = set(sig_i[1:])
    return [x for i, x in enumerate(out) if i not in drop]


def _join_fragments(text_parts: list[str]) -> str:
    """Join fragment texts, repairing OCR end-of-line hyphenation."""
    if not text_parts:
        return ""
    out = text_parts[0]
    for part in text_parts[1:]:
        if not part:
            continue
        if out.endswith(("-", "—", "–")):
            out = out[:-1] + part
        else:
            out = out + " " + part
    return out


def _build_footnotes(
    page_id: str,
    body_lines: list[dict],
    marginalia_lines: list[dict],
    body_anchor_to_lineid: dict[int, str],
    *,
    group_by_marker: bool = False,
) -> list[dict]:
    """Construct footnotes[] from coalesced marginalia and attach markers[].

    With ``group_by_marker`` an unmarked line continues the note above it
    (see ``group_footnote_lines``) and lines are joined with newlines.
    """
    body_id_to_line = {line["line_id"]: line for line in body_lines}
    body_id_to_index = {line["line_id"]: idx for idx, line in enumerate(body_lines)}

    if group_by_marker:
        groups = group_footnote_lines(marginalia_lines)
        order_markers = [
            str(g["fragments"][0].get("marker_id") or "")
            for g in groups if not g.get("leading")
        ]
        if marker_order_anomaly(order_markers):
            print(
                f"[pilot_to_phase3b] {page_id}: footnote markers not in "
                f"ascending order ({''.join(order_markers)}); check column order.",
                file=sys.stderr,
            )
    else:
        groups = _coalesce_marginalia_groups(marginalia_lines, body_anchor_to_lineid)

    # Stamp each group with marker_id (first non-empty from its fragments)
    # and a slot for the matched body anchor's char_offset.
    for group in groups:
        marker_symbol = ""
        for frag in group["fragments"]:
            mid = str(frag.get("marker_id") or "").strip()
            if mid:
                marker_symbol = mid
                break
        group["marker_symbol"] = marker_symbol
        group["char_offset"] = None

    # Symbol-matching pass: bind body inline ^X sentinels to the
    # marginalia group whose marker_id matches. Each body line consumes
    # its pending markers in order; a group can claim only one anchor.
    consumed_groups: set[int] = set()
    unmatched: list[tuple[str, str]] = []  # (body_line_id, symbol)
    for body_line in body_lines:
        pending = body_line.pop("_pending_inline_markers", []) or []
        for entry in pending:
            symbol = entry.get("symbol", "")
            offset = entry.get("char_offset")
            match = None
            for group in groups:
                if id(group) in consumed_groups:
                    continue
                if group.get("marker_symbol") == symbol:
                    match = group
                    break
            if match is None:
                unmatched.append((body_line["line_id"], symbol))
                continue
            consumed_groups.add(id(match))
            match["body_line_id"] = body_line["line_id"]
            match["char_offset"] = offset

    if unmatched:
        details = ", ".join(f"{lid}:'{sym}'" for lid, sym in unmatched)
        print(
            f"[pilot_to_phase3b] {page_id}: {len(unmatched)} inline superscript "
            f"sentinel(s) had no matching marginalia marker_id: {details}",
            file=sys.stderr,
        )

    # Stable ordering: anchored notes by body-line position; orphans last in
    # the order they appeared. This drives marker_number assignment.
    orphan_index: dict[int, int] = {id(g): i for i, g in enumerate(groups)}

    def sort_key(group: dict) -> tuple[int, int]:
        body_line_id = group.get("body_line_id")
        if body_line_id and body_line_id in body_id_to_index:
            return (0, body_id_to_index[body_line_id])
        return (1, orphan_index[id(group)])

    groups_sorted = sorted(groups, key=sort_key)

    footnotes: list[dict] = []
    for ordinal, group in enumerate(groups_sorted, start=1):
        text_gold = (
            "\n".join(group["text_parts"])
            if group_by_marker
            else _join_fragments(group["text_parts"])
        )
        body_line_id = group.get("body_line_id") or ""
        fn_id = _footnote_id(page_id, ordinal)
        source_ids = [frag.get("line_id", "") for frag in group["fragments"]]

        footnotes.append(
            {
                "footnote_id": fn_id,
                "page_id": page_id,
                "marker_number": ordinal,
                "seq": ordinal,
                "marker_id": group.get("marker_symbol", ""),
                "body_line_id": body_line_id,
                "text_gold": text_gold,
                "text_ocr_original": text_gold,
                "kind": FOOTNOTE_KIND_DEFAULT,
                "source_region": "marginalia",
                "source_marginalia_line_ids": source_ids,
                "review_status": "draft",
                "notes": group.get("note", ""),
            }
        )

        if body_line_id and body_line_id in body_id_to_line:
            body_id_to_line[body_line_id].setdefault("markers", []).append(
                {
                    "number": ordinal,
                    "footnote_id": fn_id,
                    "char_offset": group.get("char_offset"),  # int or None.
                }
            )

    # Drain any pending markers on body lines that were never consumed
    # (e.g. body lines with no marginalia at all on this page).
    for body_line in body_lines:
        body_line.pop("_pending_inline_markers", None)

    return footnotes


def convert_record(
    record: dict,
    *,
    source_pdf: str | None = None,
    edition: str | None = None,
) -> dict:
    """Convert a single pilot-OCR page record into a Phase 3b payload."""
    edition_value = edition or str(record.get("edition") or "") or DEFAULT_EDITION
    if edition_value not in ALLOWED_EDITIONS:
        edition_value = DEFAULT_EDITION
    page_id = str(record.get("page_id") or f"p{int(record.get('page_num', 0)):04d}")
    part = str(record.get("part", ""))
    page_num = int(record.get("page_num", 0))

    raw_lines: list[dict] = list(record.get("lines", []))
    group_by_marker = edition_value in EDITIONS_WITHOUT_MARGINALIA
    if group_by_marker:
        raw_lines = normalise_signatures(raw_lines)

    # First pass over body lines so marginalia anchor_index → body line_id.
    body_anchor_to_lineid: dict[int, str] = {}
    body_ordinal = 0
    for src in raw_lines:
        if src.get("region") != "body":
            continue
        body_ordinal += 1
        line_id = _line_id(page_id, "body", body_ordinal)
        line_index = src.get("line_index")
        if isinstance(line_index, int):
            body_anchor_to_lineid[line_index] = line_id

    regions: dict[str, list[dict]] = {r: [] for r in PHASE3B_REGIONS}
    region_counters: dict[str, int] = {r: 0 for r in PHASE3B_REGIONS}

    for src in raw_lines:
        region = str(src.get("region", "body"))
        # Pilot OCR output may include a "footnote" region; we no longer emit
        # one (footnotes are derived from marginalia). Map any incoming
        # footnote lines into marginalia so the text isn't lost.
        if region == "footnote":
            region = "marginalia"
        if region not in regions:
            region = "body"
        region_counters[region] += 1
        regions[region].append(
            _convert_line(
                page_id,
                region,
                region_counters[region],
                src,
            )
        )

    footnotes = _build_footnotes(
        page_id,
        regions["body"],
        regions["marginalia"],
        body_anchor_to_lineid,
        group_by_marker=group_by_marker,
    )

    payload: dict = {
        "page_id": page_id,
        "part": part,
        "edition": edition_value,
        "source_pdf": source_pdf or "",
        "page_num": page_num,
        "regions": regions,
        "footnotes": footnotes,
        "meta": {
            "reviewer": "",
            "annotation_status": "ocr_seeded",
            "review_status": "draft",
            "notes": "",
            "ocr_engine": str(record.get("ocr_engine", "")),
            "ocr_provider_model": str(record.get("ocr_provider_model", "")),
            "ocr_lang": list(record.get("ocr_lang", [])),
            "ocr_confidence_avg": record.get("raw_confidence_avg"),
            "ocr_confidence_min": record.get("raw_confidence_min"),
            "ocr_page_summary": str(record.get("page_summary", "")),
        },
    }
    return payload


def write_phase3b_files(
    pilot_records: Iterable[dict],
    out_dir: Path,
    *,
    source_pdf: str | None = None,
    edition: str | None = None,
    overwrite: bool = False,
) -> list[Path]:
    """Write one ``page_pNNNN.json`` per pilot record. Returns paths written.

    Raises ``FileExistsError`` if a target file exists and ``overwrite=False``.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for record in pilot_records:
        payload = convert_record(record, source_pdf=source_pdf, edition=edition)
        target = out_dir / f"page_{payload['page_id']}.json"
        if target.exists() and not overwrite:
            raise FileExistsError(str(target))
        target.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        written.append(target)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot-json", required=True, help="Pilot OCR JSON file")
    parser.add_argument(
        "--out-dir",
        default="08_working_scratch/phase3b/annotations",
        help="Phase 3b annotations directory",
    )
    parser.add_argument("--source-pdf", default="", help="Source PDF path to embed")
    parser.add_argument(
        "--edition",
        default=DEFAULT_EDITION,
        choices=list(ALLOWED_EDITIONS),
        help="Edition key written into the payload (default: %(default)s)",
    )
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    records = json.loads(Path(args.pilot_json).read_text(encoding="utf-8"))
    if not isinstance(records, list):
        records = [records]
    written = write_phase3b_files(
        records,
        Path(args.out_dir),
        source_pdf=args.source_pdf or None,
        edition=args.edition,
        overwrite=args.overwrite,
    )
    for path in written:
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
