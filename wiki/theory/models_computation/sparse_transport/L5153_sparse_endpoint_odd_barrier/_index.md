---
name: theory/models_computation/sparse_transport/L5153_sparse_endpoint_odd_barrier
title: "L5153: odd-letter barrier at a sparse burst endpoint"
desc: "A smaller positive predecessor of a sparse first endpoint needs more odd shortcut letters than the original burst exponent."
tags: []
sources: []
id: L5153
statement: "Let r>=3 and v>=1 be integers with 3^r v=3 mod 4, put H=2^r v-1 and M=(3^r v-1)/2, and let T be the 3x+1 shortcut map. No positive integer z<H reaches M by a finite T word containing at most r odd letters."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T12:31:46Z
updated: 2026-10-26T12:31:46Z
---

# L5153: odd-letter barrier at a sparse burst endpoint

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5153_sparse_endpoint_odd_barrier/_proof|_proof]]: The maximal carry eliminates all but three word forms, and ternary divisibility eliminates the remaining smaller sources.

***

The [proof](_proof.md) bounds arbitrary word lengths, not merely words
up to a fixed search depth. It uses the positive carry bound and exact
divisibility by three. The statement permits any integer v in its
specified domain; primality to three is not needed.

The bound is not an obstruction to all smaller predecessors. At r=5,
v=1, the actual integer 27 reaches M=121 with seven odd letters.
The proof and finite checks are author-recorded, tier 0.

## Roadmap

The odd-letter barrier is proved. Its
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/merger_methods|role in adaptive merger search]]
is to force certificates beyond the initial ternary factors, not to
prohibit such certificates.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|shared evidence]]
replays the escaping seven-odd-letter path and checks inverse trees on
the finite panel stated there. The proof supplies the unbounded-word
length reduction that makes those finite trees relevant.
