---
name: theory/models_computation/L9688_unbounded_partner_height_increase
title: "L9688: unbounded rational partner height increase"
desc: "Exact native rational partners have arbitrarily large minima and pass any fixed prefix cylinder floors while the whole height increases."
tags: []
sources: []
id: L9688
statement: "For W=(1,2,1,3,1), G=(1,2,3,1,2,1,1), P=(1,1,1,1,4), and Q=(1,1,2,2,1,2,2), there are positive integer pairs (p,q) tending to infinity such that the positive native rational cycles W^pG^q and P^pQ^q have the same type n=5p+7q, E=8p+11q with 3^n<2^E<4^n, corresponding cuts x=2u-3, and minima tending to infinity. The W/G to P/Q transformation strictly increases the complete whole maximum, with the ratio of target to source maxima tending to 3/2. For every fixed prefix length K, all ordinary nonterminal cylinder lower inequalities at every phase through K steps hold for both rational cycles for all sufficiently large members. These inequalities are defined in the proof; they do not assert ordinary integrality."
status: proved
tier: 0
depends_on: [L9687]
created: 2026-10-28T06:46:00Z
updated: 2026-10-28T07:19:04Z
---

# L9688: unbounded rational partner height increase

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9688_unbounded_partner_height_increase/_proof|_proof]]: Two affine fixed points, irrational balance and explicit complete heights give the unbounded family and its fixed-floor consequence.

***

**Dependency roles.** [[theory/models_computation/L9687_global_peak_pq_descent/_index|L9687 supplies the exact block identities and complete height formulas]],
used here in the reverse direction.

This defeats replacement of the ordinary-source hypothesis by an arbitrarily
large fixed minimum and finitely many cylinder floors. It is not an ordinary
cycle counterexample, nor a barrier to source-dependent unbounded information.
The [[theory/models_computation/L9688_unbounded_partner_height_increase/_proof|proof gives the entire family and the precise floor predicate]].

**Standing.** Author-recorded tier 0; no independent or formal verification.

## Verification

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/global_peak/evidence/main.py

The exact finite instances supplement the infinite proof and do not replace it.

## Roadmap

The family and its scope have no remaining author-proof obligation.
[[research/models_computation/native_offset_descent/global_peak/_index|Ordinary native cut selection]] must retain more than the refuted fixed-floor predicate.
