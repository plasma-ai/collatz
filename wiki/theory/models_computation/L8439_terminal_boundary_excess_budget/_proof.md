---
name: theory/models_computation/L8439_terminal_boundary_excess_budget/_proof
desc: "Terminal chart outputs obey a weighted boundary excess budget, yielding an exact finite anchor theorem and a conditional terminal exclusion through maximum 2^8933."
tags: []
sources: []
created: 2026-10-28T12:19:00Z
updated: 2026-10-28T12:19:00Z
---

# theory/models_computation/L8439_terminal_boundary_excess_budget/_proof

[[theory/models_computation/L8439_terminal_boundary_excess_budget/_index|claim]]

## Endpoint excess identity

For a positive integer t put

    w(t) = v_2(t) + 2 v_3(t).

At a terminal-output chart write

    z+b = rho (x+a),  a,b in P, z in {1,2},
    H(x,a) = w(x+a),
    s(1)=0, s(2)=1,
    theta(z,b) = w(z+b)-s(z).

Taking valuations in the full affine transport identity gives, for input
type (n,k), output type (m,h), and endpoint slopes rho,rho',

    rho'/rho = 2^(n-m) 3^(h-k).

Every native terminal segment has 2h-m=s(z')-s(z), whatever its winding
count. Therefore the exact **endpoint excess identity** is

    2k-n = H(x',a')-H(x,a) - theta(z',b')+theta(z,b).       (P1)

No intermediate source chart is required. Both sides come from the same
ordinary source, actual output path, and full affine identity. Prime-to-six
content does not enter these two valuations. The finite terminal table is

    {theta(z,b): z in {1,2}, b in P} = {-1,0,1,2,3,5}.

Its spread is exactly 6. This charges only actual boundary visits.

A block-length consequence is also available: a native source block
staying in [m,M], m>1, has an explicit length cap. The coefficient of w per
logarithmic unit is largest for powers of 3, so

    v_2(t)+2v_3(t)
       <= (2/log 3)(v_2(t) log 2 + v_3(t) log 3)
       <= 2 log_3(t).

The endpoint relation, even with the coarser separate bounds on w(z+b)
and terminal excess, gives

    2k-n <= 7 + floor(2 log_3(M+136)) =: Q(M).

With beta_m=log_2(3+1/m)<2, the native product along the same block gives

    log_2(x'/x) <= beta_m*k-n,
    (2-beta_m)n <= beta_m*(2k-n)+2 log_2(M/m),
    n <= [beta_m Q(M)+2 log_2(M/m)]/(2-beta_m).            (P2)

Thus B can be bounded by O(log M) for these terminal
transports on a source bounded away from 1. The 19-step unit counterexample to
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/boundary_coverage|intermediate row coverage]] passes (P1) exactly: source excess -3, endpoint H change -2,
terminal theta change 1, hence -3=-2-1. Its coarser valuation form is
Delta phi=-2 and terminal excess -1. Its length cap from (P2) is 155, so its
missing chart at 433 is entirely consistent with this repair.

For V=2^71 and M<=2^k, the exact family count described below and (P2) already
exclude terminal output for k<=590. At k=590 the conservative figures are
19,310,490 boundary rows, block length at most 5,368, and hence
N_X<=103,658,710,320<103,768,467,014. At k=591 that coarse estimate ceases to
exclude. The cyclic budget below gives a stronger consequence.

## Cyclic boundary budget

Let B_X be the set of actual rows of the primitive source X that admit at
least one allowed chart to 1 or 2. For x in B_X let A_x be the set of input
anchors a occurring in those charts and put

    d(x)=max_{a in A_x} w(x+a)-min_{a in A_x} w(x+a).

Any finite closed terminal-output chart walk with positive total input clock
satisfies the **weighted terminal boundary bound**

    E_X = 2K_X-N_X <= sum_{x in B_X} (6+d(x)).             (P3)

Proof. Retain its input-positive transports and group all intervening
zero-input edges between them. Suppose the total input is r complete source
windings and there are t input-positive transports. Sum (P1) over those
transports. The source-excess sum is rE_X. Each terminal theta drop is at
most 6, so the total theta contribution is at most 6t. At the source row
between consecutive positive transports, the incoming and outgoing H
values can differ only by a change of allowed input anchor; their positive
difference is at most d(x). Among the rN_X distinct input-clock positions,
each primitive source phase occurs r times. The starts, and separately the
ends, of input-positive transports occupy distinct such positions. Thus
t<=r|B_X| and the H contribution is at most r sum d(x). Dividing by r proves
(P3).

