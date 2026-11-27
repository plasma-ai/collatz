---
name: theory/models_computation/annular_gluing/L9292_finite_cubic_price
title: "Cubic mass price at finite first descent"
desc: "An open cubic transport inequality restricted to actual finite first descents; it does not assume all first descents are finite."
tags: []
sources: []
id: L9292
statement: "For every positive odd integer p>1 whose odd 3n+1 orbit first falls below p at a finite time sigma, with endpoint q and cumulative valuation A, p^3-(2^A/3^sigma)*q^3>=p*sigma."
status: open
depends_on: []
created: 2026-10-28T05:15:58Z
updated: 2026-10-28T08:54:25Z
---

# Cubic mass price at finite first descent

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9292_finite_cubic_price/evidence/_index|evidence/]]: Reconstruct the exact inputs and checks supporting L9292, with finite coverage distinguished from the written argument.

***

## Scope

This finite-descent proposal is abbreviated CP. It is weaker than the corresponding part of CCP but is not classified as a weaker keystone relative to the Collatz conjecture. The stronger price p^2*sigma is false at p=7, sigma=4, q=5, A=7.

The [[research/models_computation/annular_gluing/coupled_payment/return_interactions|interaction sketch]] explains the connection to the original-bank supplier.

## Standing and verification

Open; the finite checks do not settle the quantified statement.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9292_finite_cubic_price/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] gives the exact finite ranges, dependencies, arithmetic model, and limitations.

## Roadmap

No counterexample occurs in the retained finite range or fixtures. A proof must use actual positive integrality; finite-descent hypotheses alone do not eliminate an infinite censored excursion.

## Parameterized paid subdomains

[[theory/models_computation/annular_gluing/L9296_simple_excursion_price/_index|Few-block and single-rise excursions]] and [[theory/models_computation/annular_gluing/L9299_five_run_price/_index|five expanding runs followed by a falling tail]] satisfy CP for their full stated parameters. [[theory/models_computation/annular_gluing/L9300_weighted_endpoint_carry/_index|Weighted endpoint carry WC]] is an open repair for arbitrary fresh words; it implies CP when the separate duration bound sigma<=p holds. These restricted suppliers do not prove arbitrary CP or the existence of every first descent.
