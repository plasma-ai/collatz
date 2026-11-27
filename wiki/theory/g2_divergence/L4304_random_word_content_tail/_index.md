---
name: theory/g2_divergence/L4304_random_word_content_tail
title: Exponential tails for the numerical content of independent words
desc: |
  Suffix injectivity gives an exponential content tail and almost-sure sublinear content uniformly over all windows.
tags: []
sources: []
id: L4304
statement: |
  For binary words define F_1(z)=3z/2, F_0(z)=(z+1)/2,
  F_w(z)=(3^O_w z+E_w)/2^|w|, and g_w=gcd(3^O_w-2^|w|,E_w).
  Let the bits be independent, with both probabilities at every position
  at most a fixed theta<1. For every epsilon>0 there are C,c>0 such that
  Pr(O_W>=1 and log g_W>=epsilon n)<=C n^2 exp(-c n) for every length-n
  window W, uniformly in its starting position. Log denotes the natural
  logarithm. Consequently, for an infinite such tape, almost surely
  max{log g_[t,s):0<=t<s, O_[t,s)>=1}=o(s).
  The analogous conclusions hold with multiplier 5 and with signed
  zero-branch deposit -1. These are statements about formal words,
  not about any specified positive integer orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:51:00Z
updated: 2026-10-26T15:10:20Z
---

# Exponential tails for the numerical content of independent words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4304_random_word_content_tail/_proof|_proof]]: Complete author argument for L4304, with its scope and controls.

***

**Standing.** Complete author-recorded argument, tier 0. No independent
whole-statement review or Lean warrant is retained. This does not prove L528.

This bounds all numerical content, including formal factors, probabilistically. It gives no uniform deterministic bound on selected words.

The [proof](_proof.md) states the conventions and all deductions.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/evidence/_index|shared finite evidence]] checks
the declared exact fixtures and controls. The infinite conclusion rests on
the written argument, not on an extrapolation from those checks.

## Roadmap

The stated proposition is closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/_index|The whole-target sketch]] retains the unresolved
same-integer occurrence and nonzero-height obligation.
