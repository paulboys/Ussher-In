"""Stage 1 check for ch3: same ids, identical Latin (carets stripped), no empty English,
model recorded, length ratios to spot omissions."""
import json
import re
import statistics
import sys
from pathlib import Path

D = Path(r"C:\Users\User\Documents\UssherIn\03_segmented_text\part1")
FILES = {
    "opus48": ("segments_sentences_xpage_opus48_ch3.jsonl", "claude-opus-4-8"),
    "gemini31": ("segments_sentences_xpage_gemini31_ch3.jsonl", "gemini-3.1-pro-preview"),
    "gpt61sol": ("segments_sentences_xpage_gpt61sol_ch3.jsonl", "gpt-6.1-sol"),
}
CARET = re.compile(r"\^\{?[a-z]+\}?|\^")


def strip(s):
    return re.sub(r"\s+", " ", CARET.sub("", s or "")).strip()


def latest_english(r):
    h = r.get("translation_history") or []
    return (h[-1].get("english") if h else "") or r.get("final_english") or ""


data = {}
for label, (fn, model) in FILES.items():
    p = D / fn
    if not p.exists():
        print(f"{label}: MISSING {fn}")
        continue
    recs = [json.loads(l) for l in p.open(encoding="utf-8") if l.strip()]
    ids = [r["segment_id"] for r in recs]
    dup = len(ids) - len(set(ids))
    models = sorted({(r.get("translation_history") or [{}])[-1].get("model") for r in recs})
    empty = [r["segment_id"] for r in recs if not latest_english(r).strip()]
    body = sum(r["segment_type"] == "body" for r in recs)
    print(f"{label}: {len(recs)} records ({body} body, {len(recs) - body} footnote), dup={dup}, "
          f"models={models} (expected {model}), empty={empty}")
    data[label] = {r["segment_id"]: r for r in recs}

if len(data) < 2:
    sys.exit()
labels = list(data)
base = labels[0]
allids = set().union(*[set(d) for d in data.values()])
for l in labels:
    miss = sorted(allids - set(data[l]))
    if miss:
        print(f"{l}: missing ids {miss}")
lat_diff = []
for sid in sorted(set.intersection(*[set(d) for d in data.values()])):
    lats = {l: strip(data[l][sid]["latin_text"]) for l in labels}
    if len(set(lats.values())) > 1:
        lat_diff.append(sid)
print(f"Latin differs (carets stripped): {lat_diff or 'none'}")

# English/Latin length ratio per unit; flag units where one candidate is far shorter than the others
print("\nUnits where a candidate's English is < 60% of the median of the three (possible omission):")
flag = 0
for sid in sorted(set.intersection(*[set(d) for d in data.values()])):
    lens = {l: len(latest_english(data[l][sid])) for l in labels}
    med = statistics.median(lens.values())
    for l, n in lens.items():
        if med and n < 0.6 * med:
            flag += 1
            print(f"  {sid} {l}: {n} chars vs median {med:.0f}  ({lens})")
print(f"  total flags: {flag}")
