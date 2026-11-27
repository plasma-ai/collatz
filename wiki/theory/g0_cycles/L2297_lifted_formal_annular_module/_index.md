---
name: theory/g0_cycles/L2297_lifted_formal_annular_module
desc: "A fixed-cut annular formal image has an integral lifted basis without any absolute unit-minor hypothesis."
tags: []
sources: []
id: "L2297"
statement: "Fix a cut of a positive literal rational 3x+1 cycle with minimum above one. With x_i=A_i*X+B_i before closure and literal l_i=2^(H-floor(log2 x_i)), let K_Z=ker_Z(1,l) and f(c)=(sum c_i*l_i*A_i,sum c_i*l_i*B_i). Over R=Z[1/6], the image M=f(K_Z tensor R) is free of rank at most two. Integer unimodular column operations after power-of-two row clearing construct a basis of the actual integer image and integral lifts in K_Z. Every integral input has an integral representative in the span of these lifts with the same formal image; its coefficient gcd equals the gcd of its image-basis coordinates. Primitive reduction is therefore valid and cannot increase the norm of a nonzero evaluated value. The nonunit part of this coordinate content is independent of the R-basis for the fixed cut. No support or coefficient-height bound, absolute unit minor, or cut-invariance is asserted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T01:45:38Z"
updated: 2026-10-27T01:54:05Z
---

# theory/g0_cycles/L2297_lifted_formal_annular_module

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2297_lifted_formal_annular_module/_proof|_proof]]: A fixed-cut annular formal image has an integral lifted basis without any absolute unit-minor hypothesis.

***

This supplies the admissible normalization required by the
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|formal unit-selection sketch]].
Only identities valid for a free initial value are removed. The closing
relation is not imposed in the quotient. Four original columns need
not form a unit basis; the construction permits combinations and all
rank cases.

The result is author-recorded, tier 0; no independent review or Lean proof is claimed.

The full argument is in [_proof.md](_proof.md).

## How to verify

From the repository root run:

```
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/main.py
```

The shared [[research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/_index|evidence page]] specifies each checked
clause, exact inputs and finite ranges. The replay is supplementary author
evidence; the proof supplies the stated quantifiers.

## Roadmap

The missing implication is strict global selection after normalization. Choosing a basis cannot force Q_ann<d; L2298 describes exactly how far the unit arithmetic alone goes.
