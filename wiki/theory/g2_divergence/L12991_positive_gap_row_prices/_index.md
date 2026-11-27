---
name: theory/g2_divergence/L12991_positive_gap_row_prices
title: "Complete prices for positive return-difference rows"
desc: "Rows born from positive differences X_t-n have native denominators and an exact complete pair-price formula, while own-cut periodic centers face uniform expiry."
tags: []
sources: []
id: L12991
statement: |
  For one ordinary positive shortcut-three orbit with X_t>n, put d_t=X_t-n
  and q_t=2^t d_t/3^s_t. This original evaluation has non6 denominator1,
  non6 numerator non6(d_t), and local row(1,-n) at its birth cut t.
  For t<u with d_t,d_u>0, put L=u-t, O=s_u-s_t,
  K=2^L d_u-3^O d_t, G=gcd(3^O d_t,2^L d_u),
  g0=gcd(non6(d_t),non6(d_u)), and Omega=non6(d_t)non6(d_u)/g0^2.
  If K!=0, the complete price at u is
  Jstar=Omega non6(K) (G/g0)/2^L. The two leading coefficients at u are
  2^L/gcd(d_t,2^L) and1. Source cancellation is automatic, with
  S0=non6(d_t)/g0. No useful price inequality is asserted.
  If a divergent orbit also has sup_t C_t/3^s_t<infinity, the family of
  periodic-center originals (Delta_t/g_t,C_t/g_t), where
  Delta_t=3^s_t-2^t>0 and g_t=gcd(Delta_t,C_t), has own-cut leading
  A_t satisfying A_t^2/X_t^3>=c(32/27)^t eventually for a fixed c>0.
  Native scaling cannot remove its non6 denominator A_t.
status: proved
tier: 0
depends_on: ['L12988']
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:23:03Z
---

# Complete prices for positive return-difference rows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12991_positive_gap_row_prices/_proof|_proof]]: Complete author-recorded argument for L12991, with its precise scope.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
states the hypotheses and its imported premises. No independent examination,
formal verification, or solution of L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 supplies the complete primitive price identity and positive-three growth bound]].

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
