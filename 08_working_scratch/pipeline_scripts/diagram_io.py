"""Brace-diagram support: load, flatten, and render hand-authored diagram trees.

A diagram (e.g. the Jutia/Saxonia/Anglia table, Antiquitates pp. 449-451 =
p0472-p0474) cannot be carried in linear body text. The verbatim printed lines
stay in ``regions.body``; the structure lives in
``phase3b/diagrams/diagram_<first>-<last>.json`` (see ANNOTATION_GUIDELINE.md).

Node: ``{node_id, text, line_ids, children?, note?}``. Document:
``{diagram_id, pages, root, ...}``.

This module is pure (no network, no LLM): loading, line-id bookkeeping,
the translation-prompt outline, and Markdown / HTML / LaTeX renderers that
take an ``english`` map ``{node_id: str}`` (or ``None`` for the Latin tree).
"""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Callable, Iterator

_HERE = Path(__file__).resolve().parent
DIAGRAMS_DIR = _HERE.parent / "phase3b" / "diagrams"


def load_diagrams(diagrams_dir: Path | None = None) -> list[dict]:
    d = Path(diagrams_dir) if diagrams_dir else DIAGRAMS_DIR
    if not d.is_dir():
        return []
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(d.glob("diagram_*.json"))]


def iter_nodes(node: dict, depth: int = 0) -> Iterator[tuple[dict, int]]:
    yield node, depth
    for ch in node.get("children", []):
        yield from iter_nodes(ch, depth + 1)


def node_ids(diagram: dict) -> list[str]:
    return [n["node_id"] for n, _ in iter_nodes(diagram["root"])]


def diagram_line_ids(diagrams: list[dict] | None = None) -> set[str]:
    """Every body line_id owned by some diagram."""
    out: set[str] = set()
    for dg in (load_diagrams() if diagrams is None else diagrams):
        for n, _ in iter_nodes(dg["root"]):
            out.update(n.get("line_ids", []))
    return out


def diagram_starting_on(page_id: str, diagrams: list[dict] | None = None) -> list[dict]:
    return [d for d in (load_diagrams() if diagrams is None else diagrams)
            if d.get("pages") and d["pages"][0] == page_id]


def validate(diagram: dict) -> list[str]:
    """Structural problems: duplicate node ids, nodes with no text."""
    problems: list[str] = []
    seen: set[str] = set()
    for n, _ in iter_nodes(diagram["root"]):
        if n["node_id"] in seen:
            problems.append(f"duplicate node_id {n['node_id']}")
        seen.add(n["node_id"])
        if not n.get("text", "").strip():
            problems.append(f"{n['node_id']}: empty text")
    return problems


# --------------------------------------------------------------------------
# Translation prompt support
# --------------------------------------------------------------------------

def outline(diagram: dict, *, english: dict[str, str] | None = None) -> str:
    """Indented outline with node ids; one line per node (Latin, or English)."""
    lines: list[str] = []
    for n, depth in iter_nodes(diagram["root"]):
        txt = (english or {}).get(n["node_id"]) if english else n["text"]
        brace = " {" if n.get("children") else ""
        lines.append(f"{'  ' * depth}[{n['node_id']}] {txt or ''}{brace}")
    return "\n".join(lines)


def reading_paths(diagram: dict) -> list[list[dict]]:
    """Root-to-leaf paths: each is a complete reading of the diagram."""
    paths: list[list[dict]] = []

    def walk(n: dict, acc: list[dict]) -> None:
        acc = acc + [n]
        kids = n.get("children", [])
        if not kids:
            paths.append(acc)
        for k in kids:
            walk(k, acc)

    walk(diagram["root"], [])
    return paths


# --------------------------------------------------------------------------
# Renderers
# --------------------------------------------------------------------------

def _text_fn(english: dict[str, str] | None) -> Callable[[dict], str]:
    if english is None:
        return lambda n: n["text"]
    return lambda n: english.get(n["node_id"], "") or ""


def render_markdown(diagram: dict, english: dict[str, str] | None = None) -> str:
    """Nested list; ``{`` marks a node whose children are braced together."""
    t = _text_fn(english)
    out: list[str] = []
    for n, depth in iter_nodes(diagram["root"]):
        out.append(f"{'  ' * depth}- {t(n)}" + (" ⎨" if n.get("children") else ""))
    return "\n".join(out) + "\n"


_HTML_CSS = (
    ".dg{margin:.4em 0}.dg-row{display:flex;align-items:center;margin:.15em 0}"
    ".dg-label{flex:0 0 11em;text-align:right;padding-right:.4em}"
    ".dg-kids{border-left:2px solid #333;border-radius:.6em 0 0 .6em;padding-left:.5em;flex:1}"
    ".dg-leaf{padding:.05em 0}.dg-root{font-weight:600;margin-bottom:.3em}"
)


def _html_node(n: dict, t: Callable[[dict], str]) -> str:
    txt = html.escape(t(n))
    kids = n.get("children", [])
    if not kids:
        return f'<div class="dg-leaf">{txt}</div>'
    inner = "".join(_html_node(k, t) for k in kids)
    return (f'<div class="dg-row"><div class="dg-label">{txt}</div>'
            f'<div class="dg-kids">{inner}</div></div>')


