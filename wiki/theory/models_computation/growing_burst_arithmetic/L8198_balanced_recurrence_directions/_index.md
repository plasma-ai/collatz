---
name: theory/models_computation/growing_burst_arithmetic/L8198_balanced_recurrence_directions
title: "L8198: Balanced directions in the hard recurrence component"
desc: "Balanced directions in the hard recurrence component."
tags: []
sources: []
id: "L8198"
statement: "Put p(X)=X^3+X^2+1 and let rho be the modulus of its real root, so 7/5<rho<3/2. Let T(a,b,c)=(b,c,-a-c). For every integer t>=1, u=floor(2t/3) and each standard basis vector e_l of Z^3, extend T^(-u)e_l by a_h+a_(h+2)+a_(h+3)=0 for 0<=h<t. The resulting three rows a_0,...,a_(t+2) are an integral basis of the recurrence component and each has height at most 96 rho^(t/3). For t>=40, with P=243,Q=128,lambda=Q/P, at least one of these rows has |sum a_i lambda^i|>1/(4P^2)>(N+1)H lambda^M, where H is its height, N=5(t+1), M=6(t+1). Extended by zeros to length N+1, it lies in the kernel for the binary word with ones exactly at N+1,N-1,N-2."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T13:35:02Z
---

# L8198: Balanced directions in the hard recurrence component

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8198_balanced_recurrence_directions/_proof|_proof]]: Balanced directions in the hard recurrence component at its stated scope.

***

Put p(X)=X^3+X^2+1 and let rho be the modulus of its real root, so 7/5<rho<3/2. Let T(a,b,c)=(b,c,-a-c). For every integer t>=1, u=floor(2t/3) and each standard basis vector e_l of Z^3, extend T^(-u)e_l by a_h+a_(h+2)+a_(h+3)=0 for 0<=h<t. The resulting three rows a_0,...,a_(t+2) are an integral basis of the recurrence component and each has height at most 96 rho^(t/3). For t>=40, with P=243,Q=128,lambda=Q/P, at least one of these rows has |sum a_i lambda^i|>1/(4P^2)>(N+1)H lambda^M, where H is its height, N=5(t+1), M=6(t+1). Extended by zeros to length N+1, it lies in the kernel for the binary word with ones exactly at N+1,N-1,N-2.

This is a finite useful-direction construction in the component used by L8193. The exact geometric evaluation is controlled, but no cofinal occurrence or original-source payment is claimed. The paired native realizations and their full bills are checked by the shared evidence.

This is author-recorded, tier 0. The complete [argument](_proof.md) is elementary; no independent verification or Lean warrant is asserted.

## How to verify

Read the exact hypotheses and argument. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/evidence/_index|shared finite replay]] checks the retained witnesses and controls with integers and rational numbers; it does not establish any unbounded source estimate. Run its documented command from the repository root.

## Roadmap

The finite claim has no remaining proof obligation at author standing. Its unbounded application retains the gap in the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/_index|same-source growing-prefix sketch]].
