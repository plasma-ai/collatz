---
name: theory/models_computation/burst_compression/L4493_source_quotient_interface
title: "Integral source-pair interface for binary ramps"
desc: "Integral source-pair interface for binary ramps."
tags: []
sources: []
id: L4493
statement: |
  For n>=2 and one binary word, use M=18n, q=8/9, z=128/243,
  the full-support lattice Lambda and the original pair (A_r,B_r) defined in the proof.
  Lambda has rank n+1 and pair rank two. Its pair-zero lattice is exactly
  (3^(2M+5)X-2^(3M+7)) times the lattice of integral vectors supported on
  0..2n-1 killing rows 0..n. Division decreases degree and does not increase
  sup norm. A nonzero paid vector with nonzero pair exists for every n>=2.
  If F(z)=w is one fixed ordinary integer, all paid pairs satisfy A_r=wB_r
  for sufficiently large n, with R_n, E and V as displayed in the proof.
  The first-live-head inequality delta<2M+3-2J-4n is a sufficient
  certificate for a negative three-adic pair ratio under its stated support conditions.
status: proved
tier: 0
lean: Collatz.L4493.claim
depends_on: ["L4471", "L4476"]
created: 2026-10-28T15:00:00Z
updated: 2026-11-23T20:33:20Z
---

# Integral source-pair interface for binary ramps

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4493_source_quotient_interface/_proof|_proof]]: Exact arguments with the original prefix costs and all integrality conditions retained.

***

**Statement.** For n>=2 and one binary word, use M=18n, q=8/9, z=128/243,
the full-support lattice Lambda and the original pair (A_r,B_r) defined in the proof.
Lambda has rank n+1 and pair rank two. Its pair-zero lattice is exactly
(3^(2M+5)X-2^(3M+7)) times the lattice of integral vectors supported on
0..2n-1 killing rows 0..n. Division decreases degree and does not increase
sup norm. A nonzero paid vector with nonzero pair exists for every n>=2.
If F(z)=w is one fixed ordinary integer, all paid pairs satisfy A_r=wB_r
for sufficiently large n, with R_n, E and V as displayed in the proof.
The first-live-head inequality delta<2M+3-2J-4n is a sufficient
certificate for a negative three-adic pair ratio under its stated support conditions.

**Current verification record.** Author-recorded, tier 0, by [the proof](_proof.md), which gives the uniform argument and has no independent review; finite checks do not replace it. The declaration named in the `lean:` field, `Collatz.L4493.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); it states the lattice and pair ranks, the pair-zero factorization with its degree and norm descent, the paid vector with nonzero pair, the integral source consumer and the first-live-head test, and proves them along the argument, using the zero-block statement of L4471 and the short relation of L4476. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the tier stays as recorded (tier 0).

**Evidence and scope.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/evidence/_index|The exact evidence]] retains both failed automatic rules and their tested repairs. No infinite positive ordinary source is supplied by a finite word.

## Roadmap

The interface is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/selection|The remaining selection problem]] is arithmetic avoidance of the possible short source line, not existence of a nonzero pair. The complete L528 sketch still needs extraction and schedule coverage.
