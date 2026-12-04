---
name: theory/g0_cycles/L8580_one_drop_equal_unit_gaps/_proof
desc: "Equal-unit matched-top gap decay at the larger branch threshold J/8."
tags: []
sources: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8580_one_drop_equal_unit_gaps/_proof

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|source law, original members and recipe conventions]] apply throughout. Evidence filenames below are relative to [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|the shared evidence owner]]. All arithmetic and probability arguments have author standing only.

The following bounds an intersection with the no-strict event. It is not a probability conditioned on that event or a bound for the total number of close gaps on the strict event.
A common top means a common actual label, not an equal leading unit from two
different labels.

**Proved at author level by the argument below.** On UOD, restrict to pairs of
genuine three-height canonical forms with a common unique highest label z of
height J, equal oriented top coefficients, and equal actual signed units
u_1=u_2=u. Put V=-log2|u|. On the event of no strict original member, the
probability of a distinct close gap in this class with V<=J/8 is bounded by

    C sum_(J>=b0) (J+1)^12 2^(-cJ),                    (EP)

once the minimum height is sufficiently large. Constants are absolute but
not optimized. The probability of the omitted V>J/8 class is not supplied
here. In particular EP does not transfer L8561 wholesale.

If the forms share another label, G excludes the close event on the no-strict
original-member event. Otherwise their four lower labels are distinct. Q
shows that either the two lower height patterns agree, or their common top
coefficient is 2^m and their lower gaps d,e are different divisors of m.
For agreeing patterns, the deterministic part of L8564 applies on the single
UOD climb: it forces V>J-C for a close gap. Its same-height spacing and short
arc estimates hold with the looser constants already used here. Its PS
probability conclusion is not invoked.

It remains to handle different divisors d<e of m. Put B=J-m, and name the
lower labels b,c and b',c' with heights B,B-d and B,B-e respectively. Define

    P=x_b'-x_b,
    Q_d=(x_c-x_b)/(2^d-1),
    Q_e=(x_c'-x_b')/(2^e-1).

The whole unnormalized difference, including all affine constants, is exactly

    Delta=T1-T2=2^m P+(2^m-1)(Q_d-Q_e).                (EP1)

For b!=b', same-height locality and a nonunit homogeneous multiplier give
|P|>=2^(B-C_s), and |P|<=2^(B+1), at sufficiently large B. One may take the
spacing constants in L8564; their proof uses only a bounded climb interval.
Also |Q_d|<=2^(B-d+2), and likewise for e. Thus if d exceeds an absolute
constant D_0, P dominates the two corrections in EP1 and
|Delta|>=c2^J. A close gap then forces V>=J-O(1).

Suppose d<D_0. Put F_d=P+Q_d. Its three labels lie in a fixed bounded height
band. There are only finitely many relative row patterns, intervening exponent
words, coefficients and affine transfer maps, uniformly in K. Thus F_d is
either a formal constant of bounded magnitude, or |F_d|>=c_1 2^B at large B,
with uniform positive c_1. This is a finite-set argument on bounded arcs,
not an assertion of a uniform separation for arbitrary long words.

If F_d=C_d is constant, EP1 becomes

    Delta=2^m C_d-Q_d-(2^m-1)Q_e.

Both -Q_d and -Q_e are positive. The last term is at least
2^(m+B-e-2), and it dominates 2^m|C_d| once B-e is sufficiently large.
Therefore |Delta|>=2^(J-e-3). Since e<=m and e<=B-h_min,
J-e>=(J+h_min)/2. This forces V>=J/2-O(1), which is excluded by V<=J/8.
The constant case really occurs: on the literal block (3,1,1), labels
b'=t,c=t+1,b=t+3 can have heights B,B-2,B and satisfy
3x_b'+x_c-4x_b=-6, hence F_2=-2. The exact first test retains five examples.

If F_d is not constant and e exceeds another absolute constant E_0, its
term 2^m F_d dominates -Q_d-(2^m-1)Q_e, using m>=e. Again
|Delta|>=c2^J. Only d,e<=E_0 remain.

For these bounded gaps the whole four-label interval is bounded. Set

    F=P+Q_d-Q_e,  G=-Q_d+Q_e=P-F,
    Delta=2^m F+G.                                   (EP2)

