#!/bin/bash
# ch3 Stage 4: Opus 4.8 slim reconcile. Extra args pass through (e.g. --limit 3, --dry-run). Resumable by rerun.
cd /c/Users/User/Documents/UssherIn
P=03_segmented_text/part1; M=04_translation_work/ab/antiquitates_ch3
python 08_working_scratch/pipeline_scripts/reconcile_ch2.py --provider anthropic --model claude-opus-4-8 --slim --no-baker \
 --start-unit seg_p0069 --end-unit seg_p0085 \
 --candidate opus48=$P/segments_sentences_xpage_opus48_ch3.jsonl \
 --candidate gemini31=$P/segments_sentences_xpage_gemini31_ch3.jsonl \
 --candidate gpt61sol=$P/segments_sentences_xpage_gpt61sol_ch3.jsonl \
 --merged-dir $M/mqm/merged \
 --context "ch. III: Taurinus, Eutropius, Timothy, Novatus, Praxedes, Pudentiana, Marcellus, and Lucius, first teacher of the Bavarians and Raetians; the authors' differing views on when King Lucius reigned in Britain, and over which part of the island" \
 --output $M/reconciled/reconciled_opus48.jsonl "$@"
