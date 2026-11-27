---
name: theory/g2_divergence/L9337_paid_merger_cylinder
title: "An eight-step merger cylinder for a paid-source consumer"
desc: "One actual hit of a specified affine cylinder by an original binary prefix transfers the entire divergent H2 future; occurrence of such a hit remains unproved."
tags: []
sources: []
id: L9337
statement: |
  For the positive shortcut 3x+1 map, every positive integer
  x congruent to 181 modulo 768 and y=(x+2)/3 satisfy
  T^8(x)=T^8(y)=(27x+233)/256. Their first eight parity words
  are respectively 10000101 and 10011100.
  Consequently, fix an ordinary positive source n with divergent H2
  orbit and a proper positive binary prefix m=floor(n/2^j),
  1<=j<bitlength(n). If there are t,s>=0 with
  x=T^t(n) congruent to 181 modulo 768 and T^s(m)=(x+2)/3,
  then this same m has a divergent H2 orbit and strictly smaller
  lexicographic (u,d) order than n, where d(z)=v2(z+1) and
  u(z)=(z+1)/2^d(z). No occurrence theorem for the displayed
  condition is asserted.
status: proved
tier: 0
depends_on: [L4506, L9336]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:42:26Z
---

# An eight-step merger cylinder for a paid-source consumer

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9337_paid_merger_cylinder/_proof|_proof]]: Exact word maps and their complete parity cylinders give a merger; a common future transfers divergence and H2 to the same originally paid source.

***

**Standing.** Author-recorded by Plasma AI, tier 0. This is a conditional
consumer with an explicit finite merger, not a supplier or a proof of L528.
The [proof](_proof.md) gives the complete branch and residue calculation.

**Dependency roles.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506's envelope criterion]]
makes H2 invariant under sharing a future tail.
[[theory/g2_divergence/L9336_sparse_source_bank/_index|L9336's prefix-payment conclusion]]
compares the two original sources, without restarting at the merger value.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/merger_hits|fixed-source tests]]
give an ordinary example, the exact failure of its fixed-history pullback,
and signed ternary and quinary controls. Their
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/_index|evidence entry point]]
checks the literal words, identities, source histories and full envelopes.

## Roadmap

The finite identity and conditional consumer are closed at author standing.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/_index|descent sketch]]
still needs an actual occurrence for a fixed originally paid pair associated
with every hypothetical divergent H2 minimum. No weaker-than-L528
classification of that supplier is claimed.
