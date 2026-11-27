---
name: theory/models_computation/pair_trace/L10425_ordered_current_finite_bounds/_proof
desc: "Exact finite endpoint enumeration certifies the stated primitive and block bounds."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:30:00Z
---

# theory/models_computation/pair_trace/L10425_ordered_current_finite_bounds/_proof

***

The separate odd-count budgets are defined completely in
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/primitive|the primitive construction]].
The [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|executable evidence]] reconstructs every
word in the stated finite domains and merges all actual endpoint multiplicities.
It uses rational intervals, never floating comparisons or cached output.

For 0<x<=1, the harmonic kernel satisfies
K(x)=x^(-2)+sum_(j>=1)(x+j)^(-2), with the last sum between 0 and 2.
Thus its integral between r/q and t/q is enclosed by
q(t-r)/(rt) and that value plus 2(t-r)/q.
The regular U term is enclosed by sixteen exact summands and decreasing
integral tails, whose logarithms are enclosed by alternating rational bounds.
All root constants use rational power enclosures. The hinge integral is
computed exactly after splitting at its rational zero.

The ordered module certifies the two separate budgets, the direct and
commutator formulas for each marked difference, and A_n=0 at every depth
1 through 16. The coalesced module builds all four actual two-step suffixes
and checks the strict inequalities at input depth 12. Total terminal depth
does not exceed 16. All guards remain active under python -O.
This is author-recorded finite computational evidence, not an infinite estimate.


## Verification

Author-recorded proof, without independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The evidence record]] distinguishes the exact finite checks from the analytic deductions.
