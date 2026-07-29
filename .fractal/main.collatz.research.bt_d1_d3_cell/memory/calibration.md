---
name: calibration
desc: |
  Pricing calibration: the plan's priced line items against recorded spend,
  per iteration, with the divergences named so the next plan prices from
  actuals rather than from the seeded estimates.
tags: []
sources: []
created: 2026-07-29T15:10:45Z
updated: 2026-07-29T15:10:45Z
---

# calibration

## 8.1 (iteration 1)

| Line | Priced | Actual | Note |
|---|---|---|---|
| PREPARE | ~$1.6 | $1.64 | on |
| SYNC | ~$0.5 | $0.47 | on |
| PLAN | ~$9 | $8.40 | on (incl. literature-survey agent) |
| ATTACK | $35 | $9.46 | -73%: the framework + K1/K2/K3 + fences fit one 23-min max-effort turn |
| CONVERGE | $14 | $8.05 | -42%, AND it carried the problem further (Lemmas 1-4, Theorem O/O') — spend-per-attack-charge, not padding |
| RESOLVE | $8 | $9.17 | +15%: overage carried R1 (the partition-plus-one-bit synthesis) — calibration, not defect |
| REVIEW + COMMIT | ~$10.5 | (REVIEW in flight) | — |

Iteration total through RESOLVE: $37.2 against ~$68.5 priced — the detached
attack chain runs at roughly 40% of seeded estimates on this problem class
(exact toy-scale adjudication, stdlib-only, no deep search). Next-iteration
pricing: a wind-down iteration (gates + handoff + finish) is a
confirm-and-close and prices as one (~$20-30 total); any fresh mathematical
swing prices ATTACK nearer $12-18 than $35.

Tranche state at REVIEW: ~$212.8 of $250 remaining. The DEAD arm completes
at iteration 1; iteration 2 is wind-down per RESOLUTION's recommendation —
well inside (cap - reserve).
