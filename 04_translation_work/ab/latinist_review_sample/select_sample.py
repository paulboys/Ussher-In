"""select_sample.py - choose the Latinist review sample (about 1,500 Latin words) from chapters 1, 3 and 4.

Selection rule: passages where the three candidate translations (Opus 4.8, Gemini 3.1 Pro,
GPT-6.1-Sol) differ most from each other.

- Disagreement of a unit = mean over the 3 candidate pairs of (1 - difflib ratio) on lower-cased
  word tokens, footnote carets stripped. This measures surface wording difference, not meaning:
  a unit can score high on synonyms alone, or low while hiding one real error.
- Passages are runs of consecutive body units (footnotes left out) of 220-420 Latin words, scored
  by the Latin-word-weighted mean disagreement. The best run in each chapter is taken first, then
  the best remaining runs overall, without overlap, until the total reaches 1,450 words (cap 1,650).
  Runs that touch are merged.
- Chapter 2 is left out: Baker's 1930 English of it is published, and its reconciliation had a
  fourth candidate (Fable 5), so its scores are not comparable.
- The English shown to reviewers is the reconciler's output (``final_english`` in
  ``reconciled_opus48.jsonl``), i.e. machine output before any hand edit, with footnote markers removed.

Run from the repo root:  python 04_translation_work/ab/latinist_review_sample/select_sample.py
Writes sample_passages.md, review_sheet.csv and selection.md next to this script.
"""
from __future__ import annotations

import csv
import difflib
import itertools
import json
import re
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SEG = ROOT / "03_segmented_text" / "part1"
AB = ROOT / "04_translation_work" / "ab"
ANN = ROOT / "08_working_scratch" / "phase3b" / "annotations"
OUT = Path(__file__).resolve().parent

CHAPTERS = [1, 3, 4]
CAND = {
    1: {"opus48": "segments_sentences_xpage.jsonl", "gemini31": "segments_sentences_xpage_gemini31_ch1.jsonl",
        "gpt61sol": "segments_sentences_xpage_gpt61sol_ch1.jsonl"},
    3: {"opus48": "segments_sentences_xpage_opus48_ch3.jsonl", "gemini31": "segments_sentences_xpage_gemini31_ch3.jsonl",
        "gpt61sol": "segments_sentences_xpage_gpt61sol_ch3.jsonl"},
    4: {"opus48": "segments_sentences_xpage_opus48_ch4.jsonl", "gemini31": "segments_sentences_xpage_gemini31_ch4.jsonl",
        "gpt61sol": "segments_sentences_xpage_gpt61sol_ch4.jsonl"},
}
# seg_p0034_s0002 lacks Latin line p0034_body_l0024 ("nos Christi fidem, illa Gildae satis indicant;
# "Interea"), so its English omits that clause through no fault of the models. Excluded.
EXCLUDE = {"seg_p0034_s0002"}
MIN_W, MAX_W, TARGET, CAP = 220, 420, 1450, 1650

CONTEXT = {
    "seg_p0035_s0001": "Tertullian and Eusebius (in Rufinus's Latin) on the spread of the Gospel under Tiberius; "
                       "Arnobius; Gildas's dating of the first preaching in Britain; Theodoret, in Greek followed "
                       "by a Latin version, counting the Britons among the converted nations.",
    "seg_p0043_s0001": "Martial's epigrams on Claudia and on the marriage of Pudens and Claudia, and Ussher's "
                       "criticism of Thomas Dempster's use of them.",
    "seg_p0081_s0002": "Whether King Lucius ruled Britain: Ussher sides with Francis Godwin, then turns to "
                       "Caledonia, Tertullian and Goscelin.",
    "seg_p0087_s0001": "Baronius's account of Lucius's conversion, which Ussher traces to the Magdeburg Centuries.",
}

SMALL_CAPS = str.maketrans("ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘʀꜱᴛᴜᴠᴡʏᴢ", "ABCDEFGHIJKLMNOPRSTUVWYZ")
LIGATURES = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"}


def clean(text: str) -> str:
    text = re.sub(r"\^[A-Za-z0-9]{1,2}", "", text or "")
    for a, b in LIGATURES.items():
        text = text.replace(a, b)
    text = text.translate(SMALL_CAPS)
    return re.sub(r"\s+", " ", text).strip()


