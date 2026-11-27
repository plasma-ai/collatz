---
name: theory/g0_cycles/literal_compensation/L10612_sharp_native_fold_tube
desc: "The native 3x+13 source through 131 has sharp lower-target source-ray tube radius 53, attained by a closed primitive five-cycle."
tags: []
sources: []
id: L10612
statement: |
  For the ordinary 3x+13 source through 131 with word
  (1,1,1,3,1,1,1,1,1,2,1,2,1,2,5), counts(15,24), and maximum 1853,
  the complete same-count ordinary positive slice has one primitive 15
  class, the source, and seven primitive 5 classes. The least source-ray
  integer tube radius over all lower-rank classes, alignments and dyadic
  clock scalings is 53. It is attained by the target(259,395,599,905,341),
  presented three times. Thus the radius rule R<=2*abs(b)=26 fails on a
  nonleast native source, whereas an adaptive radius gives literal closure
  and a strict drop from primitive rank(15,1853) to(5,905).
status: proved
tier: 0
depends_on: ["L10610"]
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10612_sharp_native_fold_tube

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10612_sharp_native_fold_tube/_proof|_proof]]: The native 3x+13 source through 131 has sharp lower-target source-ray tube radius 53, attained by a closed primitive five-cycle.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has not received independent whole-statement review. No ordinary-unit
existence theorem or solution of L526 is claimed.

**Dependency roles.** [[theory/g0_cycles/literal_compensation/L10610_integer_clock_completion/_index|L10610 supplies the normalized clock and exact tube-radius criterion]].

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
