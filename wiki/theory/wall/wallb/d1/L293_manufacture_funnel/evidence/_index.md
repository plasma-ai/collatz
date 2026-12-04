---
name: theory/wall/wallb/d1/L293_manufacture_funnel/evidence
desc: |
  Machine evidence for L293: the four AS inequalities at every
  battery pd pair ((iii) tight, slack 0), AS0 with the coast cap
  at all 148 even pds, the storage chain and descent arithmetic on
  all 1,031 dip segments, the dichotomy necessity probe, the RL1
  translation with the aggregate bound, the threshold counting
  step, and the per-road funnel scores. 20 checks, exact integer
  arithmetic; quick ~1 s, full ~2 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:05:18Z
updated: 2026-12-04T02:12:50Z
---

# theory/wall/wallb/d1/L293_manufacture_funnel/evidence

[[theory/wall/wallb/d1/L293_manufacture_funnel/_index|..]]

[[theory/wall/wallb/d1/L293_manufacture_funnel/evidence/main.py|main.py]]: ...

***

The leg is self-contained on the shared tools harness: the lane
primitives (T-orbit calculus, the certified D3 evaluator, the pd
predicate, Phi as an exact integer, the battery and the engineered
witness grids) are re-derived in-file from the committed
conventions, with no cross-claim imports. Full mode pins the
committed in-vivo author-battery figures exactly; quick mode
truncates the DEEPTOP stretch and relaxes count guards to floors.
From the repository root, run `uv run --no-sync python wiki/theory/wall/wallb/d1/L293_manufacture_funnel/evidence/main.py` (full, ~2 s) or
`uv run --no-sync python wiki/theory/wall/wallb/d1/L293_manufacture_funnel/evidence/main.py --quick`
(~1 s); exit 0 = green, 20 checks.
