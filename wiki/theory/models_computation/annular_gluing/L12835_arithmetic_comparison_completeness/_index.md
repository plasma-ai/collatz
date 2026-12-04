---
name: theory/models_computation/annular_gluing/L12835_arithmetic_comparison_completeness
title: "Arithmetic comparison completeness and stable integer roots"
desc: "Affordable adjacent comparisons with an integer-root guard are complete for per-word native exclusion; stable positive integer alignment remains the exclusion itself."
tags: []
sources: []
id: "L12835"
statement: "Let P>Q>=2 be coprime, Q a power of2, P<Q^2, and R=P-Q. Fix any subset S of the positive integers. For each infinite binary word e let z=-(R/P) sum_(i>=0) e_i(Q/P)^i in Z_2. A comparison at length N consists of integral A,B, B nonzero, degrees<=d<N and B F_N-A divisible by X^N. Set U=P^d B(Q/P), V=P^d A(Q/P), T=P sum_j |b_j|Q^jP^(d-j). Admit a row with (U,V) nonzero if U=0 or -RV/(PU) is not in S, with price Q^N/T; admit an evaluated independent pair with price Q^N/max(T_1,T_2). These valid certificate prices are unbounded if and only if z is not in S. More precisely, polynomial-height comparisons of degree floor(theta N), 1/2<theta<log(Q)/log(P), can be chosen at every sufficiently large N with (U,V)!=(0,0) and raw price tending to infinity. Any such choices either have infinitely many guarded rows or changes of consecutive roots, the latter giving independent pairs with the shifted preceding row, or eventually have one constant root Y in S, in which case z=Y and Y follows the entire word as a positive integer native path. Conversely z=Y in S forces eventual root Y and bounds every valid certificate price by Y+1. For (P,Q)=(9,8),(243,128),(2187,2048), the rows may have l1 norm at most (floor(2N/3)+1)^2 and degree floor(2N/3), and the certificates may be cleared at the common degree floor(3N/4) for N>=12."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:57:03Z
---

# Arithmetic comparison completeness and stable integer roots

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L12835_arithmetic_comparison_completeness/_proof|_proof]]: Exact argument, dependency roles, controls and limits of the stated result.

***

Let P>Q>=2 be coprime, Q a power of2, P<Q^2, and R=P-Q. Fix any subset S of the positive integers. For each infinite binary word e let z=-(R/P) sum_(i>=0) e_i(Q/P)^i in Z_2. A comparison at length N consists of integral A,B, B nonzero, degrees<=d<N and B F_N-A divisible by X^N. Set U=P^d B(Q/P), V=P^d A(Q/P), T=P sum_j |b_j|Q^jP^(d-j). Admit a row with (U,V) nonzero if U=0 or -RV/(PU) is not in S, with price Q^N/T; admit an evaluated independent pair with price Q^N/max(T_1,T_2). These valid certificate prices are unbounded if and only if z is not in S. More precisely, polynomial-height comparisons of degree floor(theta N), 1/2<theta<log(Q)/log(P), can be chosen at every sufficiently large N with (U,V)!=(0,0) and raw price tending to infinity. Any such choices either have infinitely many guarded rows or changes of consecutive roots, the latter giving independent pairs with the shifted preceding row, or eventually have one constant root Y in S, in which case z=Y and Y follows the entire word as a positive integer native path. Conversely z=Y in S forces eventual root Y and bounds every valid certificate price by Y+1. For (P,Q)=(9,8),(243,128),(2187,2048), the rows may have l1 norm at most (floor(2N/3)+1)^2 and degree floor(2N/3), and the certificates may be cleared at the common degree floor(3N/4) for N>=12.

## Standing and evidence

The [proof](_proof.md) is author-recorded, tier 0. No independent review or Lean warrant is claimed. [[research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/evidence/_index|The exact executable evidence]] checks the retained finite witnesses; the general conclusions depend on the written argument.

## Roadmap

The stated proposition is closed at author-recorded scope. [[research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/_index|The native-exclusion and original-bank applications]] retain their separate open obligations.
