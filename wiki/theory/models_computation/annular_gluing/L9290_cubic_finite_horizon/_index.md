---
name: theory/models_computation/annular_gluing/L9290_cubic_finite_horizon
title: "Censored cubic inequality through a uniform finite horizon"
desc: "An exact finite original scan and two integer inequalities establish the cubic proposal through time 2965 for every positive odd original."
tags: []
sources: []
id: L9290
statement: "For every positive odd integer p>1, with odd 3n+1 orbit n_t, cumulative valuation A_t, and first-descent time sigma(p) in the positive integers or infinity, p^3-(2^A_t/3^t)*min(p,n_t)^3>=p*t for every integer 0<=t<=min(2965,sigma(p)). The first-descent endpoint is included when it lies in this interval."
status: proved
tier: 0
lean: Collatz.L9290.claim
depends_on: []
created: 2026-10-28T05:15:58Z
updated: 2026-11-25T01:24:40Z
---

# Censored cubic inequality through a uniform finite horizon

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9290_cubic_finite_horizon/_proof|_proof]]: A finite small-original check and monotone coefficient bounds prove the cubic inequality through time 2965 for all originals.

[[theory/models_computation/annular_gluing/L9290_cubic_finite_horizon/evidence/_index|evidence/]]: Reconstruct the exact inputs and checks supporting L9290, with finite coverage distinguished from the written argument.

***

## Scope

This is a uniform time horizon for all originals. It does not assert that all originals descend within 2965 steps, and it cannot be iterated by replacing the original.

The complete [argument](_proof.md) states the hypotheses and limits.

The [[research/models_computation/annular_gluing/coupled_payment/return_interactions|interaction sketch]] explains the connection to the original-bank supplier.

## Standing and verification

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L9290.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. The Lean proof
evaluates the small-original scan and the two integer inequalities in the
kernel.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9290_cubic_finite_horizon/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] gives the exact finite ranges, dependencies, arithmetic model, and limitations.

## Roadmap

The stated finite horizon is proved at author standing. The sufficient exact-carry majorant fails at time 2966; this is not a counterexample to the unbounded proposal [[theory/models_computation/annular_gluing/L9289_censored_cubic_price/_index|L9289]].
