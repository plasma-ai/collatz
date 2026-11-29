---
name: theory/g2_divergence/L9383_sublinear_odd_count_loss
title: "Cofinally sublinear odd-count loss transfers divergence"
desc: "An ordinary positive divergent orbit transfers divergence to a positive output whose odd-count deficit is sublinear along a cofinal subsequence."
tags: []
sources: []
id: L9383
statement: |
  Let T be the positive shortcut Collatz map, x_t=T^t(n), y_t=T^t(m),
  and q_x(t),q_y(t) their numbers of odd steps before t. If x_t tends
  to infinity and limsup_{t->infinity}(q_y(t)-q_x(t))/t >= 0, then y_t
  tends to infinity. More generally, for a fixed nonempty finite set S
  of positive integers, limsup_t max_{m in S}(q_m(t)-q_x(t))/t >= 0
  implies that at least one m in S has a divergent orbit.
status: proved
tier: 0
lean: Collatz.L9383.claim
depends_on: []
created: 2026-10-28T03:30:00Z
updated: 2026-11-27T16:34:15Z
---

# Cofinally sublinear odd-count loss transfers divergence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9383_sublinear_odd_count_loss/_proof|_proof]]: A harmonic product bound for the divergent input and the strict odd-density deficit of every positive cycle.

***

**Standing.** Author-recorded proof, tier 0. The [argument](_proof.md) is
elementary and uses ordinary positive integrality twice. The declaration
named in the `lean:` field, `Collatz.L9383.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
examination is recorded, so the tier stays as recorded (tier 0). The Lean
proof replaces the prose proof's harmonic product bound by the weaker
telescoping product bound
`(t+1)`, which suffices for the sublinear estimate.

**Role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/_index|infinite affine transport sketch]]
uses this consumer to allow an unbounded coefficient level. Selecting one
proper output with the required odd counts and transferring H2 remain
separate obligations.

## Roadmap

The stated conditional consumer and finite-set version are proved. No
existence theorem for a favorable output is included. Verification consists
of reading the product bound and positive-cycle argument in the proof.
