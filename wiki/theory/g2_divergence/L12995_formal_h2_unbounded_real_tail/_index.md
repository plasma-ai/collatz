---
name: theory/g2_divergence/L12995_formal_h2_unbounded_real_tail
title: "A formal H2 word with unbounded real tails"
desc: "A formal parity word has depth-two full-pd anchors, growing multipliers and finite real completion, but unbounded tails at those anchors."
tags: []
sources: []
id: L12995
statement: |
  For the formal binary word w obtained by concatenating (110)^(12j)0^j
  for j=1,2,..., put s_t=sum_(i<t) w_i and P_t=3^(s_t)/2^t.
  Then P_t tends to infinity and S=sum_(i>=0,w_i=1) 1/(3P_i) is finite.
  If d_t is the length of the consecutive run of ones starting at t,
  every start of a 110 block is a full-pd anchor of depth2, meaning
  3d_(t+h)<=3d_t+2h for every h>=0. With
  R_t=P_t sum_(i>=t,w_i=1) 1/(3P_i), the start t_j of the last110
  before the j-th zero run satisfies R_(t_j)>=5/9+(8/9)2^j.
  Thus formal H2, P_t tending to infinity and finite real completion
  do not imply bounded real tails, even at shallow full-pd anchors.
  No positive ordinary integer realizing this word is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T04:36:36Z
updated: 2026-10-30T04:36:36Z
---

# A formal H2 word with unbounded real tails

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12995_formal_h2_unbounded_real_tail/_proof|_proof]]: Stage growth makes the real series converge, while the zero runs force arbitrarily large tails at depth-two anchors.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a formal-word
construction. It is not a divergent positive integer orbit or a refutation
of L528; ordinary realization of this word is not established.

## How to verify

Read the [proof](_proof.md), including its normalization of the real tail.
The short exact affine checks in
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/anchor_and_tail_limits|the tail analysis]] illustrate the construction without supplying its infinite
conclusion.

## Roadmap

The formal counterexample is complete at author standing. Whether a positive
least divergent H2 source has a stronger tail bound requires an additional
ordinary-integer argument; this construction does not decide it.
