---
name: theory/g0_cycles/L2640_integer_gap_source_bound/_proof
desc: "Positive ordinary cycles obey a quantitative integer-gap path bound and have at least five odd states below half their maximum. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2640_integer_gap_source_bound/_proof

***

## Result and role in the descent sketch

For a primitive positive ordinary 3x+1 odd cycle with K>1 states, minimum
m, maximum M and q states below M/2, put

    L=floor((K-1)/(3q+2)),  C_q=3*(3/2)^q.

The actual source implies

    3^L <= M < C_q*m < 180*C_q*K^(143/10).       (G)

The exact product also implies

    2^A < (3+C_q/3^L)^K.                       (P)

No condition on gcd(K,A) is imposed. Combining these statements with the
finite checks below excludes q<=4. Thus any nontrivial ordinary cycle
has at least five odd states below half its maximum.

This excludes the one-low shape where the canonical height box has no
second zero. It supplies a quantitative source-integrality and size law,
not a shorter ordinary target or a general height-zero supplier. The
conclusion for q>=5 is still the parameter-dependent bound (G), not an
exclusion. This is a necessary source restriction, not a solution of L526.

## 1. Lift one actual source into one strict dyadic band

Set r_i=floor(log_2(M/x_i)), z_i=2^r_i*x_i, f_i=2^r_i and
v_i=e_i+r_i-r_(i+1). These definitions are exact integer operations:
r_i is the largest nonnegative integer with 2^r_i*x_i<=M. Since x_i
and M are odd,

    M/2 < z_i <= M,
    2^v_i*z_(i+1)=3*z_i+f_i.

The z_i are distinct positive integers, because their distinct odd parts
are the primitive source states. There are exactly q exceptional ranks
with r_i>0. The other, normal ranks have f_i=1.

The canonical exponents are positive: if v_i<=0, the row would give
z_(i+1)>=3z_i+f_i>M. At every normal rank, v_i is one or two, because
v_i>=3 would give z_(i+1)<M/2 from (3M+1)/8<M/2. No restriction on
the exceptional exponents or on the maximum height is needed below.

Sort all z as Z_0<...<Z_(K-1), keeping the actual successor permutation.
Among the normal inputs, every exponent-one input precedes every
exponent-two input. Indeed their output bounds give

    3Z_a+1<=2M<4Z_0<=3Z_b+1.

The normal exponent-two outputs all precede the normal exponent-one
outputs, since (3M+1)/4<(3Z_0+1)/2. Within either branch the normal
outputs retain their input order. Exceptional inputs and outputs can
occur anywhere; they are not silently placed in a rank rotation.

## 2. Construct a partial graph on positive integer gaps

Use K gaps:

    g_r=Z_(r+1)-Z_r  (0<=r<K-1),
    g_(K-1)=2Z_0-Z_(K-1).

All are positive integers at most M. If two consecutive source ranks
are both normal, have the same exponent v, and their successor ranks
are consecutive in increasing order, subtraction gives an edge

    g_r -> g_s,  2^v*g_s=3*g_r.                 (E)

The artificial wrap gap is included as a vertex but assigned no outgoing
edge by this rule. The graph is a partial injection: two different
ordered pairs cannot have the same ordered successor pair, because the
source successor is a permutation.

There are at least K-(3q+2) edges. Among the K-1 usual input gaps:

* At most 2q meet an exceptional input.
* At most one remaining gap crosses the normal exponent-one/two cut.
* For each remaining pair, its outputs are consecutive among normal
  outputs. If they are not consecutive among all outputs, the interval
  contains an exceptional output. These open intervals are disjoint,
  so at most q pairs are lost this way.

The extra missing outgoing edge is the wrap vertex. This gives at most
3q+2 missing edges in total, including overlaps conservatively.

A directed cycle of homogeneous edges is impossible: multiplying (E)
would give 2^a=3^ell for ell>=1. Thus every component is a directed
path. If there are B missing edges, there are B paths covering all K
vertices. One has at least ceil(K/B)-1 edges, hence at least L edges.

Along a path of ell edges, v_3(g) increases by ell. Its terminal positive
integer gap is therefore at least 3^ell. This proves 3^L<=M. Its initial
gap is also divisible by the full product of the powers of two along the
path. These are coupled differences of actual source values; a rational
cycle does not supply the integer lower bound.

## 3. Couple the gap bound to source size

