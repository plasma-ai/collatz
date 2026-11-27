---
name: theory/g2_divergence/L11815_minimum_peak_join_selection
title: "Conditional complete minimum-peak joining"
desc: "A queue over positive integer inverse or grand-orbit vertices finds a least-peak paid join whenever one exists, with exact source clocks; termination under divergent H2 minimumhood remains open."
tags: []
sources: []
id: "L11815"
statement: "For the positive shortcut map T and fixed positive n, a priority queue on inverse edges y->2y and y->(2y-1)/3 when integral and positive, ordered by the maximum visited value, finds a least-peak m<n reaching any fixed actual target x_t whenever such an m exists. Nonpaid multiples of three may be pruned. Allowing the forward edge T(y), starting at n, and transporting exact labels (L,t) with T^L(y)=T^t(n), instead finds a join of least joint source/output peak whenever the positive grand orbit of n contains an integer below n. No fixed length, odd-count, run-count or peak cap is required, and no smaller-orbit convergence oracle is used. Exact minimum output peaks for (n,t)=(10459,0),(247131,4),(263259,8) are 27890,18745370,6318242, attained by m=8263,180391,246527 with (L,A)=(6,4),(40,26),(19,13). Exact minimum joint peaks for n=27,10459,247131,263259,77671 are 4616,27890,938330,2401676,785412368. The algorithms do not assert existence of payment or termination for a divergent H2 minimum."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T13:11:24Z"
updated: 2026-10-29T13:17:59Z
---

# Conditional complete minimum-peak joining

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11815_minimum_peak_join_selection/_proof|_proof]]: Finite integer sublevels make the queue fair; literal edge labels preserve one actual common future and closed lower sublevels prove exact finite minima.

[[theory/g2_divergence/L11815_minimum_peak_join_selection/evidence/_index|evidence/]]: Local entry point for the exact retained finite checks and their scope.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md)
and [[theory/g2_divergence/L11815_minimum_peak_join_selection/evidence/_index|local executable evidence]] state the exact scope.
No independent review or formal verification is claimed.

**Role in the target.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/_index|The whole-source joining sketch]]
uses this result to distinguish a complete search from an unproved supplier
for a permanent divergent H2 minimum. L528 remains open.

## Roadmap

The stated scoped result is proved at author standing. The separate
H2-dependent acquisition obligation remains open in the linked research sketch.
