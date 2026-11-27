---
name: theory/models_computation/annular_gluing/L5002_integral_shadow_transport
title: "Integral shadow transport with a precision cost"
desc: "Negative integer centers pull back exactly through an orbit segment, consuming one ternary precision digit per step."
tags: []
sources: []
id: "L5002"
statement: "For S(n)=(3n+1)/2^v2(3n+1), positive odd n and integer r>=0 define Q_r(n)=sup over positive odd c with 3^r dividing n+c of [v2(n+c)-log2(c+1)]. This is a finite maximum in [-r log2(3), -r log2(3)+log2((n+1)/2)]. For every positive odd p, integer ell>=0 and q=S^ell(p), Q_r(p)>=ell+Q_(r+ell)(q)."
status: "proved"
depends_on: []
tier: 0
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Integral shadow transport with a precision cost

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5002_integral_shadow_transport/_proof|_proof]]: Author-recorded argument for L5002, with its hypotheses and limits explicit.

[[theory/models_computation/annular_gluing/L5002_integral_shadow_transport/evidence/_index|evidence/]]: Exact finite witnesses and checks for L5002, delegated to the self-contained annular evidence implementation.

***

## Statement

All logarithms here are to base 2. Put alpha=log2(3) and

\[
Q_r(n)=\sup_{\substack{c\ge1\text{ odd}\\3^r\mid n+c}}
\left(v_2(n+c)-\log_2(c+1)\right).
\]

Write S(n)=(3n+1)/2^v2(3n+1). For every positive odd n and integer r>=0,
this supremum is a finite maximum
and lies in [-r*alpha, -r*alpha+log2((n+1)/2)]. For every actual ell-step
odd-map segment p->q, Q_r(p)>=ell+Q_(r+ell)(q).

## Standing

Author-recorded, tier 0. No independent review or Lean proof is claimed.
The exact finite checks support the displayed witnesses and checked ranges;
the mathematical conclusion rests on the written argument.

## How to verify

Read the argument and run, from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5002_integral_shadow_transport/evidence/main.py
```

The [[research/models_computation/annular_gluing/evidence/_index|shared evidence page]] states the exact coverage,
arithmetic, and limitations. A successful finite run does not promote the tier.

## Roadmap

The precision-consuming transport is proved. It has no lower bound uniform in
r. The [[research/models_computation/annular_gluing/shadow_corrections|shadow-correction analysis]] distinguishes it
from the missing global gluing inequality.
