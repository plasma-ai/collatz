---
name: theory/g0_cycles/L2957_partial_quadratic_context
desc: "A partially cancelled quadratic has an exact eight-step ordinary-context exclusion through 1470."
tags: []
sources: []
id: L2957
statement: >-
  For any nonzero odd forcing c, an ordinary odd path 3x_i+c=2^e_i*x_(i+1) with relative exponents (e_-1,...,e_6)=(2,1,1,1,1,1,2,1), and m=x_0, satisfies Q=x_-1*x_4-3*x_0*x_2=-c*(m+65c)/48 and Q/c is an integer multiple of 32. At unit forcing the possible positive designated labels are exactly m=1471+1536t with integer t>=0. In particular Q is nonzero for m>0, and the bound N(Q)<1 for 1<=m<1471 excludes any ordinary unit realization there. Literal denominator clearing by q scales the raw homogeneous quadratic by q^2 and its forcing-normalized affine value Q/c by q. No uniform supply of this context in a closed source is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:20:00Z
updated: 2026-10-27T16:35:26Z
---

# theory/g0_cycles/L2957_partial_quadratic_context

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2957_partial_quadratic_context/_proof|_proof]]: A partially cancelled quadratic has an exact eight-step ordinary-context exclusion through 1470.

***

**Standing.** Author-recorded, tier 0. No independent verification or
formalization is claimed. The statement has the hypotheses and scope in
[the proof](_proof.md); it does not prove or refute L526.

This explicit partial cancellation retains a nonconstant source term and its exact forcing charge. It supplies a short conditional context certificate, not a uniform cycle exclusion.

## How to verify

Read the proof and run the [[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence/_index|shared exact evidence]]
from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence/main.py
```

The evidence reconstructs the finite witnesses and indices; the general
identities use the written argument. No cached output is a premise.

## Roadmap

The stated scoped result is complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/_index|closed-source context and height cover]] remains open.
