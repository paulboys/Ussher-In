"""lint_translator_notes: deterministic checks."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline_scripts"))

import lint_translator_notes as ln  # noqa: E402
from draft_translator_notes import sha  # noqa: E402

LA = "Glastoniæ bis sex hidas dedit Arviragus rex."
EN = "King Arviragus gave twelve hides to Glastonbury."


def rec(**kw):
    base = {"segment_id": "x", "status": "ok", "anchor": "to Glastonbury", "latin_anchor": "Glastoniæ bis sex",
            "note": "*Glastoniæ* is a dative after *dedit*.", "english_sha256": sha(EN)}
    base.update(kw)
    return base


def test_clean_note_passes_and_null_is_skipped():
    assert ln.lint_record(rec(), LA, EN) == []
    assert ln.lint_record({"status": "null"}, LA, EN) == []


def test_normalisation_lets_ae_u_v_i_j_match():
    assert ln.lint_record(rec(note="*Glastoniae* and *dedit*; cf. *Arvirago*."), LA, EN)[0].startswith("latin_not")
    assert ln.lint_record(rec(note="*Glastoniae* is dative."), LA, EN) == []
    assert ln.lint_record(rec(note="*hidas* is accusative; *rex* is nominative."), LA, EN) == []


def test_invented_latin_is_flagged():
    probs = ln.lint_record(rec(note="*Glastoniæ* is dative, unlike *regis*."), LA, EN)
    assert "latin_not_in_unit:regis" in probs


def test_banned_terms_and_labels():
    for bad in ("Another translator read it as a genitive.", "The Baker rendering differs.",
                "Candidate C reads it differently.", "A's genitive is wrong.", "Judges disagreed.",
                "C and D reverse the clause."):
        assert any(p.startswith("banned_term") for p in ln.lint_record(rec(note=bad), LA, EN)), bad
    assert ln.lint_record(rec(note="A dative of the recipient, not a genitive."), LA, EN) == []


def test_length_and_sentence_limits():
    assert any(p.startswith("too_many") for p in ln.lint_record(
        rec(note="One thing. Two things. Three things."), LA, EN))
    assert any(p.startswith("too_long") for p in ln.lint_record(rec(note=" ".join(["word"] * 80) + "."), LA, EN))
    assert ln.lint_record(rec(note="It is dative, i.e. recipient. Hence 'to'."), LA, EN) == []


def test_anchor_and_stale_checks():
    assert "anchor_count:0" in ln.lint_record(rec(anchor="nowhere"), LA, EN)
    assert "stale_english" in ln.lint_record(rec(), LA, EN + " Edited.")
    assert "status:anchor_not_found" in ln.lint_record(rec(status="anchor_not_found"), LA, EN)


def test_latin_anchor_checks():
    assert "latin_anchor_missing" in ln.lint_record(rec(latin_anchor=""), LA, EN)
    assert "latin_anchor_count:0" in ln.lint_record(rec(latin_anchor="Glastoniae bis"), LA, EN)  # not verbatim
    assert f"latin_anchor_count:{LA.count(chr(97))}" in ln.lint_record(rec(latin_anchor="a"), LA, EN)
    assert "status:latin_anchor_not_found" in ln.lint_record(rec(status="latin_anchor_not_found"), LA, EN)


def test_waiver_applies_only_to_the_approved_note_text():
    r = rec(note="*Glastoniae* is dative, unlike *regis*.")
    probs = ln.lint_record(r, LA, EN)
    assert "latin_not_in_unit:regis" in probs
    w = {"decision": "approved", "waive": ["latin_not_in_unit"], "note_sha256": sha(r["note"])}
    assert ln.apply_waiver(probs, r, w) == []
    assert ln.apply_waiver(probs, r, None) == probs
    edited = dict(r, note=r["note"] + " More.")
    assert ln.apply_waiver(ln.lint_record(edited, LA, EN), edited, w) != []   # note changed: waiver void
    other = {**w, "waive": ["anchor_count"]}
    assert "latin_not_in_unit:regis" in ln.apply_waiver(probs, r, other)       # only named codes waived


def test_load_waivers_ignores_closed_and_unhashed(tmp_path):
    import json
    p = tmp_path / "rv.jsonl"
    p.write_text("".join(json.dumps(x) + "\n" for x in [
        {"segment_id": "a", "decision": "closed_null"},
        {"segment_id": "b", "decision": "approved", "waive": ["x"]},
        {"segment_id": "c", "decision": "approved", "waive": ["x"], "note_sha256": "h"}]), encoding="utf-8")
    assert list(ln.load_waivers(p)) == ["c"] and ln.load_waivers(tmp_path / "none.jsonl") == {}


def test_split_problems_hard_vs_advisory():
    hard, soft = ln.split_problems(["latin_not_in_unit:ipse", "too_many_sentences:3", "too_long:80 words",
                                    "anchor_count:0", "banned_term:Baker", "stale_english",
                                    "latin_anchor_count:0", "status:anchor_not_found"])
    assert soft == ["latin_not_in_unit:ipse", "too_many_sentences:3", "too_long:80 words"]
    assert hard == ["anchor_count:0", "banned_term:Baker", "stale_english", "latin_anchor_count:0",
                    "status:anchor_not_found"]


def test_main_exit_status_ignores_advisories_only(tmp_path):
    import json
    seg, notes = tmp_path / "s.jsonl", tmp_path / "n.jsonl"
    seg.write_text(json.dumps({"segment_id": "u1", "latin_text": LA, "translation_history": [{"english": EN}]}) + "\n",
                   encoding="utf-8")
    notes.write_text(json.dumps(rec(note="*Glastoniae* is dative, unlike *regis*.", segment_id="u1")) + "\n",
                     encoding="utf-8")
    assert ln.main(["--notes", str(notes), "--segments", str(seg)]) == 0      # advisory only
    notes.write_text(json.dumps(rec(note="The Baker rendering differs.", segment_id="u1")) + "\n", encoding="utf-8")
    assert ln.main(["--notes", str(notes), "--segments", str(seg)]) == 1      # hard gate still blocks