def render_html(diagram: dict, english: dict[str, str] | None = None) -> str:
    t = _text_fn(english)
    root = diagram["root"]
    body = "".join(_html_node(k, t) for k in root.get("children", []))
    return (f'<style>{_HTML_CSS}</style><div class="dg">'
            f'<div class="dg-root">{html.escape(t(root))}</div>{body}</div>')


_TEX_SPECIAL = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
                "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\^{}"}
LABEL_FRAC = 0.15   # label column width, fraction of \linewidth
BRACE_FRAC = 0.02   # brace allowance per level


def _tex_escape(s: str) -> str:
    return "".join(_TEX_SPECIAL.get(c, c) for c in s)


def _tex_node(n: dict, depth: int, t: Callable[[dict], str]) -> str:
    kids = n.get("children", [])
    used = depth * (LABEL_FRAC + BRACE_FRAC)
    if not kids:
        w = max(0.2, 1.0 - used)
        return rf"\parbox[t]{{{w:.2f}\linewidth}}{{\raggedright\strut {_tex_escape(t(n))}\strut}}"
    rows = r"\\[5pt]".join(_tex_node(k, depth + 1, t) for k in kids)
    return (rf"\parbox[c]{{{LABEL_FRAC:.2f}\linewidth}}{{\raggedleft {_tex_escape(t(n))}}}\,"
            rf"$\left\{{\vcenter{{\hbox{{\begin{{tabular}}{{@{{}}l@{{}}}}{rows}\end{{tabular}}}}}}\right.$")


def render_latex(diagram: dict, english: dict[str, str] | None = None) -> str:
    """Brace diagram as LaTeX: root as a heading line, each top-level branch a
    braced group. Needs no packages beyond base LaTeX (tabular, parbox, math)."""
    t = _text_fn(english)
    root = diagram["root"]
    blocks = [rf"\noindent{{\footnotesize\textbf{{{_tex_escape(t(root))}}}}}\par\smallskip"]
    for k in root.get("children", []):
        blocks.append(r"\noindent{\footnotesize " + _tex_node(k, 1, t) + r"}\par\medskip")
    return "\n".join(blocks) + "\n"


# --------------------------------------------------------------------------
# Editing support (used by the annotation UI)
# --------------------------------------------------------------------------

def diagrams_for_page(page_id: str, diagrams: list[dict] | None = None) -> list[dict]:
    return [d for d in (load_diagrams() if diagrams is None else diagrams) if page_id in d.get("pages", [])]


def validate_edit(new: dict, old: dict | None = None) -> list[str]:
    """Problems with an edited diagram document (empty list = acceptable)."""
    errs: list[str] = []
    if not isinstance(new, dict) or not isinstance(new.get("root"), dict):
        return ["diagram must be an object with a 'root' node"]
    if old is not None and new.get("diagram_id") != old.get("diagram_id"):
        errs.append("diagram_id cannot change")

    def check(n: object, path: str) -> None:
        if not isinstance(n, dict):
            errs.append(f"{path}: node must be an object")
            return
        if not isinstance(n.get("node_id"), str) or not n["node_id"]:
            errs.append(f"{path}: missing node_id")
        if not isinstance(n.get("text"), str):
            errs.append(f"{path}: text must be a string")
        lids = n.get("line_ids", [])
        if not isinstance(lids, list) or not all(isinstance(x, str) for x in lids):
            errs.append(f"{path}: line_ids must be a list of strings")
        ch = n.get("children", [])
        if not isinstance(ch, list):
            errs.append(f"{path}: children must be a list")
            return
        for i, c in enumerate(ch):
            check(c, f"{path}/{i}")

    check(new["root"], "root")
    if not errs:
        errs.extend(validate(new))
    return errs


def diff_diagrams(old: dict, new: dict, *, reviewer: str, ts: str) -> list[dict]:
    """Edit-log entries between two versions of one diagram (by node_id)."""
    def flat(doc: dict) -> dict:
        out: dict[str, dict] = {}

        def walk(n: dict, parent: str | None, idx: int) -> None:
            out[n["node_id"]] = {"text": n.get("text", ""), "line_ids": n.get("line_ids", []),
                                 "note": n.get("note"), "parent": parent, "index": idx}
            for i, c in enumerate(n.get("children", [])):
                walk(c, n["node_id"], i)
        walk(doc["root"], None, 0)
        return out

    a, b = flat(old), flat(new)
    did = new.get("diagram_id")
    base = {"ts": ts, "diagram_id": did, "reviewer": reviewer}
    entries: list[dict] = []
    for nid in b:
        if nid not in a:
            entries.append({**base, "target_id": nid, "field": "_added", "before": None, "after": b[nid]})
            continue
        for f in ("text", "line_ids", "note", "parent", "index"):
            if a[nid][f] != b[nid][f]:
                entries.append({**base, "target_id": nid, "field": f, "before": a[nid][f], "after": b[nid][f]})
    for nid in a:
        if nid not in b:
            entries.append({**base, "target_id": nid, "field": "_deleted", "before": a[nid], "after": None})
    return entries
