---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal/evidence
desc: |
  Exact actual-orbit controls for first disagreement, phase and copy
  changes, first-exit surgery, signed physical-address reanchoring,
  quotient height costs, and the full exit-carry bridge identity.
tags: []
sources: []
created: 2026-10-21T02:20:58Z
updated: 2026-10-21T02:20:58Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal/evidence/main.py`.
The driver uses exact standard-library arithmetic and `tools`, writes
no files, and should finish in seconds. Default, `--quick` and optimized
Python run the same finite domain.

The phase check constructs every integral positive `11010` event
with repetition count 2 through 8 and lift 1 through 12: 17 events
and 119 actually realized phase/copy-count pairs. It checks the first
disagreement by literal iteration, the rotated carries, the lift
transfer and both valuation budgets. The named event is
`x=6710891`, `r=5`, `y=1`; its two-copy prefix lift is 32,768
and its one-step-shifted four-copy lift is 48.

The first-exit family is checked at `r=1,5,9,13,17`. Its actual
exit words end in `00`; none is a rotation of the mechanical word
with the same length and weight. At `r=5`, literal iteration also
rejects the putative second copy and verifies the return lift
5,275,998. The general growth assertion is the explicit formula on
the owning page, not an extrapolation from these five cases.

Seven listed Farey pairs test the closed Wronskian, both signed parent
anchors, the original and shortened physical exponents, and the
negative shift. The unit-conductor pair is used only for the exact
Wronskian. At the six nonunit conductors and `r=3,5,17`, exact
integer comparisons check both quotient-height lower bounds and
the loss of the stated certificate. This is neither a window scan
nor a new proof of Bugeaud--Laurent's theorem.

The bridge test uses the positive actual events `11010` repeated
five times at 6,710,891 and `110` repeated three times at 507.
It follows separators of lengths 0, 1, 3 and 9 and subsequent
periods of lengths 1, 2, 5, 8 and 13, testing one or two copies
only when they actually occur. It retains all separator carries,
including the empty-word boundary and both old conductor signs.

Every domain is finite. No control is asserted divergent, globally
NT, or subject to cofinal H2. The computations supply no same-orbit
inventory, later recurrence, or bound on the general bridge defect.
The separate L886 driver checks its local height theorem's controls.
