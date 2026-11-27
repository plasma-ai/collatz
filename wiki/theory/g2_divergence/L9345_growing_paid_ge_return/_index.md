---
name: theory/g2_divergence/L9345_growing_paid_ge_return
title: "A growing GE return of an originally paid prefix"
desc: "The actual state y=3x+2 merges inside either GE block and grows over two blocks; short original-source bridges realize this return beyond the bit boundary for infinitely many exponents of every odd part."
tags: []
sources: []
id: L9345
statement: |
  Let T be the positive shortcut 3x+1 map, M0=1101110 and M1=1110110.
  If x,y are positive integers with y=3x+2 and the next two literal
  input blocks belong to {M0,M1}, then T^a(x)=T^a(y), where a=4
  when the first block is M0 and a=5 when it is M1, and
  T^14(x)=T^14(y)>y>x. For every fixed positive odd integer u,
  infinitely many h>=1 give the fixed originals
  n=u*2^(h+3)-1 and m=n>>1=u*2^(h+2)-1 with an actual state
  y=T^s(m)=3*T^t(n)+2 at the start of two literal GE blocks,
  with t>bitlength(n), s=t-1>bitlength(m). Hence they have the
  preceding merger and growing return on the same originally paid
  pair, of lexicographic prices (u,h+3) and (u,h+2). This is
  existence of infinitely many exponents for each u, not coverage of
  every given original exponent or an infinite GE word.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:32:44Z
---

# A growing GE return of an originally paid prefix

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9345_growing_paid_ge_return/_proof|_proof]]: Literal branch identities give a merger, and powers of nine select ordinary exponents whose fixed half-prefix reaches the gate after both original digit streams end.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The
[proof](_proof.md) gives the local merger identities and an elementary
binary lift for the original sources. No independent examination or
whole-GE exclusion is claimed.

The [ordinary histories and controls](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/growing_return.md)
include complete replays for odd parts 1 and 5. The input and output
advance together after the gate, and the output exceeds its gate value
after fourteen further steps.

## Roadmap

The conditional construction is complete at author standing.
The [fixed-source supplier](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/_index.md)
remains open: a proposed minimum's exponent cannot be replaced by the
one the lift selects. No source-dependent theorem forces this gate or
an exit for an arbitrary unchanged original.
