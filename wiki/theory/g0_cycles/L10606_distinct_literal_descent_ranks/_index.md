---
name: theory/g0_cycles/L10606_distinct_literal_descent_ranks
desc: "An exact positive literal decomposition can lower excess and exit count while increasing primitive period-maximum rank, already on an ordinary 3x+5 source."
tags: []
sources: []
id: L10606
statement: |
  For the ordinary 3x+5 source e=(1,2,2), x=(23,37,29), let
  W=(1,2,8), C=W*x coordinatewise, Y(a,b,c)=(b,c,32a), E=3,
  H=(2,7,20), Z=2(5-Y)H and Q=4EC-30H.
  Then Z=(6,30,72), Q=(216,678,2184), (Y-3)Q=5Z, and
  (YZ)_0>4Z_0. There is an exact positive literal decomposition
  Z=2T(113)+T(131)+3T(311), where T(v) is its power-of-two
  prefix vector; the same coefficients reproduce Q from T(v)*y(v).
  The three ordinary target terms are rotations of (19,31,49).
  They lower (A-K,number of exponents above one) from (2,2) to (2,1)
  but raise (primitive odd period,maximum) from (3,37) to (3,49).
  All six positive words at counts (3,5) are ordinarily admitted for
  3x+5 and have maximum 37 or 49. Thus the first rank conclusion
  does not imply the second, even with a full literal decomposition.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:19:19Z
---

# theory/g0_cycles/L10606_distinct_literal_descent_ranks

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10606_distinct_literal_descent_ranks/_proof|_proof]]: An exact positive literal decomposition can lower excess and exit count while increasing primitive period-maximum rank, already on an ordinary 3x+5 source.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent whole-statement review. No ordinary unit-source
existence theorem or solution of L526 is claimed.



The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/_index|discrete-correction sketch]] states how this result
enters a proposed descent and identifies the remaining ordinary-unit gap.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/_index|evidence contract]] specifies the exact finite
checks and their limits. Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/main.py` from the repository root.
The checks use exact arithmetic and remain active under Python optimization.
Finite checks do not establish the universal clauses of a theorem.

## Roadmap

The stated result has no open clause. The ordinary-source supplier in the
linked sketch remains open.
