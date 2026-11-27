---
name: theory/spine_potential/paid_excursion/L12946_weighted_overlap_correction
title: "L12946: Complete charge for a source-zero overlapping-row correction"
desc: "Complete charge for a source-zero overlapping-row correction."
tags: []
sources: []
id: L12946
statement: |
  For an integer row matrix A and integer source row X, let
  L0={z in Z^(K+1): A_i z=0 for i<h, X dot z=0}, f(z)=A_h z,
  and t in f(L0), t!=0. For positive diagonal W, set
  pi=projection_span(WL0)(W^(-1)A_h^T), ell=|t|/||pi||, and let b_i
  be a full basis of W(L0 intersect ker f), with Gram--Schmidt vectors b_i*.
  There is z in L0 with f(z)=t and
  ||Wz||_1<=sqrt(K+1)*sqrt(ell^2+(1/4)sum_i||b_i*||^2).
  For complete original rows, suppose c_h kills every row i<h and
  X dot c_h=16^h. With admitted t=-16f(c_h), these corrections give
  c_(h+1)=16c_h+z_h killing every row i<h+1 and of source 16^(h+1).
  At fixed weights w_j=3^O_j r^j, r>1/16,
  summability of ||Wz_h||_1/16^(h+1), including a finite initial vector,
  implies the bounded analytic cost excluded by L12945.
status: proved
tier: 0
depends_on: [L12945]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:49:59Z
---

# L12946: Complete charge for a source-zero overlapping-row correction

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12946_weighted_overlap_correction/_proof|_proof]]: Complete charge for a source-zero overlapping-row correction.

***

The [complete author argument](_proof.md) is recorded at tier 0. It has no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L12945_bounded_analytic_cost_consumer/_index|L12945]] converts bounded complete analytic cost into survivor exclusion.

## Verification

The [[research/spine_potential/paid_excursion/overlapping_relations/evidence/_index|complete finite checks and retained witnesses]] reconstruct the arithmetic examples. They neither prove an asymptotic supplier nor confer an independent tier.

## Roadmap

The stated result is closed at author scope. The source-dependent asymptotic supplier remains open in the linked research argument. The [[research/spine_potential/paid_excursion/overlapping_relations/_index|full proof sketch, controls and exact remaining gap]] explain the role of this claim.
