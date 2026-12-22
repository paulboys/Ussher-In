"""Export a facing-page (Latin/Greek left, English right) LaTeX edition.

One printed 1847 page = one spread (Latin verso, English recto). Footnotes use the
PRINT's letters (taken from the data, never auto-numbered). When the English (plus its
footnotes) will not fit one right-hand page, the spread is split at a SENTENCE boundary:
the Latin for the first sentences stays left of the first English page (leaving that left
page sparse) and the rest of the Latin moves to the left page opposite the overflowed
English ("p. N, cont."). A sentence is never split across spreads.

Pipeline reuse: loaders and cross-page footnote grouping come from render_interlinear.

Fit estimation is a HEURISTIC (characters-per-line / lines-per-page, no TeX needed). It must
be calibrated against a real compile (use --compile and read the report). LaTeX parity
macros keep Latin on even pages and English on odd pages even if a page overflows, at the
cost of a blank page; the compile report counts them.

Usage
-----
    python export_latex_facing.py --part part1 \\
        --segments-name segments_sentences_xpage.jsonl \\
        --start-page 32 --end-page 45 --name antiquitates_ch1_A \\
        --edition-label "Edition A (Opus 4.8)" [--compile]
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from string import Template

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import render_interlinear as ri  # noqa: E402
from structural_validate import quote_marks  # noqa: E402
import tnotes_export as tne  # noqa: E402
import diagram_io as dio  # noqa: E402
import translate_diagrams as tdg  # noqa: E402

WORKSPACE_ROOT = _HERE.parent.parent
ANNOT_DIR = WORKSPACE_ROOT / "08_working_scratch" / "phase3b" / "annotations"
DEFAULT_OUT_ROOT = WORKSPACE_ROOT / "05_final_output" / "latex"
# One list of abbreviations for the whole Antiquitates, printed in the front matter of every build.
ABBREVIATIONS_FILE = WORKSPACE_ROOT / "04_translation_work" / "apparatus" / "abbreviations.csv"

# ---------------------------------------------------------------------------
# Text normalisation and TeX conversion
# ---------------------------------------------------------------------------

# Long s and presentation ligatures are NOT in the printed book where checked (scan p.31) and
# cost font coverage; normalise at export time, never in the locked gold annotations.
LIGATURES = {
    "\u017f": "s", "\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl",
    "\ufb03": "ffi", "\ufb04": "ffl", "\ufb05": "st", "\ufb06": "st",
}
# Unicode small-capital letters (used by the transcription for printed small caps).
SMALL_CAPS = {
    "\u1d00": "a", "\u0299": "b", "\u1d04": "c", "\u1d05": "d", "\u1d07": "e", "\ua730": "f",
    "\u0262": "g", "\u029c": "h", "\u026a": "i", "\u1d0a": "j", "\u1d0b": "k", "\u029f": "l",
    "\u1d0d": "m", "\u0274": "n", "\u1d0f": "o", "\u1d18": "p", "\ua7af": "q", "\u0280": "r",
    "\ua731": "s", "\u1d1b": "t", "\u1d1c": "u", "\u1d20": "v", "\u1d21": "w", "\u028f": "y",
    "\u1d22": "z",
}
_GREEK = "\u0370-\u03ff\u1f00-\u1fff"
GREEK_RUN = re.compile(
    rf"[{_GREEK}]+(?:[ \u00a0,.;\u0387\u00b7\u2019'\-]+[{_GREEK}]+)*"
)
SC_RUN = re.compile("[" + "".join(SMALL_CAPS) + "]+")
# Insular letters (Latin Extended-D A779-A787, e.g. insular r in "Hẏdelandeꞃ", p0056) and
# insular g (U+1D79) are not in Libertinus; its wynn (U+01BF) and Tironian et (U+204A, which
# looks like a "7" there, p0076) do not match the printed type. All are typeset from a
# fallback font (--fallback-font).
INSULAR_RUN = re.compile("[Ꝺ-ꞇ\u1d79\u01bf\u204a]+")
CARET = re.compile(r"\^([A-Za-z0-9]{1,2})")
# Print-layout tokens from apply_layout.py (layout_markup.jsonl), at print-line starts:
# paragraph, flush resume, verse line (+ = set further in), quotation, heading, argument.
LAYOUT_TOKEN = re.compile(r"⟦(¶|p|v\+?|q|h|a)⟧")

# private-use placeholders (survive TeX escaping untouched)
P_FN_O, P_FN_C = "\ue000", "\ue001"
P_SC_O, P_SC_C = "\ue002", "\ue003"
P_GR_O, P_GR_C = "\ue004", "\ue005"

TEX_ESCAPES = {
    "\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
    "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
}


def normalise_chars(text: str, log: list[str] | None = None) -> str:
    """Long-s / ligature normalisation, ano teleia after Greek. Logs each conversion."""
    out = []
    for m in re.finditer(r"\S+|\s+", text):
        tok = m.group()
        if any(c in LIGATURES for c in tok):
            new = "".join(LIGATURES.get(c, c) for c in tok)
            if log is not None:
                log.append(f"{tok} -> {new}")
            tok = new
        out.append(tok)
    text = "".join(out)
    return re.sub(rf"(?<=[{_GREEK}])\u00b7", "\u0387", text)


def smart_quotes(text: str) -> str:
    """Straight quotes -> curly (open after start/space/bracket/dash, else close)."""
    text = re.sub(r'(^|[\s(\[\u2014\u2013\u27e7])"', "\\1\u201c", text)
    text = text.replace('"', "\u201d")
    text = re.sub(r"(^|[\s(\[\u2014\u2013\u201c\u27e7])'", "\\1\u2018", text)
    return text.replace("'", "\u2019")


def insular_tex(escaped: str) -> str:
    """Wrap insular letters in already-escaped TeX so that they print from the fallback font."""
    return INSULAR_RUN.sub(lambda m: r"\insular{" + m.group() + "}", escaped)


def tex_escape(text: str) -> str:
    return "".join(TEX_ESCAPES.get(c, c) for c in text)


def to_tex(text: str, fn_resolver, *, log: list[str] | None = None,
           missing: list[str] | None = None, tn: "tne.Numberer | None" = None,
           in_fn: bool = False) -> str:
    """Convert transcribed text (with ^x carets) to TeX.

    ``fn_resolver(letter) -> str | None`` returns ready-made footnote TeX for the letter.
    """
    text = normalise_chars(text or "", log)
    text = smart_quotes(text)
    text = CARET.sub(lambda m: f"{P_FN_O}{m.group(1)}{P_FN_C}", text)
    text = SC_RUN.sub(
        lambda m: P_SC_O + "".join(SMALL_CAPS[c] for c in m.group()) + P_SC_C, text)
    text = GREEK_RUN.sub(lambda m: P_GR_O + m.group() + P_GR_C, text)
    text = tex_escape(text)
    text = insular_tex(text)
    text = text.replace(P_SC_O, r"\textsc{").replace(P_SC_C, "}")
    text = text.replace(P_GR_O, r"\gr{").replace(P_GR_C, "}")

    def fn(m: re.Match) -> str:
        if m.group(2) is not None:             # translator's note (numeral), never Ussher's letter
            if tn is None:
                return ""
            num, _note = tn.take(int(m.group(2)))      # note text is typeset at the end of the chapter
            # numeral links down to its note; an empty target just before it takes the link back up
            return rf"\hypertarget{{tnref-{num}}}{{}}\hyperlink{{tn-{num}}}{{\textsuperscript{{{num}}}}}"
        letter = m.group(1)
        body = fn_resolver(letter)
        if body is None:
            if missing is not None:
                missing.append(letter)
            out = rf"\fnx{{{letter}}}{{\emph{{[footnote missing]}}}}"
        else:
            out = rf"\fnx{{{letter}}}{{{body}}}"
        return out + (tn.drain() if tn is not None else "")

    return re.sub(f"{P_FN_O}(.*?){P_FN_C}|{tne.P_TN_O}(\\d+){tne.P_TN_C}", fn, text)


# ---------------------------------------------------------------------------
# Spread model and fit estimation
# ---------------------------------------------------------------------------


@dataclass
class Sentence:
    seg_id: str
    la_tex: str
    en_tex: str
    la_cost: float
    en_cost: float


@dataclass
class Spread:
    page_id: str
    label: str
    sentences: list[Sentence] = field(default_factory=list)
    continued: bool = False       # "p. N, cont." (overflow spread)
    cue: str = ""                 # e.g. opening lines complete previous sentence
    oversize: bool = False
    la_raw: str = ""             # pre-rendered LaTeX (brace diagrams) used instead of sentences
    en_raw: str = ""


def _plain(text: str) -> str:
    text = LAYOUT_TOKEN.sub("", text or "")
    return re.sub(r"\s+", " ", CARET.sub("", normalise_chars(text)))


def est_lines(text: str, cpl: int) -> int:
    return max(1, math.ceil(len(_plain(text)) / cpl))


def est_body(text: str, cpl: int, joined: bool = False) -> float:
    """Lines for a sentence's body.

    joined=False (no layout data): every sentence is its own paragraph, so its text
    rounds up to whole lines. joined=True (layout mode): sentences run on inside the
    print's paragraphs, so running text counts fractionally; verse lines count one line
    each (small type, they rarely wrap); paragraph ends and block edges add spacing."""
    if not joined:
        return est_lines(text, cpl)
    parts = LAYOUT_TOKEN.split(text or "")    # [lead, tok, txt, tok, txt, ...]
    prose_chars = len(_plain(parts[0]))
    lines = 0.0
    prev = None
    for tok, txt in zip(parts[1::2], parts[2::2]):
        in_verse = prev is not None and prev.startswith("v")
        if tok.startswith("v"):
            lines += 1 + (0 if in_verse else 0.6)      # skip before a verse block
        elif tok in ("h", "a"):
            lines += math.ceil(len(_plain(txt)) / cpl) + 1.0
        else:                                           # ¶ p q: running text resumes
            prose_chars += len(_plain(txt))
            lines += 0.5 + (0.6 if in_verse else 0)     # part-filled last line / skip after verse
        prev = tok
    return lines + prose_chars / cpl


def est_cost(body: str, footnotes: list[str], cpl: int, joined: bool = False) -> float:
    """Lines used by one sentence on one page: text + 0.85*footnote lines, plus 0.6 for the
    paragraph skip when each sentence is its own paragraph (not in layout mode)."""
    fn_lines = sum(math.ceil(len(_plain(f)) / (cpl * 1.15)) for f in footnotes)
    return est_body(body, cpl, joined) + 0.85 * fn_lines + (0 if joined else 0.6)


def split_sentences(sentences: list[Sentence], capacity: float) -> tuple[list[list[Sentence]], list[str]]:
    """Group sentences into spreads, closing a group when either side would overflow.
    Splits only at sentence starts. A lone over-capacity sentence stays alone (flagged)."""
    groups: list[list[Sentence]] = []
    warnings: list[str] = []
    cur: list[Sentence] = []
    la = en = 0.0
    for s in sentences:
        if cur and (la + s.la_cost > capacity or en + s.en_cost > capacity):
            groups.append(cur)
            cur, la, en = [], 0.0, 0.0
        cur.append(s)
        la += s.la_cost
        en += s.en_cost
        if len(cur) == 1 and (s.la_cost > capacity or s.en_cost > capacity):
            warnings.append(f"{s.seg_id}: single sentence exceeds estimated page capacity "
                            f"(la={s.la_cost:.0f}, en={s.en_cost:.0f}, cap={capacity:.0f})")
    if cur:
        groups.append(cur)
    return groups, warnings


# ---------------------------------------------------------------------------
# Oversize-sentence splitting at shared footnote anchors
# ---------------------------------------------------------------------------


def _pieces(text: str) -> list[str]:
    """Cut *text* just after each ^x caret and any punctuation that follows it, so that no
    part begins with a stray mark; the last piece is the tail after the final caret."""
    out, last = [], 0
    for m in CARET.finditer(text):
        end = m.end() + len(re.match(r"[;:,.!?)\]”’]*", text[m.end():]).group())
        out.append(text[last:end])
        last = end
    out.append(text[last:])
    return out


def anchor_parts(la_src: str, en_src: str, fn_la: dict, fn_en: dict, cpl: int,
                 capacity: float, joined: bool = False) -> list[tuple[str, str]] | None:
    """Split one over-long sentence into (latin, english) parts of matching content.

    The carets are the only alignment points the data has: both languages carry the same
    letters in the same order (checked). Parts are cut after a caret so the Latin and its
    English stay opposite each other. Returns None when no safe split exists (no carets,
    or the carets differ / are reordered between languages).
    """
    la_l = [m.group(1) for m in CARET.finditer(la_src)]
    en_l = [m.group(1) for m in CARET.finditer(en_src)]
    if not la_l or la_l != en_l:
        return None
    la_p, en_p = _pieces(la_src), _pieces(en_src)

    def cost(pieces, fns, lo, hi):
        txt = "".join(pieces[lo:hi])
        notes = [fns[l] for l in re.findall(r"\^([A-Za-z0-9]{1,2})", txt) if l in fns]
        return est_cost(txt, notes, cpl, joined)

    parts, lo = [], 0
    n = len(la_p)
    while lo < n:
        hi = lo + 1
        while hi < n and cost(la_p, fn_la, lo, hi + 1) <= capacity \
                and cost(en_p, fn_en, lo, hi + 1) <= capacity:
            hi += 1
        parts.append(("".join(la_p[lo:hi]), "".join(en_p[lo:hi])))
        lo = hi
    return parts if len(parts) > 1 else None


# ---------------------------------------------------------------------------
# Build spreads from the renderer's page bundles
# ---------------------------------------------------------------------------


DEFAULT_PRINTED_OFFSET = 21  # scan index - printed number: 23/23 annotated pages (46-68) agree


def printed_label(page_id: str, offset: int | None = DEFAULT_PRINTED_OFFSET,
                  derived: list[str] | None = None) -> str:
    """'p. N' from the annotation's printed_page_num, else derived as scan - offset
    (recorded in ``derived`` so the report shows which labels are inferred), else scan index."""
    n = int(re.search(r"(\d+)", page_id).group(1))
    f = ANNOT_DIR / f"page_{page_id}.json"
    printed = None
    if f.exists():
        try:
            printed = json.loads(f.read_text(encoding="utf-8")).get("printed_page_num")
        except (ValueError, OSError):
            printed = None
    if printed:
        return f"p. {printed}"
    if offset is not None and n - offset > 0:
        if derived is not None:
            derived.append(f"{page_id} -> p. {n - offset}")
        return f"p. {n - offset}"
    return f"scan p. {n}"


def carried_lines(seg: dict | None, page_id: str) -> int | None:
    """How many of *page_id*'s opening body lines belong to the carried-over sentence
    (highest l00NN of that page in its source_line_ids; lines are numbered from 1)."""
    if not seg:
        return None
    nums = [int(m.group(1)) for lid in seg.get("source_line_ids") or []
            if (m := re.fullmatch(rf"{page_id}_body_l(\d+)", lid))]
    return max(nums) if nums else None


def reader_cue(b: "ri.PageBundle", label: str, home_label: str, lines: int | None,
               adjacent: bool) -> str:
    """Reader-facing note (no internal ids) for a printed page that opens mid-sentence.
    The carried-over sentence is printed whole with its home page, so these lines of the
    1847 page do not appear on this spread. The note sits on the Latin (verso) page."""
    if not b.continued_from:
        return ""
    where = "on the preceding spread" if adjacent else "on an earlier spread"
    page = f"{label} in the 1847 edition"
    if not b.body:
        what = f"All of {page} belongs to"
    elif lines == 1:
        what = f"The first line of {page} completes"
    elif lines:
        what = f"The first {lines} lines of {page} complete"
    else:
        what = f"The opening lines of {page} complete"
    return (f"{what} a sentence that begins on {home_label}. "
            f"The whole sentence is printed with {home_label}, {where}.")


def build_spreads(bundles: list[ri.PageBundle], *, cpl: int, capacity: float,
                  report: dict, printed_offset: int | None = DEFAULT_PRINTED_OFFSET,
                  keep_whole: dict[str, str] | None = None,
                  markup: dict[str, list[dict]] | None = None,
                  quote_ok: dict[str, str] | None = None,
                  tnotes: dict[str, list[dict]] | None = None,
                  numberer: "tne.Numberer | None" = None) -> list[Spread]:
    """*keep_whole*: segment_id -> reason. Those sentences are never split at footnote
    anchors, even when the estimate says they exceed a page (a human checked the fit;
    the post-compile page check still verifies it).

    *markup*: segment_id -> layout_markup.jsonl records (apply_layout.py). When given,
    the build is in layout mode: a record is used only if its source Latin and English
    equal the sentence's current text (else reported stale), and sentences run on into
    the print's paragraphs instead of each being a paragraph."""
    keep_whole = keep_whole or {}
    quote_ok = quote_ok or {}          # segment_id -> reason a quote-count difference is legitimate
    joined = markup is not None
    markup = markup or {}
    lay_used = report.setdefault("layout_markup_used", {"confirmed": 0, "proposed": 0}) if joined else None
    spreads: list[Spread] = []
    seg_by_id = {s.get("segment_id"): s for bb in bundles for s in bb.body}
    tnotes = tnotes or {}
    numberer = numberer or tne.Numberer()
    placed: set[str] = set()           # translator notes already given a mark
    skipped_stale: set[str] = set()

    def usable(unit: dict) -> list[dict]:
        """Notes for this unit written for exactly its current printed English."""
        ok = []
        for n in tnotes.get(unit.get("segment_id", ""), []):
            if tne.is_current(n, ri._strip_carets(ri.latest_english(unit))):
                ok.append(n)
            elif f"{n['segment_id']}|{n.get('anchor')}" not in skipped_stale:
                skipped_stale.add(f"{n['segment_id']}|{n.get('anchor')}")
                report["warnings"].append(
                    f"translator note on {n['segment_id']} is stale (the English changed since it was "
                    "written); not printed until it is redrafted")
        return ok
    for idx, b in enumerate(bundles):
        fn_by_letter: dict[str, dict] = {}
        for fn in b.footnotes:
            ltr = str(fn.get("marker_id") or "")
            if not ltr:
                continue
            if ltr in fn_by_letter:
                report["warnings"].append(
                    f"{b.page_id}: duplicate footnote letter {ltr!r} "
                    f"({fn_by_letter[ltr].get('segment_id')} / {fn.get('segment_id')})")
            fn_by_letter[ltr] = fn
        used: set[str] = set()
        norm_log: list[str] = report["normalisations"]
        missing: list[str] = []

        def fn_tex(kind: str):
            def resolve(letter: str):
                fn = fn_by_letter.get(letter)
                if fn is None:
                    return None
                used.add(letter)
                src = fn.get("latin_text") if kind == "la" else ri.latest_english(fn)
                text = ri._strip_carets(src or "")
                if kind == "en" and tnotes:
                    text, _ = tne.mark_notes(text, usable(fn), placed, numberer)
                    return to_tex(text, lambda _l: None, log=norm_log, tn=numberer, in_fn=True)
                return to_tex(text, lambda _l: None, log=norm_log)
            return resolve

        sents: list[Sentence] = []
        for seg in b.body:
            la_src = seg.get("latin_text") or ""
            en_src = ri.latest_english(seg)
            recs = markup.get(seg.get("segment_id", ""), [])
            if recs:
                rec = next((r for r in reversed(recs) if r.get("latin_source") == la_src
                            and r.get("english_source") == en_src), None)
                if rec is None:
                    report["warnings"].append(
                        f"{seg.get('segment_id')}: layout markup is stale (sentence text changed "
                        "since apply_layout.py); printed without its layout")
                else:
                    la_src, en_src = rec["latin_marked"], rec["english_marked"]
                    lay_used[rec.get("layout_status", "proposed")] += 1
            letters = [m.group(1) for m in CARET.finditer(la_src)]
            fns_la = [ri._strip_carets(fn_by_letter[l].get("latin_text") or "")
                      for l in letters if l in fn_by_letter]
            fns_en = [ri._strip_carets(ri.latest_english(fn_by_letter[l]))
                      for l in letters if l in fn_by_letter]
            en_letters = [m.group(1) for m in CARET.finditer(en_src)]
            if sorted(letters) != sorted(en_letters):
                report["warnings"].append(
                    f"{seg.get('segment_id')}: Latin carets {letters} != English carets {en_letters}")
            sid = seg.get("segment_id", "")
            if sid not in quote_ok:
                lo, lc = quote_marks(seg.get("latin_text") or "")
                eo, ec = quote_marks(ri.latest_english(seg))
                if eo < lo or ec < lc:
                    report["warnings"].append(
                        f"{sid}: English has fewer double quotation marks than the Latin "
                        f"(open {eo}/{lo}, close {ec}/{lc}); restore_quotes.py, or list it under "
                        "quote_ok in the layout file if the difference is legitimate")
            la_cost = est_cost(la_src, fns_la, cpl, joined)
            en_cost = est_cost(en_src, fns_en, cpl, joined)
            pieces = [(la_src, en_src)]
            if sid in keep_whole:
                report.setdefault("kept_whole", []).append(f"{sid}: {keep_whole[sid]}")
            elif max(la_cost, en_cost) > capacity:
                fn_la = {l: ri._strip_carets(fn_by_letter[l].get("latin_text") or "")
                         for l in fn_by_letter}
                fn_en = {l: ri._strip_carets(ri.latest_english(fn_by_letter[l]))
                         for l in fn_by_letter}
                parts = anchor_parts(la_src, en_src, fn_la, fn_en, cpl, capacity, joined)
                if parts:
                    pieces = parts
                    report.setdefault("anchor_split_sentences", []).append(
                        f"{sid} -> {len(parts)} parts")
                else:
                    report["warnings"].append(
                        f"{sid}: oversize and no usable footnote anchors to split at; "
                        "needs a manual split")
            for k, (la_part, en_part) in enumerate(pieces):
                notes_la = [ri._strip_carets(fn_by_letter[m].get("latin_text") or "")
                            for m in re.findall(r"\^([A-Za-z0-9]{1,2})", la_part) if m in fn_by_letter]
                notes_en = [ri._strip_carets(ri.latest_english(fn_by_letter[m]))
                            for m in re.findall(r"\^([A-Za-z0-9]{1,2})", en_part) if m in fn_by_letter]
                en_marked = en_part
                if tnotes:
                    en_marked, body_placed = tne.mark_notes(en_part, usable(seg), placed, numberer)
                    _ = body_placed          # only a superscript numeral is added to the page
                sents.append(Sentence(
                    seg_id=sid if len(pieces) == 1 else f"{sid}#part{k + 1}",
                    la_tex=to_tex(la_part, fn_tex("la"), log=norm_log, missing=missing),
                    en_tex=to_tex(en_marked, fn_tex("en"), log=norm_log, missing=missing,
                                  tn=numberer if tnotes else None),
                    la_cost=est_cost(la_part, notes_la, cpl, joined),
                    en_cost=est_cost(en_part, notes_en, cpl, joined),
                ))
        for letter in sorted(set(fn_by_letter) - used):
            report["warnings"].append(
                f"{b.page_id}: footnote {letter!r} "
                f"({fn_by_letter[letter].get('segment_id')}) is never referenced by a caret")
        for letter in missing:
            report["warnings"].append(f"{b.page_id}: caret {letter!r} has no footnote record")

        derived = report.setdefault("derived_page_labels", [])
        label = printed_label(b.page_id, printed_offset, derived)
        cue = ""
        if b.continued_from:
            home = b.continued_from.get("from_page", "")
            cue = reader_cue(
                b, label, printed_label(home, printed_offset, []),
                carried_lines(seg_by_id.get(b.continued_from.get("sentence_id")), b.page_id),
                adjacent=idx > 0 and bundles[idx - 1].page_id == home)
        if not sents:
            spreads.append(Spread(b.page_id, label, [], cue=cue))
            continue
        groups, warns = split_sentences(sents, capacity)
        report["warnings"].extend(f"{b.page_id}: {w}" for w in warns
                                  if w.split(":", 1)[0] not in keep_whole)
        for i, g in enumerate(groups):
            spreads.append(Spread(
                page_id=b.page_id,
                label=label if i == 0 else f"{label}, cont.",
                sentences=g, continued=i > 0, cue=cue if i == 0 else "",
                oversize=len(g) == 1 and (g[0].la_cost > capacity or g[0].en_cost > capacity),
            ))
            if i > 0:
                report["split_spreads"].append(f"{b.page_id} -> part {i + 1}")
    if tnotes:
        in_range = {s.get("segment_id") for bb in bundles for s in list(bb.body) + list(bb.footnotes)}
        for sid, notes in tnotes.items():
            for n in notes:
                key = f"{sid}|{n.get('anchor')}"
                if sid in in_range and key not in placed and key not in skipped_stale:
                    report["warnings"].append(
                        f"translator note on {sid} (anchor {n.get('anchor')!r}) was not placed: anchor "
                        "not found exactly once in the text as typeset (split sentence?)")
        report["translator_notes"] = {"printed": len(numberer.printed), "numbered": numberer.printed}
    return spreads


