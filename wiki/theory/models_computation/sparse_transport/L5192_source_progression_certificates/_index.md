---
name: theory/models_computation/sparse_transport/L5192_source_progression_certificates
title: "L5192: Source-progressive companion merger certificates"
desc: "Exact affine rank slopes lift three same-companion mergers to whole positive progressions and preserve the original first-descent clocks."
tags: []
sources: []
id: L5192
statement: "For n in each progression n_*+3^5*2^E*u, u>=0, and m=(3n+11)/4, the triples (n_*,E,merger clocks,first rank-descent clock,Q clocks) are (20863945748975899330937675055099,119,103/101,115,27/20), (4788529765717368702500859,94,81/79,91,23/17), and (44837975664222556752183291,92,85/83,87,25/15). Each merger uses the same original companion before its first own-rank descent and satisfies the eighth-power correction payment. The general seed-and-slope criterion in the proof also supplies by-clock rank certificates on further exact progressions, without implying coverage."
status: proved
tier: 0
depends_on: ["L5184", "L5162"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T07:59:04Z
---

# L5192: Source-progressive companion merger certificates

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5192_source_progression_certificates/_proof|_proof]]: Exact affine rank slopes lift three same-companion mergers to whole positive progressions and preserve the original first-descent clocks.

***

For n in each progression n_*+3^5*2^E*u, u>=0, and m=(3n+11)/4, the triples (n_*,E,merger clocks,first rank-descent clock,Q clocks) are (20863945748975899330937675055099,119,103/101,115,27/20), (4788529765717368702500859,94,81/79,91,23/17), and (44837975664222556752183291,92,85/83,87,25/15). Each merger uses the same original companion before its first own-rank descent and satisfies the eighth-power correction payment. The general seed-and-slope criterion in the proof also supplies by-clock rank certificates on further exact progressions, without implying coverage.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5184_mixed_translation_returns/_index|L5184 identifies the unchanged original family and companion rank]]; [[theory/models_computation/sparse_transport/L5162_paid_excursion_extension/_index|L5162 supplies the original-record eighth-power payment criterion]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent
review or formal verification is claimed. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/_index|exact exit and boundary evidence]] reconstructs the stated finite certificates;
the universal conclusions use the written reductions, not sampling.

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its application
to every original remains open in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/sparse_boundaries|the positive boundary transport sketch]].
