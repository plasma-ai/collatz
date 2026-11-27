---
name: theory/g0_cycles/shifted_gcd/L2734_rotation_defects
title: "L2734: Full-rotation defects and unit cancellation"
desc: "L2734: Full-rotation defects and unit cancellation."
tags: []
sources: []
id: L2734
statement: "In the notation of L2731, suppose two full rotations agree outside windows A and B of common length r and exponent sum s. If P is the preceding exponent sum and ell the number of following letters, then T(w)-T(wprime)=2^P 3^ell Delta, where Delta=(C(A)-C(B))/(2M) is an integer divisible by tau and |Delta|<=((2^(s-r)-1)/M)(3^(r-1)-2^(r-1)). If the window is a swap (1,H+1) versus (H+1,1), then tau=1. In particular tau=1 for e_j=1+H(floor((j+1)m/K)-floor(jm/K)) whenever 0<m<K and gcd(m,K)=1, if D>0. At any subword (1,H+1), its three consecutive cyclic T values A,B,C satisfy tau=gcd(B-A,C-B)."
status: proved
tier: 0
depends_on: [L2731]
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# L2734: Full-rotation defects and unit cancellation

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2734_rotation_defects/_proof|_proof]]: Author-recorded argument for L2734, with its hypotheses and limitations.

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 supplies the common cyclic gcd and the numerator normalization]]. The [proof](_proof.md) requires two full rotations. Arbitrary intermediate swaps need not share tau. [[theory/g0_cycles/shifted_gcd/L2733_one_two_block_exclusion/_index|L2733 turns tau=1 into the target inequality for the floor-coded family]], with its logarithm-source qualification; that additional consequence is not part of the elementary defect identity.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** Read the argument on this card and its companion page, where present. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared exact evidence]] states the exact finite checks and their single command; those checks do not prove an open uniform assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|the shifted-gcd research sketch]] records the remaining global obligation and the tested repairs. The stated result is complete at author standing; it does not settle the global target.
