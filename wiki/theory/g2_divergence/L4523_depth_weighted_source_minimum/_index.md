---
name: theory/g2_divergence/L4523_depth_weighted_source_minimum
title: "A depth-weighted minimum for ordinary H2 sources"
desc: "A coercive integer height makes every hypothetical minimum divergent H2 source pd and admits finite-source extraction without a completion-price bound."
tags: []
sources: []
id: L4523
statement: |
  For the positive shortcut Collatz map put d(n)=v2(n+1),
  u(n)=(n+1)/2^d(n), J_p(n)=2^d(n) u(n)^p, and
  D(n)=max_{h>=0}(3d(T^h(n))-2h). For every integer p>=9,
  J_p is a positive integer height with finite sublevel sets. If the
  set S of divergent positive integer H2 sources is nonempty, any
  minimizer of J_p on S is 3 modulo 4, is not 2 modulo 3, and is pd, meaning
  D(n)=3d(n). Here H2 means cofinal pd times of bounded depth.
  More generally fix any positive integer n. Suppose there are
  positive integers m_j with J_p(m_j)<J_p(n), integers 0<=r_j<=s_j,
  and a fixed finite W, such that T^r_j(m_j) tends to infinity
  and D(T^s_j(m_j))<=W for every j. Then one of the m_j is a
  divergent H2 source with smaller J_p than n. Consequently these
  supplied data are impossible when n minimizes J_p on S.
status: proved
tier: 0
lean: Collatz.L4523.claim
depends_on: [L4506]
created: 2026-10-27T08:00:00Z
updated: 2026-11-24T18:27:42Z
---

# A depth-weighted minimum for ordinary H2 sources

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_proof|_proof]]: The ternary growth bound makes a height minimizer pd; a finite source bank extracts one literal divergent H2 orbit.

***

**Standing.** Author-recorded proof, tier 0. The [argument](_proof.md)
proves the height and conditional extraction statements. The declaration
named in the `lean:` field, `Collatz.L4523.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide); the Lean proof imports the Lean proof of
L4506 for the full-envelope equivalence. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained (no report, grade or decision record naming its subject date,
paths, scope and verdict), so the card stays author-recorded (tier 0).

**Dependency role.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 identifies cofinal bounded full depth envelopes with H2]].
The proof uses that implication at the supplied later exit times.
It does not assume finite completion or an inverse-price cap.

**Scope.** Minimizing this height differs from minimizing ordinary size
or the completed height. The minimum condition is on $J_p$. Neither
every ordinary iterate exceeding the original source nor every forward
multiplier being at least one is assumed. Those properties cannot be
imported from another choice of minimum.

## How to verify

Read the proof. The
[[theory/g2_divergence/L4524_weighted_original_source_pullbacks/evidence/_index|shared exact checks]]
also test the maximizing-time inequality on positive integers through
2000. This finite check does not replace the all-integer proof.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|weighted-source sketch]]
leaves the supply of smaller-height integer sources and their full
future exits open for arbitrary H2 inputs.
