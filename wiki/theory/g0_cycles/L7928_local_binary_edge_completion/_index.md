---
name: theory/g0_cycles/L7928_local_binary_edge_completion
desc: "Separately feasible literal unit edges around one cyclic root need not admit a simultaneous cyclic binary rounding."
tags: []
sources: []
id: L7928
statement: |
  Let alpha be a positive t-word with D=2^sum(alpha)-3^t>0,
  q canonical with positive alpha_i+q_(i+1)-q_i, and R the nonintegral
  unit cyclic root of 2^alpha_i R_(i+1)=3R_i+2^q_i. At phase i allow
  B_i in {floor(R_i),ceil(R_i)}, requiring positive integer values and
  positive physical exponents. If for every i there is an allowed pair
  (B_i,B_(i+1)) satisfying 2^alpha_i B_(i+1)=3B_i+low(B_i), then
  there is one allowed cyclic row satisfying all these edges together.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:53:27Z
---

# theory/g0_cycles/L7928_local_binary_edge_completion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7928_local_binary_edge_completion/_refutation|_refutation]]: Separately feasible literal unit edges around one cyclic root need not admit a simultaneous cyclic binary rounding.

***

The [counterexample](_refutation.md) has three nonempty phase matrices
whose cyclic product has zero diagonal. Its rows are ordinary finite unit
edges; no joint ordinary source is claimed.

**Standing.** Author-recorded exact refutation, tier 0. This is a failure
of local-to-global completion, not of the full
[[theory/g0_cycles/L7926_cyclic_binary_rounding_criterion/_index|Boolean-product criterion]].

**How to verify.** Inspect the three matrices and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/_index|exact binary counterexample]].

## Roadmap

The local completion statement is false. The full cyclic product retains
the missing correlation; constructing a nonzero diagonal from both ordinary
unit source modes remains open in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/unit_rounding|unit rounding argument]].
