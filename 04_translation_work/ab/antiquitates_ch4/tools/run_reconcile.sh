#!/bin/bash
# ch4 Stage 4: Opus 4.8 slim reconcile. Extra args pass through (e.g. --limit 3, --dry-run). Resumable by rerun.
cd /c/Users/User/Documents/UssherIn
P=03_segmented_text/part1; M=04_translation_work/ab/antiquitates_ch4
python 08_working_scratch/pipeline_scripts/reconcile_ch2.py --provider anthropic --model claude-opus-4-8 --slim --no-baker \
 --start-unit seg_p0085 --end-unit seg_p0100 \
 --candidate opus48=$P/segments_sentences_xpage_opus48_ch4.jsonl \
 --candidate gemini31=$P/segments_sentences_xpage_gemini31_ch4.jsonl \
 --candidate gpt61sol=$P/segments_sentences_xpage_gpt61sol_ch4.jsonl \
 --merged-dir $M/mqm/merged \
 --context "ch. IV: the letters King Lucius is said to have sent to Eleutherus, bishop of Rome, by the envoys Elvanus and Medwinus; the Cambridge doctors; Timothy, Faganus, Derwianus (Duvianus) and Aaron, said to have preached the faith to the Britons then" \
 --output $M/reconciled/reconciled_opus48.jsonl "$@"
