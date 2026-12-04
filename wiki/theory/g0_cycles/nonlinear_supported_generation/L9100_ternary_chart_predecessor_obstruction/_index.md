---
name: theory/g0_cycles/nonlinear_supported_generation/L9100_ternary_chart_predecessor_obstruction
desc: "Finite power-of-three and mixed-chart transfers meet only predecessor components at ordinary cyclic clocks."
tags: []
sources: []
id: L9100
statement: |
  Use U_b=(1,1,3,1,1,b) and boundary charts H(n)=(2^s*n+j)/3^h,
  with (s,h) in {(1,1),(2,2),(4,3)} and j odd, not divisible by 3,
  satisfying -55*2^s < j < 47*3^h-55*2^s. Decode target carries with the
  source-anchored outgoing residue. For each fixed chart allow every
  single U_b and every two- or three-tile block with all b in {1,...,6}.
  The three resulting graphs have 481,1380,5895 edges. Every strongly
  connected component has a potential excluding the ordinary source clock
  interval 2/5<delta/r<1/2 except the predecessor singleton j=-1,-5,-19,
  respectively. Their retained loops are source rotations.
  For transitions between the three charts use target clocks
  K'=K+h_in-h_out, A'=A+s_in-s_out and carry
  (2^s_in*C+2^A'*j_out-3^K*j_in)/3^h_out; allow every single tile and
  every two-tile block with b,c in {1,...,6}. This graph has 609 vertices
  and 5060 edges, including 1621 single-tile edges. Its only component
  not excluded by the same clock potentials consists of the three
  predecessor charts. For a positive ordinary unit-3 source cycle, any closed ordinary target
  constructed from a cyclic cover in either specified grammar lies on
  that original primitive cycle, so these grammars supply no proper target cycle. The cyclic total changes in K,A telescope to zero.
  No statement about all longer blocks or other representative ranges is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:26:18Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9100_ternary_chart_predecessor_obstruction

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9100_ternary_chart_predecessor_obstruction/_proof|_proof]]: Proof and exact scope of L9100.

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
