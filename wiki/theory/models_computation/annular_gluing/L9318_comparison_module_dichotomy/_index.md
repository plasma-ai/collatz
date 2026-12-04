---
name: theory/models_computation/annular_gluing/L9318_comparison_module_dichotomy
title: "Degree dichotomy for the full comparison module"
desc: "A basis-degree identity separates full evaluated rank two from a low-degree collapsed generator."
tags: []
sources: []
id: L9318
statement: "Let N>=1 be an integer, F a rational polynomial of degree below N, u a nonzero rational, and d=floor(3N/4). The module of polynomial pairs (A,B) with A-BF divisible by X^N has a basis v0,v1 of row degrees r0<=r1 with r0+r1=N and predictable degree deg(f0 v0+f1 v1)=max(deg f0+r0,deg f1+r1). The evaluated space of pairs of row degree at most d has rank two exactly when r1<=d. Otherwise every such pair is a multiple of v0, r0+d<N, and cancellation of its common factor X^s gives a coprime generator with B0(0)!=0, row degree r<=r0-s, matching F through N-s>=4r+1 coefficients."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:34:49Z
---

# Degree dichotomy for the full comparison module

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9318_comparison_module_dichotomy/_proof|_proof]]: Exact author-recorded argument with its hypotheses and limitations.

***

Let N>=1 be an integer, F a rational polynomial of degree below N, u a nonzero rational, and d=floor(3N/4). The module of polynomial pairs (A,B) with A-BF divisible by X^N has a basis v0,v1 of row degrees r0<=r1 with r0+r1=N and predictable degree deg(f0 v0+f1 v1)=max(deg f0+r0,deg f1+r1). The evaluated space of pairs of row degree at most d has rank two exactly when r1<=d. Otherwise every such pair is a multiple of v0, r0+d<N, and cancellation of its common factor X^s gives a coprime generator with B0(0)!=0, row degree r<=r0-s, matching F through N-s>=4r+1 coefficients.

## Scope and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review or Lean warrant is claimed.
The [[research/models_computation/annular_gluing/coupled_payment/original_bank/_index|whole original-bank sketch]] distinguishes this result
from the unresolved global payment and source-selection requirements.
The [[research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/_index|exact evidence suite]] states its finite domain,
inputs and limitations. It runs with:

```sh
uv run --no-sync python -O wiki/research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/main.py
```

## Roadmap

The stated proposition is closed at author-recorded scope. The whole original-bank bound remains open.
