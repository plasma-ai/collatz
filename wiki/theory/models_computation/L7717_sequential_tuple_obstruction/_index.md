---
name: theory/models_computation/L7717_sequential_tuple_obstruction
title: "Finite ternary sequential tuples cannot pay all unit edges"
desc: "Finite ternary sequential tuples cannot pay all unit edges."
tags: []
sources: []
id: "L7717"
statement: "On U={n>=1:3 does not divide n}, no finite lexicographic tuple strictly decreasing on every halted shortcut edge n>1 can have every coordinate bounded below on a fixed discrete lattice and of the form W_a(n)+beta_a bitlen(n)+sum_p gamma_(a,q_a(n),p)v2(n-p)+c_a(n). Here W_a is a rational additive readout of a complete finite ternary DFA on canonical words, each coordinate may read in either direction, beta_a and gamma are rational, q_a and c_a have finite ranges, and the centres form a finite subset of Q intersect Z_2 containing no positive integer. A finite override at one is allowed."
status: "proved"
tier: 0
depends_on: ["L7716"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Finite ternary sequential tuples cannot pay all unit edges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7717_sequential_tuple_obstruction/_proof|_proof]]: Full author argument and its exact scope.

***

**Statement.** On U={n>=1:3 does not divide n}, no finite lexicographic tuple strictly decreasing on every halted shortcut edge n>1 can have every coordinate bounded below on a fixed discrete lattice and of the form W_a(n)+beta_a bitlen(n)+sum_p gamma_(a,q_a(n),p)v2(n-p)+c_a(n). Here W_a is a rational additive readout of a complete finite ternary DFA on canonical words, each coordinate may read in either direction, beta_a and gamma are rational, q_a and c_a have finite ranges, and the centres form a finite subset of Q intersect Z_2 containing no positive integer. A finite override at one is allowed.

**Standing.** Author-recorded, tier 0; no independent examination or
formalization. The [full proof](_proof.md) contains the current verification
record. This is a certificate-class result, not a resolution of termination.

[[theory/models_computation/L7716_joint_radix_windows/_index|L7716 supplies the joint digit-window bound]];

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
