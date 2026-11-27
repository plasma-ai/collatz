---
name: theory/g2_divergence/L4542_ordinary_readout_prefix_freezing
title: "Ordinary source readout and prefix freezing"
desc: "Parity readout recovers the ordinary binary source, and retaining its sufficiently long prefix prevents a cheaper positive source."
tags: []
sources: []
id: L4542
statement: |
  For a length-t shortcut Collatz parity prefix of weight o and carry c,
      its least source r_t in [0,2^t) has endpoint R_t=(3^o r_t+c)/2^t
      in [0,3^o). The recurrence b_t=e_t XOR (R_t mod2),
      r_(t+1)=r_t+b_t 2^t recovers the source binary digits. An infinite
      tape has an ordinary nonnegative realizer iff these digits vanish
      eventually. If t>d(n)=v2(n+1) and 2^t>n, no positive integer
      sharing n's length-t parity prefix has smaller lexicographic
      (u,d) order, where u(n)=(n+1)/2^d(n). For odd n>1, the only
      positive source cheaper than n sharing h=(n-1)/2's length-t
      prefix, when t>d(h) and 2^t>n, is h itself.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:40:00Z
updated: 2026-10-27T20:52:49Z
---

# Ordinary source readout and prefix freezing

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4542_ordinary_readout_prefix_freezing/_proof|_proof]]: Parity readout recovers the ordinary binary source, and retaining its sufficiently long prefix prevents a cheaper positive source.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review, formal verification, or whole-target solution is asserted.



## How to verify

Read the [argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/evidence/_index|exact evidence]] checks the stated finite examples
and controls. Quantified conclusions rest on the argument, not on a finite search.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/_index|paired-source argument]] explains the implication for
original-source descent and the missing coverage. L528 remains open.
