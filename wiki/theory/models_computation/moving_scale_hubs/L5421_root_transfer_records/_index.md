---
name: theory/models_computation/moving_scale_hubs/L5421_root_transfer_records
title: "Quantified path-record consequences of selected-energy bounds"
desc: "A corrected transfer from adjacent-height power bounds to uniform records, including persistence thresholds and the strict boxed-floor slack."
id: "L5421"
statement: "Let M(m)=sup_(j>=0) T^j(m), p=41/32, and U(A) be L5412's selected energy. Suppose 0<delta<p and U(A)+U(2A)<=C A^(p-delta) on an unbounded set of dyadic A. Then some c1>0 gives M(m)<4A for every sufficiently large controlled A and every integer 1<=m<=c1 A^(delta/p)/(log A)^(2/p). If all sufficiently large dyadic A are controlled, then for every eta>0, M(m)<m^(p/delta+eta) for all sufficiently large m. In either case every positive integer orbit is bounded."
status: "proved"
tier: 0
depends_on: ["L5412", "L5413", "L5416", "L5417", "L5419"]
created: "2026-10-26T20:59:22Z"
updated: 2026-10-26T21:08:04Z
---

# Quantified path-record consequences of selected-energy bounds

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5421_root_transfer_records/_proof|_proof]]: Exact argument, quantifiers, and limitations for the claim.

***

The estimates imply record bounds; that implication does not make a
record theorem a required input to proving the estimates.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_index|The selected floor]]
gives the root-dependent lower bound used in the theorem.
[[theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy/_index|The annular estimate]]
and
[[theory/models_computation/moving_scale_hubs/L5417_boxed_floor_slack/_index|the strict floor improvement]]
give the little-o corollary.
[[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|The unit-pair floor]]
and
[[theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor/_index|the branched distance floor]]
give corresponding record exponents for those sufficient criteria.

The proof retains the cofinal versus eventual distinction, the box domain,
and the changed threshold for persistence filters. It does not claim that
any of the sufficient upper estimates is known.

## How to verify

The proof is in [_proof.md](_proof.md). The
[[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
recomputes the finite witnesses and exact arithmetic. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

The computations do not establish an asymptotic upper bound or an independent
verification tier.

## Roadmap

No mathematical obligation remains in the stated reduction. It is
author-recorded, tier 0; independent verification is not claimed.
