---
name: theory/models_computation/sparse_transport/L5187_cycle_head_saturation
title: "L5187: Cycle-head saturation at coupled climbing exits"
desc: "Every native seventeen-cycle head at a specified climbing exit returns to a state already visited by the same source."
tags: []
sources: []
id: L5187
statement: "For an original of L5184 whose first group DP^p, p>=1, exits at z=2^K h-1 with K>=4 and h odd, apply the entire L5164 grammar to both excursion rungs of the canonical state: all fiber roots, all seven phases and every allowed positive cycle count. It gives exactly 7p-5 head certificates and 2p-1 distinct quotient states. All are source states already visited during P^p, and all have rank greater than R. This excludes that grammar at these exits only. Complete one-extra-burst searches at six specified originals find no smaller parent; those searches have finite scope."
status: proved
tier: 0
depends_on: ["L5184", "L5164"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T07:59:04Z
---

# L5187: Cycle-head saturation at coupled climbing exits

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5187_cycle_head_saturation/_proof|_proof]]: Every native seventeen-cycle head at a specified climbing exit returns to a state already visited by the same source.

***

For an original of L5184 whose first group DP^p, p>=1, exits at z=2^K h-1 with K>=4 and h odd, apply the entire L5164 grammar to both excursion rungs of the canonical state: all fiber roots, all seven phases and every allowed positive cycle count. It gives exactly 7p-5 head certificates and 2p-1 distinct quotient states. All are source states already visited during P^p, and all have rank greater than R. This excludes that grammar at these exits only. Complete one-extra-burst searches at six specified originals find no smaller parent; those searches have finite scope.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5184_mixed_translation_returns/_index|L5184 supplies the literal source and the coupled ternary content of DP^p]]; [[theory/models_computation/sparse_transport/L5164_negative_seventeen_cycle_heads/_index|L5164 supplies the cycle-head and excursion grammar being exhausted]].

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
