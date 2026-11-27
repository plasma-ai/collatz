---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals
title: "Short-chain and renewal evidence"
desc: "Exact source reconstruction, finite prefix certificates, primitive grouped products, renewal decoding and original-rank guard complements."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T13:09:58Z
---

# Short-chain and renewal evidence

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/main.py|main.py]]: ...

***

The entry point checks the finite arithmetic supporting
[[theory/models_computation/sparse_transport/L5198_primitive_short_chain_grouping/_index|L5198's original-source grouping obstruction]]
and [[theory/models_computation/sparse_transport/L5199_renewal_forest_source_diagonal/_index|L5199's renewal forest and lifted-source bounds]].
The checked domain, dependencies, runtime and limitations are stated in
`main.py`. Normal and optimized Python execute the same explicit checks.

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/main.py
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/main.py
```

`assets/original_sources.json` contains the exact J=64,128 source triples
and the J=4096,lift=1 source, reconstructed from their parameters before
use. `assets/witnesses.json` contains the finite affine prefix certificate,
the exact conditional grouped-product window, and all 18 original renewal
sources with their companions and source-progression steps, together with
the full 293-bit source for the complementary five-letter return. Each is
recomputed and compared with the retained input. These are mathematical
witnesses, not a cached success report.

The helpers use the retained exact constructor in the sibling `exits/util`.
Disposable results go to ignored `output/checks.json`. All inputs are
retained at repository-relative paths. The infinite counterfamilies and summation
identities use their written proofs; finite replay alone proves neither
termination nor sublinear occupation. Native 3x-1 and 5x+1 cycles survive
the controls with their positive atoms.

The complementary return is a first test for the open extension in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/renewal_transport|the renewal occupation construction]].
Its entry point checks the explicit inverse, disjoint image classes and
the full unchanged original path. It does not claim complete complement
coverage, absence of internal mergers on mixed paths or extinction.
