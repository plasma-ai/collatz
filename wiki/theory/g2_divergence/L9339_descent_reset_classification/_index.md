---
name: theory/g2_divergence/L9339_descent_reset_classification
title: "A complete descent-reset classification"
desc: "A reset with two input halvings and an output descent followed by repeated 110 and 10 blocks has exactly one positive integral realization."
tags: []
sources: []
id: L9339
statement: |
  Let T be the positive shortcut 3x+1 map, and let r,p,q be
  nonnegative integers. For a positive integer z with z-1>0,
  suppose the input 4z follows 00 to z and the output 4z-1
  follows the literal parity word 11 0^r (110)^p (10)^q to z-1.
  Such an actual positive reset exists if and only if
  (r,p,q,z)=(2,0,3,29). In particular this entire word family
  cannot supply unbounded positive reset values. The proof
  consumes L328's effective measure and an exact finite box.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:01Z
---

# A complete descent-reset classification

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9339_descent_reset_classification/_proof|_proof]]: Repeated-block divisibility bounds the expansion count; positivity bounds the descent and contraction counts, leaving a complete exact box.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md)
reduces all three unbounded parameters to an exact box of 167400 triples.
Two author implementations check that box; they are not independent reviews.

**Dependency role.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] bounds a
nonzero linear form in logarithms of two and three, with the published-source
qualification on that card. The proof supplies its own endpoint integrality
and positivity arguments.

The complete output word at the sole positive solution is `1100101010`.
It takes 115 to 28 while two input steps take 116 to 29. Both subsequently
merge at 11 and reach the component of 1,2. This is a classification of one
candidate supplier, not a refutation of an ordinary coasting orbit.

## Roadmap

The stated classification is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/descent_resets|research account]]
records the unrestricted-word modulus-three obstruction, original-source
tests, cousin controls, and the remaining arbitrary-word occurrence gap.
Run the linked
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/_index|evidence entry point]]
from the repository root to reproduce the finite box and literal witness.