# ---------------------------------------------------------------------------
# LaTeX document
# ---------------------------------------------------------------------------

# clickable numerals (text -> note, note -> text); hyperfootnotes off so Ussher's lettered \fnx notes,
# which set their own marks, are untouched; the links (numerals in the text, numbers in the notes
# list) are the only linked text, set in blue so they stand out
TNOTES_PREAMBLE = r"\usepackage[colorlinks=true,linkcolor=blue,hyperfootnotes=false,bookmarks=false]{hyperref}"

PREAMBLE = Template(r"""\documentclass[11pt,twoside,openany]{book}
\usepackage[paperwidth=6.14in,paperheight=9.21in,inner=0.85in,outer=0.65in,top=0.8in,bottom=0.95in]{geometry}
\usepackage{fontspec}
\usepackage{polyglossia}
\setmainlanguage{english}
\setotherlanguage{latin}
\setotherlanguage[variant=polytonic]{greek}
\setmainfont{$font}
\newfontfamily\greekfont[Script=Greek]{$greekfont}
\newfontfamily\insularfont{$fallbackfont}
\newcommand{\insular}[1]{{\insularfont #1}}
\usepackage{microtype}
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[LE]{\small\textsc{\leftmark}}
\fancyhead[RO]{\small\textsc{\rightmark}}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{0pt}
$parfmt
$tnotes
\raggedbottom
\newcommand{\gr}[1]{\textgreek{#1}}
\makeatletter
% footnote with the PRINT's own letter (never auto-numbered)
\newcommand{\fnx}[2]{{\protected@xdef\@thefnmark{#1}\@footnotemark\@footnotetext{#2}}}
% print verse: lines start 2em in, both margins indented; a line too long for the measure
% wraps with a deep 3em hang (never mistaken for a deliberately indented line); no hyphens
\newenvironment{usverse}{\let\\\@centercr\list{}{\itemsep\z@\itemindent -3em%
  \listparindent\itemindent\rightmargin 2em\leftmargin 5em\topsep 0.5\baselineskip}%
  \item\relax\small\hyphenpenalty\@M\exhyphenpenalty\@M}{\endlist}
\makeatother
% continuation note on the Latin page: small italic, then one blank line before the body text
\newcommand{\cue}[1]{{\footnotesize\emph{#1}\par}\vspace{\baselineskip}}
% parity: Latin on even (verso) pages, English on odd (recto) pages
\newcommand{\startverso}{\clearpage\ifodd\value{page}\mbox{}\thispagestyle{empty}\clearpage\fi}
\newcommand{\startrecto}{\clearpage\ifodd\value{page}\else\mbox{}\thispagestyle{empty}\clearpage\fi}
\begin{document}
\frontmatter
\pagestyle{empty}
\begin{titlepage}
\centering\vspace*{0.2\textheight}
{\Large\textsc{Britannicarum Ecclesiarum Antiquitates}\par}
\vspace{1.2em}{\large $title\par}
\vspace{1.2em}{\small $edition\par}
\end{titlepage}
$abbrev\mainmatter
\pagestyle{fancy}
""")


