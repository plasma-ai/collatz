---
name: theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price
desc: "Open uniform 8/5 price for the positive primitive predecessor rank."
tags: []
sources: []
id: L9005
statement: |
  There exists a real C>=1 such that for every positive integer z,
  (8/5)^D(z)<=C(z+1), where D is the positive-integer primitive
  predecessor rank of L9003.
status: open
depends_on: [L9003]
created: 2026-10-28T07:13:00Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price

[[theory/spine_potential/paid_excursion/_index|..]]

***

**Dependency role.** [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 defines the finite rank]].
The [[theory/spine_potential/paid_excursion/L9006_primitive_rank_price_consumer/_index|conditional rank-price consumer]] would exclude
divergent orbits at its stated author-recorded premises. No converse
or strictly weaker-keystone classification is asserted.

Equivalently, if a_N is the least positive endpoint of an N-edge
chain, then a_N+1>=(8/5)^N/C for every nonempty level. If the
rank price holds, any such endpoint has D>=N. Conversely, for any
z put N=D(z); the level exists and a_N<=z. The equivalence includes
N=0 by the trivial bound C>=1.

The exact constant-one price passes the complete graph through 2^24.
[[theory/spine_potential/paid_excursion/L9007_primitive_rank_stronger_price_counterexample/_index|A stronger constant-one price fails on a retained chain]].
The [[theory/spine_potential/paid_excursion/L9004_primitive_predecessor_cylinder_mass/_index|word-mass estimate]] has (8/5)rho<=14/15<1,
but supplies no least-representative bound. Finite optimality, a residue
average, and a free atom at the original do not discharge that cost.

The [[research/spine_potential/paid_excursion/arithmetic/least_starts|least-start identity]]
retains this obligation as r_W+1+E_W>=(8/5)^N/(C c(W)) for every
ordered N-edge word. Summable rational valuation charges and fixed-width
additive binary numeral charges fail at the scopes of L9013 and L9014.
They do not refute the quantified rank price.

The same C would also give
X+1<=(9/8)^45 C^39 (M+1)^40 for every positive cycle, by
[[theory/spine_potential/paid_excursion/L9016_rank_price_cycle_envelope/_index|the conditional finite-lap implication]].
This adds no hypothesis to the open statement and proves no converse
or strictness relative to L529.

The rank price implies the clock-free price L9002, by
[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002 (tier 0), which bounds the coefficient by a power of the source]],
with exponent ln(3/2)/ln(16/15), which lies between 6.28 and 6.29.


## Verification

Open; no verification tier is asserted. Finite passes do not establish
the universal quantifiers or an asymptotic estimate. The
[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|exact evidence]] checks the retained finite
objects, comparisons and native controls, not unproved infinite statements.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py`.
The optional `--quick` reduces only the rank and cylinder-cover ranges.

## Roadmap

Bound the least positive representatives of arbitrary literal composed cylinders, with all carry, positivity and boundary terms retained. The repeated-block case is covered by L9010; nonrepeating compositions remain open.
