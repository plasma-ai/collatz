---
name: theory/g0_cycles/literal_compensation/L10628_changed_count_point_returns
desc: "Full affine residual certificates give four-phase native 125 and 251 descents at changed counts after target selection."
tags: []
sources: []
id: L10628
statement: |
  The native 3x+125 cycle with original primitive rank (74,181729)
  admits the source-paid point return (57X+487b)/1024 at its actual phase
  X=1501 to the primitive cycle through 143 of counts (19,33), maximum 1261.
  The native 3x+251 cycle with original rank (50,319051) admits
  (9X+41b)/256 at X=1445 to the primitive cycle through 91 of counts
  (40,74), maximum 15787. Both targets have explicit four-actual-phase
  expressions and satisfy every literal edge and the full seam through
  the affine residual identity in the proof. These are certificates for
  selected targets, not an ordinary target-word selection theorem.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10628_changed_count_point_returns

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10628_changed_count_point_returns/_proof|_proof]]: Author proof of L10628, including its exact hypotheses, controls and limitations.

***

A functional conjugacy at a single nonconstant affine chart preserves
the exponent counts. A point return can change them: its functional
residual is a multiple of the admitted source return residual. The full
source seam makes that residual zero at the actual source point.
These two finite native descents distinguish a paid changed-count seam
from an unproved target selector.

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
