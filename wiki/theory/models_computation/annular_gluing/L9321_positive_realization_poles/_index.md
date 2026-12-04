---
name: theory/models_computation/annular_gluing/L9321_positive_realization_poles
title: "A binary prefix restricts positive integer realizations"
desc: "A binary prefix of length 4s-1 rules out productive branching in a positive integer realization of size s."
tags: []
sources: []
id: L9321
statement: "Let z_n=v^T M^n w with M an s by s nonnegative integer matrix and v,w nonnegative integer vectors. If z_0,...,z_(4s-2) lie in {0,1}, every productive strongly connected component of the directed multigraph of M is a simple cycle with unit edges or a loopless singleton. The reduced generating function has no poles of modulus below 1; its coefficients have at most polynomial growth and its value is nonnegative at every real 0<u<1."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:34:49Z
---

# A binary prefix restricts positive integer realizations

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9321_positive_realization_poles/_proof|_proof]]: Exact author-recorded argument with its hypotheses and limitations.

***

Let z_n=v^T M^n w with M an s by s nonnegative integer matrix and v,w nonnegative integer vectors. If z_0,...,z_(4s-2) lie in {0,1}, every productive strongly connected component of the directed multigraph of M is a simple cycle with unit edges or a loopless singleton. The reduced generating function has no poles of modulus below 1; its coefficients have at most polynomial growth and its value is nonnegative at every real 0<u<1.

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
