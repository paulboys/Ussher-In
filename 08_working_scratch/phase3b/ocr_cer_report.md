# OCR character-error-rate (formal recomputation)

Pages scored: **552**. Definition: `CER = sum(Levenshtein(hyp,ref)) / sum(len(ref)), micro-averaged`.
Edit distance: uniform-cost Levenshtein (rapidfuzz.distance.Levenshtein). Unicode: NFC on both sides; no case-fold, no whitespace collapse. Reference: human-locked text_gold; hypothesis raw text_ocr_original; review_status==locked only.

| Region | Basis | CER | Char accuracy | Lines exact | n lines | ref chars |
|---|---|---:|---:|---:|---:|---:|
| body | gold (line-to-line) | 0.13% | 99.87% | 97.69% (2200/2252) | 2252 | 117824 |
| header | gold (line-to-line) | 5.87% | 94.13% | 91.30% (63/69) | 69 | 1943 |
| footnote | gold merged (naive whole-note) | 38.30% | 61.70% | 68.92% (153/222) | 222 | 15051 |
| footnote | prefix-aligned (hyp vs gold[:len(hyp)]) | 2.51% | 97.49% | 89.30% (192/215) | 215 | 9526 |
