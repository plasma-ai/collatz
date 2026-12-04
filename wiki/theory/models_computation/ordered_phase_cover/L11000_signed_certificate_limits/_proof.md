---
name: theory/models_computation/ordered_phase_cover/L11000_signed_certificate_limits/_proof
desc: Proof with exact scope, original-unit arithmetic, and control checks.
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# theory/models_computation/ordered_phase_cover/L11000_signed_certificate_limits/_proof

***

## Certificate and its limits

The assets in [[research/models_computation/ordered_phase_cover/evidence/_index|the shared evidence]] give complete
native words, not rounded phase values. Recompute D and all C_i from each.
Since D is coprime to six, ordinary integrality implies that every integer
linear combination N of original C_i is divisible by D. A nonzero N with
0<rad_6(N)<D therefore excludes integrality of that profile.
A similar implication holds for a modular filter of C_0 multiplied by
units and an integer polynomial. Such a filter need not preserve its gcd,
but D dividing C_0 still forces D to divide the filtered N.

The 306-letter correlation word has r=306,A=485, h between 1651 and 1652,
and 2^80<M/h<2^81. The checker evaluates all 4,728,720 ordered
triples. Their minimum rad_6/D is between 1.507 and 1.508.
It also checks every unscaled pair difference, all of which have rad_6>=D.
The difference of adjacent gaps with temporal endpoint pairs (7,303) and
(13,302) has valuations (4,3) and rad_6/D between 0.0079 and 0.0080.
Thus the rational-class universal triple rule is false, and this witness
is detected by the four-phase repair. No theorem restricted to ordinary
sources is refuted by a proper-denominator witness alone.

The interval word has r=15601,A=24727, h between 74043 and 74044,
and 2^524<M/h<2^525. It has fixed normalized rank shift 9126 and
maximal scale 524, with effective alphabet {1,2} and native alphabet
{1,2,3}. Every native C_i and the full D remain in the checker.
For the 15600 adjacent gaps the maximum valuations of nonzero pair
differences are v_2=33,v_3=24. Among all 121,672,200 pairs, the minimum
rad_6/D is between 6.308 and 6.309; there are no zero differences.
For all 31199 intervals of length at most two the maxima are 43 and 24,
and no nonzero difference gives rad_6<D. In contrast the endpoint pairs
(6,8),(22,15591) have rank lengths at most four, valuations (8,11),
and rad_6/D between 0.1619 and 0.1620.
No exhaustive triple result is asserted for this longer word, so these
examples do not refute a combined triple-or-adjacent-gap test.

## Exhaustive checking without a quadratic large-integer loop

For a finite set V of distinct integers, the least K such that their
residues modulo p^K are distinct satisfies
max_{x!=y}v_p(x-y)=K-1. Monotonicity permits exact binary search for K.
Duplicate values are handled separately as zero differences.
If the valuation maxima are a,b, every pair with absolute difference
at least cD2^a3^b has rad_6 at least cD. Sort V numerically and examine
all pairs inside this window. This is exhaustive pruning, not sampling.
At c=16 it checks 45288 nonzero adjacent-gap pairs; every omitted pair
has rad_6>=16D, which certifies the stated global minimum.
At c=1 the length-two interval test checks 205917 nonzero pairs.
The checker independently tests the valuation routine on small sets and
on prescribed valuations 193 and 179 with duplicate values present.

## Retained filters for the two wide witnesses

The complete wide and prime words both have r=306,A=485 and proper
denominators D and D/929, respectively. The assets retain a 96-coordinate
integer filter Q for each. Rotate each source to the recorded minimum,
form its exact level polynomial P=sum 2^{-n_q}Y^q in Y^r=1/2,
and clear the common dyadic denominator of PQ. The first 24 temporal
coefficients vanish. Compress the remaining support across its largest
cyclic gap using exact integer powers of two and three.
The independent arithmetic checker verifies N!=0, the congruence
N=unit*scale*P(Y)Q(Y) modulo the unchanged D, and 0<rad_6(N)<D.
The filters have l1 norms 2826 and 581; their ratios are respectively
between 0.03794 and 0.03795, and between 0.00004231 and 0.00004232.
No lattice-reduction algorithm or claimed saturation is needed to verify
these explicit witnesses. Their discovery supplies no uniform short-vector
bound and does not eliminate the zero-compression subspace.

## Native controls

The evidence reconstructs the full 3x-1 cycles through 5 and 17 and the
5x+1 cycles through 13 and 17 with their actual multipliers, offsets and
integer phases. Radix stripping uses only primes that are units modulo the
native D. For example the 5x+1 cycle (17,43,27) has D=3; stripping a factor
three from its sorted second difference would give a false certificate.
The terminal 3x+1 cycle and rational 19/5 and 5/7 profiles are also kept
distinct. This is why these separators alone are not a universal argument
against cycles for arbitrary affine maps.
