---
name: theory/g0_cycles/L2306_moving_annulus_triangle_supplier
desc: "Three literal rational sources defeat all ordinary pairs and single canonical triangles over every common annulus phase."
tags: []
sources: []
id: "L2306"
statement: "Every primitive positive literal rational 3x+1 odd cycle with minimum above one has either an ordinary odd-state pair difference of norm below one, or a nonzero primitive canonical annular triangle of norm below one for some common annulus boundary. For unequal weights use the actual primitive vector of weight differences; when all three weights coincide use (1,-2,1) in increasing placed-state order. Every common phase is allowed, but no combination of two triangles is included."
status: "refuted"
tier: 0
depends_on: []
created: 2026-10-27T07:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2306_moving_annulus_triangle_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2306_moving_annulus_triangle_supplier/_refutation|_refutation]]: Three literal rational sources defeat all ordinary pairs and single canonical triangles over every common annulus phase.

[[theory/g0_cycles/L2306_moving_annulus_triangle_supplier/evidence/_index|evidence/]]: Exact executable evidence for the stated selector claim.

***

Moving the common annulus boundary does not rescue single canonical
triangles, even when every ordinary pair is also admitted. Three held
literal rational words defeat the complete family.

The complete argument is in [[theory/g0_cycles/L2306_moving_annulus_triangle_supplier/_refutation|refutation]]. Its standing
is author-recorded, tier 0. No independent examination or integer-cycle
proof is claimed. The
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|selector analysis]] explains its place in the
whole-target sketch and the remaining gap.

## Verification

Run the exact replay from the repository root:

```
uv run --no-sync python -O wiki/theory/g0_cycles/L2306_moving_annulus_triangle_supplier/evidence/main.py
```

The replay reconstructs literal sources and coefficient vectors. Exact zero
is retained as zero, never counted as a strict norm certificate.

## Roadmap

The stated refutation of moving-annulus single-triangle and ordinary-pair suppliers is closed at author standing (tier 0; no independent review or Lean formalization). Supplying a certificate family that survives all literal sources in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|the selector analysis]] remains open.
