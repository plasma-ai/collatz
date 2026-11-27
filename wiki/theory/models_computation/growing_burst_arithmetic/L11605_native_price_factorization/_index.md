---
name: theory/models_computation/growing_burst_arithmetic/L11605_native_price_factorization
title: "The native Gamma price factorization"
desc: "Exact factorization of the native homogeneous price, with one-way lower bounds and integral coset scope."
tags: []
sources: []
id: L11605
statement: "For one positive ordinary 3x+1 source define eps_j=n_j mod 2, S_j=sum_(t<j)eps_t, g_j=3^(j-S_j), Y_j=g_j*n_j, d_j=eps_j*g_j and C_j=(2/3)^j*Y_j. For integers N>=0 and L>=1 put b=N+1,M=b+L, and let a in Z^(N+1) annihilate d at windows b,...,b+L-1, with Gamma=sum_i a_i*g_(b-i) nonzero. Define B_Y=sum_i |a_i|*Y_(b-i), F_Y=sum_i |a_i|*Y_(M-i), F_G=sum_i |a_i|*g_(M-i), R_N=max_(1<=j<=b) C_(j+L)/C_j and mu_N=min_(L+1<=j<=M)n_j. Then B_Y/(2^L*|Gamma|)=F0*W*X, where F0=(3/2)^L*B_Y/F_Y lies in [1/R_N,1], W=F_Y/F_G>=mu_N, and X=F_G/(3^L*|Gamma|)>=1. Thus the price is at least mu_N/R_N. This is a one-way lower bound; it asserts neither a cofinal upper bound nor that integer source-value cosets attain the unrestricted optimum."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# The native Gamma price factorization

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11605_native_price_factorization/_proof|_proof]]: Complete author argument at the displayed scope.

***

For one positive ordinary 3x+1 source define eps_j=n_j mod 2, S_j=sum_(t<j)eps_t, g_j=3^(j-S_j), Y_j=g_j*n_j, d_j=eps_j*g_j and C_j=(2/3)^j*Y_j. For integers N>=0 and L>=1 put b=N+1,M=b+L, and let a in Z^(N+1) annihilate d at windows b,...,b+L-1, with Gamma=sum_i a_i*g_(b-i) nonzero. Define B_Y=sum_i |a_i|*Y_(b-i), F_Y=sum_i |a_i|*Y_(M-i), F_G=sum_i |a_i|*g_(M-i), R_N=max_(1<=j<=b) C_(j+L)/C_j and mu_N=min_(L+1<=j<=M)n_j. Then B_Y/(2^L*|Gamma|)=F0*W*X, where F0=(3/2)^L*B_Y/F_Y lies in [1/R_N,1], W=F_Y/F_G>=mu_N, and X=F_G/(3^L*|Gamma|)>=1. Thus the price is at least mu_N/R_N. This is a one-way lower bound; it asserts neither a cofinal upper bound nor that integer source-value cosets attain the unrestricted optimum.

Author-recorded, tier 0. The complete argument has no independent review or Lean warrant.

## How to verify

Read [[theory/models_computation/growing_burst_arithmetic/L11605_native_price_factorization/_proof|the complete proof]] and run the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|exact finite checks and certificate verifier]].
The computation does not verify an infinite Collatz exclusion.

## Roadmap

The stated result is complete at author standing. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/_index|source-conditioned terminal-lift sketch]] records the
missing cofinal upper bound and its relation to the native target.
