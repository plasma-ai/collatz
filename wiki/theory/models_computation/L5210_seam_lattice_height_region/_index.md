---
name: theory/models_computation/L5210_seam_lattice_height_region
title: "L5210: exact lattice and complete height regions"
desc: "Every phase bound intersects one exact parity progression; cyclic closure retains its odd conductor, and shared integer arcs pay an exponential size cost."
tags: []
sources: []
id: L5210
statement: "For positive odd m, odd s, a binary word of length L>=1, and exclusive integer caps C_j>=1 at every phase j=0,...,L, write its affine prefixes x_j=(A_j x+B_j)/Q_j with Q_j=2^j and A_j=m^(number of ones before j). Exactly the integer inputs realizing the literal word and satisfying 0<x_j<C_j form [l,u] intersected with rho+2^L Z, where rho=-B_L A_L^(-1) modulo 2^L, l=max_j ceil((Q_j-B_j)/A_j), and u=min_j floor((Q_j(C_j-1)-B_j)/A_j). Their number is max(0,1+floor((u-l-((rho-l) mod 2^L))/2^L)). If a full word has D=2^L-A_L nonzero and unit-offset numerator B_1, its cyclic point at odd offset s is integral exactly when |D|/gcd(|D|,B_1) divides s. Two distinct positive integer starts x<n realizing the same L letters satisfy 2^L dividing n-x and 2^L<n."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:10:00Z
updated: 2026-10-27T11:21:35Z
---

# L5210: exact lattice and complete height regions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5210_seam_lattice_height_region/_proof|_proof]]: Every phase bound intersects one exact parity progression; cyclic closure retains its odd conductor, and shared integer arcs pay an exponential size cost.

***

**Standing.** Author-recorded tier 0. The [proof](_proof.md) uses integer
and rational arithmetic only. Its interval count is exact, not a density
estimate. The conductor condition handles integer closure; positivity and
every height cap remain separate conditions.

For an insertion at source phase i use C_0=C_L=n_i and internal
caps C_j=M. These are the original strict seam bounds and full maximum,
not a box chosen independently of the word. The
[[research/models_computation/finite_binary_carry_surgery/lattice_height_regions|calibration]] includes rational unit
cycles through 19/5 and 5/7, their offset clearings, all four native integer
controls, and empty and nonempty regions in one integral source.

## Verification

From the repository root run

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The evidence rebuilds each progression, interval and conductor and checks
every candidate input by literal iteration. It also tests shared-parity
arc divisibility directly. The general formulas rest on the written proof.

## Roadmap

The formulas describe every individual seam candidate. They do not force
compatible candidates around a whole cyclic source. That global supplier
is [[theory/models_computation/L5212_balanced_seam_supplier/_index|open in the integer seam graph]].