There are finitely many affine maps for F and G. If F is nonconstant, it
dominates for all m beyond a fixed constant. For the remaining finitely many
m, Delta itself has bounded coefficients on a bounded arc. If its homogeneous
coefficient is nonzero, the same finite-set bound gives |Delta|>=c2^J. If
that coefficient is zero, the actual-normalized alias rule gives a gap zero
or at least two. These alternatives exhaust the nonconstant-F case.

If F=C is constant, EP2 reads

    Delta=(2^m-1)C+P.                                 (EP3)

When C=0, a close equal-unit gap forces N(P)<1 by DP, so the ordinary pair is
strict. When C!=0, C belongs to a finite set bounded away from zero, and
same-height spacing bounds P above and below by fixed multiples of 2^B.
Unless |m-B| is bounded, one term in EP3 dominates and a close gap forces
V>=J/2-O(1). Hence in the remaining low-branch case B=J/2+O(1).

This last case is paid by a complete cyclic response, not by discarding C.
Fix the bounded lower interval, the label-containing blocks, and a proposed
branch. Outside that interval C is fixed, and the homogeneous coefficient of
u Delta is R_*=u(P_b'-P_b). For a complete climb block j outside the interval,
changing its affine offset has response coefficient

    R_*/((1-rho)P_(4j+4))             before the lower interval,
    rho R_*/((1-rho)P_(4j+4))         after the lower interval.

The actual normalizing branch is part of the candidate recipe, not part of
the probabilistic conditioning. Same-height spacing for the homogeneous
multipliers, x0(1-rho)<=64 and phase correction <=2 imply

    |R_*|/(1-rho)>=2^(B-V-C_2).

Thus the first min(M, floor((B-V-C_3)/log2(81/64))) complete blocks have
response amplitude at least eight, apart from the bounded fixed interval
and the top label block. This is at least c_2 J blocks: B=J/2+O(1),
V<=J/8, and J<=C_0 K while M is a positive multiple of K.

Select every tenth block in a remaining interval. Condition each four-choice
block on one of the pairs of offsets (65,89) and (125,179), all divided by
64, leaving a fair binary choice. Choose the amplitude cutoff so the smallest
coin response is at least eight. Consecutive selected responses differ by
at least (81/64)^10*(24/54)>3, including the possible different pair spacings.
Distinct coin sums therefore differ by more than four, so the
conditional probability of landing in (-2,2) is at most 2^(-c_3 J). This
argument includes the cyclic denominator 1-rho. Fixing other blocks and then
averaging is legal. If a proposed height recipe is unrealizable, it contributes
zero; if it is realizable, its fixed coefficient satisfies the displayed
response lower bound, so the same small-ball bound applies to all completions.

Finally count fixed label/height/branch recipes at height J by C(J+1)^12.
This intentionally loose polynomial follows by counting at most five labels
among O(J+1) labels, their possible heights, and the O(J^2) branches with
V<=J/8. Summing proves EP. No independence between different recipes is used.

The first tests cover 882822 unequal-divisor matched pairs over UOD seeds
2472,1,2,3,4, including 49212 with equal actual units; none is close in that
finite set. A separate slope test checks 220887 two-label pieces on 100 height
bands of two words. It finds no four-distinct-label formal-constant F in the
tested d,e<=8 range; the proof retains that case nevertheless. The cyclic
response used for EP3 is independently tested by rebuilding literal words
with three different blocks flipped; all three differences equal the closed
response formula exactly, with response log-sizes about 113,107,79. The
first test of F_d=-2 above verifies why constants cannot be discarded.

EP does not cover unequal actual units, top terms on different labels, or
nonshared-label leading zero subsums. In its own high-branch class, UB pays
for a binary valuation which is a positive fraction of J whenever a carrier
is nonaligned. If both forms are aligned, distinct norms differ by at least
2x0 and cannot be close. If exactly one is aligned but the units are equal,
the other has the same high binary valuation and is paid by UB. For choosing
r<=k use the elementary bounds J<=C_0 K and k>=c_0 K. Thus the remaining
unpaid part of this same equal-unit class is a large ternary carrier. Q and
the local-tail tool are available for further repairs; they do not supply
that width-independent ternary bound.