def render_layout(tex: str) -> str:
    """Turn one page side's run-on text with layout tokens into LaTeX blocks.

    Text before the first token continues a paragraph from the previous page (\\noindent).
    ⟦¶⟧ new indented paragraph; ⟦p⟧ running text resumes flush; ⟦v⟧/⟦v+⟧ verse lines in
    a verse environment (both margins indented; v+ set further in); ⟦q⟧ indented small
    quotation; ⟦h⟧ centred heading line; ⟦a⟧ small argument with hanging indent."""
    parts = LAYOUT_TOKEN.split(tex)
    out: list[str] = []
    mode = None
    closers = {"verse": "\n\\end{usverse}\n", "quote": "\n\\end{quote}\n",
               "head": "\\par}\\medskip\n", "arg": "\\par}\\medskip\n"}

    def close():
        nonlocal mode
        if mode:
            out.append(closers[mode])
        mode = None

    lead = parts[0].strip()
    if lead:
        out.append("\\noindent " + lead)
    for tok, txt in zip(parts[1::2], parts[2::2]):
        txt = txt.strip()
        if tok in ("v", "v+"):
            if mode == "verse":
                out.append("\\\\\n")
            else:
                close()
                out.append("\n\\begin{usverse}\n")
                mode = "verse"
            # the translation's own " / " line-break marks are redundant once lines are set
            txt = re.sub(r"\s+/(?=\s|$)", "", txt).strip()
            out.append(("\\hspace*{1.5em}" if tok == "v+" else "") + txt)
        elif tok == "h":
            if mode == "head":
                out.append("\\\\\n" + txt)
            else:
                close()
                out.append("\n\n{\\centering\\large " + txt)
                mode = "head"
        elif tok == "a":
            close()
            out.append("\n\n{\\small\\noindent\\hangindent=1.5em\\hangafter=1 " + txt)
            mode = "arg"
        elif tok == "q":
            close()
            out.append("\n\\begin{quote}\\small\n" + txt)
            mode = "quote"
        elif tok == "p":
            close()
            out.append("\n\n\\noindent " + txt)
        else:  # ¶
            close()
            out.append("\n\n" + txt)
    close()
    return "".join(out).strip()


