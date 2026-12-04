---
name: theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget
desc: "A fully specified positive integer refutes the fixed quarter-shadow completion budget before first descent."
tags: []
sources: []
id: L6082
statement: |
  For every positive integer n and integer h>=3 whose first h
  three-symbol blocks belong to {110,101} and begin (110)^3, put
  m=(n-15)/4. Then L_t(m)<=n+7 for every integer 0<=t<=3h, where
  L_t(x)=2^t T^t(x)/3^O_t(x) for the positive shortcut map.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:44:29Z
---

# theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget/_refutation|_refutation]]: Complete affine heads and two compatible congruences license a finite positive-integer counterexample with symbolic exponent.

[[theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget/evidence/_index|evidence/]]: Compressed exact positive-integer source, full parity heads and conductor checks.

***

The [refutation](_refutation.md) specifies one ordinary positive
integer by an exact exponential expression and verifies its complete
source congruences. Its donor converges while the original retains its
coded prefix with no first descent through the tested time. The same
witness refutes the stronger budget n+5.

This refutes a universal finite-prefix rule. It constructs no infinite
coded integer and no divergent minimizing source. The
[[theory/models_computation/pair_trace/L6081_finite_source_completion_consumer/_index|finite-pool consumer]] remains valid, and the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/source_minima/_index|two-source repair]] remains open.

## Verification

Author-recorded refutation, tier 0. The [evidence](evidence/_index.md)
checks complete modular conductors, primitive contents, head carries,
literal parity residues and the short terminal orbit using exact arithmetic.
No infeasible simulation of the symbolic exponent is required.

## Roadmap

The displayed finite-prefix statement is refuted. A joint estimate for
the genuinely distinct donor (11n-57)/16 is not refuted by this example.
