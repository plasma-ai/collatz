---
name: theory/g0_cycles/L2658_fixed_bound_halving_obstruction/_proof
desc: "Ordered exact cofactor returns, literal coordinated corrections, and a finite graph reduction to ordinary orbit witnesses."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2658_fixed_bound_halving_obstruction/_proof

***

## Ordered returns

Fix any positive schedule v and
the exact ordinary maps

    F_v(Z) = (3Z + f(Z))/2^v,   f(Z)=2^nu_2(Z),   nu_2(Z)<=2,

on their integral domains. Their numerators are nondecreasing: for
distinct positive integers Z<W, 3(W-Z)+f(W)-f(Z)>=3-3=0.
Division by a positive power of two preserves this order. This proof
does not require a coprime total or a mechanical schedule.

Two distinct returns Z,Y under the same schedule differ at every phase.
Equality at one phase would propagate by determinism around the whole
cycle. If Y_0<Z_0, monotonicity then gives Y_i<Z_i at every phase;
the alternative is strict inequality in the other direction everywhere.
Thus all returns are totally ordered phasewise. In particular, a
nonzero change to a literal cofactor return has full support and one
sign. A change of a polynomial cofactor supported on fewer than K
phases cannot be a distinct literal return under the same schedule.
This is a restriction on cofactor changes, not on the support of the
forcing or gap-polynomial difference.

If Z is the canonical lift of a primitive ordinary source of odd
period K, its maximum is the source maximum M. A return satisfying 0<Y_i<Z_i at every phase decodes
to odd states y_i=Y_i/f(Y_i) with maximum strictly below M. Its primitive
odd period divides K. Therefore it has lower original rank. This gives
a rigorous sufficient condition for the rank step without assuming a
target is already an ordinary integer cycle: the exact integral rows
themselves give that conclusion.

The canonical qualification is essential. For schedule (2), the integer
returns 1,2,4 all decode to the fixed odd state 1. Smaller lifted
cofactors alone do not lower the original rank when the source lift is
not canonical. The script verifies this scale control explicitly.

The same order proof holds for aZ+b f(Z) when a>=3|b|, in particular
for the required 3x-1 and 5x+1 controls at height at most two. For
changed positive forcing b>1 the whole integer domain need not be
monotone. There is a more limited fact used below: on a fixed residue
class modulo b, distinct inputs differ by at least b, and
3(W-Z)+b(f(W)-f(Z))>=0. This is monotonicity in that class only;
normalization does not make arbitrary rational returns ordered.

## Nearest-integer halving

First try

    Y_i = (Z_i+delta_i)/2,
    delta_i=0 if Z_i is even, and delta_i in {-1,1} otherwise.

For the ordinary map, the exact correction equation is

    2^v_i delta_(i+1) = 3 delta_i + 2 f(Y_i) - f(Z_i).       (H)

At an even input Z_i, exact halving has f(Y_i)=f(Z_i)/2 and delta_i=0.
Equation (H) forces delta_(i+1)=0. Consequently an even-to-odd source
edge cannot survive this construction: at the next odd input an
integer half requires an odd correction. No choice at the odd inputs
repairs this edge.

A canonical ordinary near source with M>2m has a phase of height zero
at its odd maximum and a phase of positive height. Its
cyclic height word therefore has an even-to-odd edge. Nearest-integer
halving fails for every such source. This is an exact failure of this
specific construction, not a counterexample to an ordinary cycle
descent with more general corrections. The same local obstruction
works for the stated signed and changed-forcing controls.

## Coordinated integer corrections

Allow any integer
delta_i with delta_i congruent to Z_i modulo 2, require
nu_2(Y_i)<=2, and impose (H) with cyclic closure. Then every Y_i is an
integer from its definition. Actual valuations, positivity and every
literal row are checked, rather than supplied by separate mode
solutions. The inequalities -Z_i<delta_i<Z_i give 0<Y_i<Z_i, and
the ordered-return lemma supplies original-rank decrease for a canonical source.

This addresses full scalar integrality directly; it does not assert
integrality of signed-trace coefficients in the Smith images. It is a
replacement target construction, not a solution of the old amplitude
equations. At b=1, unrestricted delta is just the parameterization
delta=2Y-Z of every smaller return. Without a bound or a new existence
argument, rewriting the problem this way supplies no target.

