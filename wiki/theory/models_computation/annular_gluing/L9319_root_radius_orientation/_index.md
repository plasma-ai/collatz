---
name: theory/models_computation/annular_gluing/L9319_root_radius_orientation
title: "Root location orients a sufficiently long binary prefix"
desc: "A radius-4/5 root exclusion orients a rational generator throughout the collapsed degree range."
tags: []
sources: []
id: L9319
statement: "Put u=128/243. Let A,B be integer polynomials coprime over Q[X], of degrees at most r, B(0)!=0, with BF_L-A divisible by X^L for a nonzero binary prefix F_L of length L>r whose first 1 is at index a. If all roots of B have modulus at least rho>u and ((rho+1)/(rho-u))^r u^(L-a)<1-u, then A(u)/B(u)>0. In particular rho=4/5 and L>=4r+1 suffice for r>=3. The same positivity holds for r=0,1,2 and L>=4r+1 without a root hypothesis. An all-zero prefix of length greater than r has A=0."
status: proved
tier: 0
depends_on: [L9318]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:34:49Z
---

# Root location orients a sufficiently long binary prefix

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9319_root_radius_orientation/_proof|_proof]]: Exact author-recorded argument with its hypotheses and limitations.

***

Put u=128/243. Let A,B be integer polynomials coprime over Q[X], of degrees at most r, B(0)!=0, with BF_L-A divisible by X^L for a nonzero binary prefix F_L of length L>r whose first 1 is at index a. If all roots of B have modulus at least rho>u and ((rho+1)/(rho-u))^r u^(L-a)<1-u, then A(u)/B(u)>0. In particular rho=4/5 and L>=4r+1 suffice for r>=3. The same positivity holds for r=0,1,2 and L>=4r+1 without a root hypothesis. An all-zero prefix of length greater than r has A=0.

## Scope and verification

**Dependency roles.** The consequence for collapsed comparison spaces uses
[[theory/models_computation/annular_gluing/L9318_comparison_module_dichotomy/_index|L9318 to supply the reduced generator and its coefficient length]].
The elementary root-radius inequality itself does not require that input.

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
