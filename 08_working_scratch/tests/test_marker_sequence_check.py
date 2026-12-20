"""Tests for marker_sequence_check.py (footnote-letter gaps/duplicates)."""
import sys
from pathlib import Path

_PIPE = Path(__file__).resolve().parent.parent / "pipeline_scripts"
if str(_PIPE) not in sys.path:
    sys.path.insert(0, str(_PIPE))

from marker_sequence_check import check_sequence  # noqa: E402


def kinds(pages, *, with_start=False, **kw):
    """Issue tuples; START (sample data begins mid-alphabet) is ignored unless asked."""
    return [(i.kind, i.page, i.letter) for i in check_sequence(pages, **kw)
            if with_start or i.kind != "START"]


def test_clean_sequence_with_wrap_and_skipped_j_v():
    pages = [("p1", list("abcdefghik")), ("p2", list("lmnopqrstuwxyz")), ("p3", list("abc"))]
    assert kinds(pages) == []


def test_p0059_original_defect_is_flagged_as_duplicate_p():
    # p0058 ...o p ; p0059 printed label p (should be q), r, s
    pages = [("p0058", list("iklmnop")), ("p0059", list("prs"))]
    got = kinds(pages)
    assert ("DUPLICATE", "p0059", "p") in got
    assert ("GAP", "p0059", "r") in got  # q skipped


def test_emended_q_is_clean():
    assert kinds([("p0058", list("iklmnop")), ("p0059", list("qrs"))]) == []


def test_gap_reports_skipped_letters():
    issues = [i for i in check_sequence([("p1", list("tx"))]) if i.kind == "GAP"]
    assert issues and "'uw'" in issues[0].detail


def test_chapter_start_resets_sequence():
    pages = [("p1", list("opq")), ("p2", list("abc"))]
    assert kinds(pages, chapter_starts={"p2"}) == []
    assert kinds(pages)  # without the reset, q -> a is flagged


def test_unknown_letter_and_bad_start():
    assert ("UNKNOWN", "p1", "v") in kinds([("p1", list("av"))])
    assert ("START", "p1", "c") in kinds([("p1", list("c"))], with_start=True)


# --- documented printed exceptions -------------------------------------------
from marker_sequence_check import apply_exceptions  # noqa: E402


def test_exception_suppresses_exact_gap_only():
    issues = check_sequence([("p1", list("a")), ("p2", list("cd"))])  # skips b on p2
    gap = [i for i in issues if i.kind == "GAP"]
    ok = [{"page": "p2", "kind": "GAP", "skipped": "b"}]
    rem, allowed, stale = apply_exceptions(gap, ok)
    assert rem == [] and len(allowed) == 1 and stale == []
    # a different skipped-letter set or page is NOT suppressed
    for wrong in ({"page": "p2", "kind": "GAP", "skipped": "bc"},
                  {"page": "p9", "kind": "GAP", "skipped": "b"}):
        rem, allowed, stale = apply_exceptions(gap, [wrong])
        assert len(rem) == 1 and allowed == [] and stale == [wrong]
