---
name: theory/g0_cycles/shifted_gcd/L11907_geometric_matching_counterfamily
title: "L11907: A complete counterfamily to height-only matching selection"
desc: "Primitive positive rational words pass count, height, complexity and common-height packing tests while every matching-context modulus is far below a phase height."
tags: []
sources: []
id: L11907
statement: "For the fixed constants and full-context moduli of L11906, put H=262144, L_*=239482670968572754134904361577396882254381533957896782229409626828, R0=256/((ab)^3*(ab-4)) and B0=(3Kb/(2a))*R0. There exists a complete primitive positive-closing binary word with counts m,n both divisible by L_*, m>2^H, 2/3<n/m<7/10 and 0<epsilon=(422m+n)-(266m+n)*log2(3)<min(2^(-H),B0/(5*2^40)). Simultaneously at offsets K and K/5, all phases exceed 2^(H-6), their reciprocal sum is below R0, their common reduced denominator is divisible by seven, and for any two distinct phases sharing any full context c with p>=0 past and f>=1 future letters, max(z_i,z_j)>2^45049*M(c). The cyclic factor complexity satisfies p_w(80)>=266721. Consequently N_C(h)<=p_w(2j+1) whenever 2^h<=Q_min(j). This is a nonordinary counterfamily to a sufficient geometric witness supplier, not to ordinary cycle exclusion."
status: proved
tier: 0
depends_on: ["L11906", "L11909"]
created: 2026-10-29T07:59:09Z
updated: 2026-10-29T07:59:09Z
---

# L11907: A complete counterfamily to height-only matching selection

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11907_geometric_matching_counterfamily/_proof|_proof]]: A complete finite block-word construction with a height envelope, overlap-safe matching bound and surviving denominator seven.

***

The [proof](_proof.md) specifies the entire finite word by an explicit
nonempty selection set, including its complete future. It uses no
unproved logarithm estimate and makes no claim to have expanded the
astronomical construction.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906 supplies the context modulus and rational closed-word valuation properties]].
The short-square consequence uses [[theory/g0_cycles/shifted_gcd/L11909_short_square_payment/_index|L11909 for the sufficient height payment]].
The values of L_* and the related count constraints are explained in the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/failed_suppliers|exact count and failed-supplier analysis]].
The proof itself uses L_* only as its displayed positive integer.

**Standing.** Author-recorded, tier 0. Shared executable evidence checks
finite constants and retained controls; it does not replace the existence
argument. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|evidence index specifies the exact replay and its limits]].

## Roadmap

The stated counterfamily is proved at author standing. A universal
source-conditioned witness remains open; [[theory/g0_cycles/shifted_gcd/L11908_unbounded_height_difference_pairs/_index|L11908 shows why retaining actual differences is a live repair]].
