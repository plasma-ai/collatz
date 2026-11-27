---
name: theory/models_computation/sparse_transport/L5185_mixed_group_descent_limits
title: "L5185: Mixed-group descent bounds and unbounded finite expansion"
desc: "Exact rank profiles give small-group descent and show that no fixed count of expanding groups follows from absence of original descent."
tags: []
sources: []
id: L5185
statement: "In the original family and guarded D/P/E grammar of L5184, completion of 46 consecutive groups with every p_i<=13 forces rank below R, and 48 force rank below 8R/9. Every finite code with p_i>=14 and odd terminal E endpoint has positive original realizations with no original rank descent through that endpoint. If no group-end descent has occurred and r<=R/100000, the necessary exact bound is 3^(8r+7S)/2^(14r+11S)>25000/425419. The stronger proposed bound S>13.94r-43.2 is false: repeat the block (13,14,...,14) with fifteen 14s 1081 times, then use an odd E endpoint."
status: proved
tier: 0
depends_on: ["L5184"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T07:59:04Z
---

# L5185: Mixed-group descent bounds and unbounded finite expansion

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5185_mixed_group_descent_limits/_proof|_proof]]: Exact rank profiles give small-group descent and show that no fixed count of expanding groups follows from absence of original descent.

***

In the original family and guarded D/P/E grammar of L5184, completion of 46 consecutive groups with every p_i<=13 forces rank below R, and 48 force rank below 8R/9. Every finite code with p_i>=14 and odd terminal E endpoint has positive original realizations with no original rank descent through that endpoint. If no group-end descent has occurred and r<=R/100000, the necessary exact bound is 3^(8r+7S)/2^(14r+11S)>25000/425419. The stronger proposed bound S>13.94r-43.2 is false: repeat the block (13,14,...,14) with fifteen 14s 1081 times, then use an odd E endpoint.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5184_mixed_translation_returns/_index|L5184 supplies the exact guarded recurrence and positive finite-code realization]].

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
