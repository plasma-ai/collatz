---
name: theory/g1_tower/L3721_timed_affine_source_grams/_proof
desc: A valuation and positivity proof of timed three-sum rigidity, followed by complete Gram counting and exact signed specialization witnesses.
tags: []
sources: []
created: 2026-10-27T17:58:00Z
updated: 2026-10-27T18:05:42Z
---

# theory/g1_tower/L3721_timed_affine_source_grams/_proof

## Three-sum rigidity

Write A_t=2^(L-t) product_(j<t)b_j, with b_j positive odd. Thus
v2(A_t)=L-t and 2A_t=b_(t-1)A_(t-1) for t>=1.
First, a nontrivial two-sum relation with equal time sums is impossible.
After common indices cancel, its largest time cannot occur once,
because that would be the unique summand of least 2-adic valuation.
If it occurs twice on one side, the other two indices have smaller sum.

Now suppose two triples have equal time and slope sums. Cancel their
common indices. The two-sum observation handles a nonempty cancellation.
Otherwise, their largest time K occurs twice on one side: multiplicity
one or three gives an uncancelled odd contribution at valuation L-K.
Write that side as 2A_K+A_i. Time equality implies i<=K-3. Put
b=b_(K-1) and replace 2A_K by bA_(K-1). The other triple must have
either one or three copies of K-1, by valuation at L-K+1.

Three copies give i=K-3 and A_i=(3-b)A_(K-1). For b>=3 this
contradicts positivity. For b=1 the valuation instead forces i=K-2.
If there is one copy, call the remaining times l<=m<=K-2. Then

    (b-1)A_(K-1)+A_i=A_l+A_m,
    i=l+m-K-1<=l-3.                                    (1)

For b=1, unequal l,m leave a unique latest valuation, while l=m
would force i=l-1. Both contradict (1). Assume C=b-1>0 and put
j=K-1-v2(C), the effective time of CA_(K-1). Since i<l, the
valuation of A_i cannot account for the right side's least valuation.
When l=m, this forces j=m-1, so

    CA_(K-1)/(2A_m)
      = [C/2^(K-m)] product_(r=m)^(K-2)b_r >= 1.

This contradicts the additional positive A_i in (1). When l<m,
valuation instead forces j=m, and CA_(K-1)=wA_m for a positive
odd integer w. Equation (1) becomes (w-1)A_m+A_i=A_l. If w=1,
the distinct valuations of A_i and A_l give a contradiction. Otherwise
v2(w-1)=m-l, whence

    (w-1)A_m/A_l
      = [(w-1)/2^(m-l)] product_(r=l)^(m-1)b_r >= 1,

again contradicting A_i>0. A negative effective time j cannot match
the nonnegative latest time on the right. These cases exhaust the
relation and prove the lemma. No toll coordinate or fixed choice of
odd branch multiplier is used.

## Counting the complete Gram

Let Ftilde and R_t be as in the statement. For m=N-1-t, R_t has
m different time degrees and norm squared m. Its product with Ftilde
has Nm original terms. A coincidence within that product is equivalent
to an equal-time two-sum after the center cancels. The only additional
matches exchange the two positive indices j,k, both larger than t.
There are m(m-1) ordered additional matches. Consequently

    ||R_t||^2+||R_t Ftilde||^2=m+Nm+m(m-1)=m(N+m).

Also <Ftilde,R_t Ftilde>=m: exactly the terms whose second graph
index is t match Ftilde. Thus the constant-to-tangent entry is m.

For different centers t<u, the multiplier inner product is zero by
the two-sum lemma. A product coincidence requires

    {j,k,u}={l,q,t},     j>t, l>u,

by the three-sum lemma, since equality of both time and slope sums
is necessary. It forces k=t, q=u and j=l>u. These are exactly
N-1-u=min(m,l) common graph terms. The toll coordinates agree for
these universal coincidences and cannot add any forbidden ones.
This proves every entry of the stated full Gram, without truncating
any product at the original source cut.

The tangent matrix is B=D+K with

    D_mm=m(N+m-1),        K_ml=min(m,l).

K is positive semidefinite, being the Gram of initial-segment indicator
vectors. Hence B^(-1)<=D^(-1). The profiles are independent because
their maximal time degrees are distinct, so B is positive definite.
With b_m=m, the normalized minimum satisfies

    E0=N+1-b^T B^(-1)b
      >=N+1-sum_(m=1)^(N-1)m/(N+m-1)
      =2+(N-1)(H_(2N-2)-H_(N-1)).                      (2)

The right side is asymptotic to N log 2. It is a floor only in this
reference space, not in arbitrary actual-source correction spaces.

## The aggregate profile and exact counterexamples

Put P=sum_t R_t. Summing the complete Gram gives

    B0=||P||^2=N(N-1)/2,
    C0=||P||^2+||P Ftilde||^2=N(N-1)(7N-5)/6.

Thus 1-3P/(7N-5) has minimum energy
N+1-3N(N-1)/(2(7N-5)) within its scalar family. For the actual
profile P^n, write B=||P^n||^2 and C=||P^n||^2+||P^n F_N||^2.
The constant cross term is B, because P^n is the entire positive-time
part of |F_N|^2. Its scalar minimum is therefore N+1-B^2/C.

All sources below use the positive shortcut 3x+1 map. Source 9 has
the distinct prefix

    9,14,7,11,17,26,13,20,10,5,8.

Here B0=55, C0=1320, B=67 and C=2046. The reference and actual
minima are respectively 233/24 and 20063/2046. Their difference,
actual minus reference, is 799/8184>0. Keeping the reference scalar
coefficient 1/24 gives actual energy 319/32: specialization costs
25/96, while reoptimization saves 5329/32736. Both norms are included.

Two length-12 distinct prefixes have the same extra pair-profile norm:

    n=33:  33,50,25,38,19,29,44,22,11,17,26,13;
    n=123: 123,185,278,139,209,314,157,236,118,59,89,134.

Both have B0=66, C0=1738 and B=70. Yet their complete norms give

| Source | C | Actual scalar minimum | Reference minus actual |
| --- | ---: | ---: | ---: |
| 33 | 2288 | 6211/572 | -16481/45188 |
| 123 | 1934 | 10121/967 | 2084/76393 |

These rational values are obtained by summing every coefficient of P^n
and P^n F_N; the evidence reconstructs both polynomials. Equal extra
pair counts do not determine the sign of the optimized energy gain.

## Scope and controls

For a fixed actual parity word, 2^t x_t=a^o_t n+C_t, with
C_(t+1)=aC_t+c2^t on an odd step and C_t otherwise. Set
A_t=2^(N-1-t)a^o_t and B_t=2^(N-1-t)C_t. Substituting v=u^n
in Ftilde yields F_N with all spatial exponents multiplied by 2^(N-1).
The lemma implies that every extra actual timed relation of at most
three summands has a nonzero coefficient of n; it selects at most one
source for that word. It does not prove a three-sum lemma for the
actual states, or assign a favorable sign to the source contribution.

The proof works for every positive odd branch factor and both toll
signs. Positive 3x-1 and 5x+1 cycles retain their periodic multipliers.
No ternary-specific global upper estimate follows from (2) or the
finite exceptions. Every numerical witness has one fixed positive
integer source; comparing different sources is explicitly a separate
finite control.
