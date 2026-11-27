---
name: theory/g2_divergence/L12992_paid_source_supported_exchange_paths
title: "Finite paid source-supported exchange schedules"
desc: "Two seven-edge schedules keep one fixed initial original, use fresh originals and triples, pay complete costs and deadlines, and certify their source-prime support."
tags: []
sources: []
id: L12992
statement: |
  For n=59718906902231428199135911, initial primitive original
  (133734320049626216811,308396621495008988467), and cuts
  71,104,109,112,118,140,148, the retained exact originals specify two
  seven-edge schedules. At each edge both local leadings squared are <=X^3,
  both values are positive and <=2X, their maximum is >=X/2, Jstar^16<=X^15,
  and4Jstar<X. Each outgoing pays its leading and positive upper-value body
  at the next displayed cut, and the last outgoing pays at149. The initial
  row pays at71. Each schedule has eight distinct originals and seven
  distinct unordered primitive comparison triples, with V' dividing V.
  In one schedule new numerator primes are supported by n,n+1 and positive
  gaps X_j-n observed by the edge cut; in the other they are at most that cut
  and have explicit nonzero actual pair-difference dividends. The initially
  paid numerator support is retained in either case. No cofinal schedule,
  divergence, infinite selector, or H2-forcing implication is asserted.
status: proved
tier: 0
depends_on: ['L12988']
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:23:03Z
---

# Finite paid source-supported exchange schedules

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12992_paid_source_supported_exchange_paths/_proof|_proof]]: Complete author-recorded argument for L12992, with its precise scope.

[[theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence/_index|evidence/]]: Exact primitive-row replays, source-support witnesses, finite gap searches, and arithmetic control families.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
states the hypotheses and its imported premises. No independent examination,
formal verification, or solution of L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 defines the complete source prices and cancellation law used in the replay]].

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
