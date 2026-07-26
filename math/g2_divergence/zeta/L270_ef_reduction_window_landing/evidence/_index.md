---
name: g2_divergence/zeta/L270_ef_reduction_window_landing/evidence
desc: |
  Machine evidence for L270: the EF reduction checked by two
  independent routes (letter-by-letter itineraries vs modular
  residue-class counts) at every (d, A, j) in range, both
  necessity witnesses, the exact T-EF classification with the
  per-landing near cutoff and empty far support, the measured
  collapse data with its pinned straggler, and a corruption probe.
tags: []
sources: []
created: 2026-07-23T23:25:00Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/zeta/L270_ef_reduction_window_landing/evidence

[[g2_divergence/zeta/L270_ef_reduction_window_landing/_index|..]]

[[g2_divergence/zeta/L270_ef_reduction_window_landing/evidence/main.py|main.py]]:
EF reduction y-side (letters) vs V-side (residue classes) at every (d, A, j),
partition teeth, the (11, 7) and hand necessity witnesses, exact atom/near/far
classification with the near cutoff asserted at every landing and far support
emptiness, the measured collapse (23/24 by A + L, straggler pinned), corrupted-C
probe. ~0.2 s quick / ~0.8 s full.

[[g2_divergence/zeta/L270_ef_reduction_window_landing/evidence/verify/_index|verify/]]:
Second-route check for L270 from the fresh-context adversarial round: a
deep-corner sweep in the A > L regime with ACTIVATED near-critical cells -- 14
(d, L, A) triples with genuine far words, 13 slots with real far landings -- on
which the full statement (reduction, trichotomy, far-cell confinement,
atom-equals-cycle-element identity, near cutoff, partition with F > 0, set-level
disjointness) holds non-vacuously. Exit 0 = all attacks survived.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 =
green; ~0.2 s `--quick` at A <= 8, window 2^12; ~0.8 s full at
A <= 12, window 2^16): checks the reduction equality by two
genuinely independent routes at every (d, A, j in [A, j*]),
verifies the partition at set level for one modest configuration,
reproduces both necessity witnesses for j >= A, classifies every
branch word exactly with Fractions and asserts the T-EF split, the
one-landing-per-atom fact, the near cutoff at every landing, and
far-support emptiness (hence F == 0), re-measures the collapse
data with the (d, A) = (-1, 6) straggler pinned exactly, and runs
a corrupted-C falsifiability probe.
