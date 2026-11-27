---
name: theory/models_computation/annular_gluing/L9288_cubic_excursion_consumer
title: "Cubic payment from finite first-descent prices"
desc: "A cubic mass-times-duration inequality pays every prefix of a finite excursion and composes without resetting the original."
tags: []
sources: []
id: L9288
statement: "Let p>1 be a positive odd integer with finite first descent at sigma to q<p, local ratio z_s=2^B_s/3^s, and suppose p^3-z_sigma*q^3>=p*sigma. For every lambda>0 with S=lambda*p>=3 and P=lambda*p^3, every 0<=s<=sigma satisfies s+8(j(n_s)-j(p))+lambda*z_s*(n_s+1)<=4P. The boundary potential ceil(4*lambda*p^3)+8j(p) decreases by at least sigma under transport lambda->lambda*z_sigma, p->q. Any consecutive finite first descents starting at an original m and satisfying the hypothesis are therefore funded, including terminal value 1, by the one-original bank H_t=4m^3-t-8(j(n_t)-j(m))."
status: proved
tier: 0
depends_on: [L9283]
created: 2026-10-28T05:15:58Z
updated: 2026-10-28T05:27:32Z
---

# Cubic payment from finite first-descent prices

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9288_cubic_excursion_consumer/_proof|_proof]]: The mass-times-duration premise pays all finite-excursion prefixes and transports a single cubic original bank.

[[theory/models_computation/annular_gluing/L9288_cubic_excursion_consumer/evidence/_index|evidence/]]: Reconstruct the exact inputs and checks supporting L9288, with finite coverage distinguished from the written argument.

***

## Scope

The first-descent price is an explicit premise. Neither its universal truth nor existence of a first descent is asserted here.

**Dependency role.** [[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]] supplies the integral center and liability realization and the finite-chart debit consumer once the cubic bank is solvent.

The complete [argument](_proof.md) states the hypotheses and limits.

The [[research/models_computation/annular_gluing/coupled_payment/return_interactions|interaction sketch]] explains the connection to the original-bank supplier.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is claimed.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9288_cubic_excursion_consumer/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] gives the exact finite ranges, dependencies, arithmetic model, and limitations.

## Roadmap

The conditional consumer is complete, including interior climbs and the terminal endpoint. [[theory/models_computation/annular_gluing/L9292_finite_cubic_price/_index|L9292]] asks for its finite-descent premise; [[theory/models_computation/annular_gluing/L9289_censored_cubic_price/_index|L9289]] additionally treats indefinitely censored excursions.