def render_spread(sp: Spread, layout: bool = False) -> str:
    if sp.la_raw:
        la, en = sp.la_raw, sp.en_raw
    elif layout:
        la = render_layout(" ".join(s.la_tex for s in sp.sentences))
        en = render_layout(" ".join(s.en_tex for s in sp.sentences))
    else:
        la = "\n\n".join(s.la_tex for s in sp.sentences)
        en = "\n\n".join(s.en_tex for s in sp.sentences)
    head = tex_escape(sp.label)
    # no-break space after "p." so a page number never splits from its label across lines
    cue = rf"\cue{{{tex_escape(sp.cue.replace('p. ', 'p.' + chr(0xa0)))}}}" + "\n\n" if sp.cue else ""
    return (
        f"% ---- {sp.page_id} {sp.label}"
        f"{' [oversize]' if sp.oversize else ''} ----\n"
        r"\startverso" "\n"
        rf"\markboth{{Antiquitates}}{{{head}}}" "\n" + cue +
        r"\begin{otherlanguage}{latin}" "\n" + la + "\n"
        r"\end{otherlanguage}" "\n"
        r"\startrecto" "\n" + en + "\n"
    )



# ---------------------------------------------------------------------------
# Brace diagrams (hand-authored trees; see diagram_io.py / translate_diagrams.py)
# ---------------------------------------------------------------------------

