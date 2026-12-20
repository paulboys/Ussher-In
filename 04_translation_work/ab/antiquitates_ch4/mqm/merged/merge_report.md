# MQM issue-list merge (read-only analysis of existing judge runs)

Units are tiered by how many judges flagged them. Provisional: one run per judge, no human key.

## opus48  (judges: gemini, gpt; units: 80)

- both_agree: 5
- single_judge: 4
- clean: 71
- unscored: 0
  - flagged by gemini only: 1
  - flagged by gpt only: 3
- of 5 both_agree units: locus_match 5, locus+dimension match 4 (heuristic span pairing)
- max severity among flagged units: {'minor': 6, 'major': 3}

## gemini31  (judges: opus, gpt; units: 80)

- both_agree: 12
- single_judge: 14
- clean: 54
- unscored: 0
  - flagged by opus only: 9
  - flagged by gpt only: 5
- of 12 both_agree units: locus_match 8, locus+dimension match 8 (heuristic span pairing)
- max severity among flagged units: {'minor': 26}

## gpt61sol  (judges: opus, gemini; units: 80)

- both_agree: 3
- single_judge: 16
- clean: 61
- unscored: 0
  - flagged by opus only: 15
  - flagged by gemini only: 1
- of 3 both_agree units: locus_match 3, locus+dimension match 3 (heuristic span pairing)
- max severity among flagged units: {'minor': 18, 'major': 1}
