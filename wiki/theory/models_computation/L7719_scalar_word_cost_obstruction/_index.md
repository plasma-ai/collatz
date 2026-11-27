---
name: theory/models_computation/L7719_scalar_word_cost_obstruction
title: "Scalar word costs with finite binary budgets cannot pay all unit edges"
desc: "Scalar word costs with finite binary budgets cannot pay all unit edges."
tags: []
sources: []
id: "L7719"
statement: "For either base b=2 or b=3 and either reading direction, a rational additive readout W of a complete finite DFA on canonical base-b words cannot yield a bounded-below strict scalar rank F(n)=W(n)+beta bitlen(n)+sum_p gamma_(q(n),p)v2(n-p) on all halted unit shortcut edges n>1, 3 not dividing n. Here beta and gamma are rational, q is the terminal state, and P is a finite subset of Q intersect Z_2 with no positive integer centre. An override at one is allowed."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Scalar word costs with finite binary budgets cannot pay all unit edges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7719_scalar_word_cost_obstruction/_proof|_proof]]: Full author argument and its exact scope.

***

**Statement.** For either base b=2 or b=3 and either reading direction, a rational additive readout W of a complete finite DFA on canonical base-b words cannot yield a bounded-below strict scalar rank F(n)=W(n)+beta bitlen(n)+sum_p gamma_(q(n),p)v2(n-p) on all halted unit shortcut edges n>1, 3 not dividing n. Here beta and gamma are rational, q is the terminal state, and P is a finite subset of Q intersect Z_2 with no positive integer centre. An override at one is allowed.

**Standing.** Author-recorded, tier 0; no independent examination or
formalization. The [full proof](_proof.md) contains the current verification
record. This is a certificate-class result, not a resolution of termination.



**Construction consequence.**
[[research/models_computation/automatic_order_compatibility/joint_word_costs/_index|The word-cost construction explains which all-input
comparison link this result changes and the surviving sparse alternative]].

**How to verify.** Read the full proof and its linked derivation. From the
repository root run the shared
[[research/models_computation/automatic_order_compatibility/joint_word_costs/evidence/_index|exact finite calibration entry point]].
Those checks support finite examples only, with their scope stated there.

## Roadmap

The stated proposition is closed at author standing. Constructing a paying
comparison outside this class remains open.
