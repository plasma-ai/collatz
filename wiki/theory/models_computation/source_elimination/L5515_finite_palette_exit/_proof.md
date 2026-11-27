---
name: theory/models_computation/source_elimination/L5515_finite_palette_exit/_proof
desc: "Finite-palette exit compression retains original arithmetic and has exact noncovering branches."
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:40:00Z
---

# theory/models_computation/source_elimination/L5515_finite_palette_exit/_proof

***

## 2. Exact exit law: proved, without an effective logarithmic height bound

Use L5511's progression

    N=N0+DN*j, N0=181549864782, DN=188286357654,
    A=A0+DA*j=2N/3+2, j>=0,
    Y=3^A, x_0=Y-10, b_d=2*3^(A+d-1)-1.

The original source reaches x_0 at clock N+36. Its original rank satisfies

    2^(N-3)<R<2^N,  2^(A+3)<R.

Put Y*=363/35 and P_0=13/35. The shortcut map on odd-denominator rationals
has the native cycle

    (P_0,...,P_7)=(13,37,73,127,208,104,52,26)/35

with word w=OOOOEEEE and four odd letters. Let

    v=v2(35*3^A-363), r=v mod 8,
    o_v=4*floor(v/8)+min(r,4).

For A in the progression, the integer 35*3^A-363 is positive and nonzero,
so v is finite. Its valuation equals v2(x_0-P_0). If two rational points
are equal modulo 2^k, k>=1, their next native letters agree and their
difference after that letter has valuation k-1, because the slope is an
odd unit divided by 2. Induction gives exactly v common letters between
x_0 and P_0; the letters at clock v differ. This is the exit law, with no
heuristic about digit distributions.

Equivalently, the even-exponent map a -> 3^a is a bijection from 2 Z_2 to
1+8 Z_2. One can prove this by lifting one bit at a time using

    v2(3^(2h)-1)=3+v2(h).

Since Y*=1 modulo 8, there is a unique even alpha with 3^alpha=Y*;
alpha=2 modulo 4 and alpha=22 modulo 64. Then

    v=v2(A-alpha)+2.

Alpha is not an ordinary integer: no nonnegative power of 3 equals 363/35,
and no negative power does either, by unique factorization. The simpler
nonzero-integer argument above already proves finite exit for actual A.

If m=v-2, a_m is the least nonnegative residue of alpha modulo 2^m, and
z=m-bit_length(a_m), then A>=a_m gives m<=log2(A)+z+1. This is correct but
supplies no estimate on z. It must not be reported as v=O(log A). The
original rank-or-exit alternative does not need such a bound.

## 3. Exact pair compression and the arithmetic that survives it

The actual exit variable has the rational, positive expression

    sigma=3^o_v*(35*3^A-363)/(35*2^v),
    x_v=P_r+sigma.

It is an odd 2-adic unit and is not an integer, since x_v is integral and
P_r has denominator 35. More specifically, A>=2 implies

    v3(35*3^A-363)=1,
    v3(sigma)=o_v+1,
    35*x_v-P_num(r)=3^o_v*(35*3^A-363)/2^v.

Thus the actual integer domain retains a ternary reserve growing with v.
Two equal-phase exits v and v+8 cannot have the same rational sigma: their
ternary valuations differ by four. Matching finite binary residues, as in
a binary-residue experiment, does not equate the underlying originals or their
arithmetic states.

For the companion head y_0=3^d*Y-1 put Q_d=3^d*Y*-1. Its initial difference
from Q_d has the same binary valuation v. Hence it shadows Q_d for exactly
v letters. If p_d(v) is the odd count of that shadow,

    y_v=Q_d(v)+3^e_d(v)*sigma,
    e_d(v)=d+p_d(v)-o_v,
    D_d(v)=Q_d(v)-3^e_d(v)*P_r.

This is an exact equality of affine functions, not a sampled equality of
integer endpoints. In particular D_d(v) is independent of sigma.

For d=-12,...,40, exact rational iteration finds a repeated pair
(Q_d(t),t mod 8), with a period of eight and four odd letters. The maximal
entry clock is 317 (at d=31,32). No (e,D)=(0,0) occurs in a transient or
its periodic continuation. the retained exact exit check checks the transient and
one complete repeated period; equality of the repeated states proves the
infinite continuation. It also compares the exact configurations at
320+r and 328+r. This is a finite-palette theorem, not evidence about all d.

Fix a finite palette for which these certificates hold, and take v beyond
all its entries. At fixed r the set of (Q,e,D) is independent of the block
count. Each initial slope 3^e is a 2-adic unit, so sigma modulo 2^ell fixes
all native words through ell post-exit letters. Composing those words makes
a symbolic merger the equality of their rational coefficient and constant.
Therefore the palette's symbolic-merger decisions through ell depend only
on r and sigma modulo 2^ell. A next-odd checkpoint requires the additional
bit appropriate to that checkpoint.

To conclude completeness for actual smaller-rank companions, one must still
apply L5513 with its literal clocks, original rank, and even-run alternative.
That theorem allows offsets in a clock-dependent interval; the fixed palette
[-12,40] is not that complete set. Neither eventual periodicity for every d
nor a uniform removal of every transient is supplied here.

## 4. Two tempting extensions are false

### Arbitrary cycle entry is insufficient

