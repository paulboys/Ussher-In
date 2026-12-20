import sys, json, shutil
sys.path.insert(0, r"C:\Users\User\Documents\UssherIn\08_working_scratch\pipeline_scripts")
import draft_translator_notes as dn
from translation_adapters import SLIM_CLI_ARGS
R = dn.ROOT / "04_translation_work/ab/antiquitates_ch2/reconciled"
AL = "The English now renders the abbreviation al. as 'Or' (alias/aliter, introducing a variant of a word in the main text); the note must be consistent with that and must not say 'elsewhere' or alibi."
FIX = {
 "seg_p0050_s0001": "The printed English reads 'Avallonia', not 'Avalloniam'. A previous note wrongly said the English keeps the exact Latin form. Describe only what the English actually does with the name.",
 "seg_p0057_fn_004": "Grammar correction: histor. abbreviates the NOUN historia and Britann. is the ADJECTIVE (Britannica); do not call histor. Britann. an 'adjectival title'.",
 "seg_p0058_fn_002": "Grammar correction: MS. agrees directly with bibliotheca (manuscripta bibliotheca, 'manuscript library'); it is NOT an abbreviation of manuscripto. Do not claim otherwise.",
 "seg_p0058_fn_006": AL + " The variant word is præparatis.",
 "seg_p0058_fn_005": AL,
 "seg_p0058_fn_007": AL + " Keep within two sentences.",
 "seg_p0062_fn_001": "Correction: the whole footnote is rendered into English (Vid., lib., cap., pag. and the name Melchiorem are all rendered); do NOT say only Vid. is rendered. Say only what is true of how the titles are treated, in at most two sentences.",
 "seg_p0063_s0001": "Drop any 'impersonal' / 'one finds' alternative for reperit. The English reads 'But he finds that chronological detail stated in none of the English annals' and that 'he' reading stands; the note may say the subject is understood from the context but must not offer the impersonal alternative.",
}
adapter, model = dn._build_adapter("anthropic", "claude-opus-4-8"); adapter.extra_cli_args = SLIM_CLI_ARGS
us = {u["segment_id"]: u for u in dn.load_units(dn.DEFAULT_SEGMENTS, dn.DEFAULT_RECONCILED)}
rows = []
for sid, fix in FIX.items():
    u = us[sid]; orig = dn.build_prompt
    extra = "\nEDITOR'S CORRECTION (authoritative; the note MUST satisfy it; a note is required for this unit, do not return null):\n" + fix + "\n"
    dn.build_prompt = lambda unit, _o=orig, _e=extra: _o(unit) + _e
    try:
        for attempt in (1, 2, 3):
            r = dn.draft_unit(adapter, u, "claude-opus-4-8")
            if r["status"] == "ok": break
    finally:
        dn.build_prompt = orig
    r.update(model=model, slim=True, attempts=attempt, correction=fix)
    rows.append(r); print(sid, r["status"], "attempts", attempt, flush=True)
(R / "translator_notes_redraft.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
# merge into the reviewed notes file (backup first); the superseded note is kept
shutil.copy(R / "translator_notes_reviewed.jsonl", R / "translator_notes_reviewed.jsonl.bak_before_redraft")
cur = [json.loads(l) for l in (R / "translator_notes_reviewed.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
new = {r["segment_id"]: r for r in rows if r["status"] == "ok"}
out = []
for c in cur:
    n = new.get(c["segment_id"])
    out.append({**n, "reviewed": "human_corrected", "superseded_note": c.get("note"),
                "superseded_anchor": c.get("anchor")} if n else c)
(R / "translator_notes_reviewed.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out), encoding="utf-8", newline="\n")
print("merged", len(new), "of", len(rows), "into reviewed file")
