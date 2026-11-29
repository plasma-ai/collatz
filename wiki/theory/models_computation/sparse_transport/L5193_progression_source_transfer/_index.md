---
name: theory/models_computation/sparse_transport/L5193_progression_source_transfer
title: "L5193: Quantitative transport to a fixed source progression"
desc: "A bounded-clock linear-height ancestor lift gives an all-horizon occupation comparison to one coupled boundary progression."
tags: []
sources: []
id: "L5193"
statement: "Every positive tail P of a nonempty arithmetic progression modulo 2^alpha 3^beta contains a forward ancestor y of every positive three-unit n, with T^d(y)=n, d<=D and y+1<=C_P n for explicit constants depending only on P. The deterministic lift has multiplicity at most D+1. For any fixed canonical j=2 progression P in L5188, with a_P the restricted source, h=19+2p+q, b_P=L^h a_P and c(j,v)=(2^j v)^(-2), explicit finite constants M,B give ||sum_{t<N} L^t c||_2 <= M ||sum_{t<N} L^t b_P||_2+B for all N. Sublinear squared occupation energy or c0 total occupation for b_P is equivalent to convergence of every positive integer. No such boundary estimate is constructed."
status: "proved"
tier: 0
lean: Collatz.L5193.claim
depends_on: ["L5150", "L5188", "L5184", "L5167"]
created: "2026-10-27T00:00:00Z"
updated: 2026-11-24T18:27:42Z
---

# L5193: Quantitative transport to a fixed source progression

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5193_progression_source_transfer/_proof|_proof]]: A bounded-clock linear-height ancestor lift gives an all-horizon occupation comparison to one coupled boundary progression.

***

Every positive tail P of a nonempty arithmetic progression modulo 2^alpha 3^beta contains a forward ancestor y of every positive three-unit n, with T^d(y)=n, d<=D and y+1<=C_P n for explicit constants depending only on P. The deterministic lift has multiplicity at most D+1. For any fixed canonical j=2 progression P in L5188, with a_P the restricted source, h=19+2p+q, b_P=L^h a_P and c(j,v)=(2^j v)^(-2), explicit finite constants M,B give ||sum_{t<N} L^t c||_2 <= M ||sum_{t<N} L^t b_P||_2+B for all N. Sublinear squared occupation energy or c0 total occupation for b_P is equivalent to convergence of every positive integer. No such boundary estimate is constructed.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the exact killed quotient]]; [[theory/models_computation/sparse_transport/L5188_injective_shadow_boundary/_index|L5188 supplies the canonical progression, boundary and actual clock]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. The declaration named
in the `lean:` field, `Collatz.L5193.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); its proof uses the Lean modules of L5188 and, through
them, those of L5184, L5150 and L5167 (the quotient clocks, the correction
vectors and the original family). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded and no independent review is
claimed. The exact arithmetic checks in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/_index|the source and phase evidence]] test the stated
identities, witnesses and control cases; they do not verify an ineffective
asymptotic theorem by enumeration. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/main.py
```

## Roadmap

The stated result is complete at author standing. Its role and remaining
limits are set out in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/phase_transport|the source-preserving
phase transport sketch]]. The global positive occupation estimate remains open.
