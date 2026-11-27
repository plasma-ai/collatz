---
name: theory/g2_divergence/L4414_secondary_depth_pd_failure
title: Primary pd does not control the secondary 110 depth
desc: Complete positive Collatz basins have primary pd depth two and secondary depth one at time zero, while the secondary depth at time four is arbitrarily large.
tags: []
sources: []
id: L4414
statement: |
  For the shortcut Collatz map, put d(x)=v_2(x+1) and
  e(x)=floor(v_2(x+5)/3). For every integer k>=1 there exists
  a positive integer seed whose entire parity sequence is
  1100(110)^k 0^r (10)^infinity for some integer r>=1.
  Its orbit reaches 1, all its primary depths are at most two,
  and time zero is pd with d(x_0)=2. Yet e(x_0)=1 and e(x_4)=k.
  Thus there is no finite bound for e(x_4) depending only on
  d(x_0) and e(x_0) on this class. In particular primary pd
  does not imply e(x_h)<=e(x_0)+floor(2h/3) for every h>=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:40:00Z
updated: 2026-10-26T23:49:45Z
---

# Primary pd does not control the secondary 110 depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4414_secondary_depth_pd_failure/_proof|_proof]]: The primitive root 2 modulo powers of 3 gives actual bounded completions, and the 110 affine coordinate has arbitrarily large depth four steps after a primary pd time.

***

**Standing.** Author-recorded counterexample theorem, tier 0.
Every witness is a complete positive integer Collatz orbit;
no infinite property is inferred from a finite parity window.

The [proof](_proof.md) completes each prescribed prefix by a
power-of-two tail and proves its full primary pd property.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/logarithmic_supply|logarithmic-supply
sketch]] uses this result to reject transfer of primary pd to the
secondary expanding-block coordinate. Source-dependent bounds
or different cofinal selections are outside this refutation.

**How to verify.** The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|shared
evidence]] checks k=2,3,4,5 using exact integer seeds and verifies
that their terminal states are the stated powers of two. The
proof supplies the infinite tails and arbitrary k.

## Roadmap

The stated transfer inequality is false even in the complete
no-111 subcase. This does not refute L528.
