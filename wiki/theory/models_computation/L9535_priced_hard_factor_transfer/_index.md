---
name: theory/models_computation/L9535_priced_hard_factor_transfer
desc: "A priced hard gap factor bounds literal mechanical depth; linear and polynomial prices have different all-factor consequences."
tags: []
sources: []
id: L9535
statement: |
  For the gap maps of L9534, suppose a critical factor w of length k is
  hit by every N consecutive starts and mu(w)>=y. A pairwise-distinct
  literal native mechanical path below the same endpoint y, with q blocks,
  satisfies q<=2N+k-2. Exponential hard factors at every sufficiently
  large length with recurrence windows O(k) are equivalent, up to constants,
  to an eventual exponential all-factor gap floor. With recurrence O(k^kappa),
  kappa>=1, the forward implication instead yields phi(K)>=exp(c*K^(1/kappa)).
status: proved
tier: 0
depends_on: [L7956, L9533, L9534]
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9535_priced_hard_factor_transfer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9535_priced_hard_factor_transfer/_proof|_proof]]: Author-recorded proof of L9535, including its hypotheses, exact scope and limitations.

***

Author-recorded proof, tier 0; no independent examination or formal verification.

The [[theory/models_computation/L9535_priced_hard_factor_transfer/_proof|proof]] gives the
complete argument and its scope. Finite checks support their stated
finite clauses; they are not an independent proof review or an asymptotic
survivor-floor certificate.

## Roadmap

A characteristic floor with exponent a would give logarithmic restricted depth by choosing k=floor(log2(y)/a)+1. Arbitrary-path coverage and the matching FAST estimate remain open.

The complete conditional consumer is the
[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic hard-factor sketch]]. Its arithmetic floor,
arbitrary-path charge and matching FAST estimate remain separate obligations.
