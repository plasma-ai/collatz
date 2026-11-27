---
name: theory/models_computation/annular_gluing/L5003_unbounded_additive_logarithmic_delay
title: "Unbounded additive logarithmic delay"
desc: "Exact fixed-unit shadow renewals give orbit prefixes whose length exceeds log2 of their start by an unbounded amount."
tags: []
sources: []
id: "L5003"
statement: "For S(n)=(3n+1)/2^v2(3n+1) and every real H there exist a positive odd integer m and an integer L>=1 such that S^t(m)>1 for every 0<=t<=L and L-log2(m)>H. Consequently no globally bounded-below real V with V(n)>=1+V(S(n)) for all odd n>1 can satisfy V(n)<=log2(n)+K for one constant K."
status: "proved"
depends_on: []
tier: 0
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Unbounded additive logarithmic delay

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5003_unbounded_additive_logarithmic_delay/_proof|_proof]]: Author-recorded argument for L5003, with its hypotheses and limits explicit.

[[theory/models_computation/annular_gluing/L5003_unbounded_additive_logarithmic_delay/evidence/_index|evidence/]]: Exact finite witnesses and checks for L5003, delegated to the self-contained annular evidence implementation.

***

## Statement

Write S(n)=(3n+1)/2^v2(3n+1) on positive odd integers.
For every real H there are a positive odd integer m and L>=1 such that the
actual orbit stays above 1 through time L and L-log2(m)>H. The construction
uses m=5*2^N-1 and successive binary lifts of v2(5*3^N+1).

The conclusion rules out a unit-descent potential bounded above by
log2(n)+K and bounded below globally. It does not rule out a coefficient
greater than 1 in front of log2(n), or a general unbounded annular correction.

## Standing

Author-recorded, tier 0. No independent review or Lean proof is claimed.
The exact finite checks support the displayed witnesses and checked ranges;
the mathematical conclusion rests on the written argument.

## How to verify

Read the argument and run, from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5003_unbounded_additive_logarithmic_delay/evidence/main.py
```

The [[research/models_computation/annular_gluing/evidence/_index|shared evidence page]] states the exact coverage,
arithmetic, and limitations. A successful finite run does not promote the tier.

## Roadmap

The prefix construction and its potential obstruction are proved. It does not
decide eventual convergence. The [[research/models_computation/annular_gluing/shadow_corrections|precision-gauge analysis]]
uses the result to exclude bounded corrections to scalar shadow envelopes.
