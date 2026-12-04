---
name: theory/models_computation/unit_return_trace/L8159_wide_pair_sieve_witnesses
title: "Wide positive rational profiles survive the pair and prime tests"
desc: "Wide positive rational profiles survive the pair and prime tests."
id: "L8159"
statement: "There exist two primitive positive rational dyadic 3x+1 cyclic profiles with r=306, A=485, D=2^485-3^306>0, all phases greater than 1025, and odd integral rotation numerators C_i=Dx_i. Every distinct pair satisfies |C_i-C_j|>D*2^v2(C_i-C_j)*3^v3(C_i-C_j). The first profile satisfies the stronger inequality with 3D and gcd(C_0,D)=1. The second has gcd(C_0,D)=929 and hence passes the actual determinant-prime condition C_0=0 mod 929, while its original-input denominator is D/929>1. The exact words are retained as the two evidence assets. These profiles refute sufficiency of the stated necessary-condition suite, not the Collatz conjecture."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Wide positive rational profiles survive the pair and prime tests

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8159_wide_pair_sieve_witnesses/_proof|_proof]]: Exact argument, finite certificates, and scope.

***

There exist two primitive positive rational dyadic 3x+1 cyclic profiles with r=306, A=485, D=2^485-3^306>0, all phases greater than 1025, and odd integral rotation numerators C_i=Dx_i. Every distinct pair satisfies |C_i-C_j|>D*2^v2(C_i-C_j)*3^v3(C_i-C_j). The first profile satisfies the stronger inequality with 3D and gcd(C_0,D)=1. The second has gcd(C_0,D)=929 and hence passes the actual determinant-prime condition C_0=0 mod 929, while its original-input denominator is D/929>1. The exact words are retained as the two evidence assets. These profiles refute sufficiency of the stated necessary-condition suite, not the Collatz conjecture.

The full local equations and ordinary-height floor survive in both witnesses. The unresolved input is a correlated word/lattice estimate, not another copy of these separate inequalities.

## Evidence and standing

Author-recorded tier 0. [[theory/models_computation/unit_return_trace/L8159_wide_pair_sieve_witnesses/_proof|The proof gives the argument and its exact hypotheses]].
[[research/models_computation/unit_return_trace/height_carry/evidence/_index|The shared evidence reconstructs the finite certificates and exact controls]].
No independent review or Lean warrant is asserted. Any use of the effective
irrationality measure retains the published-source qualification stated on L328.

## Roadmap

The stated result is complete at author level.
[[research/models_computation/unit_return_trace/height_carry/_index|The complete cycle-exclusion sketch marks the remaining wide-word and signed-boundary gap]].
