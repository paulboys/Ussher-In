# MQM issue-list merge (read-only analysis of existing judge runs)

Units are tiered by how many judges flagged them. Provisional: one run per judge, no human key.

## opus48  (judges: gemini, gpt; units: 131)

- both_agree: 1
- single_judge: 9
- clean: 121
- unscored: 0
  - flagged by gemini only: 0
  - flagged by gpt only: 9
- of 1 both_agree units: locus_match 0, locus+dimension match 0 (heuristic span pairing)
- max severity among flagged units: {'minor': 9, 'major': 1}

## gemini31  (judges: opus, gpt; units: 131)

- both_agree: 6
- single_judge: 18
- clean: 107
- unscored: 0
  - flagged by opus only: 12
  - flagged by gpt only: 6
- of 6 both_agree units: locus_match 4, locus+dimension match 3 (heuristic span pairing)
- max severity among flagged units: {'major': 3, 'minor': 21}

## gpt61sol  (judges: opus, gemini; units: 131)

- both_agree: 6
- single_judge: 26
- clean: 99
- unscored: 0
  - flagged by opus only: 26
  - flagged by gemini only: 0
- of 6 both_agree units: locus_match 6, locus+dimension match 6 (heuristic span pairing)
- max severity among flagged units: {'minor': 30, 'critical': 1, 'major': 1}