For a literal control a x+b with odd nonzero b, put s=|b| and
sigma=sign(b), and keep its actual integer canonical lifts Z. The
corresponding normalized correction class is

    Y_i = (Z_i+s delta_i)/2,
    2^v_i delta_(i+1)
        = a delta_i + sigma*(2 f(Y_i)-f(Z_i)).              (Hb)

The correction is integer; Y is an actual integer target for the same
forcing b. For b>1 this class need not contain every possible control
target. Restricting it is part of the proposed halving mechanism and
is not a universal exclusion of that forcing.

At a phase with minimal lifted Z, enumerate every parity-compatible
integer delta in

    -Z_0/s < delta < Z_0/s.

Equation (Hb) determines all subsequent corrections. The exact test
checks positivity, height, every divisibility, cyclic closure, literal
odd rows, total exponent, primitive period and actual original rank.
This is complete for smaller returns in this declared correction
class on each input. It is not an enlarged ordinary-period census.

| Source | K,A | Seed bound | Compatible seeds | Lower target returns |
|---|---|---|---|---|
| Ordinary fixed point 1 | 1,2 | 0 | 0 | 0 |
| 3x-1 through 1 | 1,1 | 0 | 0 | 0 |
| 3x-1 through 5 | 2,3 | 4 | 4 | 0 |
| 3x-1 through 17 | 7,11 | 49 | 49 | 0 |
| 5x+1 through 13 | 3,7 | 51 | 51 | 3 lifts of one target cycle |
| 5x+1 through 17 | 3,7 | 26 | 26 | 0 |
| b=272927 | 23,37 | 21 | 22 | 0 |
| b=39409 | 29,46 | 441 | 441 | 0 |
| b=17021 | 41,65 | 1883 | 1883 | 0 |

The three changed sources are exactly the retained exact cycle inputs
in `wiki/research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/assets/least_sources.json`.
The test concerns only the displayed correction classes.

The smallest successful coordinated correction is explicit. For the
5x+1 source through 13, in the selected phase order,

    Z=(52,66,83),  v=(2,2,3),  delta=(2,2,3),
    Y=(27,34,43),  h(Y)=(0,1,0),
    y=(27,17,43),  e=(3,1,3).

Indeed 5*27+1=8*17, 5*17+1=2*43, and 5*43+1=8*27.
The primitive odd period remains three and the maximum falls from 83
to 43. The other two lifts give rotations of this same odd cycle,
with correction maxima 25 and 53. This reproduces the genuine
simultaneous-boundary descent from the boundary-exchange example in integer coordinates.
It also shows why a positive instance on a control does not constitute
an ordinary supplier. The 3x-1 cycles through 1,5,17 are additionally
negated and their ordinary negative rows checked exactly.

## Ordinary integer trajectory witnesses

The successful control uses |delta_i|<=3. Test that concrete bound,
without assuming a target is closed or already integral. A source
cofactor residue r modulo 16 determines f(Z) and, after adding delta
and dividing by two, f(Y) whenever nu_2(Y)<=2. The admissible correction
transition is therefore determined exactly by (r,v,delta): reject
nonintegral halves, target heights above two, nonintegral rows, or
|delta_next|>3. This uses actual powers of two, not rounded completion.

One positive
ordinary integer trajectory has odd states

    15739,23609,17707,26561,19921,14941,5603

and exact odd exponents

    (1,2,1,2,2,3).

Its lifted integer states and schedule are

    Z=(15739,23609,17707,26561,19921,14941,22412),
    v=(1,2,1,2,2,1).

Every source lift has height at most two and satisfies its literal
ordinary cofactor row. In fact these lifts are canonical relative to
the maximum 26561 of this finite segment: all lie in (26561/2,26561].
The possible correction sets after successive edges are

    {-3,-1,1,3}, {-1,3}, {1,3}, {3}, {3}, {3}, empty.

Both seeds -3 and -1 reach a target of height above two at edge 5;
seed 1 exceeds correction three at edge 2; seed 3 does so at edge 0.
Thus every initially possible correction is eliminated in six edges.
This is a failure on one actual positive ordinary integer orbit, not
merely on a family of rational words. The segment is not periodic;
it does not refute a supplier that uses ordinary periodic closure.

Two independent exact witnesses from the other retained residue words
begin at odd integers 5487 and 10343 and eliminate all corrections in
six and seven edges respectively. Their complete rows, corrections and
failure reasons are in the regenerated `shadows.json` in the owning evidence output.

