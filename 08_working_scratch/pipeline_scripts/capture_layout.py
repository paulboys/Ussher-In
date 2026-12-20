"""Capture the 1847 print layout of each body line with Gemini (plan step 1).

For each page: render the scan, send the image plus the page's existing gold
body lines (with their line_ids) to Gemini, and ask it to *classify* each line's
layout. Gemini does not re-transcribe; the reply must cover exactly the same
line_ids or the page fails (one retry).

Per body line, ``layout`` = {block, para_start, centered, indent_left,
indent_right, smaller_type}; written into the annotation line with
``layout_status: "proposed"`` (lines already ``confirmed`` are never touched).
Text fields are not modified. Raw replies are kept in
``phase3b/layout_capture/<page>.json``; each call's tokens go to
``phase3b/layout_capture/layout_usage.jsonl``.

Usage:
    python capture_layout.py --pages p0050 p0042 p0046
    python capture_layout.py --range 32 68 --skip-done
    python capture_layout.py --pages p0050 --dry-run      # prompt only, no call
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

ANN_DIR = ROOT / "08_working_scratch" / "phase3b" / "annotations"
OUT_DIR = ROOT / "08_working_scratch" / "phase3b" / "layout_capture"
USAGE_LOG = OUT_DIR / "layout_usage.jsonl"

BLOCKS = ("prose", "verse", "block_quote", "heading", "argument")
INDENTS = ("none", "small", "large")
FIELDS = ("block", "para_start", "centered", "indent_left", "indent_right", "smaller_type")

PROMPT = """You are looking at one printed page of the 1847 Elrington/Todd edition of
James Ussher's "Britannicarum Ecclesiarum Antiquitates" (Latin, some Greek).

Below are the page's BODY lines (main text above the footnotes), already transcribed,
each with a line_id. Do NOT re-transcribe or correct them. For each line, classify its
LAYOUT as printed on the page image:

- block: one of
    "prose"       ordinary running text set to the full measure;
    "verse"       a line of poetry (set line by line, usually indented, ragged right);
    "block_quote" a prose extract set off from the running text (indented and/or in smaller type);
    "heading"     a chapter title, section title or similar display line;
    "argument"    a chapter summary/argument printed under a chapter heading.
- para_start: true ONLY if this line visibly begins a new paragraph with a first-line
  indent (or is the first running-text line directly after a heading/argument).
  Running text that resumes FLUSH LEFT after a verse or quotation block is NOT a
  paragraph start (para_start false). The first line of the page is para_start only
  if it is visibly indented, not if it continues a sentence from the previous page.
- centered: true if the line is centred on the measure.
- indent_left / indent_right: how far the line is set in from the normal text margins:
  "none", "small" (about 1-3 ems), or "large" (more). A paragraph's first-line indent
  counts as para_start, NOT as indent_left; use indent_left only for whole blocks.
  Within a verse block, give a line that is set further in than the block's other
  lines (e.g. an indented pentameter) "large", and the block's ordinary lines "small".
  Ragged-right verse lines that are simply short are indent_right "none" unless the
  block is visibly set in from the right margin.
- smaller_type: true if the line is printed in visibly smaller type than the running text.

Judge from the image, not from the wording. Return JSON only:
{"lines": [{"line_id": "...", "block": "...", "para_start": false, "centered": false,
            "indent_left": "none", "indent_right": "none", "smaller_type": false}, ...],
 "page_note": "one short sentence on anything unusual about this page's layout, or empty"}
The "lines" array must contain every line_id below exactly once, in the same order.

