---
name: theory/g1_tower/L3190_prefix_capped_primitive_selection
desc: Exact primitive binary gain with a fixed prefix budget reduces to finitely many planar coset minima, including exclusion of one actual root line.
tags: []
sources: []
id: L3190
statement: |
  Let h be the gauge of a rational polygon C symmetric about zero with
  zero in its interior, let B>=1 be an integer, and let rho be a residue
  modulo 2^B. For each 0<=V<B let h_V be the minimum h over primitive
  integer z with z_1*rho+z_2=2^V modulo 2^(V+1). Then
  S=max_(0<=V<B) 2^V/h_V is the exact maximum gain whose valuation is
  certified below B. For an integer Y congruent to rho modulo 2^B, let
  m_B^nz(Y) be the minimum h over primitive z with z_1*rho+z_2=0 modulo
  2^B and z_1*Y+z_2 nonzero. The maximum, over primitive nonzero-at-Y
  pairs, of 2^min(v_2(z_1*Y+z_2),B)/h(z) equals
  max(S,2^B/m_B^nz(Y)). These minima are attained and can be computed
  exactly by finite lattice-coset enumeration using the facets of C.
  The unrestricted frontier minimum m_B is the minimum of the two
  formal next-bit cosets V=B at residues rho and rho+2^B; this partition
  does not require observing a further parity bit.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T18:10:00Z
updated: 2026-10-26T18:12:18Z
---

# theory/g1_tower/L3190_prefix_capped_primitive_selection

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3190_prefix_capped_primitive_selection/_proof|_proof]]: Parity cosets, polygon line sections and a complete transverse bound give exact finite-prefix selection.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) gives
the complete cosets and finite transverse bounds, including root exclusion.
This is an exact finite optimization theorem, not an asymptotic estimate.

[[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184 supplies the complete-content interpretation when the norm is a carry quotient]].
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/finite_cases|finite cases]]
retain twelve complete polygons, their exhaustive coset certificates and
integer lifts. A primitive $Y$-pair is converted back to the original seed
before testing admissible roots or additional coordinate content.

## How to verify

Read the proof and run the linked finite-case evidence. Its checker verifies
every transverse line allowed by the bound; a reduced basis is not itself
an optimality certificate.

## Roadmap

Finite selection is complete. A cofinal gain that outgrows the integer
ceiling under H1 remains open.
