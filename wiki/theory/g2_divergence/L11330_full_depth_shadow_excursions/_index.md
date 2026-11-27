---
name: theory/g2_divergence/L11330_full_depth_shadow_excursions
title: Bounded full depth permits large primitive shadow excursions
desc: "One explicit ordinary family has full depth six, good fixed original rays and small final shadow prices, but unbounded intermediate prices."
tags: []
sources: []
id: L11330
statement: |
  For every integer m>=1, let u be the least positive residue of
  5*(9^m)^(-1) modulo 4^m, b=8^m*u-5, h=5m, and n=b+2^h.
  The positive integers b,n share the first h shortcut letters
  (110)^m followed by 2m even letters, and both have full depth D=6.
  The fixed primitive original ray (1,-b) at source n has Q=2^h/(b+1)>1.
  At every cut t<=h its primitive local row is (1,-T^t(b)). Its price
  at 3m is greater than (9/8)^m times its initial price, while its price
  at h is smaller than the initial price. The source n stays at least n
  through time 3m and falls below n by h. The source varies with m; this
  is not a fixed-source cofinal or post-entry renewal counterexample.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:22:11Z
updated: 2026-10-29T04:22:11Z
---

# Bounded full depth permits large primitive shadow excursions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11330_full_depth_shadow_excursions/_proof|_proof]]: An explicit common parity word, exact primitive price, and an unconditional tail bound certify the shadow excursion family.

***

**Standing.** Author-recorded proof, tier 0. The
[proof](_proof.md) pays the unobserved infinite tail and gives the entire
ordinary family. No independent examination or formal verification is claimed.

**Role.** Full pd and a small window endpoint do not by themselves bound
the intervening primitive representation price. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/_index|joint renewal sketch instead retains all transport charges]].

## How to verify

The shared evidence checks primitive shadow normalization and family members
$m=1,2,4,8,16,32,64$:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11328_literal_joint_potential/evidence/main.py
```

## Roadmap

The family and its stated limitations are complete at author scope.
No conclusion about cofinal post-entry windows of one divergent original follows.
