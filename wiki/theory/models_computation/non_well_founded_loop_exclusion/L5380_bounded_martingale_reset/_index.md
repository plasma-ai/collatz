---
name: theory/models_computation/non_well_founded_loop_exclusion/L5380_bounded_martingale_reset
desc: "A bounded nonnegative matrix semigroup with a fixed positive average state admits a finite uniform reset."
tags: []
sources: []
id: L5380
statement: |
  Let N0,N1 be finite square nonnegative real matrices with no zero
  row. Suppose (N0+N1)1/2=1 and sup_w ||N_w||_infinity is finite,
  over all finite words including the empty word. There are a finite
  word z and delta>0 such that N_z N_w 1>=delta 1 entrywise for
  every finite word w. Irreducibility, a positive product, and a
  common positive left eigenvector are not required.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:50:33Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5380_bounded_martingale_reset

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5380_bounded_martingale_reset/_proof|_proof]]: A positive almost-sure martingale limit and finite-dimensional control over all terminal states yield a uniform finite reset.

***

The [proof](_proof.md) uses a bounded vector martingale. Its limit has
all coordinates positive almost surely. Finite dimension controls
every possible remote terminal state at once, producing one finite
word with a uniform lower bound.

## Standing and scope

Author-recorded, tier 0. The positivity and finite-dimensional
supremum steps require focused review before substantial reliance.
No independent verification, Lean proof, or computational premise is
claimed. The proof includes exact counterexamples showing why each
of the three main hypotheses cannot simply be dropped.

## Roadmap

No author-level gap remains in this lemma. The
[[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|certificate construction]]
still needs to control coupled components without these uniform bounds.
