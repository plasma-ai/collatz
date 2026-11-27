---
name: theory/models_computation/growing_burst_arithmetic/L8217_weighted_deflation_factor/_refutation
title: "The unweighted root-removal factor fails in the weighted norm"
desc: "Complete argument at the stated finite scope."
tags: []
sources: []
created: "2026-10-28T23:15:00Z"
updated: 2026-10-28T23:26:11Z
---

# The unweighted root-removal factor fails in the weighted norm

***

Take p=243,q=128,N=12,L=9 and

    B=128^2+(243*128)X+243^2X^2,
    A=(243X-128)B=243^3X^3-128^3.

Then

    H_beta(B)=49152,
    H_beta(A)=4194304,
    115 H_beta(B)=5652480>4194304.

The all-zero digit word through N+L+1 puts both polynomials in the
kernel, and ||A||_1<115*128^9. This word has an actual positive ordinary
GE realization: for M=N+L+2 set y_0=k128^M, where k is the least positive
integer satisfying k128^M=106 mod115, and put x_0=(36y_0-251)/115.
All M normalized steps have epsilon=0 and literal word1110110. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/evidence/_index|exact replay checks the coset, every intermediate parity and the complete bank]].

## Valid replacement

For A=(pX-q)^s B of degree at most N,

    A(beta X)=q^s(X-1)^s B(beta X),
    H_beta(B)<=binom(N,s)q^(-s)H_beta(A).

Indeed the coefficient of degree i in B(beta X) is, up to a common sign,
q^(-s) times the sum of earlier coefficients of A(beta X) with weights
binom(i-j+s-1,s-1). Summing their absolute values through degree N-s
gives weights binom(N-j,s)<=binom(N,s). For s=1, H_beta(A) is q times
the total variation of the weighted coefficients of B, with zero at both
ends. It need not dominate (p-q) times their sum.

This is a finite norm counterexample, not a claim about infinite GE paths.
