---
name: theory/models_computation/L9730_multiscale_q_input_bound
title: "L9730: All-scale Q-input counting and the harmonic defect bound"
desc: "Distinct ordinary normalized Q-inputs satisfy N_Q(t)<=t^(1/9), giving a maximum-free logarithm defect estimate."
tags: []
sources: []
id: "L9730"
statement: "For a primitive ordinary positive mixed cyclic P/Q source with P=12122,Q=1212122 and positive integral normalized cuts z=(13x-319)/93312, let N_Q(t) count Q-inputs at most t, q count all Q letters and t0 be the least cut. Then N_Q(t)<=t^(1/9) for every t>=1, q^9<=max_Q z<max z, and 0<E ln2-n ln3<(1/1944)t0^(-8/9). This is a necessary bound, not a cycle exclusion."
status: "proved"
tier: 0
depends_on: ["L9718", "L9727"]
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# L9730: All-scale Q-input counting and the harmonic defect bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9730_multiscale_q_input_bound/_proof|_proof]]: Distinct ordinary normalized Q-inputs satisfy N_Q(t)<=t^(1/9), giving a maximum-free logarithm defect estimate.

***

For a primitive ordinary positive mixed cyclic P/Q source with P=12122,Q=1212122 and positive integral normalized cuts z=(13x-319)/93312, let N_Q(t) count Q-inputs at most t, q count all Q letters and t0 be the least cut. Then N_Q(t)<=t^(1/9) for every t>=1, q^9<=max_Q z<max z, and 0<E ln2-n ln3<(1/1944)t0^(-8/9). This is a necessary bound, not a cycle exclusion.

This is an author-recorded result, tier 0. No independent or formal
verification is asserted. The [_proof.md](_proof.md) gives the argument
and separates its finite certificates from its infinite deductions.

**Dependency roles.** [[theory/models_computation/L9718_integer_grouped_selector/_index|L9718 supplies the ordinary normalized coordinate and peak cylinder]]; [[theory/models_computation/L9727_ordinary_cut_packing_exclusion/_index|L9727 supplies the prefix-free stopping argument]].

**Evidence.** [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence/_index|The exact executable checks and their domains]]
are rerunnable from an ordinary clone. They do not prove an external
analytic premise or certify universal source coverage.

## Roadmap

The bound is complete at author standing. It supplies no period bound without a further constraint on excursions. [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/_index|The source-coverage sketch]] states the conditional sector consequence and the missing source restriction.
