---
name: theory/models_computation/source_elimination/L12454_global_carry_return/_proof
title: "Proof of L12454"
desc: "An explicit potential works above any positive exponent floor; repeated lowest-level returns complete a positive ordinary source if its donor converges."
tags: []
sources: []
created: 2026-10-30T05:40:00Z
updated: 2026-10-30T05:40:00Z
---

# Proof of L12454

***

## An unbounded carry potential

Keep the physical donor X and
source Y in the order

    Y=3^d X-C.

The exponent is transported by d_t=d_0+o_Y(t)-o_X(t), using the
actual prefix odd counts. It is not freely reset by redefining C.

For an integer floor D>=1 and d>=D, put n=d-D and

    K_D(d,C) = [3^(-n)(C-1)+2^(-n)]/(3^D-1).              (P1)

There is no bound on d or C. The algebraic inequality below even holds
for signed integer C; the actual negative-carry cone uses C>=1. Let b be
the literal parity of X. The exact native updates are

    C even, b=0: (d,C/2),
    C even, b=1: (d,(3C+3^d-1)/2),
    C odd,  b=0: (d+1,(3C-1)/2),
    C odd,  b=1: (d-1,(C+3^(d-1))/2).

On every edge whose new exponent remains >=D,

    K_D(d',C') - (3^b K_D(d,C)+b)/2 >= 0.                 (P2)

Writing L=3^D-1, the four slacks, in the order above, are exactly

    [2^(-n)-3^(-n)]/(2L),
    [1-2^(-n)]/(2L),
    0,
    [1+2^(-n)-3^(1-n)]/(2L).

The last case has n>=1 and is positive; all other signs are immediate.
This proves (P2) over the whole infinite state graph, not by extrapolating
a finite certificate. Subtracting the actual affine update of X gives

    X_t-K_D(d_t,C_t)
      <= (3^(o_X(t))/2^t)[X_0-K_D(d_0,C_0)]              (P3)

while the path remains above the floor. No positive-part relaxation is
needed. For the actual packet state (d,C)=(2,46), K_1=31/4 and K_2=23/4.

This removes the finite-region hypothesis from this comparison, but
does not supply decay of the homogeneous product or recurrence of d.
The finite-region decay proof and its explicit clock in L12443 are
different sufficient statements. In particular, replacing its finite
integer potential by (P1) does not retain the old uniform clock bound.

## Return consumer with independent original clocks

Suppose d starts at D, never falls
below D, and returns to D at arbitrarily large times. At any return,

    K_D(D,C)=C/(3^D-1),
    X-K_D(D,C)=(Y-X)/(3^D-1).

Thus (P3) gives

    Y_t-X_t <= (3^(o_X(t))/2^t)(Y_0-X_0).                (P4)

If X is a positive ordinary donor orbit that reaches 1, it eventually
alternates between 1 and 2 and 3^(o_X(t))/2^t tends to zero. At a
sufficiently late return the right side of (P4) is less than 1. The left
side is an integer, so Y_t<=X_t<=2. Positivity then gives Y_t in {1,2},
and the source reaches 1 in at most one more step. The same argument
applies if such a floor and infinitely many returns hold only after a
finite initial segment. Carries and intermediate exponent excursions
may both be unbounded.

One can re-derive (P4) without the potential. On an excursion returning
to its lowest exponent, the two words have the same odd count a, and
the source's kth odd letter occurs no later than the donor's kth odd
letter. For zero-based odd clocks i_k, a length-t word has the form

    (3^a/2^t)[x + sum_(k=1)^a 2^(i_k)/3^k].

The source's affine constant is therefore at most the donor's. This is
exactly (P4). This derivation works at any integer level of the relative
odd count; the explicit potential (P1) is stated for positive D.

## Application to the original packet

Use the shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x.
A canonical rank is a positive even integer not divisible by 3, with head R-1.
The packet supplied by
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433's literal source construction]]
has ordinary j>=0 and

    D_packet=3^23, C0=452462283127,
    N=181549864782+188286357654j, A=2N/3+2,
    R=(2^(N+36)-C0)/D_packet+1, z=3^A.

Its actual low cut is H0-1=2^(N+2)-5 at source clock 34 and its peak exit
is z-10 at clock N+36. The original rank is canonical and
2^(N-1)<R<2^N. All prices below refer to this original R.

The unchanged parameter used for the finite prefix is

    j_star=1459496671757834122103436258709470307111638647474261862182822545006511862668855.

For the unchanged packet, take Q0=2^(A+1)<R. Its head has A+1 literal
O letters to the donor exit 3z-1. The forced donor/source exit words
EOEE and OOOO give

    X_0=(9z-1)/16,  Y_0=(81z-745)/16=9X_0-46,
    full donor clock A+5,  full source clock N+40.

Strong induction on the original rank R would supply convergence of
Q0-1, hence of X_0. It supplies no return predicate for the source.
If the return consumer fires at a common post-cut clock t, the complete
merger at 1 has clocks

    source N+40+t+epsilon_Y,
    donor  A+5+t+epsilon_X,       epsilon_X,epsilon_Y in {0,1}.

