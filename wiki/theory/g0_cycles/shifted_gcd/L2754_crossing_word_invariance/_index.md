---
name: theory/g0_cycles/shifted_gcd/L2754_crossing_word_invariance
title: "L2754: Crossings depend on the rational word rather than its scale"
desc: "L2754: Crossings depend on the rational word rather than its scale."
tags: []
sources: []
id: "L2754"
statement: "Let B=2^delta, delta>=2, and let distinct phases x_i of a primitive positive rational literal-unit 3x+1 cycle satisfy e_i=1 modulo delta and min x_i>1. For r>0 set U_i=r(x_i+1)/2. A strict crossing U_i=B^l U_j-a, r(B^l-1)/3<a<r(B^l-1)/2, l>=1, is equivalent to (3x_i+1)/(3x_j+1)<B^l<x_i/x_j, independently of r. Write x_i=W_i/D with positive odd W_i,D, h_i=floor(log_B x_i), h*=max h_i, V_i=B^(h*-h_i)W_i and Z_i=B^(h*-h_i)(3W_i+D). If V_s0<...<V_s(K-1) is the circle order, absence of all strict crossings is equivalent to Z_s0<...<Z_s(K-1)<B Z_s0."
status: "proved"
depends_on: []
tier: 0
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:13:00Z
---

# L2754: Crossings depend on the rational word rather than its scale

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2754_crossing_word_invariance/_proof|_proof]]: Author-recorded argument for L2754.

***

The scale-free criterion makes exact crossing tests linear after sorting. It also separates the geometric property from the ordinary integrality needed at r<1. An identity about crossings alone cannot impose the missing lattice constraint.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

The [complete argument](_proof.md) gives the exact hypotheses and scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] states the retained inputs, replay command, checked domains and limitations. Computational checks do not settle an unbounded open assertion.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The closing sketch]] retains the separate all-level crossing and crossing-free obligations.
