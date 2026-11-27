---
name: theory/g0_cycles/nonlinear_supported_generation/L9097_rounded_block_minimum_descent
desc: "Exact 35/59 normalization and residue-rounded block descent, conditional on a cyclic decoded cover."
tags: []
sources: []
id: L9097
statement: |
  Let U_b=(1,1,3,1,1,b), b>=1, and V_b=(1,1,1,1,1,b+2).
  For a nontrivial positive ordinary unit-3 cycle with a cyclic U-cover,
  the homogeneous transfer H(n)=35n/59 is ordinary exactly when 59 divides
  one U-boundary. Writing C for the carry and D=2^A-3^K for the full
  conductor there, this gate is v59(C)>=v59(D)+1 and is automatic if
  59 does not divide D. When the gate holds, the V-cover is a nontrivial
  ordinary cycle with strictly smaller global minimum.
  Alternatively let j(n) be the even representative in 0,2,...,116 of
  -35n modulo 59 and R(n)=(35n+j(n))/59. For any cyclic grouping of the
  U-tiles, require each carry (35C(w)+2^A*j(n')-3^K*j(n))/59 to decode as
  a positive-exponent target word of clock (K,A), and require its internal
  target states to include a state below every internal source state in
  that group. Then the rounded targets form an ordinary nontrivial cycle
  with strictly smaller global minimum, without the shared-59 gate.
  For a single tile, the comparison is automatic for n>=7. Neither assertion
  supplies a universal cyclic cover or containment in the original prime support.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:26:18Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9097_rounded_block_minimum_descent

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9097_rounded_block_minimum_descent/_proof|_proof]]: Proof and exact scope of L9097.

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
