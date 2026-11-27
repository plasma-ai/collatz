---
name: theory/g0_cycles/nonlinear_supported_generation/L9099_bounded_phase_winding_obstruction
desc: "An exact potential excludes positive cyclic winding for the complete single-tile and bounded two-tile 35/59 grammar."
tags: []
sources: []
id: L9099
statement: |
  Every positive ordinary unit-3 cycle covered by r tiles
  U_b=(1,1,3,1,1,b) has 2/5 < delta/r < 1/2, where delta=sum(3-b).
  Let J be the 1362 even integers j in [-1924,846] not divisible by 59.
  Form a directed edge j to j' when a source word w is one U_b with any
  b>=1, or two U-tiles with b,c in {1,...,6}, j'=2^delta*j modulo 59,
  and (35C(w)+2^A*j'-3^K*j)/59 decodes as a positive target word with
  clock (K,A). There are exactly 4284 such edges, including 1200 single-tile
  edges; the single-tile search is complete with b<=21 by the explicit
  normalization tail bound. An integer potential with maximum 9 satisfies
  P(j')>=P(j)+delta on every edge. Hence no closed walk in this grammar
  can cover a positive ordinary unit-3 cycle. This statement concerns the
  specified fixed representative interval and joint lengths, not arbitrary
  height-dependent shifts or longer joined blocks.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:26:18Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9099_bounded_phase_winding_obstruction

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9099_bounded_phase_winding_obstruction/_proof|_proof]]: Proof and exact scope of L9099.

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
