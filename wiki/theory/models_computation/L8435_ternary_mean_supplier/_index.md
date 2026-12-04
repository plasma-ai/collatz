---
name: theory/models_computation/L8435_ternary_mean_supplier
desc: "An unbalanced ordinary offset cycle defeats every three-phase entrance into a strictly smaller cycle, even with repeated phases."
tags: []
sources: []
id: L8435
statement: "For every positive odd q and every positive ordinary integer T_q cycle X of primitive type (N,K), unbalanced cyclic word, 2K>N, and minimum greater than 3q, some mean (x_i+x_j+x_k)/3 of its actual phases, allowing repetition, is an ordinary integer on a positive T_q cycle whose whole maximum is strictly smaller than that of X."
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# theory/models_computation/L8435_ternary_mean_supplier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8435_ternary_mean_supplier/_refutation|_refutation]]: Exhaustive bounded native-orbit checking gives a finite counterexample with no arbitrary clock cutoff.

[[theory/models_computation/L8435_ternary_mean_supplier/evidence/_index|evidence/]]: Public exact checks of actual-source carry means, all stated peak coefficients, complete cyclic witnesses, and finite counterexamples.

***

## Roadmap

The [refutation](_refutation.md) exhausts the entrances of one explicit
offset-295 source, with no guessed return horizon. The unit-restricted
supplier remains open. A denominator-nine construction repairs this
same source, as the
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/supply_obstructions|actual-source weight analysis]]
records. The refutation therefore does not exclude all weighted means.

## Evidence and standing

Author-recorded finite refutation, tier 0. The
[evidence](evidence/_index.md) reconstructs the source and follows
every integral candidate entrance until it leaves the strict cap
or repeats. Every failure remains active under Python optimization.
No independent review, universal obstruction, or refutation of
the ordinary unit target is claimed.
