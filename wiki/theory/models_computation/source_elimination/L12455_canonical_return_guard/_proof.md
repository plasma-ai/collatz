---
name: theory/models_computation/source_elimination/L12455_canonical_return_guard/_proof
title: "Proof of L12455"
desc: "A unique deep ternary class pays after the canonical return; complete fixed-source lift cutoffs retain the distinction between an inhabited guard and pointwise selection."
tags: []
sources: []
created: 2026-10-30T05:40:00Z
updated: 2026-10-30T05:40:00Z
---

# Proof of L12455

***

Use the shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x.
A canonical rank is a positive even integer not divisible by 3, with head R-1.
The packet supplied by
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433's literal source construction]]
has ordinary j>=0 and

    D=3^23, C0=452462283127,
    N=181549864782+188286357654j, A=2N/3+2,
    R=(2^(N+36)-C0)/D+1, z=3^A.

Its actual low cut is H0-1=2^(N+2)-5 at source clock 34 and its peak exit
is z-10 at clock N+36. The original rank is canonical and
2^(N-1)<R<2^N. All prices below refer to this original R.

The unchanged parameter used for the finite prefix is

    j_star=1459496671757834122103436258709470307111638647474261862182822545006511862668855.

## Native numerical completion and the original price

The ordinary numerical control is

    T^2(319)=T^10(111)=719.

Here R=320,Q=112=2^4*7. After its four initial O letters the donor is 566.
Its suffix EOOEOO has affine data (81,170,64). In terms of z, take source
z-10 and donor (7/9)z-1; the donor suffix is (63z+89)/64. The complete
defect is (z-729)/64, with nonzero coefficient and constant. It vanishes
at the positive ordinary z=729, not as an affine identity.

**Variable odd part: choose the donor odd part from this full numerical equation.**
For every integer A>=7,

    u=64*3^(A-6)-1, Q=4u,
    T^(OO EOOEOO)(Q-1)=3^A-10.                    (N1)

The eight-letter word is literal. The six-letter suffix needs its input
54 modulo 64; 3^2*u-1 has exactly that residue. u is positive, odd and
3-free. This is a parameterized native numerical completion. For the packet, A is even and 3^A>2^(3A/2), so
Q>(2048/729)2^N-4>2^N>R. Thus this fixed suffix fails the full original price.

**Inverse cycle repetitions: allow an unbounded number of the native inverse cycles.**
Let C=OOE in inverse order at the shifted peak H=z-9. After m cycles,

    H_m=2^(3m)*3^(A-2m)-9.

For even A and 0<=m<=A/2-2, full final O normalization has valuation 2,
and gives

    Q_m=4*(2^(3m)*3^(A-2m-2)-1).

For m=A/2-1, use N=3A/2-3. The packet has v3(N)=3 and N even, hence
v3(2^N-1)=4. Consequently H_m=9(2^N-1) has valuation 6, and

    Qstar=64*(2^N-1)/81.                          (N2)

This is the smallest canonical endpoint of this whole cycle-and-final-O
language: the preceding Q_m decrease with m but remain at least
(9/2)*2^N-4, whereas Qstar<(4/5)*2^N. At m=A/2 the state is
2^(N+3)-9, odd and 2 modulo 3, so it cannot be normalized to a canonical
endpoint by O and the next C cannot start. Partial final normalization
only increases an endpoint compared with full normalization.

Even the best endpoint fails the unchanged price, exactly:

    81D*(Qstar-R)
      = 458885829312*2^N + 22998684003372 > 0.      (N3)

Its full merger clocks at the peak are N+36 and N+6. This is not a new
inverse geometry: Qstar=(2/3)^4 H0, so it is exactly the forced four-O
canonical predecessor of the old low cut. Thus the numerical cycle construction reaches the same interface as four
inverse O letters at the low cut; it supplies no further original price.

**A priced half-return: halve the oversized donor.** The canonical rank

    Qhalf=32*(2^N-1)/81 < R

has literal word O^5 E^2 O^(N-2) to 3^(N-1)-1, of length N+5.
The canonical power head 2^(N-1)-1 reaches the same value in N-1 O
letters. The half is genuinely priced, but it has changed the target
orbit. A merger from the original source to that power orbit is still
missing; being half of a donor which meets the source is not sufficient.
This repair is not a proof of failure of that later merger.

The checker replays (N1) for A=7..80, 204 complete cycle-family mergers,
and four literal half repairs. The formulas and monotone price comparison
prove the unbounded statements; these are not extrapolations of the sample.

## One further wait and an inhabited ordinary guard

Try the original-priced inverse suffix E^r O^q at Qstar, r,q>=0. For
r>=1,q>=1 its endpoint before any further canonical normalization is

    Qraw=2^q [2^r(Qstar-1)+1]/3^q.                (W1)

