---
name: theory/g0_cycles/shifted_gcd/L10109_context_spacing
title: "L10109: Context spacing for ordinary cyclic phases"
desc: "Context spacing for ordinary cyclic phases."
tags: []
sources: []
id: L10109
statement: "For ordinary integer phases following the same allowed exponent prefix in a fixed shifted cell, their difference is divisible by two to the sum of those exponents. Distinct phases of a least-period positive ordinary cycle obey the corresponding real spacing. In the return component R_t(u)=3^t*u/2^(t+8)+1/8, t>=11, let f_A(r) be the capped future count defined in the proof for alphabet A. Then the number of phases u<=2^r is at most f_A(r), for A={11,12,...} or A={13,14}. The resulting ordered reciprocal-sum bound is independent of the least period."
status: proved
tier: 0
depends_on: ["L2731", "L2759"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T07:52:21Z
---

# L10109: Context spacing for ordinary cyclic phases

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10109_context_spacing/_proof|_proof]]: Exact scope and argument for the author-recorded claim.

***

The ordinary-integer condition acts on a difference of two phases of
one cycle. It is not a claim that odd-denominator rational or arbitrary
2-adic phases satisfy the real inequality. A repeated word must first be
reduced to its least return period.

**Dependency roles.**
[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 supplies the exact cell row]].
[[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_index|L2759 supplies the return map and its exact input domain]].

The [proof](_proof.md) gives the argument. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/_index|The shared exact evidence]] retains exact parameters and checks.

**Standing.** Author-recorded, tier 0; no independent examination or Lean warrant.

## Roadmap

The stated conclusion is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/_index|The complete-closing sketch]] records the remaining whole-word divisor and ordinary return obligations. No unrestricted cycle exclusion follows.