Starting at the source minimum, reach the first state at least M/2 in
ell<=q steps. Otherwise a state below M/2 would repeat before the maximum
could be reached. Every actual odd row satisfies

    x_next+1 <= (3/2)*(x+1).

Therefore, also when q=0,

    M <= 2*(3/2)^q*(m+1)-2 < 3*(3/2)^q*m=C_q*m,

using m>=3 for a nontrivial positive cycle. Consequently m>3^L/C_q.
The full source product gives

    2^A=product_i(3+1/x_i) < (3+1/m)^K
         < (3+C_q/3^L)^K,

which is (P). Strictness in the first inequality follows from K>1 and
distinct source states; non-strictness there would suffice as well.

For the upper size bound, writing alpha=log_2(3),

    0<A/K-alpha <1/(3m ln 2).

[[theory/g1_tower/L328_rhin87_effective_measure/_index|The effective irrationality measure of L328]] gives A/K-alpha>1/(360*K^(143/10)) for every integer
A and K>=1, including unreduced counts. Since ln 2>2/3, m<180*K^(143/10).
This proves (G). L328 imports Rhin's published Proposition under its primary-confirmed source qualification; its source
qualification is retained, and no unreviewed preprint is used here.

## 4. Complete exclusion with at most four low phases

If q<=4, use the weaker common bounds

    L_4=floor((K-1)/14),  C=243/16.

They preserve both (G) and (P). Every such cycle has K<2800. For
n=ceil(K/14)>=200, the exact comparisons checked by the evidence are

    3^1990 * 16^10 > (180*243)^10 * 2800^143,
    3^10 * 200^143 > 201^143.

Since K<=14n, the first comparison proves the required contradiction
at n=200, and the second makes its ratio increase for every larger n.

For 2<=K<=2800, all remaining count cells are found with integers alone.
Set L=L_4 and

    U=(16*3^(L+1)+243)^K,
    V=(16*3^L)^K.

They must satisfy 3^K<2^A<4^K and 2^A*V<U. The lower exponent is
bit_length(3^K). The upper exponent is the smaller of 2K-1 and
floor(log_2(floor((U-1)/V))), evaluated by bit_length as well. This
enumeration leaves exactly 657 cells; their largest K is 147. The
counts include gcd(K,A)=1,...,23; none are discarded by a parity or
coprimality restriction.

Independently, the evidence follows every odd start 3<=x<=10000 to 1,
using a previously verified terminating tail when available. Every step
uses its exact literal 3x+1 valuation. It checks 4999 starts, with largest
unaccelerated visited value 27114424, and detects a loop or an excessive
unchecked path as a failure. Therefore a nontrivial cycle would have
m>10000. For every one of the 657 cells the exact inequality

    2^A * 10000^K > (30001)^K

contradicts the source product with that minimum. No cell survives. The
case K=1 satisfies (2^A-3)x=1 and is only x=1.

`util/gaps.py` in the shared evidence recomputes the complete proof's finite arithmetic.
The floor is a small exact convergence check retained with this argument,
not an imported numerical verification limit or an assumed cycle floor.

## 5. First tests and controls

The graph construction, adjacency-loss bound, path decomposition, exact
integer gaps and complete prime-power divisibility run on all 3506
primitive positive-D source necklaces through K=9 and A<2K, with each
word cleared by its minimal positive forcing. This includes 1696 with
canonical height at least three. These changed-forcing sources test the
graph law and are never treated as ordinary sources for (P) or the floor.

Every retained 3x+b source row enters the graph test. Selected results:

| b | K | q | missing outgoing edges | longest homogeneous path |
|---:|---:|---:|---:|---:|
| 233 | 8 | 1 | 4 | 2 |
| 499 | 10 | 1 | 4 | 4 |
| 191 | 24 | 17 | 24 | 0 |
| 251 | 50 | 47 | 50 | 0 |
| 277 | 63 | 58 | 63 | 0 |
| 2617 | 9 | 1 | 4 | 5 |
| 137264267 | 18 | 6 | 13 | 2 |

The 233 and 499 controls therefore survive the homogeneous graph law,
even when the full rank rotation fails in a control. Their size/product and convergence
laws carry b and cannot be replaced by the ordinary b=1 formulas. The
191/277 controls explain why counting many source phases by itself does
not force a useful path. Their complete proper-window nonreturns remain
intact. For 3x-1 the negative sign changes the product inequality; for
5x+1 the multiplier in (E) is five. Negative 3x+1 cycles have no positive
minimum or maximum to which the ordered argument applies.
