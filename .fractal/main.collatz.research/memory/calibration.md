---
name: calibration
desc: |
  Priced-vs-recorded spend rows, one block per iteration — the
  pricing feedback every next PLAN reads before writing its two
  ledgers.
tags: []
sources: []
created: 2026-07-29T13:25:28Z
updated: 2026-07-29T13:25:28Z
---

# calibration

## 5.1 (recorded at REVIEW, 2026-07-29)

| Line | Priced | Recorded | Note |
| --- | --- | --- | --- |
| PREPARE | ~$1 | $2.42 | price ~$2.5 next time |
| SYNC | $0.36 | $0.43 | fine |
| PLAN | ~$6 | $5.78 | fine |
| ATTACK | $25 ± 10 | $13.05 | gpt-5.6-sol ran cheap and complete; keep the floor |
| CONVERGE | $15 ± 5 | $25.87 | overran CARRYING the problem (C5 subsumption find, C6/C7 proofs) — attack-grade spend per the charge, not padding; price $20–30 when the attack product is heavy |
| RESOLVE | $10 ± 5 | $11.64 | fine |
| REVIEW | $8 ± 4 | ~$15–18 (in flight) | heavy filing iteration: two evidence homes + three cards + full audit; price $12–18 on filing-heavy iterations |
| COMMIT | $2 | — | pending |
| **Envelope** | **~$75 (55–100)** | **~$85–90 projected** | inside range; use ~$85 as the per-iteration planning number |

Spawn ledger: `bt_d1_d3_cell` $250 cap — spawn executes at MANAGE this
iteration (priced, not yet spent). Leaf-iteration estimate for future
pricing: ~$60–90 stands (own full-loop observed at ~$85 with a heavier
REVIEW than a leaf needs).
