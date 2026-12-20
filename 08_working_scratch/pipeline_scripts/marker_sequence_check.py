"""Footnote-letter sequence check: gaps, duplicates, out-of-order letters.

The 1847 print letters footnotes continuously across pages from a 24-letter
alphabet (``a-i k-u w-z``: no ``j``, no ``v``) and wraps ``z`` -> ``a``; the
sequence restarts at ``a`` at chapter starts. The letters in our data come
from the footnote labels, so a printer's error in a *label* (e.g. p0059's
footnote printed ``p`` where the body superscript is ``q``) is invisible to
the render gate, which only compares letter sets. This check reads the
annotation pages in order and flags anything that breaks the cycle.

A flag is a *lead*, not a verdict: a gap may be a real printer's skip, a
footnote the annotation omitted, or a mis-typed label. Check the scan.

Usage
-----
    python marker_sequence_check.py --start-page 47 --end-page 67 \\
        [--chapter-starts 47] [--alphabet abcdefghiklmnopqrstuwxyz]
Exit code 1 if any issue is found.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

DEFAULT_ALPHABET = "abcdefghiklmnopqrstuwxyz"
WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
ANNOT_DIR = WORKSPACE_ROOT / "08_working_scratch" / "phase3b" / "annotations"
MAX_GAP = 12  # a forward jump larger than this is reported as BACKWARD/RESET


@dataclass
class Issue:
    kind: str   # DUPLICATE | GAP | BACKWARD | UNKNOWN | START
    page: str
    prev: str | None
    letter: str
    detail: str
    skipped: str = ""   # for GAP: the letters the print skipped

    def __str__(self) -> str:
        return f"{self.kind:9} {self.page}: {self.prev or '-'} -> {self.letter}  {self.detail}"


def check_sequence(pages: list[tuple[str, list[str]]], *, alphabet: str = DEFAULT_ALPHABET,
                   chapter_starts: set[str] | None = None) -> list[Issue]:
    """*pages* is ``[(page_id, [letters in reading order]), ...]`` in page order."""
    n = len(alphabet)
    chapter_starts = chapter_starts or set()
    issues: list[Issue] = []
    prev: str | None = None
    for page, letters in pages:
        if page in chapter_starts:
            prev = None
        for ltr in letters:
            if ltr not in alphabet:
                issues.append(Issue("UNKNOWN", page, prev, ltr,
                                    f"letter not in alphabet {alphabet!r}"))
                continue
            if prev is None:
                if ltr != alphabet[0]:
                    issues.append(Issue("START", page, None, ltr,
                                        f"sequence starts at {ltr!r}, not {alphabet[0]!r}"))
                prev = ltr
                continue
            if ltr == prev:
                issues.append(Issue("DUPLICATE", page, prev, ltr, "same letter twice in a row"))
                continue
            d = (alphabet.index(ltr) - alphabet.index(prev)) % n
            if d == 1:
                pass
            elif d <= MAX_GAP:
                skipped = "".join(alphabet[(alphabet.index(prev) + k) % n] for k in range(1, d))
                issues.append(Issue("GAP", page, prev, ltr, f"skipped {skipped!r}",
                                    skipped=skipped))
            else:
                issues.append(Issue("BACKWARD", page, prev, ltr, "goes backwards / resets"))
            prev = ltr
    return issues


EXCEPTIONS_PATH = WORKSPACE_ROOT / "07_documentation" / "printed_letter_exceptions.json"


def load_exceptions(path: Path = EXCEPTIONS_PATH) -> list[dict]:
    """Documented printer's irregularities, verified against the scan.

    Each entry: ``{"page", "kind", "skipped"?, "letter"?, "reason", "verified"}``.
    An entry suppresses only an issue matching page + kind (+ skipped letters
    for GAP, + letter for DUPLICATE/UNKNOWN/START) exactly.
    """
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8")).get("exceptions", [])


def _matches(issue: Issue, exc: dict) -> bool:
    if exc.get("page") != issue.page or exc.get("kind") != issue.kind:
        return False
    if issue.kind == "GAP":
        return exc.get("skipped") == issue.skipped
    return exc.get("letter") in (None, issue.letter)


def apply_exceptions(issues: list[Issue], exceptions: list[dict]
                     ) -> tuple[list[Issue], list[tuple[Issue, dict]], list[dict]]:
    """Return (remaining, allowed, stale_exceptions)."""
    remaining: list[Issue] = []
    allowed: list[tuple[Issue, dict]] = []
    used: set[int] = set()
    for i in issues:
        hit = next((k for k, e in enumerate(exceptions) if _matches(i, e)), None)
        if hit is None:
            remaining.append(i)
        else:
            allowed.append((i, exceptions[hit]))
            used.add(hit)
    stale = [e for k, e in enumerate(exceptions) if k not in used]
    return remaining, allowed, stale


def load_pages(start: int, end: int, annot_dir: Path = ANNOT_DIR) -> list[tuple[str, list[str]]]:
    out: list[tuple[str, list[str]]] = []
    for n in range(start, end + 1):
        f = annot_dir / f"page_p{n:04d}.json"
        if not f.exists():
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        fns = [x for x in d.get("footnotes", []) if x.get("marker_id")]
        fns.sort(key=lambda x: (x.get("seq") or x.get("marker_number") or 0))
        out.append((f"p{n:04d}", [x["marker_id"] for x in fns]))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--start-page", type=int, required=True)
    ap.add_argument("--end-page", type=int, required=True)
    ap.add_argument("--chapter-starts", type=int, nargs="*", default=[],
                    help="page numbers at which the lettering restarts at 'a'")
    ap.add_argument("--alphabet", default=DEFAULT_ALPHABET)
    ap.add_argument("--annot-dir", type=Path, default=ANNOT_DIR)
    ap.add_argument("--exceptions", type=Path, default=EXCEPTIONS_PATH,
                    help="JSON of documented printed skips (default: %(default)s)")
    ap.add_argument("--no-exceptions", action="store_true")
    a = ap.parse_args(argv)
    pages = load_pages(a.start_page, a.end_page, a.annot_dir)
    starts = {f"p{n:04d}" for n in a.chapter_starts}
    issues = check_sequence(pages, alphabet=a.alphabet, chapter_starts=starts)
    excs = [] if a.no_exceptions else load_exceptions(a.exceptions)
    in_range = {p for p, _ in pages}
    issues, allowed, stale = apply_exceptions(issues, excs)
    stale = [e for e in stale if e.get("page") in in_range]  # only judge pages we scanned
    total = sum(len(l) for _, l in pages)
    print(f"{len(pages)} page(s), {total} footnote letter(s) checked.")
    for i, e in allowed:
        print(f"ALLOWED   {i.page}: {i.kind} {i.skipped or i.letter!r} - {e.get('reason', '')}")
    for e in stale:
        print(f"STALE exception (matches nothing now): {e}")
    for i in issues:
        print(i)
    print(f"{len(issues)} issue(s), {len(allowed)} documented exception(s) applied, "
          f"{len(stale)} stale.")
    return 1 if issues else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    raise SystemExit(main())
