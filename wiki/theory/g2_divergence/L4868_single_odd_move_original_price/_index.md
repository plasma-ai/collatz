---
name: theory/g2_divergence/L4868_single_odd_move_original_price
title: "Exact original price and finite occurrence for a single odd-letter move"
desc: "The original prefix permits integral coalescent edits, but their ternary divisibility forces an exponentially long zero tail."
tags: []
sources: []
id: L4868
statement: |
  Suppose a positive ordinary shortcut 3x+1 source n has actual
  parity prefix u1 0^d, where |u|=j, u has p odd letters and d>=1.
  The equal-endpoint alternate prefix u0^d1 has source
  m=n-2^j(2^d-1)/3^(p+1). Its displacement is an integer iff
  d is even and v3(d)>=p. If also m>0, the alternate prefix is
  actual, m<n, and the two originals have a common future; hence
  divergence and H2 transfer. Such a positive integral edit requires
  2*3^p<=d<=log2(n+1)+(p+1)log2(3/2).
  For each fixed n only finitely many actual occurrences can satisfy this
  necessary condition. No restriction on multiple-letter edits is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:16:24Z
---

# Exact original price and finite occurrence for a single odd-letter move

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4868_single_odd_move_original_price/_proof|_proof]]: Complete argument, hypotheses and limitations.

[[theory/g2_divergence/L4868_single_odd_move_original_price/evidence/_index|evidence/]]: Re-runnable exact finite checks, with their mathematical scope and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
establishes the stated implication at its explicit hypotheses. No independent
examination, formal verification or proof of L528 is claimed.

**Dependency roles.** No other corpus theorem is needed. The branch identity, lifting of the ternary valuation and binary-residue realization are derived directly; common futures preserve the tail-defined properties.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|source-preserving sketch]] retains the separate original-price,
actual-occurrence and terminal obligations. Its hardest open supplier is not
claimed to be strictly weaker than L528.

## How to verify

Read the complete statement and [proof](_proof.md), including the controls
and the limits of its application.

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4868_single_odd_move_original_price/evidence/main.py
```

The [[theory/g2_divergence/L4868_single_odd_move_original_price/evidence/_index|evidence scope]] states the finite domains
and the infinite assertions that computation does not establish.