DIAGRAM_ROWS_PER_SPREAD = 58.0   # est. tabular rows one diagram page holds at \small


def _branch_rows(node: dict, cpl: int = 40) -> float:
    kids = node.get("children", [])
    if not kids:
        return max(1, math.ceil(len(node["text"]) / cpl)) + 0.3
    return sum(_branch_rows(k, max(12, cpl - 6)) for k in kids)


def diagram_spreads(dg: dict, english: dict[str, str], report: dict) -> list[Spread]:
    """One or more spreads (Latin verso / English recto) for a diagram, split
    between top-level branches so each fits a page; the root heading repeats."""
    root = dg["root"]
    chunks: list[list[dict]] = [[]]
    rows = 0.0
    for br in root.get("children", []):
        r = _branch_rows(br)
        if chunks[-1] and rows + r > DIAGRAM_ROWS_PER_SPREAD:
            chunks.append([])
            rows = 0.0
        chunks[-1].append(br)
        rows += r
        if r > DIAGRAM_ROWS_PER_SPREAD:
            report["warnings"].append(f"diagram {dg['diagram_id']}: one branch (~{r:.0f} rows) may overflow a page")
    pages = f"pp. {dg['printed_pages']}" if dg.get("printed_pages") else ", ".join(dg.get("pages", []))
    out: list[Spread] = []
    for i, ch in enumerate(chunks):
        sub = {"root": {**root, "children": ch}}
        out.append(Spread(
            page_id=dg["pages"][0], label=f"{pages}, table" + (", cont." if i else ""),
            continued=bool(i), la_raw=dio.render_latex(sub), en_raw=dio.render_latex(sub, english)))
    return out


