---
name: theory/models_computation/annular_gluing/L9327_native_nearest_integer_equivalence
title: "Native paths as strict nearest-integer windows"
desc: "An exact equivalence retains positive native sources, their cosets and strict nearest-integer windows."
tags: []
sources: []
id: "L9327"
statement: "Let P>Q>=2 be coprime integers and R=P-Q. Infinite positive integer paths Qy_(n+1)=Py_n+R e_n, e_n in {0,1}, correspond bijectively to real xi>0 such that ||xi(P/Q)^n||<1/P for all n>=0 and the nearest integer m_0 is at least 1. The maps are xi=(y_0+(R/P)sum_(i>=0)e_i(Q/P)^i)/Q and y_n=Qm_n-e_n, where e_n is 1 exactly when xi(P/Q)^n-m_n<0. In the three native Collatz dictionaries one must additionally retain y_0=106 modulo 115 for (P,Q)=(243,128), y_0=g for (9,8), and y_0=139g for (2187,2048), with positive g and the stated positive Collatz state."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Native paths as strict nearest-integer windows

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9327_native_nearest_integer_equivalence/_proof|_proof]]: Exact argument, dependency roles, controls and limits of the stated result.

***

Let P>Q>=2 be coprime integers and R=P-Q. Infinite positive integer paths Qy_(n+1)=Py_n+R e_n, e_n in {0,1}, correspond bijectively to real xi>0 such that ||xi(P/Q)^n||<1/P for all n>=0 and the nearest integer m_0 is at least 1. The maps are xi=(y_0+(R/P)sum_(i>=0)e_i(Q/P)^i)/Q and y_n=Qm_n-e_n, where e_n is 1 exactly when xi(P/Q)^n-m_n<0. In the three native Collatz dictionaries one must additionally retain y_0=106 modulo 115 for (P,Q)=(243,128), y_0=g for (9,8), and y_0=139g for (2187,2048), with positive g and the stated positive Collatz state.

## Scope and verification

The [proof](_proof.md) is author-recorded, tier 0.
No independent review or Lean warrant is claimed. The
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence/_index|exact witness checks]] preserve their finite scope;
they do not establish a uniform comparison-cost bound or Collatz termination.

## Roadmap

The stated proposition is closed at author-recorded scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/_index|The cofinal comparison supplier and whole-bank sketch]]
remain open at the gaps stated there.