These clocks need not agree. This is a full numerical merger; it neither
sets the homogeneous defect to zero nor discards either affine constant.
The donor's original price is paid once and is not redefined during the
comparison. Ordinary positivity, the literal words, convergence from a
strictly cheaper canonical entrance, and the integer step in (P4) are
all essential inputs. Formal or rational tracks alone do not satisfy
this consumer.

The lemma is useful because the early exit C=109 no longer blocks the
comparison. It is not an ordinary recurrence theorem, a pointwise
packet theorem.

## First test at the unchanged source

With j=j_star, 1600 common
clocks after the forced four are determined exactly from 3^A modulo
2^1604. The physical labels are never exchanged. Throughout this prefix
d>=2. The old box still fails at peak clock 6, (d,C)=(3,109), but (P1)
with D=2 remains valid. There are just two positive-time returns to the
initial floor in this prefix:

| Clock after the forced four | C | Donor homogeneous multiplier |
| ---: | ---: | ---: |
| 1 | 73 | 3/2 |
| 3 | 59 | 9/8 |

The maximum d is 51; carries use at most 81 binary digits. At post-cut
clock 1600 the state is (d,C)=(17,900940231), with 844 donor O letters
and 859 source O letters. Thus the full original clocks there are
A+1605 and N+1640. This finite prefix supplies neither infinitely many
returns nor a non-return theorem. Its two observed returns do not even
contract homogeneously. The unchanged fixture already has a different
retained guarded payer; it is not being presented as an unpaid source.

## An ordinary, originally priced escape test

Test whether initial state (2,46), a cheaper convergent donor, and the
new potential force a bounded exponent or source descent by the donor's
first hit of 1. They do not.

For H=6m+1>=7 set x=2^H and

    R_H=8(x-5)/3,   Q_H=2(x+1)/3.                         (P5)

Modulo 9, x=2. Hence x-5 and x+1 each have exact 3-valuation one;
both ranks are positive, even and 3-free. Their difference is 2x-14>0.
The literal prefixes are

    T^3(R_H-1)=9x-46,  word OOO,
    T(Q_H-1)=x,       word O.

The source prefix is literal because v2(R_H)=3. Thereafter the donor
has H consecutive E letters and reaches 1 at its full clock H+1.
During those H common letters, the carry evolves by the 3x-1 map,

    46 -> 23 -> 34 -> 17,
    17 ->25 ->37 ->55 ->82 ->41 ->61 ->91 ->136 ->68 ->34 ->17.

The exponent rises at each odd carry. Consequently C<=136 while

    d_H=2+o_-(46,H)=(7/11)H+O(1),
    T^(H+3)(R_H-1)=3^(d_H)-C_H.                          (P6)

These are actual positive ordinary source and donor orbits, not a
changing realizer for one infinite word. Each member has its own fixed
rank and both full clocks. The family proves an arbitrarily long delay,
not an infinite nonterminating realization.

Every source value after its first step and through clock H+3 exceeds
R_H-1. For the first three source steps this is immediate. The next
three common steps have values

    (9/2)x-23,  (27/4)x-34,  (27/8)x-17,

and the last minus (R_H-1) is (17x-64)/24>0. At carry 17 the subsequent
source word follows the displayed full cycle. For each of its prefixes,
the homogeneous multiplier is at least C_prefix/17>=1: the carry word
has affine constant <=0. The actual source word has affine constant
>=0 instead, so it never goes below its value at the start of that
cycle. The full multiplier is 3^7/2^11>1, allowing repetition of the
same argument. This proves the entire stated family, not only the
sampled H values.

For H=7, the canonical pair is R=328,Q=86. The donor reaches 1 at
clock 8 while the source is 2105 at clock 10, with (d,C)=(7,82), and
the source has not yet fallen below 327. For H=13, R=21832,Q=5462,
the corresponding clocks are 16 and 14, and the source is 59015 with
(d,C)=(10,34). These do not refute eventual completion. They refute
the shortcut from a convergent cheap donor to uniformly controlled
exponent excursions or source descent by that donor's first hitting
time. They also show why a carry bound alone cannot replace control
of the exponent.

Remaining implication: the finite carry bound in the old completion lemma can be
removed at an exponent return. The actual missing input is control of
returns or escape of the relative odd count. The ordinary family rules
out a uniform short-time replacement based only on the starting state
and original price. It does not rule out an argument using the unchanged
packet exponent or source-dependent later clocks.

The global potential does not transfer to the controls. On the complete
3x-1 pair through 5 and 7, the state transition (2,38)->(2,53) has

    K_1(2,53) - (3K_1(2,38)-1)/2 = -5/24.

Thus even its first edge contradicts that proposed transfer. The
17-cycle supplies the expanding carry word in (P5)-(P6); it is replayed
in full, not assumed to terminate. Replacing 3 by 5 in formula (P1)
also fails: at D=1,d=2,C=2, the both-odd update C'=17 has slack
-1/80. The full 5x+1 cycles through 13 and 17 are replayed unchanged.
The ballot constant-order identity uses +1 and can hold for other odd
multipliers, but its conclusion here also uses a donor ending in the
3x+1 cycle {1,2}. The 5x+1 cycle of 1 instead has maximum 8; reaching
a value at most 8 does not force termination (5 enters the 13 cycle).
No carry identity or matched residue eliminates any control cycle.
