---
name: theory/models_computation/sparse_transport/L5194_exact_tail_payment
title: "L5194: Exact normalization and payment of a coupled tail"
desc: "The complete binary and resonant ternary tail law gives an exact payment cone, four whole paying progressions and unbounded unpaid tails."
tags: []
sources: []
id: "L5194"
statement: "For the positive r=2 shadow-to-climb sources of L5190, all p,q>=1 and K>=4, the actual even tail e and ternary normalization s obey equations (2)-(4) of the proof. On every fixed e,s class, original rank and next canonical rank are affine functions lambda*v+delta and mu*v+eta, with delta<0 and other coefficients positive. Payment by factor 8/9 is exactly (PAY). The four specified parameter classes have certified whole paying progressions. Every e=1 or e=2 endpoint has rank greater than (3/2)^K times its unchanged original rank. There are also unpaid endpoints with arbitrarily large e, including K=2^j, e=K/4 for j>=4 on the p=q=1 class. No coverage of all complementary tails is asserted."
status: "proved"
tier: 0
depends_on: ["L5190"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T10:39:05Z
---

# L5194: Exact normalization and payment of a coupled tail

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5194_exact_tail_payment/_proof|_proof]]: The complete binary and resonant ternary tail law gives an exact payment cone, four whole paying progressions and unbounded unpaid tails.

***

For the positive r=2 shadow-to-climb sources of L5190, all p,q>=1 and K>=4, the actual even tail e and ternary normalization s obey equations (2)-(4) of the proof. On every fixed e,s class, original rank and next canonical rank are affine functions lambda*v+delta and mu*v+eta, with delta<0 and other coefficients positive. Payment by factor 8/9 is exactly (PAY). The four specified parameter classes have certified whole paying progressions. Every e=1 or e=2 endpoint has rank greater than (3/2)^K times its unchanged original rank. There are also unpaid endpoints with arbitrarily large e, including K=2^j, e=K/4 for j>=4 on the p=q=1 class. No coverage of all complementary tails is asserted.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5190_shadow_to_climb_transport/_index|L5190 supplies the compatible original progression and the literal climb clocks]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is claimed. The exact arithmetic checks in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/_index|the source and phase evidence]] test the stated
identities, witnesses and control cases; they do not verify an ineffective
asymptotic theorem by enumeration. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/main.py
```

## Roadmap

The stated result is complete at author standing. Its role and remaining
limits are set out in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/phase_transport|the source-preserving
phase transport sketch]]. The global positive occupation estimate remains open.
