---
name: theory/g2_divergence/L9344_finite_postbit_ge_words
title: "Arbitrary finite GE words beyond an ordinary source's last bit"
desc: "Every finite GE word starting with 1110110 occurs after an odd prehistory of an ordinary source of fixed odd part 61; the chosen original changes with the word."
tags: []
sources: []
id: L9344
statement: |
  For the positive shortcut 3x+1 map let M0=1101110 and M1=1110110.
  For every K>=2 and K-block word W in {M0,M1} starting with M1,
  there is an even integer h with 0<=h<2^(7K-5) such that the
  fixed positive integer n=61*2^(h+3)-1 has h initial odd steps
  followed by the literal word W. Its bit length is h+9, so W
  extends 7K-9 steps past that boundary. Every input state strictly
  before the final endpoint retains the original lexicographic price
  (oddpart(n+1),v2(n+1))=(61,h+3). Its fixed half-prefix has price
  (61,h+2). To retain price also at W's final endpoint one may apply
  this construction with K+1 to W followed by one additional GE block,
  using the exponent bound for K+1. No single original
  realizing an infinite GE word is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:47:42Z
---

# Arbitrary finite GE words beyond an ordinary source's last bit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9344_finite_postbit_ge_words/_proof|_proof]]: Powers of nine solve the exact finite-word congruence; the price and bit-boundary calculations expose the remaining infinite-source quantifier gap.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The
[proof](_proof.md) is a finite-word construction using elementary
two-adic unit arithmetic. It disproves a uniform bound on finite
post-bit GE persistence from source integrality and forward price
retention alone. It supplies neither an infinite source nor an exit
theorem for one unchanged source.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|exact binary-lifting evidence]]
reconstructs seven example exponents. Only the $K=3$ example is
asserted there to have its full ordinary future computed.

## Roadmap

The stated construction is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/_index|fixed-source recurrence problem]]
cannot replace its unchanged original by this horizon-dependent
completion parameter. Turning compatible finite parameters into one
ordinary nonnegative parameter is unproved here.
