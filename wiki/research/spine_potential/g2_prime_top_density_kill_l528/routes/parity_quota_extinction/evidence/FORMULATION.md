---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/parity_quota_extinction/evidence/FORMULATION
title: "Formulation fixed before execution"
desc: |
  The (U') falsification census as fixed before execution: the original
  lead statement, the census domain and the pass/fail criteria that
  util/probe.py applies.
tags: []
sources: []
created: 2026-07-31T00:48:17Z
updated: 2026-09-17T15:18:18Z
---

# Formulation fixed before execution

***

Original lead: **`(U′)`: for every slack, every reachable plus-lane state has a finite credit-bounded all-odd subtree; the twin has an infinite `b=1` ray.**

Sharpening actually probed (verbatim):

> Reuse the report's exact child recurrence and credit increments `+2905` for depth 2, `-7095` for depth 1. Generate 5,000 deterministic plus-lane reachable states at hop 160: 2,000 Bernoulli-NT, 1,000 uniform, 1,000 orbit-like, and 1,000 adversarially selected by a 12-step lookahead that maximizes all-odd credit survival. Add exact rail-capital preload states obtained by following the best all-odd depth-2-biased paths from the canonical start for lengths 8..80. For slacks 6, 20, and 40, breadth-first search each credit-bounded all-odd tree to depth 400 with an explicit 5,000,000-node per-state cap. A plus state surviving to depth 400 with terminal credit positive and monotonically unbounded along a recovered path falsifies the strong finite-range pose; otherwise report extinction-depth tails and all capped/censored rows separately. Re-run the twin `b=1,dprev=2` ray to depth 400; its death falsifies the sign-site implementation. This finite census cannot prove `(U′)`.

Arithmetic: exact Python integers; deterministic seed 20260730. Bound: 5,000 states, depth 400, 5,000,000 nodes per state; the output states the exact completed count.
