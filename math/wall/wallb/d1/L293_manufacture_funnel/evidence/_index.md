---
name: wall/wallb/d1/L293_manufacture_funnel/evidence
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
updated: 2026-07-24T01:05:18Z
---

# wall/wallb/d1/L293_manufacture_funnel/evidence

[[wall/wallb/d1/L293_manufacture_funnel/_index|..]]

[[wall/wallb/d1/L293_manufacture_funnel/evidence/main.py|main.py]]:
Exact-integer verifier (20 checks, exit 0 = green, ~2 s full / ~1 s
--quick): Lemma AS's per-gap defer, defer-sum, count-floor, and
density-floor inequalities at every battery pd pair ((iii) realized
tight), AS0 with the forward coast cap at every even pd, the
odd-anchor injection and mass-storage chains, corollary AS-c's
capped-depth frequency, the R2F storage chain and naive-join
refutation on all realized dip segments, the coast-chain necessity
probe (mu_int unbounded with SigV = 0), the RL1 entry-depth identity
and aggregate bounds on DEEPTOP, the deep-horn threshold counting
step, and the per-road FN manufacture scores; full mode pins the
committed battery figures exactly (69,363 pairs, 1,031 dip segments).

***

The leg is self-contained on the shared tools harness: the lane
primitives (T-orbit calculus, the certified D3 evaluator, the pd
predicate, Phi as an exact integer, the battery and the engineered
witness grids) are re-derived in-file from the committed
conventions, with no cross-claim imports. Full mode pins the
committed in-vivo author-battery figures exactly; quick mode
truncates the DEEPTOP stretch and relaxes count guards to floors.
Run `python3 main.py` (full, ~2 s) or `python3 main.py --quick`
(~1 s); exit 0 = green, 20 checks.
