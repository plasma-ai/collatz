---
name: theory/g0_cycles/shifted_gcd/L10112_residual_coalescence
title: "L10112: The three residual signatures coalesce"
desc: "Complete ordinary input covers absorb three residual signatures and exclude the remaining zero-shadow root and all its sibling lifts."
tags: []
sources: []
id: L10112
statement: "In the (delta,d)=(3,5) partial map on positive ordinary integers U, with n=14U-5 and allowed exact exponents e=1 modulo three, write S(l,a)=(u,8^l*u-a). If both paths from any of S(3,215), S(2,40), S(2,60), or S(6,66280) continue forever, they eventually coincide at equal clock. The same holds for S(6+2h,64^h*66280+15*(64^h-1)/63) for every integer h>=0. None of these pairs can consist of distinct phases of one primitive positive ordinary cycle."
status: proved
tier: 0
depends_on: ["L2766", "L10108"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T07:26:05Z
---

# L10112: The three residual signatures coalesce

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/_proof|_proof]]: Exact physical-row partitions reduce all three signatures to two held coalescence consumers.

[[theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/evidence/_index|evidence/]]: Complete replay of 43 disjoint input cylinders and their six coalescing exits.

***

The three complete covers have 43 leaves: 37 forced rejections and six
equal-clock transitions to S(3,295) or S(4,1575). They cover every ordinary
input, without a bound on its size. No unresolved cylinder is used as an
exclusion.

**Dependency roles.**
[[theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure/_index|L2766 supplies eventual coalescence at both target states and the general sibling-lifting identity]].
[[theory/g0_cycles/shifted_gcd/L10108_zero_shadow_root_reduction/_index|L10108 reduces the root S(6,66280) to these three signatures or earlier coalescence]].

The [proof](_proof.md) records the six transitions and the complete-domain
argument. The [evidence](evidence/_index.md) replays both physical paths on
each exact dyadic cylinder using a separate implementation of the row
equation.

**Standing.** Author-recorded, tier 0. The separate replay is an author
check, not an independent examination. No Lean warrant is claimed.

## Roadmap

The stated coalescence and its sibling family are complete at author
standing. The other roots, zero-offset levels and cells remain outside
this result; the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/_index|closing-depth argument retains their remaining ordinary closing obligations]].
