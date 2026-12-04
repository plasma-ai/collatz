---
name: theory/models_computation/moving_height_blocks/L9779_weighted_drift_refutations
desc: |
  L9779: universal weighted block drift fails on a complete small-height population and on a four-source high-height prefix cell.
tags: []
sources: []
id: L9779
statement: |
  Let E_j(h) be the odd sources x of height h whose actual moving-height
  accelerated 3x+1 boundaries B^i(x) are at least x for 1<=i<=j, and
  W_j(h)=sum_{x in E_j(h)} sqrt(B^j(x)/x), c_h=(7/3)(29/30)^h.
  The proposed inequalities are: (a) W_(j+1)(h)<=c_h*W_j(h) for every
  h>=1 and 0<=j<=31; (b) for every h>=71 and every nonempty native
  prefix cell F consisting of the sources in that height interval in one
  odd residue class modulo 2^s, 1<=s<h, the same restricted-sum inequality
  W_2(F)<=c_h*W_1(F) holds.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:10:58Z
---

# theory/models_computation/moving_height_blocks/L9779_weighted_drift_refutations

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9779_weighted_drift_refutations/_refutation|_refutation]]: Exact original-source endpoints and rational root enclosures refute the two universal weighted inequalities.

***

**Standing.** Both proposed universal inequalities are refuted at
author-recorded tier 0. The [refutation](_refutation.md) gives a complete
height-5 population and a four-source height-75 cell, with rational
square-root enclosures. The checker replays the actual integer orbits.

Neither witness refutes the
[[theory/models_computation/moving_height_blocks/L9780_native_weighted_continuation/_index|full-population continuation restricted to heights at least 71]].
The high-height cell witness requires compensation from other originals;
it does not imply that such compensation is impossible.

**Evidence.** The
[[theory/models_computation/moving_height_blocks/evidence/_index|shared exact checker]]
with `--weighted-only` reads `assets/weighted_witnesses.json`, rebuilds
the native boundaries, and verifies each strict inequality by integers.

## Roadmap

The universal extensions are false. Aggregate high-height native
incidences remain the open problem of the
[[research/moving_height_block_potential/weighted_population|weighted population construction]].