BODY LINES:
"""


TYPO_PROMPT = """You are proofreading a transcription against the printed page image (1847
Elrington/Todd edition of Ussher's "Britannicarum Ecclesiarum Antiquitates"; Latin, some Greek).

Below are the page's lines already transcribed (BODY lines and FOOTNOTES, each with an id).
Do NOT retranscribe. For EACH id report, from the image only:

- punct_diffs: differences in PUNCTUATION between print and transcription: a quotation mark,
  bracket, parenthesis, dash, full stop, comma, colon, semicolon or question mark that is
  printed but missing from the text, or in the text but not printed. Give
  {"print": "<the printed words around it, 3-6 words>", "issue": "missing|extra|different",
  "char": "<the mark>"}. Ignore line-end hyphens, long s / ligature and spelling differences,
  and spacing. Report nothing when the punctuation agrees.
- italic_spans: substrings of the transcription printed in ITALIC (copy exactly as transcribed).
- smallcaps_spans: substrings printed in SMALL CAPITALS (copy exactly as transcribed).

Return JSON only: {"lines": [{"id": "...", "punct_diffs": [], "italic_spans": [],
"smallcaps_spans": []}, ...], "page_note": "one short sentence or empty"}. The "lines" array
must contain every id below exactly once, in order.

LINES:
"""


def typo_items(ann: dict) -> list[dict]:
    items = [{"id": l["line_id"], "kind": "body", "text": l.get("text_gold", "")}
             for l in body_lines(ann)]
    items += [{"id": f.get("footnote_id"), "kind": "footnote", "text": f.get("text_gold", "")}
              for f in ann.get("footnotes", []) if f.get("footnote_id")]
    return items


def parse_typo_reply(text: str, expected_ids: list[str]) -> tuple[dict[str, dict], str]:
    t = text.strip()
    if t.startswith("```"):
        t = t.strip("`").removeprefix("json").strip()
    data = json.loads(t)
    got = data.get("lines")
    if not isinstance(got, list):
        raise ValueError("reply has no 'lines' list")
    ids = [g.get("id") for g in got]
    if ids != expected_ids:
        raise ValueError(f"id mismatch: missing={sorted(set(expected_ids) - set(ids))[:5]} "
                         f"extra={sorted(set(ids) - set(expected_ids))[:5]}")
    out = {}
    for g in got:
        for k in ("punct_diffs", "italic_spans", "smallcaps_spans"):
            if not isinstance(g.get(k, []), list):
                raise ValueError(f"{g['id']}: {k} not a list")
        out[g["id"]] = {k: g.get(k, []) for k in ("punct_diffs", "italic_spans", "smallcaps_spans")}
    return out, str(data.get("page_note", ""))


def load_annotation(page_id: str) -> dict:
    return json.loads((ANN_DIR / f"page_{page_id}.json").read_text(encoding="utf-8"))


def body_lines(ann: dict) -> list[dict]:
    return [l for l in ann.get("regions", {}).get("body", []) if l.get("line_id")]


def build_prompt(lines: list[dict]) -> str:
    rows = [json.dumps({"line_id": l["line_id"], "text": l.get("text_gold", "")},
                       ensure_ascii=False) for l in lines]
    return PROMPT + "\n".join(rows) + "\n"


def render_page_png(pdf_path: Path, page_num: int, dpi: int) -> bytes:
    from pdf2image import convert_from_path
    img = convert_from_path(str(pdf_path), first_page=page_num, last_page=page_num, dpi=dpi)[0]
    buf = io.BytesIO()
    img.convert("L").save(buf, format="PNG")
    return buf.getvalue()


def gemini_call(provider, prompt: str, png: bytes, thinking_budget: int) -> tuple[str, dict]:
    """Same REST call as ocr_adapters._default_gemini_request, but keeps usageMetadata."""
    url = (f"{provider.base_url.rstrip('/')}/v1beta/models/{provider.model}:generateContent"
           f"?key={provider.api_key}")
    body = {
        "contents": [{"role": "user", "parts": [
            {"text": prompt},
            {"inline_data": {"mime_type": "image/png", "data": base64.b64encode(png).decode("ascii")}},
        ]}],
        "generationConfig": {"response_mime_type": "application/json",
                             "thinkingConfig": {"thinkingBudget": thinking_budget}},
    }
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
                                 headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=provider.timeout_seconds) as resp:
        parsed = json.loads(resp.read().decode("utf-8"))
    parts = (parsed.get("candidates") or [{}])[0].get("content", {}).get("parts", [])
    text = next((p["text"] for p in parts if "text" in p), "")
    return text, parsed.get("usageMetadata", {})


def parse_reply(text: str, expected_ids: list[str]) -> tuple[dict[str, dict], str]:
    """Validate the reply; return ({line_id: layout}, page_note). Raises ValueError."""
    t = text.strip()
    if t.startswith("```"):
        t = t.strip("`").removeprefix("json").strip()
    data = json.loads(t)
    got = data.get("lines")
    if not isinstance(got, list):
        raise ValueError("reply has no 'lines' list")
    ids = [g.get("line_id") for g in got]
    if ids != expected_ids:
        missing = sorted(set(expected_ids) - set(ids))
        extra = sorted(set(ids) - set(expected_ids))
        raise ValueError(f"line_id mismatch: missing={missing[:5]} extra={extra[:5]} "
                         f"order_ok={sorted(ids) == sorted(expected_ids)}")
    out = {}
    for g in got:
        lay = {
            "block": g.get("block"),
            "para_start": g.get("para_start"),
            "centered": g.get("centered"),
            "indent_left": g.get("indent_left"),
            "indent_right": g.get("indent_right"),
            "smaller_type": g.get("smaller_type"),
        }
        if lay["block"] not in BLOCKS:
            raise ValueError(f"{g['line_id']}: bad block {lay['block']!r}")
        for k in ("indent_left", "indent_right"):
            if lay[k] not in INDENTS:
                raise ValueError(f"{g['line_id']}: bad {k} {lay[k]!r}")
        for k in ("para_start", "centered", "smaller_type"):
            if not isinstance(lay[k], bool):
                raise ValueError(f"{g['line_id']}: {k} not a bool")
        out[g["line_id"]] = lay
    return out, str(data.get("page_note", ""))


def apply_to_annotation(page_id: str, layouts: dict[str, dict], model: str) -> tuple[int, int]:
    """Write proposed layouts into the annotation file. Returns (written, kept_confirmed)."""
    path = ANN_DIR / f"page_{page_id}.json"
    ann = json.loads(path.read_text(encoding="utf-8"))
    written = kept = 0
    for line in body_lines(ann):
        lay = layouts.get(line["line_id"])
        if lay is None:
            continue
        if line.get("layout_status") == "confirmed":
            kept += 1
            continue
        line["layout"] = lay
        line["layout_status"] = "proposed"
        written += 1
    ann.setdefault("meta", {})["layout_capture"] = {
        "model": model, "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    path.write_text(json.dumps(ann, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return written, kept


def summarise(layouts: dict[str, dict]) -> str:
    rows = []
    for lid, l in layouts.items():
        flags = [l["block"]] if l["block"] != "prose" else []
        flags += [k for k in ("para_start", "centered", "smaller_type") if l[k]]
        if l["indent_left"] != "none":
            flags.append(f"L:{l['indent_left']}")
        if l["indent_right"] != "none":
            flags.append(f"R:{l['indent_right']}")
        if flags:
            rows.append(f"    {lid[-5:]}  {' '.join(flags)}")
    return "\n".join(rows) or "    (all lines plain prose, no paragraph starts)"


def run_typography(pages, args, provider) -> int:
    tdir = OUT_DIR / "typography"
    tdir.mkdir(parents=True, exist_ok=True)
    failures = []
    for page_id in pages:
        out_path = tdir / f"{page_id}.json"
        if args.skip_done and out_path.exists():
            print(f"{page_id}: reply exists, skipped")
            continue
        ann = load_annotation(page_id)
        items = typo_items(ann)
        prompt = TYPO_PROMPT + "\n".join(json.dumps(i, ensure_ascii=False) for i in items) + "\n"
        if args.dry_run:
            print(f"--- {page_id} ({len(items)} items) ---\n{prompt[-900:]}")
            continue
        png = render_page_png(ROOT / ann["source_pdf"], int(ann["page_num"]), args.dpi)
        expected = [i["id"] for i in items]
        last_err, res = None, None
        for attempt in (1, 2):
            t0 = time.time()
            try:
                text, usage = gemini_call(provider, prompt, png, args.thinking_budget)
            except Exception as exc:
                text, usage, last_err = "", {}, f"request failed: {exc}"
            with USAGE_LOG.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({
                    "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "task": "typography", "page_id": page_id, "attempt": attempt,
                    "model": provider.model, "latency_s": round(time.time() - t0, 1),
                    "prompt_tokens": usage.get("promptTokenCount"),
                    "output_tokens": usage.get("candidatesTokenCount"),
                    "total_tokens": usage.get("totalTokenCount")}) + "\n")
            if not text:
                continue
            try:
                res = parse_typo_reply(text, expected)
                break
            except (ValueError, json.JSONDecodeError) as exc:
                last_err = f"invalid reply: {exc}"
        if res is None:
            print(f"{page_id}: FAILED ({last_err})")
            failures.append(page_id)
            continue
        lines, note = res
        out_path.write_text(json.dumps({"page_id": page_id, "model": provider.model, "page_note": note,
                                        "items": items, "result": lines}, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8")
        n_p = sum(len(v["punct_diffs"]) for v in lines.values())
        n_i = sum(len(v["italic_spans"]) for v in lines.values())
        n_s = sum(len(v["smallcaps_spans"]) for v in lines.values())
        print(f"{page_id}: ok ({len(items)} items; {n_p} punctuation diff(s), {n_i} italic span(s), "
              f"{n_s} small-caps span(s))" + (f"\n    note: {note}" if note else ""))
        for i in items:
            v = lines[i["id"]]
            for d in v["punct_diffs"]:
                print(f"    PUNCT {i['id'][-9:]}: {d}")
    return 1 if failures else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--task", choices=("layout", "typography"), default="layout",
                    help="typography: report punctuation/italic/small-caps vs the scan; "
                         "writes layout_capture/typography/<page>.json only, never the annotations")
    ap.add_argument("--pages", nargs="*", default=[])
    ap.add_argument("--range", nargs=2, type=int, metavar=("FIRST", "LAST"))
    ap.add_argument("--dpi", type=int, default=200)
    ap.add_argument("--thinking-budget", type=int, default=2048)
    ap.add_argument("--skip-done", action="store_true", help="skip pages with a saved reply")
    ap.add_argument("--dry-run", action="store_true", help="print the prompt; no API call")
    ap.add_argument("--no-apply", action="store_true", help="save replies only; do not edit annotations")
    args = ap.parse_args(argv)

    pages = list(args.pages)
    if args.range:
        pages += [f"p{n:04d}" for n in range(args.range[0], args.range[1] + 1)]
    if not pages:
        ap.error("give --pages or --range")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    provider = None
    if not args.dry_run:
        from provider_config import load_config
        provider = load_config(None).get("gemini")
        if provider.missing_fields():
            print(f"Gemini not configured: {provider.missing_fields()}", file=sys.stderr)
            return 2

    failures = []
    if args.task == "typography":
        return run_typography(pages, args, provider)
    for page_id in pages:
        out_path = OUT_DIR / f"{page_id}.json"
        if args.skip_done and out_path.exists():
            print(f"{page_id}: reply exists, skipped")
            continue
        ann = load_annotation(page_id)
        lines = body_lines(ann)
        if not lines:
            print(f"{page_id}: no body lines, skipped")
            continue
        prompt = build_prompt(lines)
        if args.dry_run:
            print(f"--- {page_id} ({len(lines)} lines) ---\n{prompt}")
            continue
        pdf = ROOT / ann["source_pdf"]
        png = render_page_png(pdf, int(ann["page_num"]), args.dpi)
        expected = [l["line_id"] for l in lines]
        last_err = None
        for attempt in (1, 2):
            t0 = time.time()
            try:
                text, usage = gemini_call(provider, prompt, png, args.thinking_budget)
            except Exception as exc:          # network / HTTP
                text, usage, last_err = "", {}, f"request failed: {exc}"
            with USAGE_LOG.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({
                    "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "page_id": page_id, "attempt": attempt, "model": provider.model,
                    "latency_s": round(time.time() - t0, 1),
                    "prompt_tokens": usage.get("promptTokenCount"),
                    "output_tokens": usage.get("candidatesTokenCount"),
                    "thought_tokens": usage.get("thoughtsTokenCount"),
                    "total_tokens": usage.get("totalTokenCount"),
                }) + "\n")
            if not text:
                continue
            try:
                layouts, note = parse_reply(text, expected)
                break
            except (ValueError, json.JSONDecodeError) as exc:
                last_err = f"invalid reply: {exc}"
        else:
            print(f"{page_id}: FAILED ({last_err})")
            failures.append(page_id)
            continue
        out_path.write_text(json.dumps({"page_id": page_id, "model": provider.model,
                                        "page_note": note, "layouts": layouts, "raw": text},
                                       ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        msg = ""
        if not args.no_apply:
            w, k = apply_to_annotation(page_id, layouts, provider.model)
            msg = f"; {w} lines proposed" + (f", {k} confirmed kept" if k else "")
        print(f"{page_id}: ok ({len(lines)} lines{msg})" + (f"\n    note: {note}" if note else ""))
        print(summarise(layouts))

    if failures:
        print(f"FAILED pages: {' '.join(failures)}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
