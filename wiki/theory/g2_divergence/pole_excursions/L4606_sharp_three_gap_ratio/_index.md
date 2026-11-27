---
name: theory/g2_divergence/pole_excursions/L4606_sharp_three_gap_ratio
title: "A sharp three-state obstruction to single-reset gap control"
desc: "A sharp three-state obstruction to single-reset gap control."
tags: []
sources: []
id: L4606
statement: |
  At an ordinary pole pair x=N>=31, y=P(N), suppose the actual paired
  prefix is 1(111100)^r and 0*1^(6r), r>=2. Reset its affine
  representation with any positive real slope c, then continue the exact
  coefficient updates along this same pair. Put h=floor(r/2),
  U=(729/64)^h and V=9^h. At times 1,6h+1,12h+1, the ratio of the
  largest absolute pole gap delta=b+1-a to its smallest nonzero absolute
  gap is at least U*V/(U+V+1)>=9^h/3. At most one gap vanishes.
  The first bound is attained by the positive slope
  c=17*(17N+49)/(32*(17N+49)+1024*s),
  s=-V*(V+1)/(U*(U+1)). Thus every window containing these three
  states has this lower bound, regardless of its one positive reset slope.
  No assertion about other anchors, companions or clock alignments is included.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:38:53Z
---

# A sharp three-state obstruction to single-reset gap control

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4606_sharp_three_gap_ratio/_proof|_proof]]: Exact proof, controls and limitations of L4606.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or Lean warrant is claimed. The frontmatter is the exact statement;
the [argument](_proof.md) supplies its proof and scope.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/_index|The original-source excursion sketch]]
explains the implication toward L528 and the remaining actual-source gap.
This result does not settle L528.

## Roadmap

The stated proposition is complete at author standing. The linked sketch
keeps the occurrence and source-payment obligations separate.

## How to verify

Read the argument and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/_index|exact evidence scope]].
From the repository root, run:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/main.py
~~~
