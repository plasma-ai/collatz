---
name: research/g2_divergence/c2/level4_steered_witness_l432/doors/non_synthetic_witness
desc: |
  Door on L432: the non-synthetic route -- instead of searched
  synthetic schedules, prove a positive-density lower bound for the
  true -1 backward tree over the {5,7} cycle (tree of 5). That would
  exhibit the class-versus-truth gap on a genuine orbit basin rather
  than a constructed model. Recorded as a named successor move; no
  attack exists. Open.
tags: []
sources: []
status: open
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T21:03:35Z
---

# research/g2_divergence/c2/level4_steered_witness_l432/doors/non_synthetic_witness

[[research/g2_divergence/c2/level4_steered_witness_l432/doors/_index|..]]

***

**Target.** Replace the synthetic witness with a true-system one:
prove a positive-density lower bound for the ancestors of 5 in the
-1 backward system -- the tree rooted at the non-root {5,7} cycle,
where exact cover provably fails. The steered witness (this claim)
shows the CLASS admits models with counting exponent below 1 at
level 4; a proven positive-density tree over a non-root -1 basin
would show the TRUE system beats every class-certifiable bound on a
genuine orbit basin, making the class-versus-truth gap non-synthetic.

**Why it is distinct.** Every other route to the level-4 bracket
runs through constructed schedules and their certificates (Perron
certificates for the ceiling, window certificates for the floor) --
objects of the method class. This route runs through the true tree
only: no schedule, no model, no certificate family. It trades the
search problem for a hard analytic one (unconditional density lower
bounds on backward Collatz-type trees), and any success would feed
the missing-ingredient analysis
([[theory/g2_divergence/c2/L151_missing_ingredient_characterization/_index|L151]],
this theme) a true-system data point that no synthetic witness can
supply.

**Status.** Open: recorded as a named successor move next to the
bracket; no attempt, partial result, or obstruction is recorded
against it. The same target -- a positive-density lower bound for
tree_{-1}(5) -- is L16's
[[research/g2_divergence/c2/negation_transfer_isomorphism_l16/doors/positive_density_for_cousin_trees/_index|positive-density
door]], where it would upgrade the co-completeness barrier to a
density barrier.
