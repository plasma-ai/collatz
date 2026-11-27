---
name: theory/g0_cycles/shifted_gcd/L10114_uniform_floor_spacing_barrier
title: "L10114: Closed rational controls for full pair spacing and uniform floors"
desc: "Closed rational controls for full pair spacing and uniform floors."
tags: []
sources: []
id: L10114
statement: "There exist least-period positive rational closed return words R_t(u)=3^t*u/2^(t+8)+1/8, t>=11, such that all u_i>2^512, all 8u_i-1>68419308663, and every distinct pair satisfies abs(u_i-u_j)>2^v2(u_i-u_j)*3^v3(u_i-u_j). These words fail an exponent-dependent ordinary floor u_i>=2^(t_i+5), so they are not ordinary return cycles. This is a barrier only to exclusion using exact rational closure, full two-prime pair spacing and the stated uniform floors."
status: proved
tier: 0
depends_on: ["L2759", "L2760", "L10106"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T07:52:21Z
---

# L10114: Closed rational controls for full pair spacing and uniform floors

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10114_uniform_floor_spacing_barrier/_proof|_proof]]: Exact scope and argument for the author-recorded claim.

***

A finite probabilistic existence argument keeps the exact closing
equation while enforcing all pair inequalities at once. Its unique large
letter is also the exact point where ordinary phasewise size fails.

**Dependency roles.**
[[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_index|L2759 supplies the physical return words]];
[[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|L2760 supplies their rational cyclic realization and exact local valuation domains]].
[[theory/g0_cycles/shifted_gcd/L10106_two_sided_length_floor/_index|L10106 identifies the uniform and exponent-dependent ordinary floors whose scopes the construction separates]].

The [proof](_proof.md) gives the argument. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/_index|The shared exact evidence]] retains exact parameters and checks.

**Standing.** Author-recorded, tier 0; no independent examination or Lean warrant.

## Roadmap

The stated conclusion is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/_index|The complete-closing sketch]] records the remaining whole-word divisor and ordinary return obligations. No unrestricted cycle exclusion follows.
