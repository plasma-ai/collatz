---
name: theory/g0_cycles/shifted_gcd/L10108_zero_shadow_root_reduction
title: "L10108: Coalescence reduces the two zero-shadow roots"
desc: "One complete first-repeat cover enters held coalescing states; the other leaves six cylinders at three explicit signatures."
tags: []
sources: []
id: L10108
statement: "In the (delta,d)=(3,5) partial map on positive ordinary U, use S(l,a)=(u,8^l*u-a). If both paths from S(6,67210) continue forever through exact allowed rows, they eventually coincide at equal clock. The same holds for S(6+2h,64^h*67210+15*(64^h-1)/63) for every h>=0, so none describes distinct phases of one primitive cycle. Two infinite positive allowed paths from S(6,66280) either eventually coincide at equal clock or reach S(3,215), S(2,40), or S(2,60); the retained complete partition has exactly six remaining cylinders, two for each signature."
status: proved
tier: 0
depends_on: ["L2766"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T07:26:05Z
---

# L10108: Coalescence reduces the two zero-shadow roots

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10108_zero_shadow_root_reduction/_proof|_proof]]: Independent physical-row replay reduces the two roots to held states and three residual signatures.

***

The exact partitions stop at first repeats. Their useful consequence comes
from identifying targets already covered by a whole-path theorem, rather
than treating a first repeat as a closed component.

**Dependency role.** [[theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure/_index|L2766 supplies coalescence at the three held target signatures and its general sibling-lifting implication]].
The [proof](_proof.md) combines that interface with complete input-cylinder
coverage. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/evidence/_index|The exact evidence]]
replays both partitions independently of their producer.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant
is claimed. The finite certificate proves the base reduction; the held
sibling identity supplies its unbounded lift.

## Roadmap

The stated reduction is complete at author standing.
[[theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/_index|Complete covers at the three residual signatures absorb all six remaining cylinders]],
giving coalescence at S(6,66280) and every sibling lift too. Other roots
and cells remain open in
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/_index|the complete-return continuation]].
No all-cell exclusion follows.
