---
name: theory/g0_cycles/literal_compensation/L10611_sharp_native_ray_obstruction
desc: "The native 3x+5 source through 347 has sharp integer source-ray tube radius 9 for any lower same-count literal return."
tags: []
sources: []
id: L10611
statement: |
  For the ordinary 3x+5 source through 347 with word
  (1,1,1,1,3,1,1,1,1,2,2,4,1,2,1,2,2), counts(17,27), and maximum 3397,
  the only positive ordinary same-count cycle class of lower rank is the
  class through 187, of maximum 2773. Across every target alignment and
  every integral dyadic scaling of its compatible clock, the least
  integer R admitting r_i=floor(alpha*x_i)+epsilon_i, abs(epsilon_i)<=R,
  is 9. In particular no uncorrected common rounded ray works. Radius9
  is attained at alpha=209/64, with all native rows, valuations and closure.
  A source-only integer-clock enumeration at height cap 3 recovers this
  target without receiving its word or phases as input.
status: proved
tier: 0
depends_on: ["L10610"]
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10611_sharp_native_ray_obstruction

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10611_sharp_native_ray_obstruction/_proof|_proof]]: The native 3x+5 source through 347 has sharp integer source-ray tube radius 9 for any lower same-count literal return.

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
