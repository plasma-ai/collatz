---
name: theory/g0_cycles/nonlinear_supported_generation/L9101_ordinary_lift_without_closure
desc: "Arbitrarily large ordinary paths preserve modular cyclic data and every rounded decoding failure of an explicit rational word."
tags: []
sources: []
id: L9101
statement: |
  For r=119 set b_i=3-(floor((i+1)*58/119)-floor(i*58/119)),
  w=U_b0...U_b118, K=714, A=1132, C=C(w), D=2^A-3^K, p=C/D.
  The reduced denominator of p is greater than one and coprime to 3*59.
  There are arbitrarily large positive ordinary unit-3 paths following ww
  such that the states separated by K rows agree modulo M=3^8*59^2,
  while their full closure residual C-D*n is nonzero. At each of the 119
  U-phases, canonical 35/59 rounding gives positive odd integer endpoints
  for the intervening K-row window, and its initial rounded state is below
  all six states of the initial U-tile. Nevertheless none of the 119
  resulting target carries decodes with clock (K,A). These paths and their
  finite congruences are not ordinary periodic sources.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:26:18Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9101_ordinary_lift_without_closure

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9101_ordinary_lift_without_closure/_proof|_proof]]: Proof and exact scope of L9101.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
retained exact evidence establish the stated scope at author standing.
No independent verification or solution of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/residue_transfers/_index|residue-transfer sketch]]
explains how this result changes the cyclic selection problem and what
remains missing.

## How to verify

Read the proof and the
[[research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence/_index|exact evidence domains]].
From the repository root run:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence/main.py

The finite replay is not a universal cycle selector or an independent review.

## Roadmap

The proposition is closed at author standing; its role toward L526 remains
conditional on the open ordinary cyclic source construction.
