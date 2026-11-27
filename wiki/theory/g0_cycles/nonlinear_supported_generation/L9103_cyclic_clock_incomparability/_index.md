---
name: theory/g0_cycles/nonlinear_supported_generation/L9103_cyclic_clock_incomparability
desc: "Equal-clock positive cycles are incomparable under sorted domination; positive-offset row-top divisibility cannot give a distinct equal-length cycle."
tags: []
sources: []
id: L9103
statement: |
  Let q>1 be odd and d nonzero odd. Two positive odd T_(q,d) cycles,
  with q*n+d>0 on every state and the same presented clock (K,A), obey
  sum log(1+d/(q*n_i))=A log2-K logq. Sorted pointwise domination of one
  cycle by the other forces equality of their state multisets and primitive
  cycles. If d>0, two positive cycles with the same presented length and
  a bijection for which each target row top divides its corresponding
  source row top must also be the same cycle, even without assuming equal
  exponent sums. A smaller minimum alone is not pointwise domination.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:51:57Z
updated: 2026-10-28T11:51:57Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9103_cyclic_clock_incomparability

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9103_cyclic_clock_incomparability/_proof|_proof]]: Logarithmic cycle balance and the exact pointwise comparison it supports.

***

**Standing.** Proved at author-recorded tier 0. The [proof](_proof.md)
states the exact scope. No independent review or solution of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/row_operations/_index|row-operation sketch]] explains how this result
constrains accepted cyclic generation and identifies the remaining ordinary
source supplier.

## How to verify

Read the proof. The [[research/g0_cycles/nonlinear_supported_generation/row_operations/evidence/_index|exact evidence account]]
identifies the finite domains and native input lists. From the repository
root run:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/row_operations/evidence/main.py

This replay checks the retained finite witnesses, not the missing universal
cyclic-source assertion or independent standing.

## Roadmap

The stated result is closed at author standing. Its use toward an ordinary
cycle contradiction remains conditional on the open source construction.