Admission is exactly 3^q | 2^r(Qstar-1)+1. Payment necessarily has
q<N, since the bracket is odd and positive, so v2(Qraw)=q and R<2^N.
It also needs r<q: if r>=q>=1, then

    Qraw >= (4/3)^q (Qstar-1) > Qstar > R,

using Qstar>4. The cases q=0 only increase Qstar; r=0 cannot start an
O since Qstar is 3-free. Additional final O normalization is already
included by increasing q.

Let r_q be the least nonnegative root exponent modulo 2*3^(q-1).
Since Qstar=2 modulo 3 it is positive and odd. The unique next root is
one of r_q, r_q+2*3^(q-1), r_q+4*3^(q-1); thus the least roots are
nondecreasing. Once r_q>=N, every larger precision and every exponent
representative is excluded by r<q<N. Before that cutoff every r_q<q
must be price-tested; in the following fixtures there are none.

| Original parameter | First q with r_q>=N | Earlier r_q<q |
| --- | ---: | ---: |
| 0 | 25 | 0 |
| 25 | 28 | 0 |
| j_star | 189 | 0 |
| j_star+2^256 | 189 | 0 |
| j_star+2^1160 | 756 | 0 |

The script recomputes every lift with the full divisor 81*3^q, retaining
the literal N of each source. This closes all r,q in this suffix language
on those five sources. It says nothing against their already retained
payments, other native prefixes, or joint waits.

