---
name: theory/models_computation/growing_burst_arithmetic/L8217_weighted_deflation_factor
title: "L8217: Weighted preservation of the unweighted deflation factor"
desc: "Weighted preservation of the unweighted deflation factor."
tags: []
sources: []
id: "L8217"
statement: "For coprime p>q>=2 and integers N,L>=1, put beta=q/p and H_beta(A)=sum |a_i|beta^i. Let Lambda consist of integer polynomials of degree at most N whose binary digit convolutions vanish at N+1,...,N+L. Whenever integer polynomials A=(pX-q)B lie in Lambda and ||A||_1<(p-q)q^L, one has (p-q)H_beta(B)<=H_beta(A)."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-28T23:15:00Z"
updated: 2026-10-28T23:26:11Z
---

# L8217: Weighted preservation of the unweighted deflation factor

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8217_weighted_deflation_factor/_refutation|_refutation]]: Complete argument at the stated finite scope.

***

For coprime p>q>=2 and integers N,L>=1, put beta=q/p and H_beta(A)=sum |a_i|beta^i. Let Lambda consist of integer polynomials of degree at most N whose binary digit convolutions vanish at N+1,...,N+L. Whenever integer polynomials A=(pX-q)B lie in Lambda and ||A||_1<(p-q)q^L, one has (p-q)H_beta(B)<=H_beta(A).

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
