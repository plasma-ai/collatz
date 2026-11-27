---
name: theory/spine_potential/paid_excursion/L11410_arbitrary_width_residue_barrier
title: "L11410: Arbitrary-width residue barrier"
desc: "The periodic character products retain their residual divisibility at every finite width, including their superexponential odd-primary cost."
tags: []
sources: []
id: L11410
statement: |
  For the fixed-base periodic product family of L11402, let
  F=N/Q be its proper reduced generating function, D=deg Q,
  M=D-1, and D_C the order of a coordinate in the character
  circulant cokernel. Every finitely supported integer c with
  R_i(c)=0 for i<M satisfies sum_(i>=0)R_i(c)z^i=s z^M/Q(z)
  with s=R_M(c) and D_C|s, independently of the width of c.
  If s=0 it is a global annihilator; otherwise delta(c)>=|s|>=D_C.
  Along this family nu_2(D_C)=nu_2((ell+3)/2), and
  log(oddpart(D_C))/M tends to infinity.
status: proved
tier: 0
depends_on: ["L11402"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T16:46:16Z
---

# L11410: Arbitrary-width residue barrier

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11410_arbitrary_width_residue_barrier/_proof|_proof]]: The periodic character products retain their residual divisibility at every finite width, including their superexponential odd-primary cost.

***

This author-recorded extension uses [[theory/spine_potential/paid_excursion/L11402_filtered_binary_kernel_barrier/_index|the filtered periodic product construction]]. It obstructs a residue-only supplier at every finite target position; it does not obstruct all positive-source filters.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/evidence/_index|exact local evidence]] recomputes the finite
witnesses and controls. It supplies no asymptotic estimate or independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/_index|whole-source sketch and remaining conic price]]
distinguishes this finite result from the unproved native exclusions and L529.
