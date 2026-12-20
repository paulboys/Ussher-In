#!/bin/bash
# usage: ch4_judge.sh <judge: opus|gemini|gpt> <candidate: opus48|gemini31|gpt61sol> [extra args e.g. --limit 3]
set -u
cd /c/Users/User/Documents/UssherIn
J=$1; C=$2; shift 2
case $J in
  opus)   PROV="--judge-provider anthropic --judge-model claude-opus-4-8" ;;
  gemini) PROV="--judge-provider gemini --judge-model gemini-3.1-pro-preview" ;;
  gpt)    PROV="--judge-provider openai --judge-model gpt-6.1-sol" ;;
esac
OUT=04_translation_work/ab/antiquitates_ch4/mqm/mqm_${J}_on_${C}.jsonl
python 08_working_scratch/pipeline_scripts/mqm_judge.py \
  --segments 03_segmented_text/part1/segments_sentences_xpage_${C}_ch4.jsonl \
  --start-page 85 --end-page 99 $PROV \
  --label ${J}-judges-${C}-ch4 --output $OUT "$@" >> ${OUT%.jsonl}.log 2>&1
echo "$J on $C exit=$?"; tail -1 ${OUT%.jsonl}.log >/dev/null
