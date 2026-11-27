---
name: theory/models_computation/L7708_finite_lexicographic_path_synthesis
title: "Complete finite synthesis of lexicographic path costs"
desc: "Zero-cost path restriction and maximal scalar payment decide arbitrary finite lexicographic dimension on a fixed graph and rational weight cone."
tags: []
sources: []
id: L7708
statement: "Let G be a finite directed graph with distinct start S and absorbing finish Z, trimmed to vertices on S-to-Z walks. For integer vector edge costs, every complete walk has strictly positive lexicographic total cost if and only if successive scalar vertex potentials, zero at S and Z, make the current coordinate nonnegative on the current graph, followed by restriction to zero reduced-cost edges and trimming, and no complete walk remains after the last coordinate. If each coordinate is chosen independently from a rational polyhedral convex homogeneous parameter cone with homogeneous rational-linear edge costs, existence of any finite tuple is decidable by maximal scalar payment; at most |E(G)| coordinates suffice whenever a tuple exists. Rational data can be scaled coordinatewise to integer data."
status: proved
tier: 0
lean: Collatz.L7708.claim
depends_on: []
created: 2026-10-27T12:10:11Z
updated: 2026-11-10T01:57:08Z
---

# Complete finite synthesis of lexicographic path costs

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7708_finite_lexicographic_path_synthesis/_proof|_proof]]: Shortest-path potentials isolate zero-cost complete walks, and maximal payment preserves every possible later coordinate.

[[theory/models_computation/L7708_finite_lexicographic_path_synthesis/evidence/_index|evidence/]]: Paid resets and incompatible loops distinguish layered lexicographic synthesis from uniform edge payment.

***

A complete walk is finite and may repeat vertices. At each coordinate,
only complete walks with zero total in every earlier coordinate remain.
Later coordinates may therefore reset on a walk that has already paid.

The [proof](_proof.md) supplies the scalar potential lemma, the complete
layered certificate, the maximal-payment procedure, and an exact dual
certificate for its nonnegative parameter special case. The cone contains
zero and is closed under addition. Parameters for different coordinates are
independent; a nonhomogeneous or cross-coordinate restriction is outside
the synthesis statement.

**Standing and verification.** Author-recorded proof, tier 0. The
declaration named in the `lean:` field, `Collatz.L7708.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the tier
stays as recorded. The
[evidence](evidence/_index.md) exercises paid and unpaid resets, a zero path,
a second-coordinate payment, a graph needing two coordinates, and an
incompatible pair of loops. These finite tests are diagnostics of the
implementation, not a replacement for the completeness argument.

## Roadmap

The fixed-graph method is closed at author standing. The
[[research/models_computation/automatic_order_compatibility/sequential_ranks|canonical source/quotient product]]
applies it to one fixed deterministic word machine. Choosing a machine
that admits all-input Collatz descent remains open.
