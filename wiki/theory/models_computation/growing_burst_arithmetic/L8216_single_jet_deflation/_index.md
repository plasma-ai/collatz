---
name: theory/models_computation/growing_burst_arithmetic/L8216_single_jet_deflation
title: "L8216: Single-value congruence preserved by exact-root removal"
desc: "Single-value congruence preserved by exact-root removal."
tags: []
sources: []
id: "L8216"
statement: "For every coprime p>q>=2 and integers N,L>=1, let Lambda consist of integer polynomials of degree at most N whose binary digit convolutions vanish at N+1,...,N+L. For H>=1 and an integer t>=0 with H<(p-q)q^L and p^(t+1)>Hq^(N+1), every nonzero A in Lambda with ||A||_1<=H and p^t dividing p^N A(q/p) has an exact-root quotient B, A=(pX-q)^s B and B(q/p) nonzero, satisfying (p/q)^(N+1)|B(q/p)|>||B||_1."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-28T23:15:00Z"
updated: 2026-10-28T23:26:11Z
---

# L8216: Single-value congruence preserved by exact-root removal

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8216_single_jet_deflation/_refutation|_refutation]]: Complete argument at the stated finite scope.

***

For every coprime p>q>=2 and integers N,L>=1, let Lambda consist of integer polynomials of degree at most N whose binary digit convolutions vanish at N+1,...,N+L. For H>=1 and an integer t>=0 with H<(p-q)q^L and p^(t+1)>Hq^(N+1), every nonzero A in Lambda with ||A||_1<=H and p^t dividing p^N A(q/p) has an exact-root quotient B, A=(pX-q)^s B and B(q/p) nonzero, satisfying (p/q)^(N+1)|B(q/p)|>||B||_1.

This is author-recorded, tier 0. The [refutation](_refutation.md)
has no independent review or Lean warrant.



## How to verify

Read the complete argument and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/evidence/_index|exact finite
replay of source lifts, original banks, jet indices and counterexamples]].
Finite checks do not supply an unbounded source estimate.

## Roadmap

The stated refuted result has no remaining obligation at author standing.
The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/_index|source-direction sketch]] retains the missing useful-row
construction and the full native Gamma estimate.
