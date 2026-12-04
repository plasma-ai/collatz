---
name: theory/models_computation/L9726_one_state_peak_optimality
title: "L9726: One-state P/Q substitutions cannot lower the complete peak"
desc: "All 7350 same-type one-state substitutions attain a production at least as high as the source peak."
tags: []
sources: []
id: "L9726"
statement: "For an ordinary positive mixed cyclic source over P=12122 and Q=1212122, every one-state substitution by positive words t_P,t_Q of types (5,8),(7,11), with target cut y=mu z+nu, nu=N(t_P)/13 and mu=(139N(t_P)+13N(t_Q))/13, gives a positive ordinary nonterminal target of the same total type whose complete maximum is at least the source complete maximum. Here z=(13x-319)/93312 and the complete maximum includes every unhalved 3x+1 production."
status: "proved"
tier: 0
depends_on: ["L9718"]
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# L9726: One-state P/Q substitutions cannot lower the complete peak

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9726_one_state_peak_optimality/_proof|_proof]]: All 7350 same-type one-state substitutions attain a production at least as high as the source peak.

***

For an ordinary positive mixed cyclic source over P=12122 and Q=1212122, every one-state substitution by positive words t_P,t_Q of types (5,8),(7,11), with target cut y=mu z+nu, nu=N(t_P)/13 and mu=(139N(t_P)+13N(t_Q))/13, gives a positive ordinary nonterminal target of the same total type whose complete maximum is at least the source complete maximum. Here z=(13x-319)/93312 and the complete maximum includes every unhalved 3x+1 production.

This is an author-recorded result, tier 0. No independent or formal
verification is asserted. The [_proof.md](_proof.md) gives the argument
and separates its finite certificates from its infinite deductions.

**Dependency roles.** [[theory/models_computation/L9718_integer_grouped_selector/_index|L9718 supplies the ordinary normalized coordinate and peak cylinder]].

**Evidence.** [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence/_index|The exact executable checks and their domains]]
are rerunnable from an ordinary clone. They do not prove an external
analytic premise or certify universal source coverage.

## Roadmap

The finite constructor-class comparison is complete at author standing. Changes of state or of target orbit remain outside it. [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/_index|The source-coverage sketch]] retains those gaps.
