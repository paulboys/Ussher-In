"""freeze_translator_notes: flags and priority (no model calls)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline_scripts"))

import freeze_translator_notes as fz  # noqa: E402
from draft_translator_notes import sha  # noqa: E402

LA = "Arviragus dedit Glastoniae duodena."
EN = "Arviragus gave twelve hides to Glastonbury."
UNIT = {"latin": LA, "english": EN}


def rec(**kw):
    base = {"segment_id": "u", "status": "ok", "latin_anchor": "dedit Glastoniae", "anchor": "to Glastonbury",
            "note": "*Glastoniae* is dative.", "english_sha256": sha(EN)}
    base.update(kw)
    return base


def test_clean_note_is_priority_3_and_not_blocking():
    f = fz.build_flags(rec(), UNIT, None, None, None)
    assert f["hard"] == [] and f["advisory"] == [] and fz.priority(rec(), f) == 3


def test_advisory_does_not_block_but_raises_priority():
    r = rec(note="*Glastoniae* is dative, unlike *regis*.")
    f = fz.build_flags(r, UNIT, None, None, None)
    assert f["hard"] == [] and f["advisory"] == ["latin_not_in_unit:regis"] and fz.priority(r, f) == 2


def test_hard_problem_blocks():
    f = fz.build_flags(rec(anchor="nowhere"), UNIT, None, None, None)
    assert f["hard"] == ["anchor_count:0"]
    f = fz.build_flags(rec(), UNIT, None, None, None)
    assert fz.build_flags(rec(english_sha256="stale"), UNIT, None, None, None)["hard"] == ["stale_english"]


def test_waiver_is_recorded_and_only_for_the_same_note_text():
    r = rec(note="*Glastoniae* is dative, unlike *regis*.")
    w = {"decision": "approved", "waive": ["latin_not_in_unit"], "note_sha256": sha(r["note"])}
    d = {"decision": "approved"}
    f = fz.build_flags(r, UNIT, w, d, None)
    assert f["advisory"] == [] and f["waived"] == "approved"
    f2 = fz.build_flags(dict(r, note=r["note"] + " More."), UNIT, w, d, None)
    assert f2["waived"] is None and f2["advisory"]


def test_gemini_verdict_current_vs_not_rechecked():
    r = rec()
    g = {"verdict": "wrong", "reason": "x", "note_sha256": sha(r["note"])}
    f = fz.build_flags(r, UNIT, None, None, g)
    assert f["gemini"]["current"] and fz.priority(r, f) == 1
    old = dict(g, note_sha256="older text")
    f = fz.build_flags(r, UNIT, None, None, old)
    assert f["gemini"]["verdict"] == "not_rechecked" and f["gemini"]["superseded_verdict"] == "wrong"
    assert fz.priority(r, f) == 1                       # redrafted and not re-checked: look first
    ok = dict(g, verdict="accurate")
    assert fz.priority(r, fz.build_flags(r, UNIT, None, None, ok)) == 3


def test_hand_note_flagged_as_hand_priority_2():
    r = rec(source="hand")
    f = fz.build_flags(r, UNIT, None, None, None)
    assert f["review"] == "hand" and fz.priority(r, f) == 2