def insert_diagram_spreads(spreads: list[Spread], diagrams: list[dict], translations: dict,
                           start: int, end: int, report: dict) -> list[Spread]:
    """Insert each translated diagram's spreads after the spreads of earlier pages."""
    def num(pid: str) -> int:
        return int(re.search(r"(\d+)", pid).group(1))
    for dg in diagrams:
        first = num(dg["pages"][0])
        if not (start <= first <= end):
            continue
        eng = translations.get(dg["diagram_id"])
        if not eng or not set(dio.node_ids(dg)) <= set(eng):
            report["warnings"].append(f"diagram {dg['diagram_id']}: no complete translation; omitted "
                                      "(run translate_diagrams.py)")
            continue
        new = diagram_spreads(dg, eng, report)
        idx = sum(1 for s in spreads if num(s.page_id) <= first)
        spreads[idx:idx] = new
        report.setdefault("diagram_spreads", []).append({"diagram": dg["diagram_id"], "spreads": len(new)})
    return spreads

def notes_section(notes: list[dict]) -> str:
    """End-of-chapter list: each translator's note under its in-text number, with its English referent."""
    plain = lambda t: insular_tex(tex_escape(smart_quotes(normalise_chars(t))))  # noqa: E731
    items = "\n".join(
        rf"\item[\hfill\textbf{{\hyperlink{{tnref-{n['number']}}}{{{n['number']}.}}}}]"
        rf"\hypertarget{{tn-{n['number']}}}{{}}{{\emph{{{plain(n['anchor'] or '')}}}}} "
        rf"--- {tne.note_tex(n['note'], plain)}" for n in notes)
    return (r"\startrecto" "\n" r"\markboth{Antiquitates}{Translator's notes}" "\n"
            r"{\centering\large\textsc{Translator's Notes}\par}\vspace{0.6em}" "\n"
            r"{\small\emph{Numerals refer to these notes; letters refer to Ussher's own notes. "
            r"These notes are first drafts, prepared with the help of a language model, and have not "
            r"yet been reviewed by a specialist in Latin.}\par}\vspace{0.8em}" "\n"
            r"{\small\begin{list}{}{\labelwidth 2em\leftmargin 2.6em\labelsep 0.5em\itemsep 0.5em}" "\n"
            + items + "\n" r"\end{list}}" "\n")


