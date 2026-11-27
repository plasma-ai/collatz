---
name: theory/g2_divergence/L9336_sparse_source_bank
title: "Finite depth certificates and a sparse source-bank consumer"
desc: "A full ternary depth envelope has an explicit finite cutoff; cofinal certified hits from one fixed finite bank force one divergent H2 output, and every proper binary prefix is originally paid."
tags: []
sources: []
id: L9336
statement: |
  For the positive shortcut 3x+1 map put d(z)=v2(z+1),
  D(z)=sup_{h>=0}(3d(T^h(z))-2h), and J(z)=13 bitlength(z+1).
  Every positive integer z satisfies
  D(z)=max_{0<=h<=J(z)}(3d(T^h(z))-2h).
  Let x_t=T^t(n) be divergent. Fix a finite nonempty set M of positive
  integers, a finite nonempty rational affine palette P with positive
  slopes, and W>=0. Suppose unbounded input times t admit m in M,
  s>=0, and (a,b) in P with T^s(m)=a x_t+b and the displayed finite
  maximum at T^s(m) at most W. Then at least one fixed m in M has a
  divergent H2 orbit. The clocks need not be ordered between certificates.
  For n>=2 every m=floor(n/2^j), 1<=j<bitlength(n), has strictly
  smaller lexicographic (u(m),d(m)) than n, where u(z)=(z+1)/2^d(z).
  No cofinal-hit supplier is asserted.
status: proved
tier: 0
depends_on: [L4506]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:44:32Z
---

# Finite depth certificates and a sparse source-bank consumer

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9336_sparse_source_bank/_proof|_proof]]: The ternary growth ceiling gives a finite full-depth test; finite pigeonhole extraction fixes one ordinary output, and binary truncation lowers its original order.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The consumer requires
one fixed finite bank, one fixed palette, and one fixed depth bound. It
does not construct infinitely many certified hits.

**Dependency role.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 identifies H2 with cofinal bounded full depth envelopes]].
The finite cutoff, ordinary-orbit extraction, and original-source payment
are proved directly in the [proof](_proof.md).

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_hits|ordinary-hit tests]]
give complete finite controls and delimit the unresolved supplier. Run their
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/_index|exact evidence entry point]]
to reproduce the displayed examples; the universal statements rely on the
proof, not on the finite checks.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/_index|descent sketch]]
still needs cofinal certified incidence for an arbitrary divergent H2
minimum. Input word completeness, positive checkpoint frequency, and a
bounded mean output clock are not hypotheses of this consumer.
