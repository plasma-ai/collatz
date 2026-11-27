---
name: theory/models_computation/annular_gluing/L9289_censored_cubic_price
title: "Censored cubic price on one positive original"
desc: "An open original-dependent cubic inequality that would force first descent before the square of the original."
tags: []
sources: []
id: L9289
statement: "For every positive odd integer p>1, let n_t be its odd 3n+1 orbit, A_t its cumulative valuation, x_t=2^A_t/3^t, and sigma(p)=inf{t>=1:n_t<p}, with infinity allowed. For every integer 0<=t<=sigma(p), or every finite t if sigma(p)=infinity, p^3-x_t*min(p,n_t)^3>=p*t."
status: open
depends_on: []
created: 2026-10-28T05:15:58Z
updated: 2026-10-28T08:54:25Z
---

# Censored cubic price on one positive original

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9289_censored_cubic_price/evidence/_index|evidence/]]: Reconstruct the exact inputs and checks supporting L9289, with finite coverage distinguished from the written argument.

***

## Scope

This is the censored cubic proposal, abbreviated CCP. It is open. Before first descent it says x_t<=1-t/p^2; hence its full truth would force descent before p^2 and imply the Collatz conjecture by descent on odd positive integers.

The [[research/models_computation/annular_gluing/coupled_payment/return_interactions|interaction sketch]] explains the connection to the original-bank supplier.

## Standing and verification

Open; the finite checks do not settle the quantified statement.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9289_censored_cubic_price/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] gives the exact finite ranges, dependencies, arithmetic model, and limitations.

## Roadmap

[[theory/models_computation/annular_gluing/L9290_cubic_finite_horizon/_index|L9290]] proves only the horizon t<=2965. The missing input is control of arbitrary compatible carry defects on one positive integer source at later coefficient crossings. The tested maximal-carry and single-defect families do not cover arbitrary words.

## Adaptive horizon and restricted suppliers

[[theory/models_computation/annular_gluing/L9295_adaptive_cubic_horizon/_index|The adaptive horizon]] pays CCP through min(sigma,h(p)), with h(p)<4p and h(p) tending to infinity with p. Its proposed first-crossing bound tau<=h(p) is unproved for arbitrary large native integers. [[theory/models_computation/annular_gluing/L9299_five_run_price/_index|The five-run endpoint theorem]] supplies a restricted finite CP class; it does not settle this claim's infinite censored-path obligation.
