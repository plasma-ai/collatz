---
name: theory/g2_divergence/L11329_initial_joint_envelope
title: An initial joint budget is not a permanent full-depth envelope
desc: "The source 31 has initial literal product 65/512, but every independent pair at a later equal-depth cut exceeds that budget."
tags: []
sources: []
id: L11329
statement: |
  For every positive ordinary shortcut source n>1, consider all positive
  fixed-cycle partial-clearing rows whose two original endpoints are
  full-pd cuts between bit_length(n) and t, before the first value below n.
  Use every donor offset and common positive conductor, discard zero
  evaluations, and identify repeated primitive original rays. Let t0 be
  the first cut with two such rays and let R0 be the minimum product
  (P_t0(r1)/Q(r1))*(P_t0(r2)/Q(r2)) over independent pairs in this bank.
  Every later full-pd cut u before the first value below n admits two
  nonzero primitive nonconstant original rays with joint product at most
  R0, even if its full-pd depth is bounded by the depth at t0.
status: refuted
tier: 0
depends_on: [L11328]
created: 2026-10-29T04:22:11Z
updated: 2026-10-29T04:22:11Z
---

# An initial joint budget is not a permanent full-depth envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11329_initial_joint_envelope/_refutation|_refutation]]: Exact source-31 initial rows and complete 122-price box exclusion at a later full-pd cut of the same depth.

***

**Standing.** Refuted at author scope, tier 0, by the ordinary source $n=31$.
The [refutation](_refutation.md) gives the complete finite reduction and
exact enumeration domain. No divergent orbit is constructed.

**Dependency roles.**
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328 bounds each local price by the square of the source times the proposed product budget]].
This reduces exclusion of every possible pair, including rows from any future
bank, to a finite local box.

## How to verify

The shared exact evidence reconstructs the initial bank and exhausts that box:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11328_literal_joint_potential/evidence/main.py
```

## Roadmap

The displayed universal envelope is refuted. A larger source-dependent budget
or a cofinal bound under divergence remains open in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/_index|accumulated-cost renewal sketch]].