This covers a block that crosses multiple source windings, arbitrarily many
output-only transports and point switches, and changed output words. No
upper bound on the number of zero-input edges, on output winding, or on an
individual block is used. It also does not assert that any omitted interior
source phase has a chart.

In particular, if every boundary row has a unique permitted input anchor,

    E_X <= 6 |B_X|.                                     (P4)

More generally any superset of the allowed input anchors and actual
boundary rows may be used on the right side of (P3): the cardinality and
the nonnegative spreads only increase. This makes the finite arithmetic
relaxation below safe even though it ignores c|D_X.

## Finite input-anchor uniqueness

In the numerator-content classes,

    core_6(x+a) | core_6(z+b), z in {1,2}.

Consequently each permitted boundary x has x+a=s*2^e*3^f with

    s in S={1,5,7,11,13,19,23,31,35,43,83,137}, e,f>=0.

The question whether two distinct a,b in P can both work is far smaller
than enumerating all these integers. Write

    x+a=g*s*2^e*3^f,  x+b=g*t*2^u*3^v,
    g=2^min(v_2(x+a),v_2(x+b))*3^min(v_3(x+a),v_3(x+b)).

Here g divides |a-b|<=135; min(e,u)=min(f,v)=0; and s,t belong to S.
If both remaining positive exponents lie on one side, the other side is
at most 137g<=18495, and both sides are at most 18630. Above that size,
the only possible form, after interchanging the two sides, is

    g*s*2^e and g*t*3^f, with 0<|s*2^e-t*3^f|<=135/g.    (P5)

For each of the 144 pairs (s,t), merge the increasing sequences s*2^e and
t*3^f. Above the small cutoff, the gap within either sequence exceeds 135,
so every pair satisfying (P5) is adjacent in the merged ordering and is
tested. Restore every 3-smooth g<=135 whose product difference is an anchor
difference, and check x+a and x+b literally. This costs O(log M) comparisons
per core pair; there is no floating logarithm or guessed exponent cutoff.

`util/anchor_rigidity.py` in the evidence performed this exact complete large-row check
through 2^10000, with 2,347,704 merge comparisons. It found that every
ambiguous source row in that interval is at most 181439. The largest
returned witness is x=181439, anchors 82 and 1:

    x+82 = 83*3^7,
    x+1  = 35*2^6*3^4.

The same-side case is already below 18630. An independent direct scan of
ordinary integers through 2^16 verifies the merge reduction's complete
set of ambiguous rows above that cutoff, including both anchor orientations.

Thus **unconditionally**, every ordinary integer

    181439 < x <= 2^10000

has at most one input anchor capable of a numerator-content terminal chart
in this palette. This is a finite certified statement, not an all-scale
S-unit theorem. It applies to the mixed-anchor charts too. The numerator
restriction is essential to this particular S and to the certificate.

## Conditional terminal exclusion

For an integer k>=71, define the explicit upper count

    A(k)=sum_{a in P} sum_{s in S}
         #{(e,f)>=0: 2^71+a <= s*2^e*3^f <= 2^k+a}.

It bounds |B_X| whenever every source row lies in [2^71,2^k]. It does not
count all source rows, and does not depend on propagating charts across a
block. The checker evaluates the count with integer shifts and comparisons,
and checks its floor/ceiling arithmetic against direct enumeration at a
small scale.

Now assume, **as a stated external conditional premise only**, that every
positive integer below V=2^71 reaches 1. The [[theory/models_computation/L8438_content_cycle_switch_rigidity/_index|conditional cycle-length bound]] gives K_X>=65470613321 for a hypothetical nonterminal unit
cycle. With

    alpha_+ = [upper interval endpoint for log 3 + 1/(3V)]
              / [lower interval endpoint for log 2],

the positive unit product identity gives N_X<alpha_+ K_X. It follows that

    E_X > (2-alpha_+)*65470613321,
    E_X >= 27172759629.                                 (P6)

The logarithm intervals use 220 rational atanh-series terms with an explicit
tail. The exact checker re-derives the complete continued-fraction exclusion
below that K bound; it reads no cached-success file as a premise. It still
does not perform or verify the external basin computation.

