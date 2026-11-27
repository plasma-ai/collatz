---
name: theory/models_computation/annular_gluing/L9293_bounded_digit_descent
title: "Bounded octal digit descent for mixed-block survival"
desc: "A periodic residue family defeats every constant loss for the specified fifteen bounded digit divisions and shifts."
tags: []
sources: []
id: L9293
statement: "Let R(y) count the admitted steps of the partial integer map y->9y/8 for y=0 mod8 and y->(9y+1)/8 for y=7 mod8, with R(y)=0 when the initial residue is inadmissible and infinity for an infinite admitted path. There exists a constant K>=0 such that for every positive integer y>=1536, R(y)<=K+max{R(floor(y/8^h)+d):1<=h<=3,-2<=d<=2}."
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T05:15:58Z
updated: 2026-10-28T05:27:32Z
---

# Bounded octal digit descent for mixed-block survival

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9293_bounded_digit_descent/_refutation|_refutation]]: The positive residues of -8/17 have unbounded admitted lengths while all fifteen divided and shifted children exit in at most one step.

[[theory/models_computation/annular_gluing/L9293_bounded_digit_descent/evidence/_index|evidence/]]: Reconstruct the exact inputs and checks supporting L9293, with finite coverage distinguished from the written argument.

***

## Scope

The statement is false for its stated finite set of digit operations. The residue family of -8/17 has arbitrarily long admitted runs while all fifteen children exit within one step.

The complete [argument](_refutation.md) states the hypotheses and limits.

The [[research/models_computation/annular_gluing/coupled_payment/return_interactions|interaction sketch]] explains the connection to the original-bank supplier.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is claimed.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9293_bounded_digit_descent/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] gives the exact finite ranges, dependencies, arithmetic model, and limitations.

## Roadmap

The refutation is complete. Retaining the discarded carry produces an exact coupled system, but its positive-integer termination remains open.
