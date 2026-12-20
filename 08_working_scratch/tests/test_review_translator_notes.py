"""review_translator_notes: no model calls (fake adapter)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline_scripts"))

import review_translator_notes as rv  # noqa: E402
import lint_translator_notes as ln  # noqa: E402
from draft_translator_notes import sha  # noqa: E402

LA = "Arviragus dedit Glastoniæ duodena."
EN = "Arviragus gave twelve hides to Glastonbury."


class Seq:
    last_usage = {"total_cost_usd": 0.1}

    def __init__(self, payloads):
        self.payloads, self.n = payloads, 0

    def complete_text(self, prompt):
        p = self.payloads[min(self.n, len(self.payloads) - 1)]
        self.n += 1
        return json.dumps(p)


def unit():
    return {"segment_id": "seg_p0050_s0006", "latin": LA, "english": EN,
            "record": {"decision": "dative", "issue_rulings": [], "model_called": True}}


def rec(note="*Glastoniæ* is dative, not genitive *Glastonia*."):
    return {"segment_id": "seg_p0050_s0006", "status": "ok", "latin_anchor": "dedit Glastoniæ",
            "anchor": "to Glastonbury", "note": note, "english_sha256": sha(EN)}


FLAGGED = ["latin_not_in_unit:glastonia"]
APPROVE = {"verdict": "approve", "reason": "deliberate contrast"}
GOOD_UPDATE = {"verdict": "update", "latin_anchor": "dedit Glastoniæ", "anchor": "to Glastonbury",
               "note": "*Glastoniæ* is a dative of the recipient after *dedit*.", "reason": "dropped the unattested form"}


def test_waivable_classification():
    assert rv.is_waivable(["latin_not_in_unit:ipse", "latin_not_in_unit:anno"])
    assert not rv.is_waivable([]) and not rv.is_waivable(["latin_not_in_unit:x", "banned_term:model"])


def test_prompt_carries_everything_the_reviewer_needs():
    p = rv.build_review_prompt(unit(), rec(), FLAGGED)
    for s in (LA, EN, "dedit Glastoniæ", "to Glastonbury", "latin_not_in_unit:glastonia", "Decision: dative"):
        assert s in p


def test_approve_allowed_only_for_waivable_problems():
    r = rv.review_unit(Seq([APPROVE]), unit(), rec(), FLAGGED, None)
    assert r["outcome"] == "approved" and r["attempts"] == 1
    a = Seq([APPROVE])   # non-waivable problem: an approve is refused, 3 calls, unresolved
    r = rv.review_unit(a, unit(), rec(), ["latin_not_in_unit:x", "too_long:80 words"], None)
    assert r["outcome"] == "unresolved" and a.n == 3 and "approve_not_allowed" in r["reason"]


def test_update_must_pass_lint_on_its_own():
    r = rv.review_unit(Seq([GOOD_UPDATE]), unit(), rec(), FLAGGED, None)
    assert r["outcome"] == "updated" and r["record"]["note"].startswith("*Glastoniæ* is a dative")
    assert ln.lint_record(r["record"], LA, EN) == []
    bad = dict(GOOD_UPDATE, note="*Glastoniæ* and *regis*.")             # new note still cites a non-Latin word
    r = rv.review_unit(Seq([bad, GOOD_UPDATE]), unit(), rec(), FLAGGED, None)
    assert r["outcome"] == "updated" and r["attempts"] == 2
    bad_anchor = dict(GOOD_UPDATE, latin_anchor="not in the latin")
    a = Seq([bad_anchor])
    r = rv.review_unit(a, unit(), rec(), FLAGGED, None, max_attempts=3)
    assert r["outcome"] == "unresolved" and a.n == 3 and "latin_anchor_not_found" in r["reason"]


def test_garbage_output_is_retried_then_unresolved():
    class Junk(Seq):
        def complete_text(self, prompt):
            self.n += 1
            return "not json"
    a = Junk([])
    assert rv.review_unit(a, unit(), rec(), FLAGGED, None)["outcome"] == "unresolved" and a.n == 3


def _setup(tmp_path, monkeypatch, payloads, note=None):
    seg, reco, notes = tmp_path / "s.jsonl", tmp_path / "r.jsonl", tmp_path / "n.jsonl"
    seg.write_text(json.dumps({"segment_id": "seg_p0050_s0006", "latin_text": LA,
                               "translation_history": [{"english": EN}]}) + "\n", encoding="utf-8")
    reco.write_text(json.dumps({"segment_id": "seg_p0050_s0006", "model_called": True,
                                "decision": "dative", "issue_rulings": []}) + "\n", encoding="utf-8")
    ok = {**rec(), "status": "ok"}
    if note:
        ok["note"] = note
    clean = {**rec("A clean note."), "segment_id": "seg_p0050_s0007"}
    seg.write_text(seg.read_text(encoding="utf-8") + json.dumps(
        {"segment_id": "seg_p0050_s0007", "latin_text": LA, "translation_history": [{"english": EN}]}) + "\n",
        encoding="utf-8")
    reco.write_text(reco.read_text(encoding="utf-8") + json.dumps(
        {"segment_id": "seg_p0050_s0007", "model_called": True, "decision": "d"}) + "\n", encoding="utf-8")
    notes.write_text(json.dumps(ok) + "\n" + json.dumps(clean) + "\n" +
                     json.dumps({"segment_id": "seg_p0050_s0008", "status": "null"}) + "\n", encoding="utf-8")
    a = Seq(payloads)
    monkeypatch.setattr(rv, "_build_adapter", lambda p, m: (a, m))
    argv = ["--model", "m", "--notes", str(notes), "--segments", str(seg), "--reconciled", str(reco)]
    return a, notes, argv


def test_main_approve_then_lint_passes_and_rerun_skips(tmp_path, monkeypatch):
    a, notes, argv = _setup(tmp_path, monkeypatch, [APPROVE])
    assert rv.main(argv) == 0
    assert a.n == 1                                             # only the flagged note; clean + null skipped
    d = [json.loads(l) for l in (tmp_path / "translator_notes_review.jsonl").read_text(encoding="utf-8").splitlines()]
    assert d[0]["decision"] == "approved" and d[0]["waive"] == ["latin_not_in_unit"]
    assert d[0]["note_sha256"] == sha(d[0]["note_approved"]) and d[0]["decided_by"].startswith("m ")
    out = [json.loads(l) for l in (tmp_path / "n_reviewed.jsonl").read_text(encoding="utf-8").splitlines()]
    assert out[0]["reviewed"] == "approved" and len(out) == 3
    assert ln.main(["--notes", str(notes), "--segments", str(tmp_path / "s.jsonl")]) == 0   # lint honours it
    assert rv.main(argv) == 0 and a.n == 1                     # nothing flagged any more: no new call


def test_main_update_replaces_note_and_keeps_original(tmp_path, monkeypatch):
    a, notes, argv = _setup(tmp_path, monkeypatch, [GOOD_UPDATE])
    assert rv.main(argv) == 0
    out = [json.loads(l) for l in (tmp_path / "n_reviewed.jsonl").read_text(encoding="utf-8").splitlines()]
    assert out[0]["reviewed"] == "updated" and out[0]["note"] == GOOD_UPDATE["note"]
    assert out[0]["original_note"].startswith("*Glastoniæ* is dative, not genitive")
    assert ln.main(["--notes", str(tmp_path / "n_reviewed.jsonl"), "--segments", str(tmp_path / "s.jsonl")]) == 0
    assert rv.main(argv) == 0 and a.n == 1                     # already decided for this exact source note
    out2 = [json.loads(l) for l in (tmp_path / "n_reviewed.jsonl").read_text(encoding="utf-8").splitlines()]
    assert out2[0]["note"] == GOOD_UPDATE["note"]              # a rerun keeps the earlier update


def test_main_unresolved_exits_1_and_approves_nothing(tmp_path, monkeypatch):
    a, notes, argv = _setup(tmp_path, monkeypatch, [{"verdict": "update", "note": "x"}])
    assert rv.main(argv) == 1
    d = [json.loads(l) for l in (tmp_path / "translator_notes_review.jsonl").read_text(encoding="utf-8").splitlines()]
    assert d[0]["decision"] == "unresolved" and "waive" not in d[0]
    assert ln.main(["--notes", str(notes), "--segments", str(tmp_path / "s.jsonl")]) == 0   # advisory only now


def test_requires_model():
    import pytest
    with pytest.raises(SystemExit):
        rv.main(["--notes", "x.jsonl"])
