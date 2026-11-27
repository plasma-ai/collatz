---
name: theory/g0_cycles/shifted_gcd/L2750_crossing_free_rotation
title: "L2750: Crossing-free cycles have coprime rotation count"
desc: "L2750: Crossing-free cycles have coprime rotation count."
tags: []
sources: []
id: "L2750"
statement: "Let delta>=2, B=2^delta, M=B-1 and 0<r=d/M<1 for a positive odd integer d. Let U_i be a primitive closed positive ordinary integer sequence satisfying 2B^k_i U_(i+1)=3U_i+r(B^k_i-1), k_i>=0. Put K for its period and m=sum k_i. If no phase pair at any l>=1 satisfies U_i=B^l U_j-a with r(B^l-1)/3<a<r(B^l-1)/2, then gcd(K,m)=1. With h_i=floor log_B(U_i-r/2), b_i=k_i-h_i+h_(i+1) is a balanced binary rotation word of slope m/K. For V_i=B^(-h_i)(U_i-r/2), the exact equation is B^b_i V_(i+1)=(3/2)V_i+r/(4B^h_i), with phase-dependent forcing."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# L2750: Crossing-free cycles have coprime rotation count

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2750_crossing_free_rotation/_proof|_proof]]: Author-recorded argument for L2750.

***

The argument retains both centers and excludes endpoint coincidences using the exact odd numerator rows. The balanced word does not erase its integer heights.

The [complete argument](_proof.md) gives the hypotheses, deductions and limits.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact evidence]] gives the retained inputs, arithmetic model, scope and single replay command. Its finite checks do not settle a uniform open assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|The research sketch]] states the remaining global bound and the crossing and height obligations. The stated result is complete at author standing; it does not settle the global bound.
