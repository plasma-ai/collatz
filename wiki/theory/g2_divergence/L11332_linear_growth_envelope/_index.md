---
name: theory/g2_divergence/L11332_linear_growth_envelope
title: Linear state growth does not repair the initial joint envelope
desc: "The source-31 full-depth cuts 8 and 12 refute even linear state-growth credit, by a complete 207-price box exclusion."
tags: []
sources: []
id: L11332
statement: |
  For every positive ordinary shortcut source n>1, form the literal bank
  from all full-pd endpoints between bit_length(n) and the current cut,
  every donor and positive conductor, discarding zero evaluations and
  identifying repeated primitive original rays. Let t be its first cut
  with two independent rays and F_t its minimum product (P1/Q1)*(P2/Q2).
  Every later full-pd cut u before the original first floor exit, whose
  full depth is no greater than that at t, admits two nonzero distinct
  primitive nonconstant original rays with product at most
  F_t*max(1,X_u/X_t), even allowing arbitrary future literal endpoints.
status: refuted
tier: 0
depends_on: [L11328]
created: 2026-10-29T07:47:36Z
updated: 2026-10-29T07:47:36Z
---

# Linear state growth does not repair the initial joint envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11332_linear_growth_envelope/_refutation|_refutation]]: A complete original-source reduction to 52358 nonzero primitive local rows at the full-depth cut 12.

[[theory/g2_divergence/L11332_linear_growth_envelope/evidence/_index|evidence/]]: A complete integer and rational enumeration of the necessary 207-price local box, including the initial literal bank.

***

**Standing.** Refuted at author scope, tier 0, by $n=31$, $t=8$, $u=12$.
The [refutation](_refutation.md) exhausts all possible primitive local rows
within the necessary price bound. This is stronger than a finite bank scan.
It does not refute cofinal renewal-or-descent on a divergent source.

**Dependency roles.**
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328 bounds the local prices by the proposed paid product times the source square]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/_index|renewal sketch therefore allows temporary acquisition debt and delayed repayment]].

## How to verify

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11332_linear_growth_envelope/evidence/main.py
```

## Roadmap

The universal per-cut envelope is refuted, including every smaller exponent
of its state-growth credit. An eventual bound or larger source-dependent
constant remains outside this counterexample.