**A positive ordinary guard: change the joint ordinary guard instead of extending a failed
fixed-source lift. The language really has priced ordinary members.**
For all ordinary j,

    Qstar(j)=2324522933 modulo 3^20,
    Qstar(j)=-1 modulo 3^19,
    v3(Qstar(j)-Qstar(j'))=20+v3(j-j').             (W2)

The valuation follows from v3(2^P-1)=24 and division by 81. On each finite
quotient the map is bijective onto its fixed residue class, by the same
valuation and counting argument as in section 3. The base residue is one
small exact modular computation. Let

    r0=2*3^18-1=774840977,
    q0=2*r0=1549681954.

The residue in (W2) satisfies

    2^r0*(Qstar-1)+1=0 modulo 3^20.

Indeed 2^(r0+1)=4^(3^18)=1+3^19 modulo 3^20 and
Qstar-1=-2+2*3^19 modulo 3^20. Therefore (W2) gives a unique class of
j modulo 3^(q0-20) satisfying the complete q0-trit admission in (W1).
This class has ordinary nonnegative representatives. No gigantic power
or billion-trit representative needs to be materialized for this finite
existence proof.

For every ordinary member of that class,

    0<Qraw<(8/9)^r0 Qstar <= (8/9)Qstar < R.

The last strict price follows, including the constant, from

    729D*(R-(8/9)Qstar)
      = (729*2^36-512D)*2^N +1241D-729C0 > 0

for N>=64. All packet members have much larger N. Also q0<N0. Let
v=v3(Qraw) and normalize Q=(2/3)^v Qraw. Its canonical head supplies a
literal common future with source clock 34 and donor clock

    4+r0+q0+v = 2324522935+v.

These are finite original clocks; choosing the unique parameter class does
not pay an unchanged parameter outside it. The guard has measure
3^(-1549681934), and is not a pointwise selector. It is compatible with
L12447's small-measure envelope and is the r=0,u=4 slice of the existing
two-wait normal form, not a new mathematical frame.

The finite lift test reaches the following prefixes of that guard:

| Full ternary depth | Parameter modulus | Least j |
| ---: | ---: | ---: |
| 24 | 81 | 20 |
| 28 | 6561 | 1154 |
| 32 | 531441 | 388253 |
| 40 | 3486784401 | 328818791 |

These finite prefixes alone do not pay; the full positive-cylinder theorem
uses (W2) and the q0-trit condition. Ordinary positivity makes the final
normalization finite. A 3-adic zero is never used as an ordinary donor.

Remaining implication: freezing the canonical precursor gives a complete fixed-target
cutoff at the calibration sources. Varying the source parameter gives a
real ordinary guard with original price. Neither step selects that guard
for the original which was fixed in advance. To repair this link one must
change the native prefix or both waits on that same original and prove the
resulting joint representative is affordable. Monotonicity of one fixed
unit logarithm cannot be transported across the changed target. This is
the exact still-open interface of L12446/L12447.

## What a contracting lift constructs

At the unchanged low cut let X=2^(N+2)-5 and use inverse words
E^r O^u E^s O^v. With q=u+v and T=r+s their admission numerator is

    F=2^(T+u)X+(2^u-3^u)2^s+3^u,
    Qraw=2^v F/3^q.                                     (P7)

Solving for r at a total wait T gives the native graph of
[[theory/models_computation/source_elimination/L12446_coupled_wait_geometry/_index|L12446, which supplies the exponent-coordinate contraction]]:

    2^(r(T))=-(2^u-3^u)2^T/(2^(T+u)X+3^u).

For fixed parity, v3(r(T)-r(T'))=u+v3(T-T') below the
working precision. Iteration of a self-map with this property makes
each ternary digit stabilize, since differences gain u digits per
iteration. The same valuation equation forces uniqueness of its limit.
Thus this elementary fixed-point construction is available; no outside
fixed-point theorem is assumed.

But iterating T -> r(T) selects s=0, outside the intended second-wait
repair. Shifting to T -> r(T)+1 selects s=1. Using T -> 2r(T)
selects the genuinely coupled waits s=r. Both are strict contractions
on their consistent exponent branches. This is a source-conditioned
test of the proposed fixed-point repair, not a fixed bank of unrelated
parity words.

For the actual first-run choice u=4, write w=2^r. In these two cases
the full limiting admission equations are respectively

    s=1:  F=32Xw-49=0,
    s=r:  F=16Xw^2-65w+81=0.                             (P8)

The first is positive at every ordinary r>=0 for the packet's X.
The second has discriminant 4225-5184X<0 and is positive at every
real w. Thus the infinite 3-adic fixed points do not supply finite
nonnegative ordinary waits. In particular, an infinitely divisible
numerator would be the zero endpoint, which is not a positive donor.
Finite lifts can still be legitimate payers, so this observation alone
does not close either repair. Their finite lifts need the full price
test below.

## Complete coupled-clock price failures

Keep u=4 and either s=1 or s=r.
In both cases F modulo 3 has the simple unit root w=-X^(-1), with
X=2 modulo 3. There is exactly one least exponent r_q modulo
2*3^(q-1) that admits q ternary divisors; these exponents are even
and nondecreasing as q increases. The derivative in w is a unit at
that root, so each successive ternary digit is unique. Direct finite
lifting checks the three choices r_q+k*2*3^(q-1), k=0,1,2.

For every admitted first wait r>=0 the middle state satisfies

    h2=16(2^r X+1)/81 >= 16(X+1)/81=Qstar>R.

Hence
[[theory/models_computation/source_elimination/L12446_coupled_wait_geometry/_index|L12446's native total-clock bounds]]
and the following directly derived price condition apply:

    s<v<N,  r+s<3N+2,  5*2^(r+s+q)<3^q.                 (P9)

For completeness, the price inequality follows directly from

    Qraw >= [2^(r+s+q)/3^q] X(1-1/R),
    R < (2^34/3^23)X,  R>=64,  5*2^40<63*3^23.

No floating logarithm is used. If final canonical normalization adds
more O letters, that only enlarges v, and is already included by
allowing every q. The middle state is not normalized or repriced.

At j=j_star, the exact least-root calculation gives:

| Relation between waits | u | First q with r_q+s_q>=3N+2 | Earlier least roots satisfying the necessary price |
| --- | ---: | ---: | ---: |
| s=1 | 4 | 189 | 0 |
| s=r | 4 | 190 | 0 |

For each fixed q, all other nonnegative roots have r>=r_q, so their
price is at least as large. At and beyond the cutoff, monotonicity of
r_q also rules out every later q by the total-clock bound. Values
q<=4 have v<=0 and cannot give the intended two-block payer. In the
balanced case r=0 has s=0 and produces the already overpriced Qstar.
Thus these are complete exclusions of the two stated wait relations,
not exclusions up to a chosen word length.

Some diagnostic least roots, all recomputed from the original exponent:

| q | r_q for s=1 | r_q=s_q for s=r |
| ---: | ---: | ---: |
| 5 | 0 | 108 |
| 10 | 4536 | 38016 |
| 20 | 1855914606 | 1354543344 |
| 40 | 885971673879782400 | 4519344140097457518 |

The final large roots and original clock ceiling are retained in the
re-runnable check's output. Neither the argument nor the check builds
2^N, 3^A, or a power whose exponent is one of these enormous waits.
Modular exponentiation supplies admission, and comparisons with 2q
bound any ordinary power needed for the price decision.

Remaining implication: strict contraction in ternary precision constructs a
coherent guard, not an affordable ordinary representative. The two
obvious ways of tying the free total clock to the contracting coordinate
have now been tested through all their admissible clocks at the actual
source. Their failure does not refute free r,s, varying u, other actual
source prefixes, or a source-dependent construction of a small root.
The general joint graph cannot inherit their monotone cutoff: its
target changes when the wait relation or u changes. This is exactly
the distinction in the retained ordinary example R=7382,Q=512.

The signed-map controls are replayed in the evidence for L12453. None of
these inverse identities alone forces termination of the complete 3x-1
cycles through 5 and 17 or the 5x+1 cycles through 13 and 17. Literal
admission, a positive ordinary endpoint, and the original strict price
are separate requirements.
