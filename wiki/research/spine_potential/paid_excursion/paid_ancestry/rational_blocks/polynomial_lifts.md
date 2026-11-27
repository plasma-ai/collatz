---
name: research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/polynomial_lifts
desc: "Delayed polynomial approximation has a proved positive-source consumer, but needs quantitative integer lifting with the full clearing cost."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:45:49Z
---

# research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/polynomial_lifts

***

The [[theory/spine_potential/paid_excursion/L11390_dominant_window_certificate/_index|dominant-window formulation]]
pays the same source evaluation through an exact integral window
sum. It separates the dominance cost from the last coefficient's
size cost and retains the weak intermediate triangle inequality.
The full-alphabet ceiling control forbids deriving the needed
certificate from shared hypotheses alone. It does not rule out
binary-sensitive lifting or nonlinear identities: its carry 7
at source 1 already fails a(a-1)=0. The delayed construction
below remains open, and its equivalence to native exclusion
through the conditional consumer and vacuity is not a refutation.

For qv'=pv+r+e put d=p-q, Z=dv+r, c=d and beta=q/p. The
three native original payments are

| Parameters | Z at the retained original |
| --- | --- |
| p=9,q=8,c=1 | (m+5)/2 |
| p=2187,q=2048,c=139 | 139(m+17)/128 |
| p=243,q=128,c=115 | 115V_0-9, with V_0=(243m+B_first+640)/4608 |

The GE initial transition and next-block admission in the
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/_index|native dictionary]]
are part of this payment. With F_N(z)=sum_(j<N)e_j z^j,
[[theory/spine_potential/paid_excursion/L11387_source_paid_polynomial_bound/_index|L11387 proves]]

    pZ_0+cF_N(beta)=q^N Z_N/p^(N-1),
    q^N divides A=pZ_0 p^D Q(beta)+c p^D P(beta),
    A!=0 => q^N<=H(pZ_0+c) sum_(j=0..D)q^j p^(D-j),

for integer polynomials P,Q of degree at most D satisfying
QF_N-P=0 modulo z^N. H is their full coefficient height. The
actual terminal's integrality and the same original are essential.

## Why ordinary approximation does not yet pay

Rational linear algebra often supplies such a pair, but neither
its clearing denominator nor its source evaluation is free. The
[[theory/spine_potential/paid_excursion/L11387_source_paid_polynomial_bound/_proof|explicit counterexamples]]
include a common zero on v=7,8,9; coprime source cancellation on
v_0=56; wholly live source cancellation on m=31739; and wholly
live opposite real signs with Q(0)=1 on m=4029435. There is also
a native word 001 for which order 3, degree 1 and Q(0)=1 are
inconsistent. A coefficient vector being nonzero, coprime, or
normalized therefore does not give the nonzero evaluation needed
by the inequality.

Enumeration over all words of lengths 2 through 7 for each native
ratio gives 192 normalized solutions and 60 inconsistencies.
Sixteen chosen solutions have opposite signs in each of the 9/8
and 2187/2048 cases; none in the 243/128 sample does. This is
only a finite observation, not a special sign theorem for GE.
The counterexamples with A=0 are retained separately, so the
particular elimination rule cannot hide them.

## A sufficient delay and cost

On one hypothetical infinite tape F, seek at unbounded n

    deg P,deg Q<=3n,
    Q=C+z^n R, C a positive integer,
    QF-P=0 modulo z^(4n).                                  (DP)

Let H be the maximum absolute coefficient of both P and Q. A
sufficient paid height condition is

    log(H/C)=o(n),
    limsup log(H)/n < log(q^4/p^3).                          (HC)

The simpler H=exp(o(n)) suffices, but is not necessary for this
consumer. For each native parameter q^4>p^3. Delay plus the first
condition makes Q(beta)>C/2 and P(beta)>0 eventually: the real
tail error is at most (3n+1)H beta^(4n)/(1-beta), while F(beta)
has a fixed positive contribution from its first 1. The finite
inequality then forces

    H > (p-q)/[p(pZ_0+c)] * (q^4/p^3)^n,

contradicting HC. This is a proved conditional consumer. Constructing
DP+HC at unbounded horizons of one unchanged positive source is
[[theory/spine_potential/paid_excursion/L11389_native_delayed_polynomial_lifting/_index|the open lifting assertion]].
Every cleared denominator contributes to H and C. Minimizing a
rational norm before clearing does not pay it.

## The actual integer system

