---
name: theory/models_computation/sparse_transport/L8082_signed_window_propagation
title: "L8082: Signed window propagation and finite-height stopping"
desc: "Signed window propagation and finite-height stopping."
tags: []
sources: []
id: "L8082"
statement: "In the native binary pair recurrence B Y_(j+1)=A Y_j+Md epsilon_j, let Y_0,...,Y_L be positive integers and c a nonzero integer vector of degree 0<=D<=L with sum c_i Y_i=0. If both signed coefficient masses H_+ and H_- are less than B, then every available digit convolution and shifted Y form vanish, and L<D(D+3)/2 for D>=1; D=0 is impossible. Consequently, for even n>=2, k=n/2<B and (binom(n,k)-1)B^(n-1)>k A^(n-1)(Y_0+d), every such path has L<(n-1)(n+2)/2. The constants and original-source interpretation are those of the conventions below; this is a fixed-height-range bound, not all-height pair extinction."
status: "proved"
tier: 0
depends_on: ["L8064"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T23:18:50Z
---

# L8082: Signed window propagation and finite-height stopping

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8082_signed_window_propagation/_proof|_proof]]: Complete author argument with its exact scope.

***

In the native binary pair recurrence B Y_(j+1)=A Y_j+Md epsilon_j, let Y_0,...,Y_L be positive integers and c a nonzero integer vector of degree 0<=D<=L with sum c_i Y_i=0. If both signed coefficient masses H_+ and H_- are less than B, then every available digit convolution and shifted Y form vanish, and L<D(D+3)/2 for D>=1; D=0 is impossible. Consequently, for even n>=2, k=n/2<B and (binom(n,k)-1)B^(n-1)>k A^(n-1)(Y_0+d), every such path has L<(n-1)(n+2)/2. The constants and original-source interpretation are those of the conventions below; this is a fixed-height-range bound, not all-height pair extinction.

## Conventions

Use A=3^40, B=2^63, M=A-B, d=3^19, c0=8d+2^33,
rho=A/B and q=B/A. The native balanced pair orders are (10,9) and
(9,10), with B y_next=A y+c0+d epsilon and epsilon in {0,1}.
Put Y=M y+c0. An actual source retains n, R=n+1, companion
m=(3n+11)/4 and weight 4/R^2. Its actual guards give positive integers
Y_i, Y_i+d<=rho^i(Y0+d), and Y0+d<7MR. An abstract recurrence is
not asserted to have a complete original-source lift. For an actual
native source and t>=1 set v_t=Y_t/d; this is an integer coprime to M. Indeed d divides A,
gcd(B,d)=1, Y_t=M y_t+c0 and gcd(c0,M)=gcd(d,M)=1.

For c=(c_0,...,c_D), write Z_t=sum c_i Y_(t+i), H=sum |c_i| and
H_+=sum max(c_i,0), H_-=sum max(-c_i,0). K(N,w,t) consists of
integer vectors with N coefficients satisfying sum c_i epsilon_(t+i+j)=0
for 0<=j<w. All specified digits and states must be available. Degree
bounds may use zero padding, but all displayed affine images use the same
declared D. No result here pays a fresh source atom at a later section.
Identify c with C(X)=sum c_i X^i. Its affine image is Phi(c)=(U,V),
where U=sum c_i A^i B^(D-i) and
V=sum c_i sum_(j<i) A^(i-1-j)B^(D-i+j)epsilon_(t+j).
It satisfies B^D Z_t=U Y_t+Md V by finite iteration of the recurrence.

**Dependency roles.** [[theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound/_index|L8064 supplies the literal pair model and finite binary closure]].

## Standing and verification

Complete author-recorded argument, tier 0. No independent review or formal verification is asserted. The [proof](_proof.md) gives the full argument and exact failure scopes.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_propagation/_index|The finite evidence replays the same complete sources and retained integer witnesses]].

## Roadmap

No obligation remains for the stated proposition. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_propagation|The propagation and gluing sketch retains the open all-height source-line rate and full positive residual estimate]].
