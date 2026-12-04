---
name: theory/models_computation/L9729_twenty_run_cycle_exclusion
title: "L9729: Exclusion of ordinary A/B cycles with at most twenty A-runs"
desc: "A triadic integer floor transported to the global minimum excludes up to twenty contracting runs at any spread."
tags: []
sources: []
id: "L9729"
statement: "For P=12122,Q=1212122,A=P\u00b2Q,B=PQ, there is no positive ordinary mixed cyclic A/B source with at most twenty maximal cyclic A-runs. No spread, primitive-type or conductor-coprimality hypothesis is imposed. The proof uses L9727 and Rhin\u2019s published exponent13.3 bound, not L2919\u2013L2921."
status: "proved"
tier: 0
depends_on: ["L9718", "L9727"]
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# L9729: Exclusion of ordinary A/B cycles with at most twenty A-runs

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9729_twenty_run_cycle_exclusion/_proof|_proof]]: A triadic integer floor transported to the global minimum excludes up to twenty contracting runs at any spread.

***

For P=12122,Q=1212122,A=P²Q,B=PQ, there is no positive ordinary mixed cyclic A/B source with at most twenty maximal cyclic A-runs. No spread, primitive-type or conductor-coprimality hypothesis is imposed. The proof uses L9727 and Rhin’s published exponent13.3 bound, not L2919–L2921.

This is an author-recorded result, tier 0. No independent or formal
verification is asserted. The [_proof.md](_proof.md) gives the argument
and separates its finite certificates from its infinite deductions.

**Dependency roles.** [[theory/models_computation/L9718_integer_grouped_selector/_index|L9718 supplies the ordinary normalized coordinate and peak cylinder]]; [[theory/models_computation/L9727_ordinary_cut_packing_exclusion/_index|L9727 excludes the small-A-count spread class]]; Rhin’s published bound handles the remaining run lengths.

**Evidence.** [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence/_index|The exact executable checks and their domains]]
are rerunnable from an ordinary clone. They do not prove an external
analytic premise or certify universal source coverage.

## Roadmap

The stated source class is excluded at author standing. A remaining mixed A/B source must have at least twenty-one maximal A-runs, more than161 A-letters and spread greater than512. [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/_index|The source-coverage sketch]] keeps that class open.
