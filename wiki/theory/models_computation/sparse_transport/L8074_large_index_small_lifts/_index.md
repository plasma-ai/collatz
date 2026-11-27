---
name: theory/models_computation/sparse_transport/L8074_large_index_small_lifts
title: "L8074: Large binary window index can coexist with unit lifts"
desc: "Large binary window index can coexist with unit lifts."
tags: []
sources: []
id: "L8074"
statement: "For every r>=2, choose a primitive a in F_(2^r) and a nonzero F2-linear functional ell. Put p=2^r-1 and epsilon_m=ell(a^m). The p by p cyclic window matrix V satisfies VV^t=2^(r-2)(I+J), |det V|=2^((r-2)2^(r-1)+1), and V^(-1)=2^(1-r)(2V^t-J). Every binary row t in its row lattice has all integer coordinates of tV^(-1) in {-1,0,1}. Repeating more rows does not change the lattice. For width p-1 and N=p, c_j=2V_(j,p-1)-1 is primitive, has norm p and coefficient sum one, and satisfies cV=2^(r-1)e_(p-1). Its first boundary is 2^(r-1), followed by p-1 zero boundaries."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:00:37Z
---

# L8074: Large binary window index can coexist with unit lifts

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8074_large_index_small_lifts/_proof|_proof]]: Proof of large binary window index can coexist with unit lifts.

***

For every r>=2, choose a primitive a in F_(2^r) and a nonzero F2-linear functional ell. Put p=2^r-1 and epsilon_m=ell(a^m). The p by p cyclic window matrix V satisfies VV^t=2^(r-2)(I+J), |det V|=2^((r-2)2^(r-1)+1), and V^(-1)=2^(1-r)(2V^t-J). Every binary row t in its row lattice has all integer coordinates of tV^(-1) in {-1,0,1}. Repeating more rows does not change the lattice. For width p-1 and N=p, c_j=2V_(j,p-1)-1 is primitive, has norm p and coefficient sum one, and satisfies cV=2^(r-1)e_(p-1). Its first boundary is 2^(r-1), followed by p-1 zero boundaries.

## Standing and verification

The argument is complete at author-recorded tier 0. No independent review or formal verification is asserted. The [proof](_proof.md) states the scope. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows/_index|The exact window evidence checks the numerical certificates, unchanged originals and controls]].

## Roadmap

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_selection|The window-selection sketch states the remaining quantitative supplier and full positive exit gap]]. No further obligation remains for this stated lemma.
