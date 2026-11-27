---
name: theory/models_computation/burst_compression/L9951_origin_index_eight_repair
title: "An origin index of eight with two paid repairs"
desc: "A fixed Thue--Morse window has full rational origin image but no full mod-two image at degree 56; mod-three leading rows and one extra degree repair the finite test."
tags: []
sources: []
id: L9951
statement: |
  For n=8 let epsilon_j=popcount(j) mod 2 and let T and M_D be as in L9950. The free-constant image of M_56 in Z^9 has index exactly eight and rank eight modulo two, despite rational rank nine. There exist nine integral polynomial rows in M_56 with coefficient infinity height 647443973, independent own-degree leading vectors modulo three, independent values at 8/9, and 5 H 3^E 2^597<2^V for the largest norm H of their individually homogenized values, E=4720 and V=8287. At D=57 the actual free-constant image is all Z^9, and a nine-row constant-independent family modulo two has coefficient height 35 and 5 H 3^E 2^618<2^V. Thus full rational origin image need not imply full mod-two image at the same cutoff; this finite obstruction does not preclude paid specialization at that cutoff.
status: proved
tier: 0
depends_on: ["L9950"]
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:29:40Z
---

# An origin index of eight with two paid repairs

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9951_origin_index_eight_repair/_proof|_proof]]: An invertible minor modulo eight and nine actual polynomial lifts certify the complete boundary index.

***

The [finite certificate argument](_proof.md) uses a relaxed modular system
for the lower index bound and explicit integral lifts for the upper bound.
It needs no completeness assertion about a discovery lattice.

**Dependency role.** [[theory/models_computation/burst_compression/L9950_filtered_boundary_and_origin_index/_index|L9950 fixes the free origin coordinates and proves the two boundary certificates]].

**Current verification record.** Author-recorded, tier 0, with [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/evidence/_index|the exact finite evidence and its rerun command]].
This is one fixed window, not a uniform degree or height theorem.

## Roadmap

The finite obstruction and both repairs are complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/_index|the integral-selection sketch states the cofinal gap and coverage limits]].
