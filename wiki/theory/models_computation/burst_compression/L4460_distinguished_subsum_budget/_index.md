---
name: theory/models_computation/burst_compression/L4460_distinguished_subsum_budget
title: "Distinguished-coordinate subsum budget"
desc: "A coordinate-basis exchange argument excludes all small-product exceptional subspaces unless a zero subsum contains the source."
tags: []
sources: []
id: L4460
statement: |
  For fixed d, finite prime sets T contained in S, rational a_i with a_0
  nonzero, and delta>0, only finitely many nonzero-coordinate integer vectors
  x satisfy P(x)<=H(x)^(-delta) and have no zero weighted subsum containing
  coordinate zero, where L=sum a_i*x_i, H=max abs(x_i), and P=product
  core_S(abs(x_i))*product over p in T of abs(L)_p/abs(x_0)_p.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# Distinguished-coordinate subsum budget

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4460_distinguished_subsum_budget/_proof|_proof]]: Coordinate pivots either retain independent forms or expose a zero subsum containing the source.

[[theory/models_computation/burst_compression/L4460_distinguished_subsum_budget/positive_cone|positive_cone]]: An alternative induction for the nonnegative-coefficient specialization.

***

**Statement.** For fixed d, finite prime sets T contained in S, rational a_i with a_0 nonzero, and delta>0, only finitely many nonzero-coordinate integer vectors x satisfy P(x)<=H(x)^(-delta) and have no zero weighted subsum containing coordinate zero, where L=sum a_i*x_i, H=max abs(x_i), and P=product core_S(abs(x_i))*product over p in T of abs(L)_p/abs(x_0)_p.

**Current verification record.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent review or formal verification is claimed.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/evidence/_index|exact finite checks and their domain]]
retain ordinary positive realizers, full products and controls. They do not
prove an infinite-orbit assertion or independently verify the prose.

**Imported input.** The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]] supplies confinement to finitely many rational subspaces, with fixed dimension, places, forms and exponent. Its proof is imported, not reconstructed here.

## Roadmap

The stated result has no unresolved mathematical step in the author argument; independent review remains absent.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/_index|whole implication and remaining gaps]] explain
what these results establish toward the bounded-depth divergence target.
