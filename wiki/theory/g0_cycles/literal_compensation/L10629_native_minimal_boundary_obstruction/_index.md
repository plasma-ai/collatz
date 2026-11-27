---
name: theory/g0_cycles/literal_compensation/L10629_native_minimal_boundary_obstruction
desc: "The complete native 125 census excludes every lower-rank target retaining a height-three difference-one half crossing."
tags: []
sources: []
id: L10629
statement: |
  The positive native 3x+125 cycle through 899 has original primitive
  rank (74,181729). No positive native 3x+125 cycle below that rank admits
  an even presentation with even exponent total and a half crossing
  (m/b,d)=(-1,3), where d and m are defined in the proof. This remains
  true when presentations by repetition are allowed. Deleting the
  specified repeated state from the original source retains that boundary
  but has unpaid denominator 138135740854712623. The assertion is a
  native boundary-retention obstruction, not an ordinary-only obstruction.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10629_native_minimal_boundary_obstruction

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10629_native_minimal_boundary_obstruction/_proof|_proof]]: Author proof of L10629, including its exact hypotheses, controls and limitations.

***

The minimum-bound census is complete through period 74. Its only even
primitive periods are4,8,74, and their half crossings are different.
The period 19 target of
[[theory/g0_cycles/literal_compensation/L10628_changed_count_point_returns/_index|the changed-count repair]]
shows why preserving the boundary is an unnecessary restriction.

## Standing and evidence

Author-recorded tier 0. No independent whole-statement review or promotion
is asserted. The [full argument](_proof.md) gives the precise scope.
[[research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/_index|The retained evidence]] reconstructs the required
words and computations from exact inputs. Run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/main.py`
from the repository root.

## Roadmap

The stated claim has no open clause. The
[[research/g0_cycles/higher_support_literal_descent/closed_return_repairs/_index|whole cycle sketch]] retains the unknown ordinary-source
selector, uncovered source classes and original coprime totals. This result
does not settle L526.
