---
name: theory/g0_cycles/L7926_cyclic_binary_rounding_criterion
desc: "Literal floor-or-ceiling correction of a nonintegral cyclic root is exactly a two-state cyclic edge-product problem."
tags: []
sources: []
id: L7926
statement: |
  Let d be a positive odd integer, alpha a positive t-word of total a,
  D=2^a-3^t>0, and q a canonical nonnegative integer vector with
  alpha_i+q_(i+1)-q_i>=1. Let R be the nonintegral cyclic solution of
  2^alpha_i R_(i+1)=3R_i+d*2^q_i. Write R_i=n_i+j_i/m with its common
  reduced denominator m>1 and 0<j_i<m, and put
  z_i=(2^alpha_i*j_(i+1)-3*j_i)/m. For epsilon,eta in {0,1}, define
  A_i(epsilon,eta)=1 exactly when n_i+epsilon and n_(i+1)+eta are
  positive integers in the prescribed inclusive bounds, their physical
  exponent is positive, and
  d*2^q_i-z_i+2^alpha_i*eta-3*epsilon=d*low(n_i+epsilon).
  There exists an ordinary literal cyclic row using floor or ceiling of
  each R_i, inside those bounds, if and only if the Boolean product
  A_0...A_(t-1) has a nonzero diagonal entry.
status: proved
tier: 0
depends_on: [L7900]
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:53:27Z
---

# theory/g0_cycles/L7926_cyclic_binary_rounding_criterion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7926_cyclic_binary_rounding_criterion/_proof|_proof]]: Literal floor-or-ceiling correction of a nonintegral cyclic root is exactly a two-state cyclic edge-product problem.

***

The [proof](_proof.md) retains every cyclic endpoint. Individual nonempty
phase matrices are insufficient; their full product is the criterion.

**Dependency roles.** [[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900 supplies the unique cyclic root and its full-D interpretation]].
The criterion itself is a finite exact equivalence, not an existence result
from source data.

**Standing.** Complete author-recorded proof, tier 0. No independent review
is asserted. The proof includes the large-forcing obstruction to nonintegral
nearest-cube correction.

**How to verify.** Read the proof and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/_index|exact binary-rounding tests]],
including positive and incompatible controls.

## Roadmap

The exact consumer is proved. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/unit_rounding|unit source-selection question]]
is whether both ordinary source modes force a generated root with a compatible
assignment. No such implication is established here.
