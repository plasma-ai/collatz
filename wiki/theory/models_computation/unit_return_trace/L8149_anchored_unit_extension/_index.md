---
name: theory/models_computation/unit_return_trace/L8149_anchored_unit_extension
title: "The terminal rank-one anchor extends to a chain map"
desc: "The terminal rank-one anchor extends to a chain map."
id: "L8149"
statement: "For m=3,q=(4), let B={-3,-2,-1,0,1,2}, let S_2,S_3 linearize the canonical radix carry maps on Z[B], and let d_1(v,w)=(S_2-I)v+(S_3-I)w. The degree-zero map J(e_0)=e_1, J(e_k)=0 for k!=0, extends to a chain map of the length-two Koszul complex of S_2-I,S_3-I."
status: "refuted"
depends_on: []
tier: 0
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# The terminal rank-one anchor extends to a chain map

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8149_anchored_unit_extension/_refutation|_refutation]]: Exact argument, hypotheses, and limitations.

***

For m=3,q=(4), let B={-3,-2,-1,0,1,2}, let S_2,S_3 linearize the canonical radix carry maps on Z[B], and let d_1(v,w)=(S_2-I)v+(S_3-I)w. The degree-zero map J(e_0)=e_1, J(e_k)=0 for k!=0, extends to a chain map of the length-two Koszul complex of S_2-I,S_3-I.

The terminal example already refutes this particular extension. A
different relative complex or a different anchor is not ruled out.

## Evidence and standing

Author-recorded tier 0. [_refutation.md](_refutation.md) gives the argument
and its scope; no independent review or Lean warrant is asserted.
[[research/models_computation/unit_return_trace/word_boundaries/evidence/_index|The shared executable evidence reconstructs the exact inputs and states the finite coverage]].

## Roadmap

The stated argument is complete at author level.
[[research/models_computation/unit_return_trace/word_boundaries/_index|The complete cycle-exclusion sketch keeps the remaining lattice and literal-height compatibility gaps explicit]].
