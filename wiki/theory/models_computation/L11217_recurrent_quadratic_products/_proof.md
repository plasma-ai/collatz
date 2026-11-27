---
name: theory/models_computation/L11217_recurrent_quadratic_products/_proof
title: "Proof: Fully paid recurrent quadratic calibrations"
desc: "Explicit product residuals prove irrationality for three changed recurrent sources while retaining all primitive prices."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Proof: Fully paid recurrent quadratic calibrations

***

Write C(k)=k(k-1)/2 and retain

    q=2^10/3^8, r=2/3, z=2^38/3^27, rho=32/27,
    c0=-51/5, c1=(56/5)rho^5, c=2^11/3^7,
    epsilon_k=popcount(k) mod 2, E_k=sum_(i<=k) epsilon_i,
    h_k=r^E_k z^k(c0+c1 rho^k), f_k=q^C(k)h_k,
    H_j=sum_(k<j)f_k, S=sum f_k in Q_2, xi=-(35+cS)/27.

Q is a formal polynomial variable, distinct from q. The numerical dyadic-half base is q^4. With L_j=C(j)+Jj,

    R_t(lambda)=sum_j q^(tj) h_(J+t+j) lambda_j,
    mu_j=q^(-L_j)lambda_j, U=sum mu_j, V=sum mu_j H_(J+j),
    Lambda=SU-V=sum_(t>=n)q^C(J+t)R_t(lambda),
    27U xi+35U+cV=-c Lambda,

when the first n rows vanish. Every head and both original coordinates remain.

A source-exclusion contradiction is conditional on xi=M for one fixed positive ordinary
integer M (or xi=p/s for a fixed rational in the stronger conclusion).
It is not an unconditional construction of an impossible integer at every M.
A nonzero primitive pair with growing K-log2 height contradicts that same
fixed source price. Changing finite congruence lifts supplies no such argument.


## Pure source


For h_k=c0 z^k, take

    Phi_n(X,Q)=prod_(t=0..n-1)(X-Q^t)=sum_j P_j(Q)X^j.

Its Q-degree is C(n), coefficient supremum is at most 2^n, and P_n=1.
Using lambda_j=z^(-j)P_j(q), the kernel equation is c0 z^(J+t)Phi_n(q^t,q),
so the first n rows vanish. For t>=n,

    v2(Phi_n(q^t,q))=10C(n),
    v2(q^C(J+t)R_t)=10C(J+t)+38(J+t)+10C(n).

The first uncancelled tail term is uniquely smallest and therefore nonzero.
One may pad to the L11213 dimensions; its free-coordinate Newton minimum is
unique at n. This proves the useful supplier for this changed pure source.

A verbatim use of L11178 is **not** correct: after removing c1,
5 remains in denominators, v3(h_k) changes, and h_k is negative at the real
place. None is fatal. Clear an additional factor 5, use the conservative
ternary bound below, and bound absolute complete heads. This repairs
all three uses. For d=ceil(3n/2), D=ceil(21n^2/25), J=floor(9n/4), the complete price below, with 10C(n) in place of 20C(n), gives leading margin 1645/16-(6297/100)log2(3)>9781/3280. The coefficient cost is O(n). Thus the pure value, and its affine xi, are
irrational by the fully paid argument below. The precise original L11178
ternary image/index statements are not asserted for this changed source.


## Two exponential components


This is a recurrent calibration, not L11213's actual-source hypothesis.
Set E_k=0 but retain both c0 and c1. The correct integral polynomial is

    Phi_n(X,Q)=prod_(t=0..n-1)(X-Q^t)(27X-32Q^t)
             =sum_(j=0..2n)P_j(Q)X^j.

It has d=2n and Q-degree D=2C(n)=n(n-1). Its total coefficient l1 norm is
at most (2*59)^n=118^n, hence its coefficient supremum is at most 118^n.
The product with roots rho Q^t has rational coefficients. Clearing them
requires the factors 27 and 32, so a 2^(2n) integral bound does not follow.

### The pivot assertion is false

At n=1 the tuple is (32,-59,27), whose free coordinates 1 and 2 are both
odd. More generally the specialized roots have distinct valuations
0,5,10,15,...,10(n-1)+5. The coefficient at X^(2n-l) has valuation 5C(l):
the elementary-symmetric product on the l least roots is uniquely minimal.
For m in [n,2n], the Newton minima are exactly m=2n-1 and m=2n. The
odd-count test therefore fails for every n. A leading coefficient 1, or any
odd leading coefficient, does not make the pivot unique.

### Factoring the residual repairs nonvanishing

