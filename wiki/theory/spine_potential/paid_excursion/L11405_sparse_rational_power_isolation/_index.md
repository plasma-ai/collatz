---
name: theory/spine_potential/paid_excursion/L11405_sparse_rational_power_isolation
title: "L11405: Sparse rational-power isolation"
desc: "A nonzero integer polynomial value at a positive rational greater than one has a degree-independent lower bound in its coefficient mass."
tags: []
sources: []
id: L11405
statement: |
  Let p>q>=1 be coprime integers and rho=p/q. Choose an integer
   A>=2 with rho^A>=p. For an integer L>=1 choose an integer B_L>=1
   with rho^B_L>=2L, and set G_L=B_L(A^(L-1)-1)/(A-1).
   Every polynomial P in Z[x] with sum_j|P_j|<=L and P(rho)!=0
   satisfies |P(rho)|>=(1/2)p^(-G_L), independently of its degree.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:14:01Z
---

# L11405: Sparse rational-power isolation

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11405_sparse_rational_power_isolation/_proof|_proof]]: A nonzero integer polynomial value at a positive rational greater than one has a degree-independent lower bound in its coefficient mass.

***

The [proof](_proof.md) separates a leading rational cluster from
 its tail, discarding exact-zero clusters. This is an author-recorded
 bound, tier 0; its constants are deliberately weak.
 It supplies the rational-evaluation input in the native kernel floor,
 not an upper estimate for Hankel coefficients.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|local evidence entry point]] recomputes the exact finite checks and controls. Its finite coverage does not replace the proof or confer independent standing.

## Roadmap

The statement is settled at author scope; the source-dependent upper price remains open.
The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/kernel_prices|kernel-price argument]] states the remaining implications and failed suppliers.
