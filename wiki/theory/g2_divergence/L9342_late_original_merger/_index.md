---
name: theory/g2_divergence/L9342_late_original_merger
title: "An originally paid merger after both source bit boundaries"
desc: "A fixed ordinary half-prefix pair merges at clocks 7607 and 7606; a literal 713/712-letter certificate gives a conditional gate for arbitrary original prices."
tags: []
sources: []
id: L9342
statement: |
  For the positive shortcut 3x+1 map, put R=61*3^6894 modulo 2^710.
  If u is a positive odd integer, d>=3, n=2^d*u-1, and
  3^(d-3)*u=R modulo 2^710, then
  T^(d+710)(n)=T^(d+709)(floor(n/2)). The output is a fixed proper
  prefix with lexicographic price (u,d-1)<(u,d), where price(z) is
  (oddpart(z+1),v2(z+1)). For n=61*2^6897-1 the first common input
  point with the complete future of floor(n/2) occurs at clocks
  7607/7606, with 7254 odd steps on each side, a 10794-bit endpoint
  greater than n, and full envelope D=6, where
  D(z)=sup_{a>=0}(3*v2(T^a(z)+1)-2*a).
  For every h=6894+2^708*k, k>=0, the fixed pair
  61*2^(h+3)-1 and 61*2^(h+2)-1 has a common future at
  h+713/h+712, each clock 704 beyond its own source bit length,
  with endpoint greater than its original input.
status: proved
tier: 0
depends_on: [L9336]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:47:42Z
---

# An originally paid merger after both source bit boundaries

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9342_late_original_merger/_proof|_proof]]: An exact finite parity-word identity supplies a late common future; its original-price congruence extends without changing either original along a history.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The gate is conditional
on the original source's congruence. No assertion forces an arbitrary
eventual-GE or divergent H2 minimum to satisfy it.

The [proof](_proof.md) gives the literal word certificate and its extension
to arbitrary original $u,d$. The finite full-depth evaluation consumes
[[theory/g2_divergence/L9336_sparse_source_bank/_index|L9336's explicit positive-three cutoff]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|ordinary-return evidence]]
retains the exact words, reconstructs both complete base histories, and
checks all native controls. It does not replace the proof of the infinite
congruence family.

The base input leaves its prescribed three GE blocks before merging.
The displayed endpoint is also below an earlier near-diagonal state.
Thus this is neither a merger inside an infinite GE tail nor a continuation
of a schedule with increasing selected heights. The family varies the
original depth; it is not cofinal recurrence of one unchanged pair.

## Roadmap

The stated construction is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/_index|paid-descent sketch]]
still needs a source-dependent merger or exit theorem for an arbitrary
minimum, with eventual-language membership on the same paid original.
