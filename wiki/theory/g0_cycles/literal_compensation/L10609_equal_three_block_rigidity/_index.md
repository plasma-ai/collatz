---
name: theory/g0_cycles/literal_compensation/L10609_equal_three_block_rigidity
desc: "Equal-count three-block permutations cannot change a word while preserving its complete third cyclotomic carry factor."
tags: []
sources: []
id: L10609
statement: |
  Let m>=3 be odd. Let U,V,W be positive exponent words, each with
  k letters of total a. Put X=2^a, Y=m^k and P=X^2+XY+Y^2.
  If P divides both C(UVW) and C(UWV), then V=W, so the two words are
  identical. This excludes a changed fully P-admitted exchange of three
  equal-count blocks, not unequal blocks or general height corrections.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10609_equal_three_block_rigidity

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10609_equal_three_block_rigidity/_proof|_proof]]: Equal-count three-block permutations cannot change a word while preserving its complete third cyclotomic carry factor.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has not received independent whole-statement review. No ordinary-unit
existence theorem or solution of L526 is claimed.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/_index|literal-compensation sketch]] explains this result's
place in the descent attempt and the remaining ordinary-source gap.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/evidence/_index|evidence contract]] states the exact finite
domains, retained witnesses and limitations. Run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/evidence/main.py`
from the repository root. The checks remain active under optimization;
finite checks do not prove the universal clauses of an algebraic statement.

## Roadmap

The stated result has no open clause.
The source-forced lower-rank ordinary return in the linked sketch remains open.
