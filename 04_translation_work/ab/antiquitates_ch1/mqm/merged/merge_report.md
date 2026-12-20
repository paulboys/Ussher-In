# MQM issue-list merge (read-only analysis of existing judge runs)

Units are tiered by how many judges flagged them. Provisional: one run per judge, no human key.

## opus48  (judges: gemini, gpt; units: 103)

- both_agree: 4
- single_judge: 10
- clean: 89
- unscored: 0
  - flagged by gemini only: 2
  - flagged by gpt only: 8
- of 4 both_agree units: locus_match 3, locus+dimension match 3 (heuristic span pairing)
- max severity among flagged units: {'minor': 6, 'major': 7, 'critical': 1}

## gemini31  (judges: opus, gpt; units: 103)

- both_agree: 6
- single_judge: 16
- clean: 81
- unscored: 0
  - flagged by opus only: 8
  - flagged by gpt only: 8
- of 6 both_agree units: locus_match 0, locus+dimension match 0 (heuristic span pairing)
- max severity among flagged units: {'minor': 17, 'major': 5}

## gpt61sol  (judges: opus, gemini; units: 103)

- both_agree: 7
- single_judge: 22
- clean: 74
- unscored: 0
  - flagged by opus only: 21
  - flagged by gemini only: 1
- of 7 both_agree units: locus_match 5, locus+dimension match 5 (heuristic span pairing)
- max severity among flagged units: {'minor': 25, 'major': 3, 'critical': 1}
