---
name: theory/models_computation/annular_gluing/L5004_center_height_rebate_pole
title: "Unbounded center-height rebates have a pole at 3"
desc: "Any unbounded ternary bonus on the center height makes the proposed shadow envelope infinite at a fixed convergent integer."
tags: []
sources: []
id: "L5004"
statement: "For every real function h on the nonnegative integers which is unbounded above, the supremum over positive odd c of v2(3+c)-log2(c+1)+h(v3(c+1)) is infinite."
status: "proved"
depends_on: []
tier: 0
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Unbounded center-height rebates have a pole at 3

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5004_center_height_rebate_pole/_proof|_proof]]: Author-recorded argument for L5004, with its hypotheses and limits explicit.

[[theory/models_computation/annular_gluing/L5004_center_height_rebate_pole/evidence/_index|evidence/]]: Exact finite witnesses and checks for L5004, delegated to the self-contained annular evidence implementation.

***

## Statement

For every real h unbounded above on the nonnegative integers,

\[
\sup_{c\ge1\text{ odd}}
\bigl(v_2(3+c)-\log_2(c+1)+h(v_3(c+1))\bigr)=+\infty.
\]

The pole occurs at the fixed positive integer 3, whose orbit is 3->5->1.
It concerns bonuses based only on the ternary valuation of the center height;
it does not exclude a cost coupled to the actual return and original integer.

## Standing

Author-recorded, tier 0. No independent review or Lean proof is claimed.
The exact finite checks support the displayed witnesses and checked ranges;
the mathematical conclusion rests on the written argument.

## How to verify

Read the argument and run, from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5004_center_height_rebate_pole/evidence/main.py
```

The [[research/models_computation/annular_gluing/evidence/_index|shared evidence page]] states the exact coverage,
arithmetic, and limitations. A successful finite run does not promote the tier.

## Roadmap

The stated obstruction is proved. The [[research/models_computation/annular_gluing/shadow_corrections|correction analysis]]
records a finite blockwise repair and its separate return failure.
