---
name: theory/g1_tower/L11756_binary_trace_normality_counterexample
desc: "A primitive trace decimation has singular binary diagonal border but nonsingular rational contact diagonal."
tags: []
sources: []
id: L11756
statement: |
  For every k>=4 and every primitive generator alpha of F_(4^k), put
  T=4^k-1, c=(T-1)/2, epsilon_i=(-1)^Tr(alpha^i) with only its sign at c
  flipped, and u_i=(1-epsilon_i)/2. The (c+2)-square integer matrix with
  rows (u_(c+i-j):0<=j<=c),-1 for 0<=i<=c, followed by
  (1,...,1,-2), is nonsingular modulo 2.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:37:15Z
---

# theory/g1_tower/L11756_binary_trace_normality_counterexample

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11756_binary_trace_normality_counterexample/_refutation|_refutation]]: A primitive trace decimation has singular binary diagonal border but nonsingular rational contact diagonal.

***

**Standing.** Refuted, author-recorded, tier 0. The counterexample uses k=4 and alpha=x^7 over modulus0x11d. Its binary border has rank 126 of 129 although its rational contact diagonal is nonsingular. This refutes the universal binary assertion only. The [counterexample](_refutation.md) covers the stated scope. No independent examination is claimed.

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/_index|shared argument places this result in the calibrated separation sketch]] and keeps all unproved implications explicit.

## Roadmap

Specify a cofinal family and prove rational normality or use unequal-grade Padé coordinates. Binary nonsingularity, when available, supplies only a valuation and not the required absolute determinant lower bound.

**How to verify.** Read the complete argument and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/_index|exact evidence coverage and limitations]]. From the repository root run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/main.py`. Finite checks do not certify a cofinal bound.