Use lambda_j=z^(-j)P_j(q) temporarily; clear its denominator before the
integer consumer. Exactly,

    R_t=z^(J+t)[c0 Phi_n(q^t,q)
               +c1 rho^(J+t) Phi_n(rho q^t,q)].

For t<n both evaluations vanish. For every t>=n, both product evaluations
have valuation

    sum_(s<n)[10s+(10s+5)]=20C(n)+5n.

Each evaluated argument has valuation greater than that of every root.
The ratio of the second weighted summand to the first has valuation
28+5(J+t)>0, so those two summands cannot cancel. Consequently

    v2(R_t)=38(J+t)+20C(n)+5n,
    v2(Lambda)=10C(J+n)+38(J+n)+20C(n)+5n.       (A)

The t=n term is uniquely smallest in the infinite tail; the later valuations
increase strictly. This is a proof of nonzero value, not a finite truncation
inference. Compared with the generic tied-pivot floor, it recovers
10C(n)+5n bits. Its quadratic part is exactly the missing price.

### All prices

Put T=2^(38d)*3^(8D), X_j=T z^(-j)P_j(q). These are integers. With
h=8log2(3), g=h-10 and coefficient supremum H,

    log2 ||q^(-L_j)X_j||_infinity
      <= log2 H+hD+gL_d+27d log2(3)-log2(1-q).  (B)

This follows directly from |P_j(q)|<=H/(1-q). There is no coefficient
refund assumption. For the pure, double and one-component period-two
sources, a conservative complete denominator is

    Delta=5*2^(10L_d)*3^B3,
    B3=8C(J)+23(J+d)+22,                       (C)

for J>=1. Indeed, multiplying a complete head term f_k, k<J+j, by
q^(-L_j) leaves ternary denominator exponent at most
8C(J)+22(J+j-1)+E_(J+j-1)+22 in the worst double-source convention;
E_k<=k+1. The factor 5 covers the single-component sources. Integer X_j
cannot worsen this bound. U needs only the binary part. Overestimating the
ternary denominator is safe, and its excess over hC(J) costs O(n) here.

Clear both (27U,35U+cV) by this entire Delta and divide their full integer
pair gcd G. Let H_pair=max(|a|,|b|). Complete real heads have a uniform
absolute bound, giving

    log2 H_pair <= log2 Delta+log2 ||mu||_infinity
                    +O(log(d+1))-log2 G.

For the double product, (A) and the additional T give exact

    K=10L_d+11+38d+10C(J+n)+38(J+n)+20C(n)+5n-v2(G).

Hence, discarding only the nonnegative odd-content refund log2 G-v2(G),

    K-log2 H_pair
      >=10C(J+n)+20C(n)-gL_d-h[D+C(J)]
           -log2 H-O(n+log(n+1)).             (D)

Every scalar, denominator and both source coordinates have been included.
Taking d=2n, D=n(n-1), J=floor(7n/4), and H<=118^n, the leading coefficient is

    1645/16-(257/4)log2(3) > 625/656 > 0,

where the strict rational inequality follows from 3^41<2^65. Thus the
complete primitive margin grows quadratically.

If xi=p/s in lowest terms, s is odd since xi is dyadically integral. The
integer ap+bs is nonzero by (A), and

    2^K <= |ap+bs| <= (|p|+s) H_pair.

This contradicts (D) at the same fixed p,s. In particular this changed
source is not one positive ordinary integer. This proves its irrationality
at author standing. It does **not** prove the fixed-window L11213 variant
for d=ceil(3n/2), D=ceil(21n^2/25), even without tape, and does not imply
irrationality of the actual Thue source.

Post-mortem: the generic Newton-floor price loses an entire quadratic term
on this relation. Keep exact residual factorization, not a supposed unique
pivot, when pricing recurrent calibrations. A negative generic bound would
not have refuted their full individual-price construction.


## Period-two source


For the one-component tape epsilon_k=k mod 2,
E_k=floor((k+1)/2), and E_(k+2l)=E_k+l. Take

    Psi_n(X,Q)=prod_(t<n)(3X^2-2Q^(2t)).

Only even columns occur; d=2n, D=n(n-1), coefficient norm <=5^n. Its
residual for t>=n is exactly

    R_t=c0 z^(J+t) r^E_(J+t) 2^n prod_(s<n)(q^(2t)-q^(2s)),

while t<n vanishes. Its exact tail valuation is

    10C(J+n)+38(J+n)+E_(J+n)+n+20C(n).

The same complete denominator (C), the individual gcd and (B) give the
same positive leading margin as (D). The one-component periodic source is
therefore irrational too. Some of its relations also have even Newton
minimum count. The expectation that a fixed narrow-window LLL
experiment must behave like the pure source was not a proved theorem.
This explicit wider-window control is the rigorous comparison.
