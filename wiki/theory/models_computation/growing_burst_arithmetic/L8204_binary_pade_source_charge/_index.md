---
name: theory/models_computation/growing_burst_arithmetic/L8204_binary_pade_source_charge
title: "L8204: The binary Pad\u00e9 source charge"
desc: "The binary Pad\u00e9 source charge."
tags: []
sources: []
id: "L8204"
statement: "Let p>q>=2 be coprime integers, R=p-q, lambda=q/p, and let q y_(j+1)=p y_j+R epsilon_j be one fixed positive integer path with epsilon_j in {0,1}. For N>=1, L>=1 and M=N+1+L, let A(z)=sum_(i=0)^N a_i z^i have integer coefficients and let B be the degree-N truncation of A F, F(z)=sum epsilon_j z^j. If AF-B=O(z^M), then the integer Z=p^N[p y_0 A(lambda)+R B(lambda)] equals q^(N+1) sum a_i y_(N+1-i), is divisible by q^M, and Z!=0 implies ||a||_infinity >= q^L/(sum_(j=1)^(N+1)y_j). In the native case (p,q)=(243,128), if on unbounded increasing scales N_next<=5N/4, L=floor(3N/4), the corresponding rational binary kernel is spanned by integer rows of height at most C(y_0) exp((kappa-delta)N), for fixed finite C(y_0)>0, delta>0 and kappa=(3/4)log(128)-log(243/128), no such infinite positive path exists. The exponential spanning hypothesis is not proved."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T18:30:22Z
updated: 2026-10-28T18:30:22Z
---

# L8204: The binary Padé source charge

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8204_binary_pade_source_charge/_proof|_proof]]: The binary Padé source charge at its stated scope.

***

Let p>q>=2 be coprime integers, R=p-q, lambda=q/p, and let q y_(j+1)=p y_j+R epsilon_j be one fixed positive integer path with epsilon_j in {0,1}. For N>=1, L>=1 and M=N+1+L, let A(z)=sum_(i=0)^N a_i z^i have integer coefficients and let B be the degree-N truncation of A F, F(z)=sum epsilon_j z^j. If AF-B=O(z^M), then the integer Z=p^N[p y_0 A(lambda)+R B(lambda)] equals q^(N+1) sum a_i y_(N+1-i), is divisible by q^M, and Z!=0 implies ||a||_infinity >= q^L/(sum_(j=1)^(N+1)y_j). In the native case (p,q)=(243,128), if on unbounded increasing scales N_next<=5N/4, L=floor(3N/4), the corresponding rational binary kernel is spanned by integer rows of height at most C(y_0) exp((kappa-delta)N), for fixed finite C(y_0)>0, delta>0 and kappa=(3/4)log(128)-log(243/128), no such infinite positive path exists. The exponential spanning hypothesis is not proved.

The conductor identity applies already to a finite path through M. The final implication is conditional, needs no L6000, and does not supply its exponential spanning hypothesis. It does not resolve GE_bin or produce the native Gamma direction.

The exact original affine lift, including an initial guarded block when used, is part of the proof. The low alphabet and primitive image gcd do not justify the spanning hypothesis.

This is author-recorded, tier 0. The [proof](_proof.md) has no independent verification or Lean warrant.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/evidence/_index|exact finite replay of the source lifts and controls]]. The finite replay does not establish an unbounded source estimate.

## Roadmap

The stated result has no remaining proof obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/_index|directional-price argument]] identifies the unproved source estimate needed for L529 or GE_bin.
