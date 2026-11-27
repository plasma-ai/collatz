---
name: theory/models_computation/growing_burst_arithmetic/L8219_binary_nonjump_skew_family
title: "L8219: An unbounded binary non-jump skew family"
desc: "L8219: An unbounded binary non-jump skew family."
tags: []
sources: []
id: "L8219"
statement: "For every integer N>=20 put L=floor(3N/4), d=N+1-L, Q=1-X+X^2-X^3, H=1-X+2X^2-X^3, and let e_j be the binary coefficients of F_N=X^L*H/Q. Set T_(k,i)=e_(N+1+k-i) for0<=k<L,0<=i<=N and Lambda=ker_Z T. There are no polynomials U,V with V(0)!=0, deg U,deg V<=delta<=L+2 and F_N=U/V modulo X^(delta+L+4). The matrix T has rank L, and skew(Lambda)=1/lambda_1(Lambda^*) is at least (7/4)^((L-3)/3)/18, where the dual is in span_R Lambda with the Euclidean norm. Consequently the implication from skew>=exp(cN) to this weak Pade jump, required for all sufficiently large N and every binary word at that N, is false for every0<c<(log(7/4))/4. The family depends on N and is not one infinite positive Collatz orbit."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T01:20:00Z"
updated: 2026-10-29T01:40:10Z
---

# L8219: An unbounded binary non-jump skew family

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8219_binary_nonjump_skew_family/_proof|_proof]]: A rank-three algebraic tail forces an exponentially short dual vector.

***

For every integer N>=20 put L=floor(3N/4), d=N+1-L, Q=1-X+X^2-X^3, H=1-X+2X^2-X^3, and let e_j be the binary coefficients of F_N=X^L*H/Q. Set T_(k,i)=e_(N+1+k-i) for0<=k<L,0<=i<=N and Lambda=ker_Z T. There are no polynomials U,V with V(0)!=0, deg U,deg V<=delta<=L+2 and F_N=U/V modulo X^(delta+L+4). The matrix T has rank L, and skew(Lambda)=1/lambda_1(Lambda^*) is at least (7/4)^((L-3)/3)/18, where the dual is in span_R Lambda with the Euclidean norm. Consequently the implication from skew>=exp(cN) to this weak Pade jump, required for all sufficiently large N and every binary word at that N, is false for every0<c<(log(7/4))/4. The family depends on N and is not one infinite positive Collatz orbit.

Author-recorded, tier0. The [[theory/models_computation/growing_burst_arithmetic/L8219_binary_nonjump_skew_family/_proof|complete argument]] has no independent review or Lean warrant.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/evidence/_index|exact finite evidence]]. Finite checks do not establish an asymptotic result.

## Roadmap

The stated result is complete at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/_index|source-price sketch]] retains the open fixed-source estimate.
