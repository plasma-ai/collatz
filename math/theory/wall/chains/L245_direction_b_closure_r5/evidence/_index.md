---
name: theory/wall/chains/L245_direction_b_closure_r5/evidence
desc: |
  Machine evidence for L245: the Lemma R invariance grid, the
  exact V-tables rebuilt from scratch (V_max = 329/2011/8807, all
  residues witnessed), the census cross-check, the sharpened
  blocked-floor sweep with its r = 5 proof-only fence, the
  complete very-high census, the six window closures with the
  peel kills of 1675 and 4513 plus a peel positive control, and
  the six witness replays.
tags: []
sources: []
created: 2026-07-23T20:26:38Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/chains/L245_direction_b_closure_r5/evidence

[[theory/wall/chains/L245_direction_b_closure_r5/_index|..]]

[[theory/wall/chains/L245_direction_b_closure_r5/evidence/main.py|main.py]]: ...

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
~0.2 s in both `--quick` and full modes) checks, in order: the Lemma R
invariance grid (29736 (P, e, c) points in full mode, zero period
violations); the V-tables rebuilt from scratch at prefix cap 24 with
every residue witnessed (18/18, 54/54, 162/162) and V_max =
329/2011/8807, all below 2^24 (the exactness gate); the census
cross-check at r in 3..5 (mu >= V on every realized class, equality
whenever 2^E > V, realization complete above the threshold; E <= 48 in
full mode); the sharpened blocked floor on every blocked +1 chain in
the sweep (2573 chains in full mode, zero violations; the r = 5 floor
is proof-only — zero sweep instances, fence); the complete very-high
census (three bar plus six non-bar classes with their exact minima and
the Theorem B gate); the six window closures (four empty windows, the
survivors 1675 and 4513 killed by the complete greedy peel, plus a
positive control peeling every census witness back to its own prefix
sums); and the six witness replays (stated minimal words, forward
replay to 1, margin identity, level-0 congruence, oddness). `--quick`
shrinks only the grid, census, and sweep caps; every load-bearing
numeral is recomputed in both modes.
