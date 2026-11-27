---
name: theory/g0_cycles/shifted_gcd/L10111_binary_context_floor
title: "L10111: A binary valley and period floor"
desc: "A binary valley and period floor."
tags: []
sources: []
id: L10111
statement: "Every least-period positive ordinary return cycle with letters t in {13,14} has minimum u>2^154, Lambda<7.006948989e-46, and return period m>=168434045292995556058742473466917631816142893."
status: proved
tier: 0
depends_on: ["L10106", "L10109", "L10110"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T07:52:21Z
---

# L10111: A binary valley and period floor

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10111_binary_context_floor/_proof|_proof]]: Exact scope and argument for the author-recorded claim.

***

The stronger binary capping counts letters 13 and 14 as one
residue at every depth at most eighteen. The conclusion is a necessary
condition for closure; it is not an exclusion of arbitrary binary words.

**Dependency roles.**
[[theory/g0_cycles/shifted_gcd/L10106_two_sided_length_floor/_index|L10106 supplies the initial phase floor]];
[[theory/g0_cycles/shifted_gcd/L10110_context_length_floor/_index|L10110 supplies a period long enough that the finite valley neighborhoods cannot overlap]];
[[theory/g0_cycles/shifted_gcd/L10109_context_spacing/_index|L10109 supplies the exact capped count and reciprocal majorant]].

The [proof](_proof.md) gives the argument. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/_index|The shared exact evidence]] retains exact parameters and checks.

**Standing.** Author-recorded, tier 0; no independent examination or Lean warrant.

## Roadmap

The stated conclusion is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/_index|The complete-closing sketch]] records the remaining whole-word divisor and ordinary return obligations. No unrestricted cycle exclusion follows.