Take the source shadow q=-1 for x=Y-10, so Y*=9=3^2. The source stays at
-1 and uses one odd letter per step. For d=0 the companion shadow is 8,
with orbit 8,4,2,1,2,1,... . Both shadows are eventually periodic, but after
entry the exponent defect decreases by one every two steps:

    (t,y_t,e_t)=(3,1,-3), (5,1,-4), (7,1,-5), ... .

Thus merely requiring companion shadows to enter cycles does not make the
state depend only on v modulo a common period. Over a common period L one
must retain the drift

    e(v+L)-e(v)=odd_companion(L)-odd_source(L).

The zero-drift hypothesis holds for the checked 13/35 and 17/35 cycles.
It is not automatic for the negative survivor families. Recursive compression
at every rational branch is therefore unproved; the asserted generalization
without a balance condition is false. The repair carries these integer drift
coordinates and tests their effect on later guards.

### Transient coverage is not monotone in v

With the fixed palette [-12,40], phase r=0 and the same sigma=3 modulo
2^36, the exact actual original lifts are:

    v=24, j=23872798899274712: first palette merger at 26, d=1 (lag 2);
    v=32, j=209943193108579288: no palette merger through 64 (lag 32).

Both have precisely the stated exit valuation. the retained transient check
reconstructs them and checks every palette word. This refutes an unqualified
monotonicity claim as more companions enter their periodic regimes. It does
not refute the stabilized equal-phase theorem of section 3, which asserts
identical decisions for one fixed fully stabilized palette.

## 5. Exact finite-palette obstruction, replacing empirical hazard

A measured per-letter hazard below log(2) does not prove that a finite tree
never closes. A finite tree can retain all branches for any prescribed
number of levels and then kill them all. A finite observed hazard also
implies no asymptotic probability law for new companions. Values of a defect
on a finite d range give no summability estimate over all d.

For the actual stabilized palette [-12,40], there is instead an all-time
symbolic nonmerger witness in every phase:

- For r=0,1,2,3 set the post-exit source to 0, i.e. sigma=-P_r.
- For r=4,5,6,7 set it to -1, i.e. sigma=-1-P_r.

These sigmas are odd 2-adic units. They are not positive original sources.
Their role is to obstruct a finite binary cover. Here is a finite exact
certificate proving their all-time nonmerger, without a search cutoff.

For source 0 its future letters are all E. A companion's exponent defect
is e+p and cannot reach zero if its initial e>0. For every checked state
with e<=0, the companion value Q+3^e*(-P_r) is strictly positive; all its
native iterates stay positive, and therefore cannot meet 0. In particular
it cannot meet symbolically.

For source -1 its future letters are all O, so a companion defect becomes
e-a where a is the number of its even letters. For e<0 it never reaches
zero. For e=0 the initial value is not -1; until its first even letter both
use O and stay unequal, and after that letter its defect is negative.
For every checked state with e>0 the initial companion value satisfies

    Q+3^e*(-1-P_r) < -2^e.

Before a reaches e, odd steps can only decrease a value below -1 and even
steps only halve it. Consequently its value when a=e is still below -1.
Later odd steps cannot create equality, and another even step makes the
defect negative forever. These sign inequalities and the finite phase
table prove all-time symbolic exclusion for every palette member.

Every finite prefix of these witnesses has exact positive original lifts.
For any v>=320 with the chosen phase and any L, prescribe the odd sigma
modulo 2^L and solve

    Y = (363+2^v*35*3^(-o_v)*sigma)/35 modulo 2^(v+L).

This is in the original exponent image and gives one j class modulo
2^(v+L-4). Adding multiples of that modulus yields arbitrarily large
positive originals. It preserves their exact exit v and the next L source
and companion letters. Choose a lift with N sufficiently large for the
desired L5513 window. Thus no fixed depth covers all actual exits by this
finite palette. This conclusion holds in all eight phases, but says
nothing about all offsets together or any particular fixed positive j.

The first test retains actual positive lifts for v=320,...,327 and L=32.
All 53 companions are unpaid through those words. At the same time each
lift has v3(sigma)=o_v+1. This answers the finite mixed-residue repair:
retaining this true ternary valuation does not prune any finite binary
sigma class, since every such class already has a positive original lift.
A height-dependent argument on one fixed original remains possible.

## 6. The proposed post-window test needs a first-payment condition

Literally, a j congruence of modulus below 2^40 does force a post-window
meeting. Take L5511's j=18 modulo 2^18, which has terminal clocks 22/23,
and append N further native iterations to both sides of the equality. The
new terminal clocks N+22/N+23 exceed the window. This is an exact meeting
but gives no new coverage: the original was already paid. The meaningful
question asks for new payment on an unresolved original and excludes this
trivial extension. That version is open.

A finite set of fixed words cannot force a post-window clock on every member
of an unbounded j class: its clock bound is fixed while N grows without
bound. A useful post-window supplier would therefore need variable words
or clocks. This observation does not rule out finite arithmetic schemata
with parameters, including the nested original guards of L5516.

One natural variable-word attempt is to force the initial contracting
periodic run all the way to its rank-paying length. It fails on every fixed
j congruence. If j=r+2^H*q, changing q by an odd number changes A by an
integer of valuation H+2 and Y by an integer of valuation H+4. Therefore
the class contains arbitrarily large positive j with exit v<=H+4. Its
initial run cannot be forced to last a length proportional to N(j).
In particular H<40 cannot force the rank-paying initial macro for all
members. This is an exact failure of that supplier only. Adaptive later
words, other meetings, and individual originals are not excluded.
