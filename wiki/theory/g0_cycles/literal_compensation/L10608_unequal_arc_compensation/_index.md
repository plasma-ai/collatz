---
name: theory/g0_cycles/literal_compensation/L10608_unequal_arc_compensation
desc: "Unequal common-height arcs preserve the whole primitive factor 193 and give a strict native literal descent despite unequal lap shifts."
tags: []
sources: []
id: L10608
statement: |
  For m=3, let U=(1,1,1,1,1,7), V=(1,1,3,2,3), W=(2).
  The primitive words s=UVW and t=UWV both have counts(12,24), identical
  height multisets for H_i=2i-S_i, and carries divisible by the complete
  primitive factor Phi_12(4,3)=193. Their marked arc shifts(0,1,-5) are
  not congruent modulo 12. Both have exact unit-forcing conductor 84175.
  In the ordinary native map 3x+84175 their maxima are930107 and 867899,
  respectively, so the changed literal target has smaller original rank.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10608_unequal_arc_compensation

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10608_unequal_arc_compensation/_proof|_proof]]: Unequal common-height arcs preserve the whole primitive factor 193 and give a strict native literal descent despite unequal lap shifts.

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
