---
name: theory/g0_cycles/literal_compensation/L10613_normalized_return_sign_gap
desc: "Normalized integer traces with unit forcing can cross the return discrepancy zero without any integer closed return."
tags: []
sources: []
id: L10613
statement: |
  Let x be a positive odd-rational literal 3x+1 cycle with positive
  word e of length K. Fix H>=0. Define a partial integer return map F
  by r_(i+1)=(3r_i+2^v2(r_i))/2^e_i, requiring every state to be positive
  and integral, x_i<=r_i<=2^H*x_i for 0<=i<K, and height minimum 0 and
  maximum at most H. If integers a<c belong to this domain and
  F(a)>a while F(c)<c, then some integer z in[a,c] belongs to the
  domain and satisfies F(z)=z.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10613_normalized_return_sign_gap

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10613_normalized_return_sign_gap/_refutation|_refutation]]: Normalized integer traces with unit forcing can cross the return discrepancy zero without any integer closed return.

***

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md)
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

The stated refutation has no open clause.
The source-forced lower-rank ordinary return in the linked sketch remains open.
