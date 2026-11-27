---
name: theory/spine_potential/paid_excursion/L12987_source_plane_energy_supplier
title: "L12987: Original-source plane energy supplier"
desc: "Original-source plane energy supplier."
tags: []
sources: []
id: L12987
statement: |
  For every ordinary positive shortcut-Collatz source m and h>=1 whose
  entire prefix through 12(h+1) is coefficient-live, put K=2h+2 and
  use the middle bank (h,K) with the definitions of L12985. This bank
  is source-feasible. If delta=0, its source-one minimizer u has N(u)<=1.
  If delta!=0, ell is nonzero on W, its minimum-norm vector q with
  ell(q)=1 has gamma=r_h.q!=0, and the explicit source-one next-bank
  vector v=u-(delta/gamma)q has N(v)<=1.
status: open
depends_on: [L12985]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T13:24:50Z
---

# L12987: Original-source plane energy supplier

[[theory/spine_potential/paid_excursion/_index|..]]

***

This is an open sufficient supplier. It has no verification tier. The specified 131 finite banks and seven complete integer-lift families do not prove its universal statement.

Next-bank feasibility is a consequence required of the proposed construction,
not an assumed restriction that permits infeasible cases to be omitted.

**Dependency roles.** [[theory/spine_potential/paid_excursion/L12985_complete_discrepancy_correction/_index|L12985 supplies the complete correction, the shift subspace and the source-plane vector]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact source-payment evidence]] reconstructs the named finite tests from their source formulas. It gives no independent tier or asymptotic conclusion.

## Roadmap

Prove the price for arbitrary wholly live words, obtain an eventual original-dependent replacement, or find a counterexample. Infeasibility is a failure, not an omitted case. The fitted source zero need not share the whole native word, so automatic admitted-root separation is not an available premise.

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/discrepancy_payment|The discrepancy payment sketch]] states its exact role and the remaining whole-target bound.
