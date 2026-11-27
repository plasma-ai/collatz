---
name: theory/g0_cycles/nonlinear_supported_generation/L9112_bounded_changed_clock_exclusion
desc: "Changed-clock dyadic matches with total exponent budget 40 and depths at most three pin the source inside an exactly checked basin of 1."
tags: []
sources: []
id: L9112
statement: |
  Let u,v be positive exponent words of lengths l,h and sums A,B,
  with A+B<=40. Let Q=2^j for j in {1,2,3}, and integers s,t satisfy
  |s|,|t|<Q. Suppose E=2^A*3^h-2^B*3^l is nonzero and
  T_v((x+s)/Q)=(T_u(x)+t)/Q for a positive real x, where each T_word
  denotes its affine ordinary 3x+1 branch composition. Then x<25944094.
  Every positive odd integer below this bound reaches 1 under ordinary
  accelerated Collatz iteration. Consequently no state of a nontrivial
  positive ordinary cycle admits such a changed-clock match. There is
  no assertion for larger total exponents, depths or offsets.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:30:58Z
updated: 2026-10-28T17:30:58Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9112_bounded_changed_clock_exclusion

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9112_bounded_changed_clock_exclusion/_proof|_proof]]: Exact carry extrema bound the forced source value; direct descent checks close the stated finite domain.

***

**Standing.** Author-recorded computer-assisted finite-domain theorem,
tier 0. The [proof](_proof.md) reduces all words in the stated domain
to a finite exact clock calculation and a direct descending-induction
check. It imports no external verification-height premise.

This excludes one proposed short changed-clock repair in the
[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/_index|ordinary source-cover sketch]].
Longer or differently bounded constructions remain open.

## How to verify

From the repository root, run the
[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/evidence/_index|complete clock bounds and integer descent checker]]:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/evidence/main.py

The default check follows every odd start in the claimed interval until
its first smaller odd iterate. Cached successes warrant nothing.

## Roadmap

The finite-domain exclusion is closed at author standing. The unbounded
ordinary-source target supplier and prime-support payment remain open;
this theorem is not a prohibition on all changed-clock constructions.
