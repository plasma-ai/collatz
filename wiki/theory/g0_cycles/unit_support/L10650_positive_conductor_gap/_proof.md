---
name: theory/g0_cycles/unit_support/L10650_positive_conductor_gap/_proof
desc: |
  A uniform gap between powers of two and three rules out paid nonidentity adjacent swaps of positive ordinary unit-3 periodic words.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L10650_positive_conductor_gap/_proof

***

**Verification record.** Author-recorded, tier 0.

## Uniform conductor gap

Suppose D=2^A-3^k is positive but D<=2^(A-k). Then A<2k: for A>=2k,
2^A(1-2^(-k))>=4^k-2^k>3^k when k>=2. The final inequality holds at
two and persists since (4/3)^k increases and 1+(2/3)^k decreases.
Unique factorization makes

    Lambda=A log2-k log3

nonzero. The assumed gap failure gives

    0<Lambda=-log(1-D/2^A)<=-log(1-2^(-k))<2^(1-k).

Use [[../library/matveev_2000_linear_forms/_index|Matveev's published Theorem 2.1]]
directly over Q, with n=2, alpha_1=2,alpha_2=3, b_1=A,b_2=-k,
height parameters log2,log3, and real logarithms. These logarithms are
Z-independent, b_2 is nonzero, and the coefficient parameter is
B=max(1,A log2/log3,k)<2k. In the printed normalization, degree and
real-embedding parameter are both one, and

    C(2,1)=387072 e^3, C0=15.8+5.5 log2<22,
    Omega=log2 log3<2, W0=log(1.5eB)<2(1+log(2k)).

Since e<3 and 387072*27*22*2*2=919683072<10^9, the theorem implies

    log Lambda> -10^9(1+log(2k)).

Combining the bounds forces (k-1)log2<10^9(1+log(2k)), hence k<K=10^12.
Indeed at K the left side exceeds (K-1)/2 while the right side is less
than 42*10^9, because 2K<2^41 and log2<1. Thereafter the derivative of
the left-minus-right difference exceeds 1/2-10^9/K>0.

## Exact rational reduction and small cases

Let theta=log3/log2 and take

    p=8573543875303, q=5409303924479.

The evidence verifies gcd(p,q)=1, q>K and K|theta-p/q|<1/(2q).
It uses the identity

    log x=2 sum_(i>=0) z^(2i+1)/(2i+1), z=(x-1)/(x+1),

for x=2 and x=3/2, with 120 terms. The omitted positive tail is at
most 2z^(241)/(241(1-z^2)). Combining the rational bounds encloses
theta, so this is an exact certificate, not floating-point rounding.
For 1<=k<K and every integer A, Aq-kp is a nonzero integer: if it
vanished, coprimality would give q|k, contrary to k<K<q. Therefore

    |A-k theta|>1/(2q), |Lambda|>1/(4q).

For k>=46 this contradicts Lambda<2^(1-k), since 2^(-45)<1/(4q).
For 2<=k<=45 the certificate checks D>2^(A-k) at the least A with
2^A>3^k using exact integers, 44 cases. For fixed k the ratio
D/2^(A-k)=2^k(1-3^k/2^A) increases with A, so every larger A follows.
This proves the unbounded assertion. No search cutoff is assumed.

The external theorem statement and constants were checked against the
printed page 1219. Its proof in section 20 and the corollary discussion
in section 21 were read in the transcription; the internal machinery of
sections 3--19 has not been independently reconstructed. The published
theorem is an explicit external premise, not an author-verified theorem.
No premise from L10642 or L10643 is consumed.

## Ordinary adjacent-swap consequence

For w=(a_0,...,a_(k-1)) set E_i=sum_(h<i) a_h,
C_w=sum_i 3^(k-1-i)2^E_i and D_w=2^A-3^k. The periodic start is
C_w/D_w. Swapping adjacent a_i=a,a_(i+1)=b gives

    C_(w')-C_w=3^(k-2-i)2^E_i(2^b-2^a).

The conductor is unchanged and prime to six. Given an ordinary source,
the target is ordinary if and only if D_w divides 2^|a-b|-1. To see
sufficiency for all rows, rotated numerators satisfy
2^a_i C_(rotation_(i+1)w)=3 C_(rotation_i w)+D_w. Oddness of D_w and
of every rotated numerator then gives odd integer states and exact
exponents. Positivity follows from the positive numerator and conductor.
Necessity follows from the displayed difference.

The two entries satisfy |a-b|<=A-k, since each exponent is positive.
For a!=b,

    0<2^|a-b|-1<2^(A-k)<D_w,

so divisibility is impossible. A cyclic adjacent pair is covered after
rotating the source. An identity swap changes nothing. This is isolation
under one operation, not exclusion of the hypothetical source cycle.

## Native controls and the larger repair

Positivity and offset +1 give D_w>0; multiplier three is used in the
power gap; offset exactly one gives the whole divisor D_w. For offset
q the payment divisor is instead D_w/gcd(D_w,q). Native swaps are paid
for the 3x-1 word (1,2), where D_w=-1, and the 5x+1 word (1,1,5),
where D_w=3. Clearing the rational unit-3 word (1,1,3) to offset five
also pays a swap. All these controls are checked in their own maps.

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/return_arithmetic|block-exchange repair]]
has defect D_v C_u-D_u C_v, which can exceed the single-swap bound.
A source-dependent paid block selector with strict minimum decrease
remains open. Neither this conductor gap nor its conditional isolation
corollary is a proof of L526 or an independently confirmed weaker keystone.
