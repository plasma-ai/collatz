---
name: theory/g2_divergence/L4527_guarded_d23_affine_companions
title: "Two guarded affine companions on the D23 return language"
desc: "Finite exact affine machines give literal divergent bounded-depth companions on two original ternary guards, without a source-coverage conclusion."
tags: []
sources: []
id: L4527
statement: |
  Let T be the positive shortcut Collatz map. Suppose x is a
  positive integer with literal infinite parity word
  0(110|1110)^infinity. If x=17 mod81, then y=(29x-7)/81
  is a positive integer and its literal T orbit diverges with
  every odd run of length at most five. If x=152 mod243,
  then y=(91x+19)/243 is a positive integer and its literal
  T orbit diverges with every odd run of length at most six.
  Thus both constructed sources are H2. The complete finite
  affine machines are supplied in the evidence. No assertion
  that an arbitrary H2 input satisfies either entire-tail
  premise or original arithmetic guard is made.
status: proved
tier: 0
depends_on: [L4506]
created: 2026-10-27T09:55:00Z
updated: 2026-12-09T08:08:24Z
---

# Two guarded affine companions on the D23 return language

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4527_guarded_d23_affine_companions/_proof|_proof]]: An exact parity-sensitive recurrence and bounded all-one paths prove the two conditional companion constructions.

[[theory/g2_divergence/L4527_guarded_d23_affine_companions/evidence/_index|evidence/]]: Exact checks of every language edge, all-one output path bounds, initial guards and cousin-map failures.

***

**Standing.** Author-recorded finite-state proof, tier 0. The
[proof](_proof.md) uses complete rational transition tables checked
by the [[theory/g2_divergence/L4527_guarded_d23_affine_companions/evidence/_index|local evidence entry point]].
The dependency on
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506]]
is the implication from uniformly bounded full depth envelopes to H2.

The input phase is before an even step following three odd steps,
not before those three steps. A contraction measured here cannot
be charged without adjustment to an earlier original source.
At the return-start phase, the minimum slopes of the supplied
machines are $29/27$ and $91/81$, both greater than one.

This result supplies further operations for the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|original-source descent problem]],
not a closure or coverage theorem for their images.

## How to verify

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4527_guarded_d23_affine_companions/evidence/main.py
~~~

## Roadmap

The stated finite exact affine companion machines on two ternary guards are closed at author standing (tier 0; no independent review or Lean formalization). Achieving contraction at the return-start phase and full source coverage in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|the original-source descent sketch]] remain open.
