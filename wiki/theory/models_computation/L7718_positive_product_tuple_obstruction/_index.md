---
name: theory/models_computation/L7718_positive_product_tuple_obstruction
title: "Finite positive-product min-plus tuples cannot pay all unit edges"
desc: "Finite positive-product min-plus tuples cannot pay all unit edges."
tags: []
sources: []
id: "L7718"
statement: "On U={n>=1:3 does not divide n}, no finite lexicographic tuple strictly decreasing on every halted shortcut edge n>1 can have every coordinate bounded below on a fixed discrete lattice and of the form H_a(n)+beta_a bitlen(n)+sum_p gamma_(a,q_a(n),p)v2(n-p)+c_a(n), where beta_a>=0 is rational, gamma is rational, q_a and c_a have finite ranges, and the finite rational 2-adic integral centre set contains no positive integer. H_a is a natural min-plus series on canonical ternary words in either reading direction, with every initial cost for first digit 1 or 2 and every final cost finite, an outgoing edge at each state on each digit, and some all-finite word product. A finite minimum of such series and an override at one are also allowed."
status: "proved"
tier: 0
depends_on: ["L7716"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Finite positive-product min-plus tuples cannot pay all unit edges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7718_positive_product_tuple_obstruction/_proof|_proof]]: Full author argument and its exact scope.

***

**Statement.** On U={n>=1:3 does not divide n}, no finite lexicographic tuple strictly decreasing on every halted shortcut edge n>1 can have every coordinate bounded below on a fixed discrete lattice and of the form H_a(n)+beta_a bitlen(n)+sum_p gamma_(a,q_a(n),p)v2(n-p)+c_a(n), where beta_a>=0 is rational, gamma is rational, q_a and c_a have finite ranges, and the finite rational 2-adic integral centre set contains no positive integer. H_a is a natural min-plus series on canonical ternary words in either reading direction, with every initial cost for first digit 1 or 2 and every final cost finite, an outgoing edge at each state on each digit, and some all-finite word product. A finite minimum of such series and an override at one are also allowed.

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
