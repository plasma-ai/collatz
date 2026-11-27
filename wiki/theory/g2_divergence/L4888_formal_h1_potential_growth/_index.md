---
name: theory/g2_divergence/L4888_formal_h1_potential_growth
title: "Formal H1 with summable reciprocal multipliers and growing potential"
desc: "An explicit binary word pays exponential burst debt on every long run while having H1, growing multipliers and finite reciprocal mass."
tags: []
sources: []
id: L4888
statement: |
  There is an infinite binary word w with finite runs of ones such that,
  writing s(t) for its number of ones before t, P(t)=3^s(t)/2^t,
  d(t) for its number of consecutive ones starting at t,
  D(t)=sup_(u>=0)[3d(t+u)-2u], and
  F(t)=sum_(v>=t)P(t)/P(v), the following hold:
  D(t) is finite for every t and tends to infinity; P(t) tends to
  infinity and sum_t 1/P(t) is finite; F(t) is finite for every t
  and tends to infinity. At the consecutive maximal one-run starts
  tau_j, with lengths ell_j, for every fixed A>1/2,
  F(tau_j)/2^(ell_j/A) tends to infinity.
  This is a formal-word assertion; no infinite ordinary positive
  Collatz source or bounded-lag half-source pair is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:41:53Z
updated: 2026-10-28T06:41:53Z
---

# Formal H1 with summable reciprocal multipliers and growing potential

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4888_formal_h1_potential_growth/_proof|_proof]]: An explicit block construction, complete depth bounds, reciprocal summability, and lower bounds on every late potential.

[[theory/g2_divergence/L4888_formal_h1_potential_growth/evidence/_index|evidence/]]: Exact valley construction, ordinary parity witnesses, lifted carry replay, and native signed controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) constructs
the word and proves all infinite conclusions analytically. The finite
[evidence](evidence/_index.md) checks its integer construction and the
ordinary and carry controls used to interpret it; finite prefixes do
not establish an infinite ordinary source.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_burst_debt|burst-debt argument]]
uses this word to rule out a supplier based only on formal H1, reciprocal
summability and positive real affine divergence. It preserves the open
requirement to use one ordinary source and its actual companion.

The
[[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/_index|bounded-lag carry controller]]
is a distinct control: it keeps the literal half-source carry relation
and bounded lag, but has H2 on both tracks. Neither construction supplies
all the properties of a least L528 counterexample and its H1 companion.

## How to verify

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4888_formal_h1_potential_growth/evidence/main.py`.
The proof needs no external theorem. The evidence index states the
finite domains and separates exact checks from numerical diagnostics.

## Roadmap

The formal statement is proved at author standing. Ordinary realization
and the fully coupled bounded-lag H1/H2 preparation problem are separate
open questions in the linked research argument.
