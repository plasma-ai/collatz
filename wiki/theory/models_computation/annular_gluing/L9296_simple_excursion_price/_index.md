---
name: theory/models_computation/annular_gluing/L9296_simple_excursion_price
title: "Cubic price for few-block and single-rise excursions"
desc: "Two parameterized native excursion classes pay cubic endpoint price, including terminal 1 and unbounded falling tails."
tags: []
sources: []
id: L9296
statement: "Every finite first-descent excursion from a positive odd integer p>1 satisfies p^3-x_sigma*q^3>=p*sigma if its valuation word either has at most three blocks 1^(ell-1),b with b>=2, or has the form 1^r,b_1,...,b_s with all b_i>=2."
status: proved
tier: 0
depends_on: ["L9290", "L9288"]
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:54:25Z
---

# Cubic price for few-block and single-rise excursions

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9296_simple_excursion_price/_proof|_proof]]: Native block charges and falling-tail compensation yield the required endpoint loss.

[[theory/models_computation/annular_gluing/L9296_simple_excursion_price/evidence/_index|evidence/]]: Exact retained checks for the stated claim, with finite coverage separated from its mathematical reduction.

***

Here sigma is the first time n_sigma=q<p, x_sigma=2^A_sigma/3^sigma,
and a block is a maximal initial string of valuation 1 followed by one
valuation b>=2. Length-one blocks are allowed. At its actual source n,
its length is ell=v2(n+1). Both classes permit arbitrarily large sources
and valuations; the second permits arbitrarily many falling steps.

**Dependency roles.** [[theory/models_computation/annular_gluing/L9290_cubic_finite_horizon/_index|L9290 supplies the finite native check for the small sources]] used after the parameterized estimates. The [proof](_proof.md) keeps every block at its actual transported scale.

The [[theory/models_computation/annular_gluing/L9288_cubic_excursion_consumer/_index|cubic consumer]] then pays every internal prefix and the terminal liability at the inherited scale. The theorem does not assert that every finite excursion belongs to either class.


## Standing and verification

Author-recorded proof and exact executable checks, tier 0. No independent review or Lean verification is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9296_simple_excursion_price/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact domains, arithmetic, dependencies and limitations.

## Roadmap

The stated restricted result is complete at author standing. The [[research/models_computation/annular_gluing/coupled_payment/structured_payment|structured-payment sketch]] identifies the open extensions; they are not conclusions of this claim.
