---
name: theory/g0_cycles/L8661_depth_four_nonliteral_closure/_proof
desc: >-
  The displayed actual path closes with slack 32, survives every depth-four
  domain, and is removed by exact depth-five projection.
tags: []
sources: []
created: 2026-10-28T00:02:33Z
updated: 2026-10-28T00:02:33Z
---

# theory/g0_cycles/L8661_depth_four_nonliteral_closure/_proof

Use the explicit arrays on the
[[theory/g0_cycles/L8661_depth_four_nonliteral_closure/_index|claim card]].
Their word has prime length 29 and is nonconstant, so it is primitive.
Its exponent sum is 46, with 2^46>3^29. Every row except the last
satisfies 3z_i+1=2^e_i z_(i+1). The last satisfies
3*319+1=2*463+32, so it is not a literal closed return.

Substitution in the depth-four congruences of
[[theory/g0_cycles/L8660_cyclic_prefix_envelopes/_index|L8660]]
checks every phase, including the prefixes crossing the closing edge.
Starting from the projected source upper bounds, exact decreasing
propagation reaches precisely the displayed z, with the third complete
sweep making no change. L8660 proves that this is the greatest member.
At depth five the second sweep drops a coordinate below three, proving
emptiness.

The complete integer calculation is the retained
[[research/g0_cycles/shared_integer_values/closed_subsolutions/evidence/_index|prefix evidence]].
It reconstructs the arrays from the actual path starting at 463 and
compares them with the defining witness in
`evidence/assets/depth4_countermodel.json` under that evidence owner.
The computation checks all congruences and every closing row, rather
than using a saved success report. No larger search is needed for
the mathematical implication of this counterexample.