For k<=10000, (P4) and the certified input-anchor uniqueness give E_X<=6A(k).
The decisive exact comparisons are

    A(8933) = 4528069020,
    6 A(8933) = 27168414120 < 27172759629;

    A(8934) = 4529083245,
    6 A(8934) = 27174499470 > 27172759629.

Therefore, **conditional on that basin premise**, no hypothetical
nonterminal ordinary unit source of whole maximum M<=2^8933 can have a
closed terminal-output chart walk in these classes. This includes arbitrary
transport lengths and clocks and separate input/output anchors. It proves
no source cycle exclusion without a separate output supplier.

For k=8934 the count fails to exclude; it does not produce a source or a
terminal schedule. Above 2^10000 the finite input-anchor uniqueness test
also supplies no result. The general weighted inequality (P3) remains
valid at every scale.

## Closed offset control

The same endpoint potential and weighted budget apply at positive odd
offset q, with H=w(x+aq) and theta=w(z+aq)-s_q(z), where
s_q(q)=0 and s_q(2q)=1. Its theta spread is still 6, since w(q) is a common
constant. The unit boundary cores and integer-size certificate do not carry
over unchanged; core_6(q) and the source lattice must be charged.

`util/terminal_controls.py` in the evidence found and checked complete terminal-output walks
from the native q=5 cycles through 19 and 23 and from the q=13 cycle through
131. These preserve the offset and every physical parity and strict height
cap. Thus closure plus these template charts does not itself imply faithful
terminal recovery in an offset-uniform argument.

One short explicit q=5 witness is

    X=(19,31,49,76,38), W=11100, type (5,3), D_X=5;
    Y=(5,10), with two output windings, total type (4,2).

At the initial pair (19,5) use

    F0(x)=-5+(5/12)(x+5)=(5x-35)/12.

Hold the source and take the actual odd output step 5->10. This transports
to F1(x)=-5+(5/8)(x+5)=(5x-15)/8. At (19,10), switch to

    F2(x)=-125+(15/16)(x+125)=(15x-125)/16.

The slopes all have prime-to-six content 5, which divides D_X. The switch
jump is 3/2 and pays excess -1. Finally use the full source word 11100
and the actual output word 010, taking (19,10) to (19,5). The full affine
identity, not merely endpoint agreement, is

    T_010 F2 = F0 T_11100 = (45x-215)/128.

Together with T_1 F0=F1, this closes the entire schedule. The maxima are
76 and 10; the output excess is 0 and the source excess 1. Dividing the
rows by 5 gives the specified rational 19/5 unit control, not an ordinary
unit source. No denominator clearing has been counted as integrality.

The broader source-conditioned boundary inventories also test (P3), using
mixed anchors and the actual D_X restriction. The table gives source excess,
number of actual permitted boundary rows, and the weighted upper budget:

    q/start      E_X   |B_X|   sum(6+d(x))
    5/19           1      5      70
    5/23           1      5      63
    13/131         6     24     212
    13/211         2      8      86
    5/187          7     25     232
    71/3985        7      2      12
    149/667       10     22     132
    1753/6431      4      0       0

The last case has no chart boundary at all in these terminal classes;
its earlier affine-mean completion is not a counterexample to this scoped
statement. The other numerical budgets permit rather than assert a walk.
The complete equal-anchor graph finds walks only in the first three rows
of this table. Failure in that subgraph is not promoted to failure for every
mixed-anchor chart.

The 3x-1 and 5x+1 controls remain intact: the positive unit
anchor table and terminal excess potential used here are not their native
tables. Rational inputs do not satisfy the ordinary-integer boundary count.
Terminal unit repeats have E_X=0, so (P3) does not exclude them. The proofs
consume neither a density statement about integers nor an independently
lifted source residue.


## Verification and remaining gap

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/evidence/_index|exact re-runnable evidence]] checks the finite anchor theorem, the exact counts,
both affine coefficients and every native row in the controls. The proofs
are author-recorded only. Above the stated exclusion range, the supplied
excess floor need not exceed the quadratic boundary count. Even an all-scale
anchor uniqueness theorem would not by itself resolve this. A sharper
inequality must concern boundary occupation on the one actual source cycle,
or a different faithful recovery argument must be supplied.
