---
name: theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision
desc: "Denominator clearing bounds every periodic-shadow horizon at one fixed positive original interface."
tags: []
sources: []
id: L5507
statement: "Fix r>=24 and a positive odd integer v', and put H=3r,G=2r+6. Let kappa=-N/D in lowest terms be the negative fixed point of a nonempty word of OOE and OEO blocks under the shortcut 3x+1 affine maps. Set A=151D-16N, beta=A/(D*3^G), k=ceil(log2 D), L=v2(v'-beta), and M=H+L-k. Then L is finite and M<=H+floor(log2(3^G*v')). Consequently the horizons certified solely by these denominator-cleared shadows at this fixed interface are uniformly bounded, even when the chosen center varies."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T20:38:33Z
---

# theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/_proof|_proof]]: A bounded negative-center interval and the ordinary size of the fixed original numerator.

[[theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/_qualification|_qualification]]: Full ternary lift debt, the maximal seventeen-cycle rate deficit and an exact denominator cost.

[[theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/evidence/_index|evidence/]]: An explicit nonintegral pullback and exact finite prefix and denominator counterexamples.

***

The [proof](_proof.md) uses the ordinary size of a positive integer
numerator, and has author standing. The [qualification analysis](_qualification.md)
separately proves the full-lift condition for recursive splicing and
retains the exact negative-seventeen prefix obstruction. Its
[evidence](evidence/_index.md) reconstructs those finite counterexamples.

This bounds the certified horizons used by
[[theory/models_computation/source_elimination/L5506_recycled_original_suppliers/_index|L5506's bounded negative-center families]].
That application is contextual; the present arithmetic proof has no claim
dependency. Advancing the actual checkpoint, changing the meeting word,
or separately certifying the later native path lies outside the bound.

## Roadmap

The stated fixed-interface bound is proved. It is not an obstruction to
every adaptive merger. The [[research/models_computation/recursive_source_guards/_recycled_compilers|original-clock successor problem]]
requires actual advancement beyond these finite shadow guards.
