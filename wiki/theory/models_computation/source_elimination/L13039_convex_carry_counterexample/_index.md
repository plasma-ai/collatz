---
name: theory/models_computation/source_elimination/L13039_convex_carry_counterexample
title: "Convex carry bounds admit nonnative payers"
desc: "At source 41 of original 27 the complete smaller-original bank never visits the cut, while the relaxed carry interval admits the original 1 with unbounded margins."
tags: []
sources: []
id: "L13039"
statement: "For shortcut 3x+1, no positive original q<27 reaches 41 at any clock. Nevertheless, for every integer v>=10, the carry B_v=41*4^v-2*3^v has both strictly positive margins inside [3^v-2^v,2^v*(3^v-2^v)], with both margins tending to infinity, and satisfies 2^(2v)*41+3^v-B_v=3^(v+1), the full original-price equality for q=1 after its first O. Thus B_v is not in the actual carry language C_(2v,v). The first hit of the complete smaller-original bank by the orbit of 27 is T^59(27)=23."
status: "proved"
tier: 0
depends_on: ["L13038"]
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# Convex carry bounds admit nonnative payers

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13039_convex_carry_counterexample/_proof|_proof]]: At source 41 of original 27 the complete smaller-original bank never visits the cut, while the relaxed carry interval admits the original 1 with unbounded margins.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strict-keystone classification or conjecture solution is claimed.

The false implication is interval membership implies native payment. The later actual bank merger remains available, so this is neither a Collatz counterexample nor an obstruction to every source-dependent cut.

**Dependency roles.** [[theory/models_computation/source_elimination/L13038_exact_original_carry/_index|L13038 supplies the equivalence between native payment and exact carry membership]], which converts the complete all-clock bank exclusion into nonmembership for every stated v.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/_index|The numerical-carry whole-conjecture sketch places this result at the open original-price selection link]].

## How to verify

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/main.py --group bank
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/_index|The evidence owner gives the complete domains, dependencies, failure behavior and exact-arithmetic method]].
The unbounded statements use the proof's reductions, not an extrapolation
from a finite search box.

## Roadmap

The stated result is complete at author standing. The universal native
original-price selector in the linked sketch remains open.
