---
name: theory/g2_divergence/L12989_fixed_prime_exchange_price
title: "A fixed-prime lower bound for complete exchange prices"
desc: "With any fixed finite nonnative prime support, complete exchange prices have an effective inverse-polylogarithmic lower bound, even with unbounded prime powers."
tags: []
sources: []
id: L12989
statement: |
  Let Pi be a finite set of primes disjoint from {2,3}. There are effectively
  computable c_Pi,K_Pi>0 such that for all coprime positive integers R!=S whose
  prime divisors outside2,3 lie in Pi, with H=max(R,S),
  non6(RS(R-S))/H >= c_Pi (1+log H)^(-K_Pi).
  The prime powers are unrestricted. Consequently, if H<=C X^4, this quantity
  cannot be <=C' X^(eta-1) along X->infinity for fixed C,C'>0 and eta<1.
  The argument uses Matveev2000 Corollary2.3 and Yu1998 Theorem1 at their
  published statement-level standing; their proofs are not reconstructed.
status: proved
tier: 0
depends_on: ['L12988']
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:23:03Z
---

# A fixed-prime lower bound for complete exchange prices

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12989_fixed_prime_exchange_price/_proof|_proof]]: Complete author-recorded argument for L12989, with its precise scope.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
states the hypotheses and its imported premises. No independent examination,
formal verification, or solution of L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 supplies the complete price interpretation and source-cancellation law for the application]].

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
