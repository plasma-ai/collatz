---
name: theory/g2_divergence/L11550_signed_newton_carry_family
title: Signed Newton carries and an exponential ordinary-origin family
desc: For a positive integer path 8h_(n+1)=9h_n+s_n, s_n in {0,1}, the Newton carries C_N=(h_0+sum_(m<N)8^m
  Delta^m s_0)/8^N are integral on each valid prefix and satisfy C_N+sum_(j<L)8^j Delta^(N+j)s_0=8^L
  C_(N+L). For N=2^r, r>=3, the positive original h_0=8(8^N-1)/17 follows (01)^(N/2), has
  C_N=(2^N+16)/34, and then follows at least floor((r+6)/3) zero digits. Its native shifted
  original 2h_0-4 is already less than 8^N. Thus no polynomial-in-N carry bound holds uniformly
  after the ordinary-origin digit cutoff.
tags: []
sources: []
id: L11550
statement: For a positive integer path 8h_(n+1)=9h_n+s_n, s_n in {0,1}, the Newton carries
  C_N=(h_0+sum_(m<N)8^m Delta^m s_0)/8^N are integral on each valid prefix and satisfy C_N+sum_(j<L)8^j
  Delta^(N+j)s_0=8^L C_(N+L). For N=2^r, r>=3, the positive original h_0=8(8^N-1)/17 follows
  (01)^(N/2), has C_N=(2^N+16)/34, and then follows at least floor((r+6)/3) zero digits. Its
  native shifted original 2h_0-4 is already less than 8^N. Thus no polynomial-in-N carry bound
  holds uniformly after the ordinary-origin digit cutoff.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T09:58:33Z
---

# Signed Newton carries and an exponential ordinary-origin family

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11550_signed_newton_carry_family/_proof|_proof]]: Complete author argument, with its ordinary-integer scope and remaining limitations.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
review is claimed. Its [[research/g2_original_source_carry/original_arithmetic/evidence/_index|executable evidence]] checks the stated
finite witnesses; the all-length conclusion follows from the argument.

## Roadmap

The exact coordinate identities and counterfamily are closed. A source-dependent bound or another mechanism forcing failure for every fixed positive 9/8 origin remains open; that conclusion is the restricted exclusion itself.