def load_abbreviations(path: Path | None) -> list[dict]:
    """Rows of abbreviations.csv (abbreviation, full_title, what_it_is); [] if no file."""
    if path is None or not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return [r for r in csv.DictReader(fh) if (r.get("abbreviation") or "").strip()]


def abbreviations_section(rows: list[dict]) -> str:
    """Front-matter page: the conventions of the added references, then one line per series."""
    if not rows:
        return ""
    items = "\n".join(
        r"\item[\textbf{" + tex_escape(r["abbreviation"].strip()) + "}] "
        + r"\emph{" + tex_escape(r["full_title"].strip()) + "}. "
        + tex_escape((r.get("what_it_is") or "").strip())
        for r in rows)
    return ("\\clearpage\n\\section*{Abbreviations and conventions}\n"
            r"{\small Square brackets in Ussher's notes enclose references added in this edition. "
            r"“=” means that the same passage is found under a different number in the edition named. "
            r"“col.” is a column, “fol.” a leaf, “ed.” the editor.\par}\vspace{0.8em}" "\n"
            r"{\small\begin{list}{}{\labelwidth 3.2em\leftmargin 3.8em\labelsep 0.6em\itemsep 0.4em}" "\n"
            + items + "\n" r"\end{list}}" "\n")


def render_document(spreads: list[Spread], *, font: str, greekfont: str,
                    title: str, edition: str, fallbackfont: str = "Junicode",
                    layout: bool = False, tnotes: list[dict] | None = None,
                    abbreviations: list[dict] | None = None) -> str:
    # layout mode follows the print: indented paragraphs, no paragraph skip
    parfmt = (r"\setlength{\parindent}{1.2em}" "\n" r"\setlength{\parskip}{0pt}") if layout else \
             (r"\setlength{\parindent}{0pt}" "\n" r"\setlength{\parskip}{0.6\baselineskip}")
    pre = PREAMBLE.substitute(font=font, greekfont=greekfont, fallbackfont=fallbackfont,
                              title=tex_escape(title), edition=tex_escape(edition), parfmt=parfmt,
                              tnotes=(TNOTES_PREAMBLE if tnotes else ""),
                              abbrev=abbreviations_section(abbreviations or []))
    body = "\n".join(render_spread(s, layout) for s in spreads)
    # logical pages of the first verso and the last recto, read back by compile_pdf to
    # verify that every spread occupied exactly two pages
    body = body.replace("\\startverso\n", "\\startverso\n\\label{firstspread}\n", 1)
    section = ("\n" + notes_section(tnotes)) if tnotes else ""
    return pre + body + "\n\\label{lastspread}\n" + section + "\\clearpage\n\\end{document}\n"


# ---------------------------------------------------------------------------
# Optional compile + log report
# ---------------------------------------------------------------------------


def _find_xelatex() -> str | None:
    """xelatex on PATH, else a per-user MiKTeX install (winget's default location)."""
    exe = shutil.which("xelatex")
    if exe:
        return exe
    local = os.environ.get("LOCALAPPDATA")
    if local:
        cand = Path(local) / "Programs" / "MiKTeX" / "miktex" / "bin" / "x64" / "xelatex.exe"
        if cand.exists():
            return str(cand)
    return None


def page_check(first: int | None, last: int | None, spreads: int) -> dict:
    """Every spread must occupy exactly two pages. If TeX overflowed a page, the parity
    macros insert extra pages, so the span first..last exceeds 2 * spreads.
    *first*/*last* are logical (mainmatter) page numbers of the first verso / last recto."""
    if first is None or last is None:
        return {"page_check": "unknown"}
    span = last - first + 1
    return {"spread_pages": span, "spread_pages_expected": 2 * spreads,
            "page_check": "ok" if span == 2 * spreads else
            f"MISMATCH: spreads span {span} pages, expected {2 * spreads} "
            "(a page overflowed its spread; lower --capacity or inspect the log)"}


