---
name: theory/spine_potential/paid_excursion/L12986_shift_only_width_payment
title: "L12986: Shift-only payment of a complete width release"
desc: "Shift-only payment of a complete width release."
tags: []
sources: []
id: L12986
statement: |
  For every ordinary positive shortcut-Collatz source m, every h>=1 and
  K>=h+2 whose entire prefix through 4(h+K+1) is coefficient-live,
  consider the feasible banks (h,K-1), (h,K), (h+1,K). Let Eo,Ew,En be
  their complete original-source energies. At the middle bank use the
  definitions u,delta,D,g_D of L12985, and assume delta!=0 and g_D>0.
  If En<=Eo, then the optimal shift-difference correction pays the row
  from the width release: delta^2/g_D<=Eo-Ew.
status: refuted
tier: 0
depends_on: [L12985, L12959]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T13:24:50Z
---

# L12986: Shift-only payment of a complete width release

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12986_shift_only_width_payment/_refutation|_refutation]]: Author argument for the stated scope of L12986.

***

The [exact counterexamples](_refutation.md) refute the stated finite implication at author tier 0. They do not refute full source-quotient payment or eventual EC.

**Dependency roles.** [[theory/spine_potential/paid_excursion/L12985_complete_discrepancy_correction/_index|L12985 supplies the complete correction, the shift subspace and the source-plane vector]]. [[theory/spine_potential/paid_excursion/L12959_full_weighted_source_reserve/_index|L12959 supplies the complete original-source energies and width release]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact source-payment evidence]] reconstructs the named finite tests from their source formulas. It gives no independent tier or asymptotic conclusion.

## Roadmap

The stated finite result has a complete author argument.

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/discrepancy_payment|The discrepancy payment sketch]] states its exact role and the remaining whole-target bound.
