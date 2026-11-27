---
name: theory/g0_cycles/literal_compensation/L10626_four_phase_superblock_descent
desc: "A four-actual-phase chart closes seven compatible paired-return blocks and halves the original primitive source period."
tags: []
sources: []
id: L10626
statement: |
  Let b be positive and odd. Suppose one positive odd integer 3x+b
  cycle has original primitive counts (2v,2a) and an actual paired
  decomposition at (8Y+b,Y) into the returns A,B,C specified in the proof.
  Suppose its chronological label word, after a cyclic choice of boundary,
  is a concatenation of ABC, ACB, BBB, BBC, CBC, CCC, ACCC and has an odd
  number of strand exchanges. Then T_b(Y)=(445Y+205b)/48, equivalently
  (15Y-142X+3X1+172X2)/48 at the four actual phases specified in the proof,
  starts a positive odd integer 3x+b cycle with literal counts (v,a).
  For b=1 and a nontrivial source this target is nontrivial and has
  primitive odd period at most v, strictly below the original period 2v.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10626_four_phase_superblock_descent

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10626_four_phase_superblock_descent/_proof|_proof]]: Author proof of L10626, including its exact hypotheses, controls and limitations.

***

The chart uses four phases of the same admitted source and a full target
return. Its denominator has a factor of 3, so this is outside a dyadic
two-phase operation. The complete seven-block identities, rather than the
four-phase representation alone, pay closure. The grammar includes ABC,
where the cyclic C-to-A boundary is outside the B/CB buffered grammar of
[[theory/g0_cycles/literal_compensation/L10623_buffered_paired_return_descent/_index|the earlier packet theorem]].

Native fixtures include primitive periods $54\to27$ and $162\to81$.
They retain nonunit conductors and establish no ordinary source existence.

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
