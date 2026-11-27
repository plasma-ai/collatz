---
name: theory/models_computation/growing_burst_arithmetic/L8215_reversed_jet_constructor
title: "L8215: A useful binary row from reversed-jet congruences"
desc: "A useful binary row from reversed-jet congruences."
tags: []
sources: []
id: "L8215"
statement: "Let p>q>=2 be coprime integers, R=p-q, beta=q/p, N>=1, L>=1, b=N+1, and let qy_(j+1)=py_j+R epsilon_j be a positive integer path through b+L with binary epsilon. Let Lambda consist of integer polynomials A of degree at most N whose epsilon-convolution vanishes at b,...,b+L-1. For H>=1 put k=min(N,floor(log_p H)), and for 0<=j<=k let t_j be the least nonnegative integer with p^(t_j+j+1)R^j>Hq^(N+1). Define J_j(A)=sum_(i=0)^(N-j) binom(N-i,j)a_i p^(N-i-j)q^i. If A is a nonzero element of Lambda, ||A||_1<=H<Rq^L, and p^t_j divides J_j(A) for every j<=k, then A=(pX-q)^s B for an integer B in Lambda with B(beta) nonzero, (p/q)^(N+1)|B(beta)|>||B||_1, and q^L<=|sum b_i y_(N+1-i)|<=(y_0+1)(p/q)^(N+1)H_beta(B)<=(y_0+1)(p/q)^(N+1)H. Here H_beta(B)=sum |b_i|beta^i. The jet congruences alone have index p^(sum t_j) in Z^(N+1)."
status: "proved"
tier: 0
depends_on: ["L8209", "L8210"]
created: "2026-10-28T23:15:00Z"
updated: 2026-10-28T23:26:11Z
---

# L8215: A useful binary row from reversed-jet congruences

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8215_reversed_jet_constructor/_proof|_proof]]: Complete argument at the stated finite scope.

***

Let p>q>=2 be coprime integers, R=p-q, beta=q/p, N>=1, L>=1, b=N+1, and let qy_(j+1)=py_j+R epsilon_j be a positive integer path through b+L with binary epsilon. Let Lambda consist of integer polynomials A of degree at most N whose epsilon-convolution vanishes at b,...,b+L-1. For H>=1 put k=min(N,floor(log_p H)), and for 0<=j<=k let t_j be the least nonnegative integer with p^(t_j+j+1)R^j>Hq^(N+1). Define J_j(A)=sum_(i=0)^(N-j) binom(N-i,j)a_i p^(N-i-j)q^i. If A is a nonzero element of Lambda, ||A||_1<=H<Rq^L, and p^t_j divides J_j(A) for every j<=k, then A=(pX-q)^s B for an integer B in Lambda with B(beta) nonzero, (p/q)^(N+1)|B(beta)|>||B||_1, and q^L<=|sum b_i y_(N+1-i)|<=(y_0+1)(p/q)^(N+1)H_beta(B)<=(y_0+1)(p/q)^(N+1)H. Here H_beta(B)=sum |b_i|beta^i. The jet congruences alone have index p^(sum t_j) in Z^(N+1).

This is author-recorded, tier 0. The [proof](_proof.md)
has no independent review or Lean warrant.

**Dependency roles.** [[theory/models_computation/growing_burst_arithmetic/L8209_binary_root_removal/_index|L8209 keeps every exact-root quotient integral and in the same kernel]]; [[theory/models_computation/growing_burst_arithmetic/L8210_binary_directional_source_price/_index|L8210 supplies the positive-source price once the strict point inequality holds]].

## How to verify

Read the complete argument and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/evidence/_index|exact finite
replay of source lifts, original banks, jet indices and counterexamples]].
Finite checks do not supply an unbounded source estimate.

## Roadmap

The stated proved result has no remaining obligation at author standing.
The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/_index|source-direction sketch]] retains the missing useful-row
construction and the full native Gamma estimate.