def english_for(r: dict) -> str:
    h = r.get("translation_history") or []
    if h and ((h[-1] or {}).get("english") or "").strip():
        return h[-1]["english"]
    return r.get("final_english") or ""


def words(t: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", clean(t).lower())


def dist(a: str, b: str) -> float:
    return 1 - difflib.SequenceMatcher(None, words(a), words(b), autojunk=False).ratio()


def load(path: Path) -> dict:
    return {r["segment_id"]: r for r in (json.loads(l) for l in open(path, encoding="utf-8") if l.strip())}


def hand_edited(ch: int) -> set[str]:
    p = AB / f"antiquitates_ch{ch}" / "reconciled" / "human_edits.md"
    return set(re.findall(r"seg_p\d{4}_(?:s|fn_)\d+", p.read_text(encoding="utf-8"))) if p.exists() else set()


def printed_page(page_id: str) -> str:
    d = json.load(open(ANN / f"page_{page_id}.json", encoding="utf-8"))
    for h in d.get("regions", {}).get("header", []):
        m = re.search(r"\b(\d{1,3})\b", h.get("text_gold") or "")
        if m:
            return m.group(1)
    return "?"


def body_units(ch: int) -> list[dict]:
    rec = [json.loads(l) for l in open(AB / f"antiquitates_ch{ch}" / "reconciled" / "reconciled_opus48.jsonl",
                                       encoding="utf-8") if l.strip()]
    cands = {m: load(SEG / f) for m, f in CAND[ch].items()}
    edited = hand_edited(ch)
    out = []
    for r in rec:
        sid = r["segment_id"]
        if "_fn_" in sid:
            continue
        texts = {m: english_for(c[sid]) for m, c in cands.items()}
        latin = clean(cands["opus48"][sid]["latin_text"])
        pair = [dist(a, b) for a, b in itertools.combinations(texts.values(), 2)]
        out.append({"ch": ch, "sid": sid, "page": sid.split("_")[1], "latin": latin,
                    "lat_words": len(latin.split()), "dis": sum(pair) / 3, "english": clean(r["final_english"]),
                    "base": r.get("base"), "rulings": len(r.get("issue_rulings") or []),
                    "hand_edited": sid in edited,
                    "greek": bool(re.search(r"[Ͱ-Ͽἀ-῿]", latin))})
    return out


def select() -> tuple[list[dict], dict]:
    body = {ch: body_units(ch) for ch in CHAPTERS}
    wins = []
    for ch, units in body.items():
        for i in range(len(units)):
            tot = wsum = 0.0
            for j in range(i, len(units)):
                if units[j]["sid"] in EXCLUDE:
                    break
                tot += units[j]["lat_words"]
                wsum += units[j]["dis"] * units[j]["lat_words"]
                if tot > MAX_W:
                    break
                if tot >= MIN_W:
                    wins.append({"ch": ch, "i": i, "j": j, "words": tot, "score": wsum / tot})
    wins.sort(key=lambda w: -w["score"])
    chosen, total = [], 0

    def free(w):
        return all(c["ch"] != w["ch"] or w["j"] < c["i"] or w["i"] > c["j"] for c in chosen)

    for ch in CHAPTERS:
        w = next(w for w in wins if w["ch"] == ch and free(w))
        chosen.append(w)
        total += w["words"]
    for w in wins:
        if total >= TARGET:
            break
        if free(w) and total + w["words"] <= CAP:
            chosen.append(w)
            total += w["words"]
    chosen.sort(key=lambda w: (w["ch"], w["i"]))
    merged = []
    for w in chosen:
        if merged and merged[-1]["ch"] == w["ch"] and w["i"] == merged[-1]["j"] + 1:
            merged[-1]["j"] = w["j"]
        else:
            merged.append(dict(w))
    passages = [{"ch": w["ch"], "units": body[w["ch"]][w["i"]:w["j"] + 1]} for w in merged]
    return passages, body


def main() -> None:
    passages, body = select()
    for n, p in enumerate(passages, 1):
        p["n"] = n
        p["words"] = sum(u["lat_words"] for u in p["units"])
        p["score"] = sum(u["dis"] * u["lat_words"] for u in p["units"]) / p["words"]
        pages = [printed_page(p["units"][0]["page"]), printed_page(p["units"][-1]["page"])]
        p["pp"] = pages[0] if pages[0] == pages[1] else f"{pages[0]}–{pages[1]}"
    total = sum(p["words"] for p in passages)

    # Reviewer-facing passages
    md = ["# Review sample: Ussher, *Britannicarum Ecclesiarum Antiquitates*", "",
          f"{len(passages)} passages, {total:,} words of Latin (Greek included). Latin text: Elrington and Todd, "
          "*The Whole Works of the Most Rev. James Ussher*, vol. v (1847); page numbers below are that volume's. "
          "English: the machine translation, unedited. Ussher's footnotes and footnote markers are left out.", "",
          "Each numbered unit is one sentence or a short run of sentences. Record errors against the unit number "
          "in the review sheet.", ""]
    for p in passages:
        md += [f"## Passage {p['n']}: chapter {p['ch']}, vol. v, p. {p['pp']} ({p['words']} words)", ""]
        ctx = CONTEXT.get(p["units"][0]["sid"])
        if ctx:
            md += [f"*{ctx}*", ""]
        for k, u in enumerate(p["units"], 1):
            md += [f"**{p['n']}.{k}**", "", f"> {u['latin']}", "", u["english"], ""]
    (OUT / "sample_passages.md").write_text("\n".join(md), encoding="utf-8")

    # Review sheet: one row per unit; reviewers add a row for each further error in a unit
    with open(OUT / "review_sheet.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["unit", "vol_v_page", "latin", "english", "latin_span", "english_span", "error_type",
                    "severity", "comment"])
        for p in passages:
            for k, u in enumerate(p["units"], 1):
                w.writerow([f"{p['n']}.{k}", printed_page(u["page"]), u["latin"], u["english"], "", "", "", "", ""])

    # Selection record (for us, not reviewers)
    med = {ch: statistics.median(u["dis"] for u in body[ch]) for ch in CHAPTERS}
    sel = ["# How the review sample was chosen", "",
           "Generated by `select_sample.py` in this folder; the method and its limits are in that script's docstring.",
           "", f"Total: {len(passages)} passages, {sum(len(p['units']) for p in passages)} units, {total:,} Latin words.",
           "", "Chapter median disagreement (body units): "
           + ", ".join(f"ch{ch} {med[ch]:.3f}" for ch in CHAPTERS) + ".", "",
           "| Passage | Ch | Vol. v p. | Units | Latin words | Disagreement | Greek |", "|---|---|---|---|---|---|---|"]
    for p in passages:
        sel.append(f"| {p['n']} | {p['ch']} | {p['pp']} | {p['units'][0]['sid']} to {p['units'][-1]['sid']} | "
                   f"{p['words']} | {p['score']:.3f} | {'yes' if any(u['greek'] for u in p['units']) else ''} |")
    sel += ["", "## Units", "", "| Unit | Segment | Latin words | Disagreement | Reconciler base | Judge issues ruled | "
            "Hand-edited in printed draft |", "|---|---|---|---|---|---|---|"]
    for p in passages:
        for k, u in enumerate(p["units"], 1):
            sel.append(f"| {p['n']}.{k} | {u['sid']} | {u['lat_words']} | {u['dis']:.3f} | {u['base']} | "
                       f"{u['rulings']} | {'yes' if u['hand_edited'] else ''} |")
    sel += ["", "## Excluded", "", "- `seg_p0034_s0002` (ch1, vol. v pp. 13–14): its Latin lacks line "
            "`p0034_body_l0024` (\"nos Christi fidem, illa Gildæ satis indicant; “Interea\"), which is in the "
            "annotation but in no segment, so all three candidates and the printed English omit that clause. "
            "It would otherwise have been in passage 1.",
            "- Chapter 2: see the script docstring."]
    (OUT / "selection.md").write_text("\n".join(sel) + "\n", encoding="utf-8")
    print(f"{len(passages)} passages, {total} Latin words -> {OUT}")


if __name__ == "__main__":
    main()
