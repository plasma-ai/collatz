---
name: theory/g0_cycles/L2302_real_small_selector
desc: "Proper rational cycles need not admit a nonzero real-small zero-sum value."
tags: []
sources: []
id: "L2302"
statement: "Every primitive positive literal rational 3x+1 odd cycle with common reduced denominator d>1 and minimum above one admits an integer coefficient vector c with sum c_i=0 and 0<|sum c_i x_i|<1."
status: "refuted"
tier: 0
depends_on: []
created: 2026-10-27T07:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2302_real_small_selector

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2302_real_small_selector/_refutation|_refutation]]: Proper rational cycles need not admit a nonzero real-small zero-sum value.

[[theory/g0_cycles/L2302_real_small_selector/evidence/_index|evidence/]]: Exact executable evidence for the stated selector claim.

***

Proper rational cycles need not admit a nonzero real-small zero-sum value.
The literal word $(1,1,3)$ has states $(19,31,49)/5$. Its real value
lattice is $(6/5)\mathbb Z$, although its least nonzero two-prime norm
is $1/5$.

The complete argument is in [[theory/g0_cycles/L2302_real_small_selector/_refutation|refutation]]. Its standing
is author-recorded, tier 0. No independent examination or integer-cycle
proof is claimed. The
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|selector analysis]] explains its place in the
whole-target sketch and the remaining gap.

## Verification

Run the exact replay from the repository root:

```
uv run --no-sync python -O wiki/theory/g0_cycles/L2302_real_small_selector/evidence/main.py
```

The replay reconstructs literal sources and coefficient vectors. Exact zero
is retained as zero, never counted as a strict norm certificate.

## Roadmap

The stated refutation of real-small zero-sum selection on rational cycles is closed at author standing (tier 0; no independent review or Lean formalization). Supplying a strict unit-selection certificate for integer cycles in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|the selector analysis]] remains open.
