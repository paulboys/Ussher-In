# MQM issue-list merge (read-only analysis of existing judge runs)

Units are tiered by how many judges flagged them. Provisional: one run per judge, no human key.

## gpt61sol  (judges: opus, gemini; units: 115)

- both_agree: 12
- single_judge: 24
- clean: 79
- unscored: 0
  - flagged by opus only: 23
  - flagged by gemini only: 1
- of 12 both_agree units: locus_match 10, locus+dimension match 9 (heuristic span pairing)
- max severity among flagged units: {'minor': 31, 'major': 5}

## gemini31  (judges: opus, gpt; units: 114)

- both_agree: 7
- single_judge: 21
- clean: 86
- unscored: 0
  - flagged by opus only: 13
  - flagged by gpt only: 8
- of 7 both_agree units: locus_match 6, locus+dimension match 5 (heuristic span pairing)
- max severity among flagged units: {'minor': 25, 'major': 3}

## opus48  (judges: gemini, gpt; units: 115)

- both_agree: 7
- single_judge: 10
- clean: 97
- unscored: 1
  - flagged by gemini only: 2
  - flagged by gpt only: 8
- of 7 both_agree units: locus_match 7, locus+dimension match 7 (heuristic span pairing)
- max severity among flagged units: {'minor': 9, 'major': 8}
