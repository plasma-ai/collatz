---
name: theory/g0_cycles/nonlinear_supported_generation/L9105_accepted_nonlinear_row_packets
desc: "Explicit supported nonlinear rows and closed native packets, including accepted mixed products and quotients, with ordinary integrality failures retained."
tags: []
sources: []
id: L9105
statement: |
  The positive ordinary path from 2639 to its first visit to 5 pays
  Q_1(593,23;233)=59 and its successor 89; this row escapes the F2-span
  of that path's original row classes. The frozen T_137 cycle at 41,
  of clock (40,72), admits the five-quotient and endpoint construction of
  (1,35,121,125) given in the proof; its rows at 1 and 121 escape the
  original quadratic span. The frozen T_313 cycle at 47, of clock (49,92),
  admits the fourteen accepted steps in the proof to (11,173,13), using
  one even-degree product. All intermediate inputs and outputs are on
  the respective frozen source supports. The targets have native clocks
  (4,14) and (3,12) and unit-normalized initial states 1/137 and 11/313,
  so neither is an ordinary unit cycle. On the T_137 source, the complete
  accepted binary-quotient closure has 237 row inputs and contains 1 but
  not 35,121,125, although all four target tops have degree-one Laurent
  certificates in the source tops. The T_5 cycle at 347 also pays the
  closed divisor target (23,37,29); its ordinary normalization 23/5 is
  nonintegral. No statement supplies an ordinary positive cyclic source.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:51:57Z
updated: 2026-10-28T11:51:57Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9105_accepted_nonlinear_row_packets

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9105_accepted_nonlinear_row_packets/_proof|_proof]]: Exact supported recipes, quadratic-span certificates, native conductors and the separation of formal and accepted quotient closure.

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
