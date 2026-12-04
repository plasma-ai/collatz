---
name: theory/models_computation/sparse_transport/L8090_native_endpoint_hankel_trapping
title: "L8090: Native endpoint trapping with terminal degree at least the contact width"
desc: "Native endpoint trapping with terminal degree at least the contact width."
tags: []
sources: []
id: "L8090"
statement: "Let A=3^40, B=2^63, M=A-B, d=3^19, rho=A/B. An infinite positive integer sequence satisfying B Y_(j+1)=A Y_j+Md epsilon_j with binary epsilon cannot have the following property at one fixed t: for every sufficiently large w, some D_w>=w admits an integer rational-kernel spanning family of E_(j,i)=epsilon_(t+i+j), 0<=j<w, 0<=i<=D_w, whose maximum l1 norm H_w satisfies H_w rho^D_w (Y_t+d)<B^w. In particular a uniform D_w<=c w and H_w<=C(Y_t)2^(kappa w), kappa<63-c log2(rho), would exclude such a sequence. This is a conditional consumer, not a supply of that estimate."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T03:12:43Z
---

# L8090: Native endpoint trapping with terminal degree at least the contact width

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8090_native_endpoint_hankel_trapping/_proof|_proof]]: Complete author argument and exact limitations.

***

Let A=3^40, B=2^63, M=A-B, d=3^19, rho=A/B. An infinite positive integer sequence satisfying B Y_(j+1)=A Y_j+Md epsilon_j with binary epsilon cannot have the following property at one fixed t: for every sufficiently large w, some D_w>=w admits an integer rational-kernel spanning family of E_(j,i)=epsilon_(t+i+j), 0<=j<w, 0<=i<=D_w, whose maximum l1 norm H_w satisfies H_w rho^D_w (Y_t+d)<B^w. In particular a uniform D_w<=c w and H_w<=C(Y_t)2^(kappa w), kappa<63-c log2(rho), would exclude such a sequence. This is a conditional consumer, not a supply of that estimate.

## Scope and significance

Retaining the actual endpoint row permits every terminal degree D>=w;
an argument that discards that row can impose an unnecessary larger floor.
The bound remains unconstructed, and this restricted consumer does not
estimate the full positive residual of the Collatz transport.

## Standing and verification

Complete author-recorded argument, tier 0. No independent review or formal
verification is asserted. The [proof](_proof.md) states every consumed
algebraic and arithmetic input. No external source theorem is imported.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/kernel_lifts/_index|The exact finite evidence checks the constructions, complete original-source inputs and controls]].
Run its documented entry point from the repository root. The finite checks
do not prove an all-width coefficient estimate.

## Roadmap

No obligation remains for the stated proposition.
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/kernel_lifts|The contact-kernel sketch retains the native supply, coefficient-price and full positive residual gaps]].