The construction of these witnesses is exact. If the changed source
has lifts Z_i and odd forcing b, choose the ordinary starting lift
congruent to Z_0/b modulo 2^N, with
N=4+sum(v_i) over the tested prefix. Each cofactor division spends only
v_i bits of precision, so every used residue modulo 16 agrees. Adding
a sufficiently large positive multiple of 2^N ensures positivity.
The script verifies the resulting ordinary integer rows directly and
decodes their actual odd trajectory. Congruence is used to construct
the source segment; it is never used to assert periodic closure.

## Every fixed bound

Increasing the bound from three is a natural repair. The following
test and argument rule out every fixed bound as a local guarantee on
ordinary integer segments, without enumerating more ordinary cells.

### Complete periodic control class

For a fixed
positive changed source (Z,b,v), let B be the positive rational
periodic solution of 2^v_i B_(i+1)=3B_i+1. Any positive periodic target
of height at most two with forcing b satisfies

    b B_i <= Y_i <= 4b B_i.

Consequently every periodic target in the correction class (Hb) has

    2B_0-Z_0/b <= delta_0 <= 8B_0-Z_0/b.                  (I)

This includes larger targets as well as the smaller ones in the
smaller-return test. Enumeration of all parity-compatible integers in (I), followed by
the actual deterministic rows, gives:

| Forcing b | B_0 | Z_0/b | Complete integer delta interval | Seeds | Returns |
|---|---|---|---|---|---|
| 272927 | 634236499703/43295774645 | 5914597/272927 | [8,95] | 44 | 0 |
| 39409 | 490121922519007/1738366812781 | 17393918/39409 | [123,1814] | 846 | 0 |
| 17021 | 364625035073295549935/420491770248316829 | 32055596/17021 | [-149,5053] | 2601 | 0 |

The inverse forcing bounds make these complete tests of the respective
half-lattice classes, with no chosen correction cap. They are not
nonexistence results for all cycles of these forcings. In particular
the original changed source is not generally in its own half-lattice
class.

### From a complete control to every fixed bound

Fix just the first
control, b=272927, K=23. For any integer C>=0, form the finite directed
graph of phase i modulo K and corrections delta in [-C,C]. The edges
are the exact residue transitions of the finite-shadow construction. No directed cycle
exists in this graph.

To prove this, a directed cycle would give a return after nK rows of
actual rational values

    (Z_i/b+delta_i)/2,

or equivalently of integer numerators (Z_i+b delta_i)/2 with forcing
b. The parity condition supplies integer numerators; residues modulo
16 supply their actual valuations at most two. A zero numerator is
excluded by that valuation condition. Even if some proposed numerators
were initially negative, the periodic row formula and 2^(nA)>3^(nK)
would force all of them to be positive, since every forcing is positive.

At each phase these integer numerators occupy the fixed class
2Y_i congruent to Z_i modulo b. the ordered-return lemma proves monotonicity on
this class. The K-step partial map is nondecreasing and therefore has
no periodic orbit of length greater than one: an ordered orbit cannot
return after a strict increase or decrease. The putative nK return
would thus already be a K return. It would lie in (I), contradicting
the complete 44-seed check.

Every bounded correction path therefore ends in at most K(2C+1)
edges. Choose a finite prefix that eliminates all its initial seeds.
Construct one ordinary integer source shadowing the rational control
to this precision, as in the finite-shadow construction. An arbitrarily large positive
multiple of the precision modulus can be added to its starting lift,
so all source lifts exceed C throughout the finite prefix. Every
bounded candidate is then positive when its half is integral. Its
local correction graph is exactly the same empty graph.

This proves the quantified statement:

    For every fixed C, there are arbitrarily large positive ordinary
    integer starts and finite exact height-two cofactor segments for
    which no corrections |delta_i|<=C satisfy all target rows.

The ordinary segment need not close, and for a long prefix its lifts
need not all be canonical relative to one common maximum. Those
qualifications are essential. Neither an ordinary near-cycle supplier
nor a source-dependent bound growing with the whole cycle is refuted.

As a exact test of the graph argument, caps 3,7,31,127,511,2047 were
run on all three retained controls. Their elimination lengths were
respectively

    b=272927: 6,15,18,18,18,21;
    b=39409:  6, 7, 9,11,16,23;
    b=17021:  7, 7, 7,14,22,22.

The finite tests are checks of the proved graph mechanism, not evidence
for an extrapolation from cap 2047 to all caps.
