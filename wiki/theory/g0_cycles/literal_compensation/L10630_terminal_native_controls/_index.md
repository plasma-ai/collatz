---
name: theory/g0_cycles/literal_compensation/L10630_terminal_native_controls
desc: "Complete native 53 and native 59 rank cutoffs distinguish terminal descent controls from native 251 above-forcing terminality."
tags: []
sources: []
id: L10630
statement: |
  For positive 3x+53 cycles of primitive odd period at most17, the
  only cycles are the fixed point53 and the period 17 cycle through 103,
  maximum 757. For positive 3x+59 cycles of period at most6, the fixed
  point59 and six period 6 cycles are all possibilities; the cycle
  through 217, maximum 559, is least among the nonfixed ones. For
  positive 3x+251 cycles of period at most50, the only cycles are the
  fixed point251, the period 40 cycle through 91, maximum 15787, and the
  period 50 cycle through 1445, maximum 319051. Thus native 53 and the least
  native 59 source have no smaller nonfixed positive target, whereas
  native 251 is terminal only for targets all of whose phases exceed251.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10630_terminal_native_controls

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10630_terminal_native_controls/_proof|_proof]]: Author proof of L10630, including its exact hypotheses, controls and limitations.

***

These are complete cutoffs in primitive odd period, with no bound
assumed on a cycle's maximum. They obstruct forcing-uniform suppliers
only when those suppliers actually admit the named source and require
the missing target. They do not obstruct a supplier requiring full
ordinary admission.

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
