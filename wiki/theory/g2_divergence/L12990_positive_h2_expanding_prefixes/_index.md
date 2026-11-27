---
name: theory/g2_divergence/L12990_positive_h2_expanding_prefixes
title: "Positive full-H2 orbits with arbitrarily long expanding prefixes"
desc: "Explicit positive integers follow arbitrarily many expanding 110 blocks while remaining above their original, then reach a power of two and the 1,2 cycle; full D is at most6."
tags: []
sources: []
id: L12990
statement: |
  For every k>=1 there exists h>=2 with 2^h congruent to -5 modulo3^(2k).
  For every such h, n=2^(3k)(2^h+5)/3^(2k)-5 is a positive integer whose
  actual shortcut-three orbit follows (110)^k to2^h. All states X_t with
  1<=t<=3k exceed n; subsequently the orbit reaches1. At every future state
  v2(X_t+1)<=2, so D(X_t)=max_(j>=0)(3v2(X_(t+j)+1)-2j)<=6 and D(n)=6.
  There are cofinally many pd times of depth1 on the eventual1,2 cycle, so
  the full H2 property holds. These orbits are not divergent.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:23:03Z
---

# Positive full-H2 orbits with arbitrarily long expanding prefixes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12990_positive_h2_expanding_prefixes/_proof|_proof]]: Complete author-recorded argument for L12990, with its precise scope.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
states the hypotheses and its imported premises. No independent examination,
formal verification, or solution of L528 is claimed.



## How to verify

Read the statement and [proof](_proof.md). The exact finite checks and their
limits are in [[theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence/_index|the source-exchange evidence]].
From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|source-exchange sketch]] retains the separate H2-conditioned
finite-extension gap. Finite checks do not prove that supplier.
