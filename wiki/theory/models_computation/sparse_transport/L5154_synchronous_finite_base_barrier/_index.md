---
name: theory/models_computation/sparse_transport/L5154_synchronous_finite_base_barrier
title: "L5154: synchronous mergers cannot close on finitely many bases"
desc: "Equal-time coalescence before absorption preserves the entire hitting time, preventing finite-base coverage of an unbounded family."
tags: []
sources: []
id: L5154
statement: "Let T be the 3x+1 shortcut map and tau(n) its first hitting time of 1. Call a pair n,m a synchronous preabsorption merger if T^t(n)=T^t(m) for some integer t>=0, with neither trajectory visiting 1 before time t. Let B be any finite set of positive integers with finite tau. The set of positive integers connected to B by finite chains of such mergers is bounded. In particular no induction using only these mergers and finitely many terminating bases covers f(r)=(3^r-1)/2 for all odd r>=3, even if merger lengths depend on the source and are unbounded."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T12:31:46Z
updated: 2026-10-26T12:31:46Z
---

# L5154: synchronous mergers cannot close on finitely many bases

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5154_synchronous_finite_base_barrier/_proof|_proof]]: A preserved first hitting time and the universal one-half step bound force a finite source range.

***

The [proof](_proof.md) uses the killing convention essentially. A meeting
after one path has already reached 1 does not preserve first hitting time.
The claim permits arbitrary intermediate integer families and arbitrary
lengths, but restricts every edge to equal shortcut times.

The proof and finite control checks are author-recorded, tier 0. This
claim does not exclude unequal-time mergers such as those used in
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|the positive source reduction]].

## Roadmap

The stated limitation is proved. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/merger_methods|general affine merger formula]]
allows unequal times and has a different, still open global coverage
problem.

## Verification

Read the short proof. Finite checks of the hitting times and the
postabsorption exception run from the repository root with:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|shared evidence]]
does not replace the general hitting-time argument.
