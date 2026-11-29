---
name: theory/g0_cycles/shifted_gcd/L2755_general_sibling_reduction
title: "L2755: Sibling reduction in every failure cell"
desc: "L2755: Sibling reduction in every failure cell."
tags: []
sources: []
id: "L2755"
statement: "Let delta>=2, B=2^delta, M=B-1 and odd 0<d<M. On positive ordinary shifted integers with exact allowed rows 2^(1+delta k)V=3U+d*(B^k-1)/M, set s=2 for odd delta and s=3 for even delta, and c=d*(B^s-1)/(3M). Then c is integral and U and B^s U-c have the same successor, with their exact exponents differing by delta s. A strict crossing (u,B^l u-a) with l>=s and a=c modulo B^s reduces to a strict crossing (u,B^(l-s)u-(a-c)/B^s) with the same two successors and necessarily l-s>0."
status: "proved"
depends_on: []
tier: 0
lean: Collatz.L2755.claim
created: 2026-10-27T17:10:00Z
updated: 2026-11-24T18:27:42Z
---

# L2755: Sibling reduction in every failure cell

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2755_general_sibling_reduction/_proof|_proof]]: Author-recorded argument for L2755.

***

This extends the special sibling reduction at ratio five sevenths to every failure cell. Its endpoint argument uses the ordinary integer offset, and does not cover arbitrary rational offsets.

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:`
field, `Collatz.L2755.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded.

The [complete argument](_proof.md) gives the exact hypotheses and scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] states the retained inputs, replay command, checked domains and limitations. Computational checks do not settle an unbounded open assertion.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The closing sketch]] retains the separate all-level crossing and crossing-free obligations.
