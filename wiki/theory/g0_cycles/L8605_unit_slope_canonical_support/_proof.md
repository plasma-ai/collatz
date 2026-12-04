---
name: theory/g0_cycles/L8605_unit_slope_canonical_support/_proof
desc: "Valuation and magnitude bounds retain the nonunit primitive divisor and bound both active gaps."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L8605_unit_slope_canonical_support/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|DENS, HW and actual primitive coefficients]].

**Author lemma.** Eventually on BOD, a genuine three-height canonical
triangle with pure-unit affine slope has active span less than B=33280.
A reduced equal-height pair or all-equal fallback has span at most 48.
An ordinary pair with pure-unit slope has span less than 64. Inactive
presentation labels are irrelevant only AFTER the exact canonical vector
has been reduced; no inactive label is silently treated as an active one.

Here is a proof with deliberately generous absolute constants. For a
nonclosing interval of length n and sum F, DENS and HW give

    P=3^n/2^F >= 2^(n/12-3),
    n/12-4.01 < height increment < 3n/5+1.01.       (P-GROWTH)

The inequalities use 19/12<log2(3)<8/5. Consider chronological labels
0,n,n+m, translating the first height to zero. Put their heights
0,d,d+e, and their two multipliers P=3^n/2^F, Q=3^m/2^G. All three
heights are distinct. The temporal cross-product of their dyadic weights
is the actual canonical vector up to its actual gcd g and an overall sign.
Taking the maximum over the three active heights merely removes the
common power of two already divided out by the actual primitive gcd.

### P2a. The last gap satisfies m<512

Suppose m>=512. Then e>38 and d>=-4, so the last height is the largest.
The raw coefficients and primitive divisor are

    c0=2^e-1,  cb=1-2^(d+e),  cc=2^(d+e)-2^e,
    g=2^gcd(e,|d|)-1.

Put j=|d| and X=e+min(d,0), so |cc|=2^X*(2^j-1).
For the raw slope Lambda=c0+cb*P+cc*P*Q, the ratios of the first two
terms to the last are at most 2/(P*Q) and 2/Q. By P-GROWTH their sum
is less than 1/2. Thus

    |Lambda| >= |cc|*P*Q/2.

Clear the dyadic denominator and set

    N=2^(F+G)*Lambda=2^G*A+cc*3^(n+m),
    A=(2^e-1)*2^F+(1-2^(d+e))*3^n.

A is odd, hence nonzero. Since X<=e<3m/5+1.01<G, the last summand
is the unique binary minimum, so v2(N)=X. Let g0=g/3^v3(g). The
6-free norm of the PRIMITIVE slope is exactly

    N6(Lambda/g)=|N|/(2^X*3^v3(N)*g0).             (P-NORM)

Let v=v3(2^e-1). Elementary lifting gives v=0 for odd e and
v=1+v3(e) for even e, so 3^v<=3e.

If n>v, the first summand of the original numerator is the unique
ternary minimum: v3(N)=v. Since g0<=2^j-1, dominance in P-NORM gives

    N6(Lambda/g) >= 3^(n+m)/(6e) > 1.

If n<=v, then n<=1+log_3(e)<=m/10 for m>=512. Also
2^F<8*3^n and max(d,0)<3n/5+2. Therefore

    |A| < 2^(e+max(d,0)+4)*3^n
        <= 2^(33m/50+8)*3^n
        < 2^m*3^n < 3^(n+m)/2.

The elementary n<=m/10 comparison holds at 512 and persists because
the exponential grows faster than the linear bound e<3m/5+2. Since
|A|<3^(n+m), v3(N)=v3(A). Formula P-NORM and g0<=2^j-1 now give

    N6(Lambda/g) >= 3^(n+m)/(2|A|) > 1.

Both cases contradict a unit slope. This retains the nonunit part of g;
it is bounded in P-NORM, never discarded.

### P2b. With m<512, the first gap satisfies n<32768

Suppose n>=32768. By P-GROWTH, d>2726 and -4<=e<308. Put
r=max(e,0), s=max(-e,0), L=d+r. The dyadic weights are
(2^L,2^r,2^s), and c0=2^r-2^s is odd and nonzero. Clearing denominators
gives

    N=c0*2^(F+G)+3^n*(2^L*A+B0),
    A=3^m-2^G,   B0=2^(G+s)-2^r*3^m.

A is odd, B0 is nonzero, G<770, |B0|<2^1127 and L>2726.
Hence v2(N)=v2(B0)<1127. Also v3(N)=v3(c0)<7 because n is large.
The actual primitive gcd divides c0, so 3^v3(N)*g0<=|c0|<2^308.

Since |2^L*A+B0|>2^(L-1), the second cluster dominates. Indeed the
ratio of the first term to 3^n*2^(L-1) is less than

    2^(1082-n/12-L) < 1/2.

Thus |N|>3^n*2^(L-2)>2^(1127+308), while its possible 2,3 content
and g0 together are smaller than 2^(1127+308). Its primitive slope
again has norm greater than one. Therefore n<32768, proving the span
bound B. All sign choices of e are included.

If heights repeat, a nonfallback triangle reduces to a pair on two equal
heights. Equal endpoint heights and P-GROWTH force their distance <=48;
the same bound applies to the whole all-equal fallback. For a separate
ordinary pair, the numerator 3^n-2^F is odd and prime to three. Its slope
is a unit only when this numerator is +1 or -1. P-GROWTH excludes that
for n>=64. This covers every terminal presentation in the stated family.

The first test `wiki/research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/util/pt_support_bound.py` checks the algebra at both large-gap
thresholds in 528 exact cases, including negative d, negative e, both
ternary branches and their actual primitive gcds. The proof is the
inequality argument above, not extrapolation from these tests.
