---
name: theory/models_computation/annular_gluing/L9294_fresh_quadratic_transport
title: "Quadratic monotonicity on fresh mildly contracting descents"
desc: "The actual first descent from 63 to 61 increases the carried quadratic interaction."
tags: []
sources: []
id: L9294
statement: "For every positive odd integer p>1 with finite first-descent time sigma, endpoint q<p, and cumulative valuation A satisfying 1<2^A/3^sigma<=2, one has (2^A/3^sigma)*q^2<=p^2."
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T05:15:58Z
updated: 2026-10-28T05:27:32Z
---

# Quadratic monotonicity on fresh mildly contracting descents

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9294_fresh_quadratic_transport/_refutation|_refutation]]: The exact 34-step first descent from 63 to 61 increases x*n squared despite its mildly contracting coefficient ratio.

[[theory/models_computation/annular_gluing/L9294_fresh_quadratic_transport/evidence/_index|evidence/]]: Reconstruct the exact inputs and checks supporting L9294, with finite coverage distinguished from the written argument.

***

## Scope

The first descent 63 to 61 at time 34, total valuation 54, refutes the statement. This leaves the repeated-word theorem and unrestricted fixed-bank proposals untouched.

The complete [argument](_refutation.md) states the hypotheses and limits.

The [[research/models_computation/annular_gluing/coupled_payment/return_interactions|interaction sketch]] explains the connection to the original-bank supplier.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is claimed.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9294_fresh_quadratic_transport/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] gives the exact finite ranges, dependencies, arithmetic model, and limitations.

## Roadmap

The refutation is complete. The cubic proposal [[theory/models_computation/annular_gluing/L9292_finite_cubic_price/_index|L9292]] repairs this witness in exact tests but remains open.
