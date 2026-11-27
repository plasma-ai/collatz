---
name: theory/models_computation/L5216_contracting_block_extraction
title: "L5216: integer extraction from contracting blocks"
desc: "Cancelling rotation defects transfer the full odd divisor, and an intact minimum block gives strict complete maximum descent."
tags: []
sources: []
id: L5216
statement: "Let s be a positive odd integer and u a binary word of length l with h>=1 ones, A=3^h, Q=2^l and D=Q-A>0. Write N_v for the unit-offset affine numerator of any word v and rho_t(u) for rotation by t letters. Let w=v_0...v_(r-1), r>=2, with every v_j of type (l,h), and choose cuts 0<=t_j<l so N_(v_j)=N_(rho_(t_j)(u))+delta_j. Set alpha_t=3^(number of ones before t)*2^(-t) modulo D and Lambda=sum_j alpha_(t_j); when D=1 the congruence conditions are automatic. Suppose sum_j delta_j=0 modulo D and gcd(Lambda,D)=1. If w is a positive integer T_s cycle, where T_s(n)=n/2 for even n and (3n+s)/2 for odd n, then u is a positive integer cycle of the same map. If some v_b is exactly rho_(t_b)(u), its numerator is minimal among all actual N_(v_j), and those numerators are not all equal, then the full maximum of u is strictly smaller than that of w. The displayed excesses satisfy E_w=r E_u for E=2*(odd count)-(length)."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:00:49Z
updated: 2026-10-27T16:07:22Z
---

# L5216: integer extraction from contracting blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5216_contracting_block_extraction/_proof|_proof]]: The full odd congruence and an intact minimum block jointly imply integer maximum descent.

***

**Standing.** Author-recorded tier 0. The [proof](_proof.md) establishes
both literal integer transfer and strict maximum descent under the stated
source decomposition. It does not force that decomposition in an arbitrary
unit cycle.

[[research/models_computation/finite_binary_carry_surgery/block_extraction|The block-extraction analysis]]
gives the nonunit-coefficient failure, a genuine cancelling-defect example,
and the limits of complete factor extraction. The relation to
[[theory/models_computation/L5206_full_copy_height_obstruction/_index|the complete-copy height obstruction]]
is directional: extraction removes the larger concatenation and retains its
smaller base cycle.

## Verification

The weighted-average and congruence arguments prove the general implication.
From the repository root, the finite checks run with

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

They include every prescribed opposite-swap pair through base length nine,
literal parities and complete carry boundaries for the named examples.

## Roadmap

The conditional theorem is proved. A source-dependent argument forcing its
simultaneous congruence and intact-block hypotheses remains open.