The coefficients q_j of Q for n<=j<=3n and its constant C must
satisfy

    sum_(j=n..3n) q_j e_(k-j) = -C e_k,
                 k=3n+1,...,4n-1.                          (IL)

This has n-1 rows and 2n+1 nonconstant unknowns. Define P from
the first 3n+1 coefficients of QF. Each column of IL is a
length-(n-1) binary window, with starting positions ranging from
1 to 2n+1; the target is the window starting at 3n+1. The desired
integer representation must make C positive, and must bound both
C and the coefficients q_j so that the full convolution height
satisfies HC. Dimension counting on the homogeneous kernel can
produce only C=0. Rational consistency alone gives no clearing
cost.

[[theory/spine_potential/paid_excursion/L11388_aperiodic_binary_window_lattice/_index|L11388 proves]]
that for every fixed dimension all windows on every tail of an
aperiodic binary sequence generate the full integer lattice. A
hypothetical positive infinite native tape is aperiodic. This removes
a permanent fixed-dimension lattice obstruction.
[[theory/spine_potential/paid_excursion/L11395_unbounded_hankel_normal_indices/_index|L11395 additionally proves]]
that the first n-1 columns of IL have full rational rank at unbounded
n, by unbounded nonsingular leading Hankel matrices. Positive C and
integer coefficients therefore exist along an unbounded subsequence.
The adjugate construction can cost exp((n/2)log n+O(log n)); it does
not give either height limit in HC. The open input is a quantitative
source-conditioned cost bound along suitable normal indices.

## First tests with all admission paid

At N=64,D=48 and delay 16, the following explicitly defined tapes
give integer solutions:

| Tape | Construction | C,H |
| --- | --- | --- |
| Alternating | e_j=j modulo 2 | 1,1, with Q=1-z^16 |
| Thue-Morse | e_j is the parity of the binary digit sum of j | 1,1, with Q=1-z^24 |
| Six-bit feedback | Start 100001, append the xor of the last and sixth-last bits | 3,10 for the retained elimination choice |

All three are realized at the least positive admitted source for
each native parameter, with every literal guard and actual terminal
checked. All their actual P(beta),Q(beta) are positive. At this
length the conservative sufficient sign-error estimates already
certify the GE parameter, but not the other two; positive computed
values are not a substitute for the asymptotic sign proof. The
feedback coefficients come from rational elimination with free
variables set to zero, followed by full integer clearing. They
are not asserted optimal.

The word of 63 zeros followed by one makes IL inconsistent with
C>0: its final row has zero columns and right side -C. It is
nevertheless fully admitted at the positive 9/8 original
v_0=7*8^63. This refutes a claim for all binary words or all
horizons. Its moving original does not refute the stated
unbounded-subsequence assertion about one hypothetical infinite
positive tape.

One unchanged original v_0=3952696, m=7905387 gives carries
0110110010 and terminal v=12835674. Its next required carry
residue is not 0 or 1. Across 38 prescribed degree/delay choices
on its admitted prefixes, 33 systems are consistent with positive
evaluations and five are inconsistent. These are finite tests on
one original; the path is not claimed wholly live or infinite.
They do not give a coefficient bound as n tends to infinity.

For the qualitative lattice first test, the gcd of maximal minors
of Thue-Morse windows reaches one in dimensions 1,2,3,4,5 by
prefix lengths 2,3,6,7,10. This illustrates the fixed-dimension
lemma without controlling growing n. The
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/hankel_price|weighted Hankel construction and its tests]]
use unbounded normal indices and
[[theory/spine_potential/paid_excursion/L11396_weighted_hankel_source_price/_index|a linear weighted source-price consumer]].
The source-conditioned cost in
[[theory/spine_potential/paid_excursion/L11399_native_weighted_hankel_lifting/_index|L11399]]
remains open, with occasional failing horizons permitted.

## Controls and remaining distance

The positive 3/2 ceiling orbit starting at 1 has exact source-zero
polynomial certificates, including degree 16, order 33, height 4.
For that multiplier q^4<p^3, so the chosen delayed consumer has
no positive threshold. The actual negative block cycle has all
e=1 and A=0; reflection changes the native carry sign. Native
five has literal multipliers 25/8 and also q^4<p^3. Neither sign
nor numerical comparison transports from these three positive
native languages without recalculation.

DP+HC would settle these block instances only. The whole-target
price S, PR and the complete mixed supplier still need arithmetic
on general changing odd cores. This mechanism does not rebrand an
unrestricted finite optimum as an asymptotic upper certificate.
