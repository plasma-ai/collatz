---
name: theory/g2_divergence/L4890_coupled_quiet_burst_blocks
title: "Coupled quiet blocks and growing companion bursts"
desc: "A conditional full-future construction, exact ordinary controls through burst length thirty, and an all-carry preparation bound."
tags: []
sources: []
id: L4890
statement: |
  Use the exact paired shortcut 3x+1 carry recurrence from (a,c)=(1,0),
  driven by companion bits e, with f=e XOR (c mod2). Set K=3,W=12,
  ell_j=j+5 for j>=1. Suppose an infinite concatenation u_j 1^ell_j
  has |u_j|<=floor(5 ell_j/4), enters each burst at a=3, stays in
  |a|<=3 with c<0 after the initial clock, starts every forced input
  block with zero, gives every input one-run starting at local r the
  score 3*(length within that block)-2r<=12, and multiplies the carry magnitude across
  block j by at least 2^floor(ell_j/10), using max(1,|c|) at its start.
  Then the full input envelope D_X is at most 12 at all block starts,
  the full companion envelope D_Y tends to infinity, sum1/|c_t| is
  finite for t>=1, and E_t/G_t tends to a negative nonzero limit.
  Here E=c/3^max(-a,0) and G is the input homogeneous multiplier.
  Such blocks exist for ell=6,...,30. The first 24 have an explicit
  fixed ordinary 895-bit realization after14 common odd steps, with
  complete D_X<=12 at all 24 cuts. All 25 have a separate fixed ordinary
  963-bit realization with complete D_X<=12 at all 25 cuts. Both converge.
  Extending the bare 878-letter word to945 letters increases its least
  half-source by 88297290704602613173*2^878; this is not stabilization.
  Infinite extension and positive ordinary infinite realization are not
  asserted. Separately, for fixed K>=1, preparations from a fixed lag
  in [-K,K], staying in that band and reaching K before an ell-one
  companion burst, can cover every initial carry residue only if their
  maximal length satisfies
  P>=ell/log2(1+cos(pi/(2K+2)))-O_K(log ell).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:30:16Z
updated: 2026-10-28T11:52:23Z
---

# Coupled quiet blocks and growing companion bursts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4890_coupled_quiet_burst_blocks/_proof|_proof]]: Elementary carry, envelope and counting proofs with finite ordinary scope kept explicit.

[[theory/g2_divergence/L4890_coupled_quiet_burst_blocks/evidence/_index|evidence/]]: Exact integer and rational checks with finite scopes and optimization-safe failure predicates.

[[theory/g2_divergence/L4890_coupled_quiet_burst_blocks/extension|extension]]: Exact extension, positive nested lift and a separate complete ordinary control.

***

**Standing.** Author-recorded, tier 0. The [[theory/g2_divergence/L4890_coupled_quiet_burst_blocks/_proof|proof keeps infinite extension conditional]].
Both finite ordinary sources converge. Neither is a counterexample to L528.

The [length-thirty extension](extension.md) retains the exact additional
word, its positive original-source lift and the distinct complete ordinary
control. The guard-absence assertion remains about the 895-bit control.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_coupled_blocks|research argument]] records the original-source gap,
primitive residual cancellation and the limits of finite steering predicates.

## How to verify

From the repository root run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4890_coupled_quiet_burst_blocks/evidence/main.py

The [[theory/g2_divergence/L4890_coupled_quiet_burst_blocks/evidence/_index|evidence description]] specifies the exact scope.

## Roadmap

An invariant family supplying every next accepted block is open. Even such
a formal infinite construction would still need a positive ordinary source.
