---
name: theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure
title: "L2766: Coalescing covers admit uniform sibling lifting"
desc: "L2766: A stronger interface for the retained 59-state cover and its unbounded sibling lifts."
tags: []
sources: []
id: "L2766"
statement: "In the (delta,d)=(3,5) partial map on positive ordinary U, let C be the 59 signatures (l,a) listed in the proof. For each S(l,a)=(u,8^l u-a) in C, if both paths are positive ordinary and continue forever through exact allowed rows, they eventually coincide at equal clock. The same conclusion holds for every signature (l+2h,64^h a+15*(64^h-1)/63), h>=0. Therefore none of these signatures can describe distinct phases of one primitive cycle. More generally the lifting implication holds for any base signature with the stated eventual-coalescence property."
status: "proved"
depends_on: ["L2755", "L2758"]
tier: 0
created: 2026-10-27T20:32:49Z
updated: 2026-10-28T07:26:05Z
---

# L2766: Coalescing covers admit uniform sibling lifting

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure/_proof|_proof]]: Author-recorded argument for L2766.

***

The key condition is eventual coalescence of any two infinite positive ordinary
paths from the base signature. A cycle-only exclusion without this property
does not automatically transfer to a different predecessor.

[[theory/g0_cycles/shifted_gcd/L10108_zero_shadow_root_reduction/_index|The complete zero-shadow-root cover uses this interface at S(6,67210)]]
and reduces S(6,66280) to six explicit cylinders.
[[theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/_index|Complete residual covers absorb those cylinders through the same coalescence interface]].

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2755_general_sibling_reduction/_index|L2755 supplies the equal-successor sibling identity]]. [[theory/g0_cycles/shifted_gcd/L2758_pair_terminal_families/_index|L2758 supplies the coalescing and odd-zero terminal rules]]. The finite covers and their recurrent ranks are retained mathematical inputs, replayed in the shared evidence.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the complete
base set and the argument for every height of lift. No independent review or
Lean warrant is claimed.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] verifies all 59 complete covers and the two whole-cylinder applications.

## Roadmap

The stated lifting result is complete at author standing.
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/shadow_boundary_rank|The shadow-boundary approach]] retains 98 residual cylinders at three roots and an open rank on complete returns. The lifts are not asserted to cover all states.
