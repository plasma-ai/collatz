---
name: theory/models_computation/L12890_source_scale_kernel_obstruction
title: "L12890: Exact obstruction for two source-scale rows"
desc: "Two progression certificates remove the scale coefficients on ten profiles; a derived 175-pattern envelope rules out strict height decrease."
tags: []
sources: []
id: "L12890"
statement: "For each r=8,...,12 and each cyclic source word P^2 Q P^r Q^3 or P^3 Q^2 P^r Q, where P=12122 and Q=1212122, form the exact rational cycle x_i=c_i/D and rounding rows at q=1,2,3,4,8,9,16,27,2^(8r),3^(5r) using residues c_i D^(-1) modulo q. No rational linear combination of these rows with forcing g_i=-2^d_i, integral d_i>=0, and positive b_i=a_i-d_i+d_(i+1) yields y_i=-U_i/2^d_i with every y_i<max_j x_j. In fact the two scale coefficients must vanish, and the remaining seven-phase envelope has exactly 175 normalized native digit patterns, none strictly decreasing on these ten profiles. Also, the full three-letter P/Q context system with every digit in {0,1} has 7182 consistent load vectors, and no realizing code strictly lowers the maximum on P^2 Q P^8 Q^3. These are finite-domain obstructions, not ordinary-cycle exclusions or theorems for other moduli, arbitrary digits or unbounded r."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T22:43:44Z
updated: 2026-10-29T22:43:44Z
---

# L12890: Exact obstruction for two source-scale rows

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12890_source_scale_kernel_obstruction/_proof|_proof]]: Power-digit progressions annihilate the two scale coefficients; native graph distances bound the remaining finite envelope.

[[theory/models_computation/L12890_source_scale_kernel_obstruction/evidence/_index|evidence/]]: Exact rerunnable author checks for L12890, with the finite scope separated from its mathematical reduction.

***

For each r=8,...,12 and each cyclic source word P^2 Q P^r Q^3 or P^3 Q^2 P^r Q, where P=12122 and Q=1212122, form the exact rational cycle x_i=c_i/D and rounding rows at q=1,2,3,4,8,9,16,27,2^(8r),3^(5r) using residues c_i D^(-1) modulo q. No rational linear combination of these rows with forcing g_i=-2^d_i, integral d_i>=0, and positive b_i=a_i-d_i+d_(i+1) yields y_i=-U_i/2^d_i with every y_i<max_j x_j. In fact the two scale coefficients must vanish, and the remaining seven-phase envelope has exactly 175 normalized native digit patterns, none strictly decreasing on these ten profiles. Also, the full three-letter P/Q context system with every digit in {0,1} has 7182 consistent load vectors, and no realizing code strictly lowers the maximum on P^2 Q P^8 Q^3. These are finite-domain obstructions, not ordinary-cycle exclusions or theorems for other moduli, arbitrary digits or unbounded r.

This is an author-recorded result, tier 0. No independent review or formal verification is asserted. The [_proof.md](_proof.md) gives the argument; the [evidence description](evidence/_index.md) specifies exact checks and their limits.

**Context.** [[theory/models_computation/L9732_coupled_exponent_transfers/_index|L9732 gives the coupled-transfer and rational-flattening interface]]. The proof here is self-contained and does not consume a stronger ordinary-source selector.

## Roadmap

The stated result is proved at author scope. [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/kernel_smoothing|The source-selector analysis records the remaining coverage gap and the tested repairs]].
