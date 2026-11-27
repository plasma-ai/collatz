---
name: theory/g2_divergence/L4874_half_source_normalized_price
title: "Normalized carry price for one actual half-source pair"
desc: "An open all-lag source price with exact binary-lift formulas, a proved one-lift inequality and an unresolved zero-lift step."
tags: []
sources: []
id: L4874
statement: |
  For shortcut 3x+1, let n>=3 be any odd ordinary positive integer,
  h=(n-1)/2, X_t=T^(t+1)(n), Y_t=T^t(h), and
  a_t=s_n(t+1)-s_h(t), where s counts preceding odd steps.
  Put p_t=3^max(a_t,0), q_t=3^max(-a_t,0), b_t=q_t X_t-p_t Y_t.
  Then R_t=abs(b_t)/3^abs(a_t)<n for every t>=0.
status: open
depends_on: []
created: 2026-10-27T21:15:00Z
updated: 2026-10-28T03:46:07Z
---

# Normalized carry price for one actual half-source pair

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4874_half_source_normalized_price/analysis|analysis]]: The exact source-dependent recurrence, shifted alignment, controls and open valuation supplier.

[[theory/g2_divergence/L4874_half_source_normalized_price/evidence/_index|evidence/]]: Exact local controls, five completed ordinary histories and a deterministic pruned binary-lift search through depth 512.

***

**Standing.** Open; no tier is asserted. Exact local identities and
finite ordinary checks do not establish a uniform-in-time price.

**Role.** At a=0 this contains
[[theory/g2_divergence/L4872_half_source_balance_price/_index|the open balance price]].
Together with bounded lag it would supply the valuation hypothesis of
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|L4873's complete-envelope consumer]].
It does not close the unbounded recurrent or escaping-lag branches of
L528. A first-integer clearing credit is a different quantity.

## Roadmap

The [analysis](analysis.md) retains the whole original binary cylinder,
proves the high-bit-one lift, and isolates the high-bit-zero inequality.
Its stronger \(R\leq2n/9\) candidate also has a paid one lift, while
the zero lift remains open. Complete tests through every odd original
below two million and the retained larger inputs find no counterexample;
the rational endpoint control explains why endpoint order alone is
insufficient. Neither observation changes the open standing.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|source-carry sketch]]
states exactly what this open price would supply to L528.

## How to verify

The analysis gives signed, quinary, rational and ordinary-prefix controls.
From the repository root, run

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4874_half_source_normalized_price/evidence/main.py
```

The [evidence scope](evidence/_index.md) distinguishes exact finite
replays from the pruned search and from the unproved universal statement.