def compile_pdf(tex: Path, spreads: int) -> dict:
    exe = _find_xelatex()
    if not exe:
        return {"compiled": False, "reason": "xelatex not found on PATH or in the user MiKTeX folder"}
    log_text = ""
    for _ in range(2):
        r = subprocess.run([exe, "-interaction=nonstopmode", "-halt-on-error", tex.name],
                           cwd=tex.parent, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        log_text = (tex.with_suffix(".log")).read_text(encoding="utf-8", errors="replace") \
            if tex.with_suffix(".log").exists() else r.stdout
        if r.returncode != 0:
            return {"compiled": False, "reason": "xelatex failed", "tail": log_text[-1500:]}
    m = re.search(r"\((\d+) pages?\)", log_text)
    pages = int(m.group(1)) if m else None
    aux = tex.with_suffix(".aux")
    aux_text = aux.read_text(encoding="utf-8", errors="replace") if aux.exists() else ""

    def label_page(name: str) -> int | None:
        m = re.search(r"\\newlabel\{" + name + r"\}\{\{[^}]*\}\{(\d+)\}", aux_text)
        return int(m.group(1)) if m else None

    return {
        "compiled": True, "pages": pages,
        **page_check(label_page("firstspread"), label_page("lastspread"), spreads),
        "overfull_hbox": len(re.findall(r"Overfull \\hbox", log_text)),
        "missing_glyphs": sorted(set(re.findall(r"Missing character: There is no (.+?) in font", log_text))),
        "undefined_refs": len(re.findall(r"undefined", log_text)),
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--part", default="part1")
    ap.add_argument("--segments-name", default="segments_sentences_xpage.jsonl")
    ap.add_argument("--start-page", type=int, required=True)
    ap.add_argument("--end-page", type=int, required=True)
    ap.add_argument("--name", required=True, help="output basename, e.g. antiquitates_ch1_A")
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--title", default="Chapter I")
    ap.add_argument("--edition-label", default="")
    ap.add_argument("--font", default="Libertinus Serif")
    ap.add_argument("--greek-font", default="Libertinus Serif")
    ap.add_argument("--fallback-font", default="Junicode",
                    help="font for insular letters (e.g. U+A783) missing from --font")
    ap.add_argument("--cpl", type=int, default=66, help="est. characters per line (first-compile measurement)")
    ap.add_argument("--capacity", type=float, default=40.0,
                    help="est. line units per page (ch1: 40 compiles with no overflow; "
                         "the compile page check guards against overshoot)")
    ap.add_argument("--printed-offset", type=int, default=DEFAULT_PRINTED_OFFSET,
                    help="scan index minus printed page number, used only where the annotation "
                         "has no printed_page_num (default %(default)s; -1 disables)")
    ap.add_argument("--layout", type=Path, default=None,
                    help="layout overrides JSON (default <out-dir>/<name>.layout.json if present); "
                         '{"keep_whole": {"<segment_id>": "<reason>"}}')
    ap.add_argument("--layout-markup", type=Path, default=None,
                    help="print-layout sidecar from apply_layout.py (default "
                         "03_segmented_text/<part>/layout_markup.jsonl if present)")
    ap.add_argument("--no-layout-markup", action="store_true",
                    help="ignore print layout: every sentence its own paragraph (old behaviour)")
    ap.add_argument("--translator-notes", type=Path, default=None,
                    help="translator_notes_final_candidate.jsonl: numerals in the text (continuous through "
                         "the chapter; Ussher's letters untouched), note texts in a list at the chapter's end")
    ap.add_argument("--abbreviations", type=Path, default=ABBREVIATIONS_FILE,
                    help="abbreviations CSV printed in the front matter (default: the one list "
                         "for the whole Antiquitates, %(default)s)")
    ap.add_argument("--no-abbreviations", action="store_true", help="omit the abbreviations page")
    ap.add_argument("--compile", action="store_true")
    a = ap.parse_args(argv)

    ri._SEGMENTS_NAME = a.segments_name
    segs = ri.load_segments(a.part)
    bundles = [b for b in ri.group_by_page(segs, part=None)
               if ri._page_in_range(b.page_id, a.start_page, a.end_page)]
    if not bundles:
        print("no pages in range", file=sys.stderr)
        return 1
    report: dict = {"warnings": [], "split_spreads": [], "normalisations": []}
    out_dir = a.out_dir or (DEFAULT_OUT_ROOT / a.name)
    # Human layout decisions, kept with the build so every rebuild repeats them.
    layout_file = a.layout or (out_dir / f"{a.name}.layout.json")
    layout = json.loads(layout_file.read_text(encoding="utf-8")) if layout_file.exists() else {}
    keep_whole = layout.get("keep_whole", {})
    seg_ids = {s.get("segment_id") for b in bundles for s in b.body}
    for sid in sorted(set(keep_whole) - seg_ids):
        report["warnings"].append(f"layout file: keep_whole {sid!r} is not in this page range")
    if layout:
        report["layout_file"] = str(layout_file)
    markup = None
    markup_file = a.layout_markup or (ri.ARTIFACTS_DIR / a.part / "layout_markup.jsonl")
    if not a.no_layout_markup and markup_file.exists():
        markup = {}
        for line in markup_file.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                markup.setdefault(r["segment_id"], []).append(r)
        report["layout_markup_file"] = str(markup_file)
    tnotes = tne.load_notes(a.translator_notes, report) if a.translator_notes else None
    if tnotes is not None:
        report["translator_notes_file"] = str(a.translator_notes)
    spreads = build_spreads(bundles, cpl=a.cpl, capacity=a.capacity, report=report,
                            printed_offset=None if a.printed_offset < 0 else a.printed_offset,
                            keep_whole=keep_whole, markup=markup,
                            quote_ok=layout.get("quote_ok", {}), tnotes=tnotes)
    spreads = insert_diagram_spreads(spreads, dio.load_diagrams(), tdg.load_translations(a.part),
                                     a.start_page, a.end_page, report)
    out_dir.mkdir(parents=True, exist_ok=True)
    tex = out_dir / f"{a.name}.tex"
    tex.write_text(render_document(spreads, font=a.font, greekfont=a.greek_font, fallbackfont=a.fallback_font,
                                   title=a.title, edition=a.edition_label, layout=markup is not None,
                                   tnotes=(report.get("translator_notes") or {}).get("numbered"),
                                   abbreviations=(None if a.no_abbreviations
                                                  else load_abbreviations(a.abbreviations))),
                   encoding="utf-8")
    if markup is not None:
        u = report["layout_markup_used"]
        print(f"layout mode: {u['confirmed']} sentence(s) with confirmed layout, "
              f"{u['proposed']} with proposed (unreviewed) layout")
    report.update(pages=len(bundles), spreads=len(spreads),
                  source=a.segments_name, cpl=a.cpl, capacity=a.capacity)
    if a.compile:
        report["compile"] = compile_pdf(tex, len(spreads))
    (out_dir / f"{a.name}.report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(bundles)} pages -> {len(spreads)} spreads; "
          f"{len(report['split_spreads'])} overflow split(s); "
          f"{len(report['warnings'])} warning(s); "
          f"{len(report['normalisations'])} char normalisation(s)")
    for w in report["warnings"]:
        print("  WARN:", w)
    print(f"wrote {tex}")
    c = report.get("compile")
    if c:
        if not c.get("compiled"):
            print("  COMPILE FAILED:", c.get("reason"))
            return 2
        print(f"  compiled: {c['pages']} pages; page check: {c['page_check']}; "
              f"overfull hbox: {c['overfull_hbox']}; missing glyphs: {len(c['missing_glyphs'])}")
        if c["page_check"] != "ok":
            return 3
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    raise SystemExit(main())
