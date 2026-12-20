import sys, json
sys.path.insert(0, r"C:\Users\User\Documents\UssherIn\08_working_scratch\pipeline_scripts")
import draft_translator_notes as dn
from translation_adapters import SLIM_CLI_ARGS
R = dn.ROOT / "04_translation_work/ab/antiquitates_ch2/reconciled"
adapter, model = dn._build_adapter("anthropic", "claude-opus-4-8")
adapter.extra_cli_args = SLIM_CLI_ARGS
us = {u["segment_id"]: u for u in dn.load_units(dn.DEFAULT_SEGMENTS, dn.DEFAULT_RECONCILED)}

# 1) rerun nulls, one call at a time, current prompt, max 3 attempts each
with (R / "translator_notes_pilot_slim_rerun.jsonl").open("w", encoding="utf-8", newline="\n") as f:
    for sid in ["seg_p0047_fn_001", "seg_p0056_fn_001"]:
        for attempt in (1, 2, 3):
            r = dn.draft_unit(adapter, us[sid], "claude-opus-4-8")
            r.update(model=model, slim=True, attempt=attempt, prompt="current")
            f.write(json.dumps(r, ensure_ascii=False) + "\n"); f.flush()
            print(sid, "attempt", attempt, r["status"], "|", r["anchor"], "|", r["note"], flush=True)
            if r["status"] != "null":
                break

# 2) the four earlier test outputs, transcribed from the console (no usage recorded)
u = us["seg_p0056_fn_001"]
rows = [
 ("control", "fol. 249b", "The Latin *fol. 249. b.* cites folio 249, where the *b* marks the verso (the reverse side of the leaf); it is kept in this form rather than expanded to the modern \"249v\"."),
 ("control", "fol. 249b", "The Latin *fol. 249. b.* cites folio 249, the appended *b* marking its verso (reverse side of the leaf); the numeral and letter are kept exactly as printed rather than expanded to a \"v\" form."),
 ("variant", "Secretum Domini [the Lord's Secret]", "*Secretum Domini* is kept as the Latin proper name of Glastonbury's great register, which *quod ... vocatur* (\"which is called\") marks as its title, with a bracketed gloss rather than a translation; *fol. 249. b.* names folio 249 verso, the *b* being the verso side."),
 ("variant", "the Secretum Domini", "The relative *quod ... vocatur* (\"which is called\") marks *Secretum Domini* as the proper title of Glastonbury's great register, not a description of it; hence the name is kept in Latin and glossed. Likewise *Domus Dei* names the item cited."),
]
with (R / "translator_notes_pilot_slim_nulltest.jsonl").open("w", encoding="utf-8", newline="\n") as f:
    for i, (label, anchor, note) in enumerate(rows, 1):
        parsed = dn.parse_result(json.dumps({"anchor": anchor, "note": note}), u["english"])
        rec = {"segment_id": u["segment_id"], **parsed, "english_sha256": dn.sha(u["english"]),
               "model": model, "slim": True, "prompt": label, "run": i,
               "source": "transcribed from console output of scratch test; usage not recorded"}
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
print("wrote", len(rows), "transcribed records")
