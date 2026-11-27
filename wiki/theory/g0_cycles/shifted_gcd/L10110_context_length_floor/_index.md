---
name: theory/g0_cycles/shifted_gcd/L10110_context_length_floor
title: "L10110: A length-independent closing bound"
desc: "A length-independent closing bound."
tags: []
sources: []
id: L10110
statement: "For every least-period positive ordinary cycle of R_t(u)=3^t*u/2^(t+8)+1/8, t>=11, in the stated ordinary return domain, put m equal to its return period, T=sum t and Lambda=(T+8m)ln2-T ln3. Then 0<Lambda<1.698479421e-10 and m>=992331170."
status: proved
tier: 0
depends_on: ["L10106", "L10109"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T07:52:21Z
---

# L10110: A length-independent closing bound

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10110_context_length_floor/_proof|_proof]]: Exact scope and argument for the author-recorded claim.

***

This is a necessary condition for ordinary closure, uniform in the
return alphabet and period. It is elementary given the retained ordinary
floor; no logarithm lower-bound theorem is used.

**Dependency roles.**
[[theory/g0_cycles/shifted_gcd/L10106_two_sided_length_floor/_index|L10106 gives u>=16874602496]].
[[theory/g0_cycles/shifted_gcd/L10109_context_spacing/_index|L10109 supplies the cumulative population count and convergent reciprocal bound]].

The [proof](_proof.md) gives the argument. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/_index|The shared exact evidence]] retains exact parameters and checks.

**Standing.** Author-recorded, tier 0; no independent examination or Lean warrant.

## Roadmap

The stated conclusion is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/_index|The complete-closing sketch]] records the remaining whole-word divisor and ordinary return obligations. No unrestricted cycle exclusion follows.
