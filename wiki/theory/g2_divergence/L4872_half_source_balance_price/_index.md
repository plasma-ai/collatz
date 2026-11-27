---
name: theory/g2_divergence/L4872_half_source_balance_price
title: "Original price at actual half-source balance cuts"
desc: "The ordinary-source zero-lag price remains open; first-balance signs, an exact negative-root formulation and rational and quinary controls isolate its missing input."
tags: []
sources: []
id: L4872
statement: |
  Let T be shortcut 3x+1. For every positive odd ordinary integer n>=3,
  put h=(n-1)/2, X_t=T^(t+1)(n), Y_t=T^t(h), and
   a_t=s_n(t+1)-s_h(t), where s counts odd steps before the indicated time.
  At every t>=0 with a_t=0, abs(X_t-Y_t)<n.
status: open
depends_on: []
created: 2026-10-27T19:15:00Z
updated: 2026-10-27T19:17:30Z
---

# Original price at actual half-source balance cuts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4872_half_source_balance_price/analysis|analysis]]: First-balance sign, a negative-root identity and the unproved ordinary-lattice bound.

[[theory/g2_divergence/L4872_half_source_balance_price/evidence/_index|evidence/]]: Deterministic finite domains, exact controls and limits of the mathematical checks.

***

**Standing.** Open. No tier is asserted. The retained partial arguments and finite checks do not establish the universal ordinary-source price.

**Dependency roles.** The [analysis](analysis.md) proves the first-balance sign and negative-root identity, but neither those statements nor the finite tests prove this price. [[theory/g2_divergence/L4870_recurrent_lag_renewal_transport/_index|L4870 bypasses the price in one conditional recurrent-lag consumer]]; the price remains relevant to the separate anchor and terminal routes.

## Roadmap

Prove the ordinary-lattice first-balance price and then control the accumulated original price at later returns from negative lag. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|source-preserving sketch]] keeps actual occurrence, complete timing and the escaping-lag branches separate. No strictly weaker keystone is claimed.

## How to verify

Read the exact statement and [partial arguments and controls](analysis.md). From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4872_half_source_balance_price/evidence/main.py
```

The [[theory/g2_divergence/L4872_half_source_balance_price/evidence/_index|evidence scope]] states the exact finite domain and its limits.
