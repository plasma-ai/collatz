---
name: theory/g0_cycles/L12166_repeated_macro_conductor_obstruction
desc: "A whole-conductor commutator excludes every positive ordinary boundary cycle in the dense language (0,9)^h,(5)."
tags: []
sources: []
id: L12166
statement: |
  Let P(x)=(a*x+c)/b and Q(x)=(A*x+C)/B, where a,A
  are nonnegative integral powers of three, b,B are nonnegative integral
  powers of two, and c,C are integers. If h is a nonnegative integer,
  D_h=B*b^h-A*a^h
  is nonzero, and P^h followed by Q has an integer fixed point, then
  D_h divides K=(A-B)c+(b-a)C. For the boundary maps
  F_l(N)=(3^(21+l)N+2^l*1004872583)/2^(36+l),
  this excludes every positive ordinary boundary cycle whose order,
  up to rotation, is (0,9)^h,(5), for any integer h>=0.
  The common-fixed-point case K=0 and arbitrary block orders are not
  excluded by the size argument.
status: proved
tier: 0
depends_on: [L11060]
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:12:34Z
---

# theory/g0_cycles/L12166_repeated_macro_conductor_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12166_repeated_macro_conductor_obstruction/_proof|_proof]]: Clear the repeated affine composition and reduce its numerator modulo the full conductor to obtain a fixed commutator.

***

The [_proof.md](_proof.md) eliminates the repeated macro without
expanding its long word. The divisor is the entire ordinary conductor;
no coprimality with $b-a$ is assumed.

**Dependency roles.**
[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|L11060 supplies the literal boundary maps for the source-language application]].
The general commutator is proved directly here and uses no logarithmic
form theorem. This dense family has no label four and is outside the
long-four-run mechanism of
[[theory/g0_cycles/L12165_sparse_nonfour_exclusion/_index|L12165's sparse-order exclusion]].

**Standing.** Author-recorded proof, tier 0. No independent review or
solution of the complete ordinary half-target implication is claimed.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter supplies the least-period descent context]].
[[research/g0_cycles/full_u_weighted_selection/actual_order_selection|The selection sketch distinguishes the full ordinary implication from these literal-template results]].

## How to verify

Read the proof and run the shared exact source-order checks from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12165_sparse_nonfour_exclusion/evidence/main.py

Its [evidence index](../L12165_sparse_nonfour_exclusion/evidence/_index.md)
describes which checks concern this elementary statement. Matveev's
corollary is used by the separate sparse-order claim, not by this one.

## Roadmap

The commutator and stated dense-family exclusion are closed at author standing. General complementary words and the K=0 case require separate arguments.
