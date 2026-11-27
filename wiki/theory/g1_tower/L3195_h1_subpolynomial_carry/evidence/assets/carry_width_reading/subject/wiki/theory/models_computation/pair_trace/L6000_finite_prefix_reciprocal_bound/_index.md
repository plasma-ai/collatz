---
name: theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound
desc: "Every finite nonrepeating shortcut orbit has an explicit uniform reciprocal bound, including the terminal-segment correction."
tags: []
sources: []
id: L6000
statement: |
  For T(n)=n/2 at even n and (3n+1)/2 at odd n, let x_0,...,x_L
   be pairwise distinct positive integers with x_(i+1)=T(x_i) for i<L.
   For every integer k>=0, #{i<=L:x_i<=2^k}<=4*2^(39k/40).
   If x_i>=M>=1 for every i, then sum_(i=0)^L 1/x_i<=K*M^(-1/40),
   where K=8/(1-2^(-1/40)). Consequently the logarithmic +1 carry
   of any such prefix is at most (K/3)*M^(-1/40). No assertion about
   the trajectory after L, or about a repeatedly traversed cycle, is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T06:07:30Z
---

# theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_proof|_proof]]: Proof of L6000: Every finite nonrepeating shortcut orbit has an explicit uniform reciprocal bound, including the terminal-segment correction.

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/_index|evidence/]]: Finite parity, compression and distinct-segment checks support the reciprocal bound.

***

This estimate can be used before a first descent or eventual convergence is known. Its no-repeat hypothesis prevents applying it to an infinite traversal of a cycle. The infinite-orbit reciprocal conclusion is already recorded in [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]; the present proof is self-contained and keeps the finite terminal correction.

## Verification

Author-recorded; no independent tier is asserted. Read [the complete argument](_proof.md). From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/main.py`.

## Roadmap

The stated result is proved at author standing. [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|The survival-transport sketch]] states the remaining all-horizon obligations.
