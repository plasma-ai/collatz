---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/flow_rounding
desc: "The complete integer strip has a fractional extreme source flow; component structure, signed flows and value costs do not provide the missing target."
tags: []
sources: []
created: 2026-10-27T03:11:31Z
updated: 2026-10-27T03:11:31Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/flow_rounding

***

## Exact return graph and the attempted supplier

For a positive ordinary source at positive odd forcing d, set

$$I_i=\{R\in\mathbb Z:0<R<S_i,\ \nu_2(R)\le H_i\},\qquad
F_i(R)=\frac{3R+d2^{\nu_2(R)}}{2^{\alpha_i}}.$$

An edge is retained only when F_i(R) is an integer in I_(i+1).
Composition over t phases is a finite partial function T on I_0.
The strip consumer L2123 identifies its loops with ordinary literal
targets. The primitive source supplies a two-cycle p=P_0,q=Q_0.
These vertices are distinct: positive height gives different
valuations, and equality at height zero would repeat a source
value after t steps.

The attempted construction averages the two source half paths
and rounds to one positive integral half return. For the directed
incidence matrix B_G its relaxed constraints are

$$B_Gf=0,\qquad \sum_e f_e=1,\qquad f_e\ge0.$$

The source gives weight 1/2 on each of its two return edges.
An integral solution would have one edge of weight one, which
conservation forces to be a loop. Thus integrality would give
exactly the missing target.

## Structural obstruction

[[theory/g0_cycles/L2133_normalized_source_flow_obstruction/_index|L2133]]
proves that the source half-flow is an extreme point. The incidence
row at p and the normalization row on its two edges have matrix

$$\begin{pmatrix}-1&1\\1&1\end{pmatrix},$$

whose determinant is -2. Total unimodularity fails, even
conditionally on a full ordinary unit source. Adding linear
constraints that retain this extreme point cannot make it integral.

Each weak component of a finite partial-function graph contains
at most one directed cycle. Tree edges carry no circulation, and
cycle edges have equal flow. The source component therefore has
only its half-flow as a normalized nonnegative circulation. Every
target lies in another component. This rules out balanced flow
modifications confined to the source component; it does not rule
out an arithmetic change of q that constructs another component.

## Tested repairs

**Signed path flows.** On the disjoint union of a two-cycle and a
three-cycle, put -1 on both edges of the first and +1 on all three
edges of the second. Conservation and integral total mass one
hold, but there is no loop. Gcd one among cycle lengths gives
a signed combination, not a positive literal path. This first
test is an abstract graph, with no claimed Collatz realization.
Negative path multiplicities are different from the signed carries
k=B-R, which still describe a single positive path.

**Minimizing positive linear value cost.** The counterexample
refuting L2131 has exactly one integral target at forcing 5063,
and that target satisfies

$$2R-S=(305,2989,7015,6527,7259,8357,2501)>0.$$

The source half-flow has phase mean S/2. Every nonzero nonnegative
weighted sum of phase values is therefore strictly smaller on
this fractional flow than on the unique integral target. Minimizing
such a cost over the relaxation cannot select an integral target
there, even though one exists. This counterexample has changed
forcing; a unit-specific cost theorem remains unproved.

**Deleting nontrivial cycle components.** This leaves only target
loops. It succeeds in the occupied controls and empties the
forcing-59 graph. Proving nonemptiness for a full ordinary unit
source is precisely the open fixed-point supplier, not a
consequence of removing the fractional source point.

## Complete finite first tests

The [evidence](evidence/_index.md) computes every ordinary start
in I_0 and every phase of each return. There is no cutoff or
nonnegative-carry restriction. For ordinary closed sources it
independently compares graph loops with full q enumeration.

| strip | return edges | directed cycles | fixed states |
|---|---:|---|---|
| ordinary forcing 59 | 44 | (347,361), (353,355) | none |
| same S normalized to forcing one | 0 | none | none |
| ordinary forcing 47, cut 4 | 12 | seven loops and (251,439) | 143,175,179,211,223,259,331 |
| ordinary forcing 5063 | 233 | (11729,12061), (12274,14017), (13298) | 13298 |
| unit denominator-1753 control, ordinary S | 1 | none | none |
| ordinary unit boundary pair, t=17,a=27 | 3 | none | none |
| unit calibration alpha=(2), H=(0), S=(2) | 1 | (1) | 1 |

The forcing-47 and forcing-5063 source components each have two
vertices. Their loops lie in other components. In the 5063 case,
requiring R_i<=B_i at every phase retains 118 edges and the two
two-cycles, but deletes the only loop. Restoring the full signed
carry interval restores that target.

The ordinary unit boundary pair starts at 731 and 31, with h_0=3
and S_0=979. Its normalized returns are 731 to 728 and 248 to
251, with seam defect -60. Both complete ordinary paths are
present, but they are not a source circulation. Likewise the
denominator-1753 unit control loses ordinary U and has no source
cycle in the graph. These examples have not been substituted for
the missing full ordinary unit source.

## Remaining link and controls

The graph facts hold for other odd forcing coefficients and do
not distinguish unit forcing. The nonvacuous forcing-59 example
retains both ordinary source paths and has no target. Its missing
unit coefficient is the exact premise protecting the scoped
selector; normalizing it to unit forcing loses ordinary U.

The named 3x-1 cycles through 5 and 17 have primitive totals
(2,3),(7,11); the negative 3x+1 controls also include (1,1), and
the 5x+1 cycles through 13 and 17 have primitive totals (3,7).
They fail the primitive even-even source antecedent. Negative
cycles also fail positivity. These are scope checks, not a proof
that the graph construction separates the maps.

The open input remains arithmetic that supplies a target component
from full ordinary unit S and U. Neither flow rounding, signed
normalization nor a positive linear value objective supplies it.
The [primewise attempt](near_sources.md) addresses a different
global correction and has its own precise compatibility failure.
Neither analysis proves all possible corrections impossible.
