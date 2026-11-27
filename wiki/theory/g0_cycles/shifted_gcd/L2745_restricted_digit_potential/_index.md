---
name: theory/g0_cycles/shifted_gcd/L2745_restricted_digit_potential
title: "L2745: Fixed digit potentials on the exact all-phase domain"
desc: "L2745: Fixed digit potentials on the exact all-phase domain."
tags: []
sources: []
id: "L2745"
statement: "Fix delta>=2, M=2^delta-1 and 0<q<M with gcd(q,6M)=1. On positive ordinary integers u coprime to q, use the exact edges 2^(1+delta*k)v=3u+q*(2^(delta*k)-1)/M, k>=0. For fixed W, w(0)=0 and real a,w, let F(u)=sum_(j>=0) w(floor(u/2^j) mod 2^W) and P(u)=a bit_length(u)+F(u)+R(u), with R of finite image. If P is nonincreasing on every edge above a fixed threshold, then a=0 and F is a bounded finite-image boundary term. Therefore P cannot strictly decrease on every k=1 edge. The conclusion also holds for periodic position weights with each zero-window weight equal to zero and for windows of the physical numerator n=2Mu-q. A bounded infinite-image R instead rules out uniform positive decrease."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# L2745: Fixed digit potentials on the exact all-phase domain

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2745_restricted_digit_potential/_proof|_proof]]: Author-recorded argument for L2745.

***

The proof constructs arbitrarily long exact ordinary inverse chains with the same q and retains arbitrary high binary digits. It derives the finite-window obstruction on the restricted map itself.

The [complete argument](_proof.md) gives the hypotheses, deductions and limits.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact evidence]] gives the retained inputs, arithmetic model, scope and single replay command. Its finite checks do not settle a uniform open assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|The research sketch]] states the remaining global bound and the crossing and height obligations. The stated result is complete at author standing; it does not settle the global bound.
