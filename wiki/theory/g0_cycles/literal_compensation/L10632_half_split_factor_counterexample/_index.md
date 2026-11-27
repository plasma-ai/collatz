---
name: theory/g0_cycles/literal_compensation/L10632_half_split_factor_counterexample
desc: "Native 251 defeats the half-split fold-or-factor replacement while failing the finest-split hypothesis of L10621."
tags: []
sources: []
id: L10632
statement: |
  The positive native 3x+251 source through 1445 has original primitive
  counts (50,80), minimum 1445, maximum 319051 and gcd(251,1445)=1.
  At the half split, D0=2^40-3^25=252223018333 is divisible by251 and
  E=2^40+3^25 is coprime to251. Nevertheless no positive native target
  has counts (25,40), and no nontrivial proper cyclic source factor u
  has D(u)>0 and D(u) dividing the actual endpoint difference.
  Thus the half-split replacement of the fold-or-factor implication is
  false. Its finest split has counts (5,8) and determinant13, so this
  source does not satisfy L10621 and does not refute that open claim.
status: proved
tier: 0
depends_on: [L10630]
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10632_half_split_factor_counterexample

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10632_half_split_factor_counterexample/_proof|_proof]]: Author proof of L10632, including its exact hypotheses, controls and limitations.

***

The determinant hypothesis must be attached to the split actually
used. This source satisfies it at the half split and fails it at the
finest split. The complete native 251 census also excludes folds at
counts $(10,16)$ and $(5,8)$, but these do not repair the missing
finest-split hypothesis.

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
