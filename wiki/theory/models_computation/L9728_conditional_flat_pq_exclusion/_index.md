---
name: theory/models_computation/L9728_conditional_flat_pq_exclusion
title: "L9728: Conditional exclusion of the normalized P/Q flat core"
desc: "Conditional on the stated L2921 minimum bound, integer cut packing and a short exact continued-fraction certificate exclude spread at most three."
tags: []
sources: []
id: "L9728"
statement: "Assume that every positive ordinary nonterminal cycle of primitive odd period n and minimum m satisfies m<(2^18433/3)n^(17/3), the minimum-bound conclusion recorded in L2921. Then no ordinary positive mixed cyclic source over P=12122,Q=1212122 has normalized cut spread max z/min z<=3, where z=(13x-319)/93312. This is a conditional implication; the assumption is not verified here."
status: "proved"
tier: 0
depends_on: ["L9718", "L9727", "L2921"]
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# L9728: Conditional exclusion of the normalized P/Q flat core

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9728_conditional_flat_pq_exclusion/_proof|_proof]]: Conditional on the stated L2921 minimum bound, integer cut packing and a short exact continued-fraction certificate exclude spread at most three.

[[theory/models_computation/L9728_conditional_flat_pq_exclusion/evidence/_index|evidence/]]: A short exact continued-fraction certificate and finite remainder; the L2921 premise is outside its scope.

[[theory/models_computation/L9728_conditional_flat_pq_exclusion/sector_consequence|sector_consequence]]: The stronger uniform sector assertion gives a conditional excursion lower bound, without excluding arbitrary spread.

***

Assume that every positive ordinary nonterminal cycle of primitive odd period n and minimum m satisfies m<(2^18433/3)n^(17/3), the minimum-bound conclusion recorded in L2921. Then no ordinary positive mixed cyclic source over P=12122,Q=1212122 has normalized cut spread max z/min z<=3, where z=(13x-319)/93312. This is a conditional implication; the assumption is not verified here.

This is an author-recorded result, tier 0. No independent or formal
verification is asserted. The [_proof.md](_proof.md) gives the argument
and separates its finite certificates from its infinite deductions.

**Dependency roles.** [[theory/models_computation/L9718_integer_grouped_selector/_index|L9718 supplies the ordinary normalized coordinate and peak cylinder]]; [[theory/models_computation/L9727_ordinary_cut_packing_exclusion/_index|L9727 supplies only the stopping-prefix lemma]]; [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 supplies the explicitly assumed minimum bound (H)]].

**Evidence.** [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence/_index|The exact executable checks and their domains]]
are rerunnable from an ordinary clone. They do not prove an external
analytic premise or certify universal source coverage.

## Roadmap

The conditional composition is complete at author standing. Its L2921 premise and this intended application require contextual scrutiny before material reliance. Neither the premise nor the implication is promoted by the finite checker. [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/_index|The source-coverage sketch]] retains non-flat and unrestricted-alphabet gaps.
