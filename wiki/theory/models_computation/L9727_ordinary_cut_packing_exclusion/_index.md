---
name: theory/models_computation/L9727_ordinary_cut_packing_exclusion
title: "L9727: Ordinary cut packing excludes normalized A/B spread at most 512"
desc: "An integer stopping-prefix bound and Rhin\u2019s 13.3 estimate exclude the flat A=P\u00b2Q,B=PQ source class."
tags: []
sources: []
id: "L9727"
statement: "For P=12122,Q=1212122,A=P\u00b2Q,B=PQ, no positive ordinary mixed cyclic A/B source has max z/min z <=512 at its A/B cuts, where z=(13x-319)/93312. The exclusion uses the published all-height Rhin exponent13.3 bound and has no coprimality hypothesis on the total odd and even counts."
status: "proved"
tier: 0
depends_on: ["L9718"]
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# L9727: Ordinary cut packing excludes normalized A/B spread at most 512

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9727_ordinary_cut_packing_exclusion/_proof|_proof]]: An integer stopping-prefix bound and Rhin’s 13.3 estimate exclude the flat A=P²Q,B=PQ source class.

***

For P=12122,Q=1212122,A=P²Q,B=PQ, no positive ordinary mixed cyclic A/B source has max z/min z <=512 at its A/B cuts, where z=(13x-319)/93312. The exclusion uses the published all-height Rhin exponent13.3 bound and has no coprimality hypothesis on the total odd and even counts.

This is an author-recorded result, tier 0. No independent or formal
verification is asserted. The [_proof.md](_proof.md) gives the argument
and separates its finite certificates from its infinite deductions.

**Dependency roles.** [[theory/models_computation/L9718_integer_grouped_selector/_index|L9718 supplies the ordinary normalized coordinate and peak cylinder]]; the proof imports Rhin’s published logarithm bound explicitly.

**Evidence.** [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence/_index|The exact executable checks and their domains]]
are rerunnable from an ordinary clone. They do not prove an external
analytic premise or certify universal source coverage.

## Roadmap

The stated spread class is excluded at author standing. Arbitrary spread remains outside this theorem. [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/_index|The source-coverage sketch]] identifies the remaining source classes.
