---
name: theory/g0_cycles/shifted_gcd/L2756_aligned_window_supplier
title: "L2756: An aligned-window size supplier is false"
desc: "L2756: An aligned-window size supplier is false."
tags: []
sources: []
id: "L2756"
statement: "For every primitive positive rational literal-unit 3x+1 cycle with minimum greater than one and exact exponent gcd H>=2, put B=2^H, M=B-1, D=2^E-3^K, x_i=W_i/D, T_i=(W_i+D)/(2M), and h_i=floor(log_B x_i). Suppose the cycle has no strict two-center crossings. For circle-adjacent phases s,t form J=B^(h_t-h0)T_s-B^(h_s-h0)T_t, h0=min(h_s,h_t), also allowing h_t-1 in place of h_t at the wrapping edge. Let C be the set of nonzero |J| stripped of factors two and three. Then C contains an element at most D/M, or two distinct elements of C have a nonzero difference whose stripped core is at most D/M."
status: "refuted"
depends_on: ["L2754"]
tier: 0
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:13:00Z
---

# L2756: An aligned-window size supplier is false

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2756_aligned_window_supplier/_refutation|_refutation]]: Author-recorded refutation for L2756.

***

The refutation retains a primitive crossing-free word of length 15601. A shorter length-41 word already refutes the single-defect version, although differencing two cores repairs that short example. All these counterexamples have r>1; no statement restricted to actual failure cycles at r<1 is refuted here.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2754_crossing_word_invariance/_index|L2754 supplies the exact crossing-free criterion]]. The long word is the retained input of L2739; its arithmetic is recomputed rather than assumed from that claim.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

The [complete refutation](_refutation.md) gives the exact hypotheses and scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] states the retained inputs, replay command, checked domains and limitations. Computational checks do not settle an unbounded open assertion.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The closing sketch]] retains the separate all-level crossing and crossing-free obligations.
