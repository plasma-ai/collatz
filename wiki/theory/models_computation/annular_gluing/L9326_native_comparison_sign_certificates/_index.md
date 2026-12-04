---
name: theory/models_computation/annular_gluing/L9326_native_comparison_sign_certificates
title: "Real sign certificates for native comparisons"
desc: "Localization and nonnegative completion give sufficient sign guards and a general strict integer-dividend price."
tags: []
sources: []
id: "L9326"
statement: "Let P>Q>=2 be coprime integers, R=P-Q, u=Q/P, and F_N=sum_(i<N)e_i X^i with e_i in {0,1}. Let A,B be integer polynomials, B nonzero, of pair degree d<N, with BF_N=A modulo X^N. Put H=sum|b_j|. If B(u)!=0, the exceptional source rho=-R A(u)/(P B(u)) satisfies |rho+(R/P)F_N(u)|<H u^N/|B(u)|. Thus |B(u)|>H u^N excludes rho>=1. Alternatively, if B=b_0-sum_(j>=1)c_j X^j, b_0>0, c_j>=0, and sum c_j u^j<b_0, then B(u)>0 and A(u)>=0. Either condition makes D=P y P^d B(u)+R P^d A(u) nonzero for every positive integer y. Independently of these guards, on a legal native path Q^N divides D and |D|<(y+1)T, where T=P sum_j |b_j|Q^jP^(d-j); whenever D!=0 this gives y+1>Q^N/T."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Real sign certificates for native comparisons

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9326_native_comparison_sign_certificates/_proof|_proof]]: Exact argument, dependency roles, controls and limits of the stated result.

***

Let P>Q>=2 be coprime integers, R=P-Q, u=Q/P, and F_N=sum_(i<N)e_i X^i with e_i in {0,1}. Let A,B be integer polynomials, B nonzero, of pair degree d<N, with BF_N=A modulo X^N. Put H=sum|b_j|. If B(u)!=0, the exceptional source rho=-R A(u)/(P B(u)) satisfies |rho+(R/P)F_N(u)|<H u^N/|B(u)|. Thus |B(u)|>H u^N excludes rho>=1. Alternatively, if B=b_0-sum_(j>=1)c_j X^j, b_0>0, c_j>=0, and sum c_j u^j<b_0, then B(u)>0 and A(u)>=0. Either condition makes D=P y P^d B(u)+R P^d A(u) nonzero for every positive integer y. Independently of these guards, on a legal native path Q^N divides D and |D|<(y+1)T, where T=P sum_j |b_j|Q^jP^(d-j); whenever D!=0 this gives y+1>Q^N/T.

## Scope and verification

The [proof](_proof.md) is author-recorded, tier 0.
No independent review or Lean warrant is claimed. The
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence/_index|exact witness checks]] preserve their finite scope;
they do not establish a uniform comparison-cost bound or Collatz termination.

## Roadmap

The stated proposition is closed at author-recorded scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/_index|The cofinal comparison supplier and whole-bank sketch]]
remain open at the gaps stated there.
