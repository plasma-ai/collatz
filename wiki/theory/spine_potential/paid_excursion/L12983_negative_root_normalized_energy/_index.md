---
name: theory/spine_potential/paid_excursion/L12983_negative_root_normalized_energy
title: "L12983: Negative fitted roots do not pay the finite normalized energy"
desc: "Negative fitted roots do not pay the finite normalized energy."
tags: []
sources: []
id: L12983
statement: |
  For every wholly coefficient-live native positive-three source bank
  with height h>=1, width K>=max(h+1,ceil(bitlength(m)/4)), feasible
  source and positive constant reserve a, if its complete fitted source
  r is nonpositive then its energy satisfies E<=16/(m+1)^2.
status: refuted
tier: 0
depends_on: [L12959]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T12:18:04Z
---

# L12983: Negative fitted roots do not pay the finite normalized energy

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12983_negative_root_normalized_energy/_refutation|_refutation]]: Author argument for the stated scope of L12983.

***

The [complete author argument](_refutation.md) has tier 0 standing.
There is no independent review or formal verification.

**Dependency roles.** [[theory/spine_potential/paid_excursion/L12959_full_weighted_source_reserve/_index|L12959 supplies the complete weighted source reserve, contents and quotient identities]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact local evidence]] reconstructs the finite witnesses
and mathematical inputs. It awards no independent tier or asymptotic conclusion.

## Roadmap

The stated finite or conditional result has a complete author argument.
[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/widening_payment|The complete payment argument]] explains its role, controls
and the remaining whole-target gap.
