---
name: theory/g0_cycles/literal_compensation/L10636_exact_affine_conductor_reach
desc: "Conductor containment is exactly smooth affine reach; equal-count reach supplies every interface after target selection."
tags: []
sources: []
id: L10636
statement: |
  For rational x,y with reduced denominators coprime to six,
  there exist alpha,beta in Z[1/6], alpha>0, with y=alpha*x+beta
  if and only if den(y) divides den(x). In that case alpha,beta
  can be dyadic with 0<alpha<1. For two exponent words with equal
  counts, the induced affine map between their unit-forcing fixed
  points intertwines the full affine returns, and prefix transport
  gives exact adjacent interfaces and the final seam. This statement
  presupposes both words and does not select a lower target.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:25:13Z
---

# theory/g0_cycles/literal_compensation/L10636_exact_affine_conductor_reach

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10636_exact_affine_conductor_reach/_proof|_proof]]: Complete author argument and exact scope for L10636.

***

The [complete argument](_proof.md) proves this statement at author
standing. No independent review or formal verification is recorded.

The [[research/g0_cycles/higher_support_literal_descent/binary_returns/evidence/_index|exact evidence]] replays the affine identities,
complete literal fixtures, controls and finite claims used here. Run from
the repository root with
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/binary_returns/evidence/main.py`.

## Roadmap

This statement has no open clause. The [[research/g0_cycles/higher_support_literal_descent/binary_returns/_index|ordinary-source
selection and coverage problem]] remains open; this claim does not prove
L526 or supply a target from every hypothetical ordinary source.
