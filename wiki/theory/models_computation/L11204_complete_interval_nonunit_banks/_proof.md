---
name: theory/models_computation/L11204_complete_interval_nonunit_banks/_proof
title: "Proof: Complete interval banks and a uniform product consumer"
desc: "Exact endpoint content yields a fixed-prime nondegenerate bank and a conditional quadratic dimension-loss threshold."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof: Complete interval banks and a uniform product consumer

***

Use the source of L11178 and the quantities in the statement. For this
Thue tape E_(2a)=a+epsilon_a and E_(2a+1)=a+1, so E_k=k/2+O(1).
The undivided N_k is positive, odd, prime to 3 and divisible by 5.
The exact deposit is f_k=2^A_k*N_k/(5*3^B_k). Under xi=M,

```text
X_K=5*27*3^(B_K+7)(M-xi)
    -sum_(k>=K)2^(A_k+11)3^(B_K-B_k)N_k,
v2(X_K)=A_K+11,
e_K=8K+22+epsilon_K.
```

The infinite expression is a dyadic identity. Positivity of X_K follows
separately from its finite real definition and M>=1; it does not identify
the real and dyadic sums.

## Primitive content and real height

Let

```text
u_k^+=7*2^(A_k+5k+39)3^(B_K-B_k),
u_k^-=-51*2^(A_k+11)3^(B_K-B_k+3k+15).
```

The finite definition gives the complete interval identity

```text
3^(B_K-B_J)X_J+sum_(J<=k<K)(u_k^++u_k^-)-X_K=0.
```

The internal dyadic valuations strictly interleave:
A_k+11<A_k+5k+39<A_(k+1)+11. The start endpoint has valuation
A_J+11 and the last has valuation A_K+11. A nonempty subsum avoiding
the start endpoint has a unique least valuation and cannot vanish.
A proper vanishing subsum containing the start endpoint would have a
nonempty vanishing complement avoiding it. Thus the sum is nondegenerate.

At 3 the minimum e_K occurs at the last internal positive term and
at X_K; the latter valuation follows from the unique least ternary
valuation among its head terms. The start endpoint has valuation
B_K-B_(J-1)>e_K. The binary minimum is A_J+11. The positive 7-term
and negative 51-term at k=J have no common prime away from 2,3.
Consequently the entire gcd is 2^(A_J+11)3^e_K. The full prefix
bank, including its original term and -X_K, similarly has gcd
2^11*3^e_K.

Every paired deposit is positive. After division by 3^B_K the successive
positive-term ratio is (2^43/3^30)q^k r^epsilon_(k+1)<1; the negative
magnitude ratio is (2^38/3^27)q^k r^epsilon_(k+1)<1. The original
term exceeds the first positive term for M>=1 since
310*3^22>7*2^39. Thus X_K dominates every internal coordinate, and
it also exceeds 3^(B_K-B_J)X_J. It is the maximum absolute coordinate.
Dividing by the whole gcd proves H=H_K/2^A_J.

Fix S={2,3,7,17}. Every internal coordinate is an S-unit. Multiplying
or dividing by a 2,3-unit does not change a coordinate's non-S part.
The exact valuations of X_j give

```text
non-S(X_j) <= H_j/2^A_j,
P <= (H_J/2^A_J)(H_K/2^A_K),
P/H <= H_J/2^A_K.
```

Neither endpoint is declared an S-unit. The prime set is independent
of M because both complete endpoint non-S parts remain in P.

## The uniform input and its complete consumer

Since all head deposits are positive and their real sum converges,
X_j/3^B_j is bounded above and below by positive constants depending
on the one fixed M. Hence

```text
log2 H_j=log2(3)*B_(j-1)+O_M(1).
```

For J=floor(theta K), fixed 0<theta<1, write alpha=4log2(3). Then

```text
log2 H=(alpha-5theta^2)K^2+O_M(K),
log2 P <= (alpha-5)(1+theta^2)K^2+O_M(K),
m=2(1-theta)K+O(1).
```

If the proposed lower bound holds at all sufficiently large m on this
interval class, subtraction gives a contradiction whenever

```text
5-alpha*epsilon-(alpha-5epsilon)*theta^2-4C(1-theta)^2>0.
```

The strict quadratic margin pays the full O_M(K) error. It is not a
bound uniform over changing originals. The threshold is maximized at

```text
theta=(5-alpha*epsilon)/(alpha-5epsilon),
Ccrit=(5-alpha*epsilon)(alpha-5epsilon)
      /[4(alpha-5)(1+epsilon)].
```

This theta lies between zero and one for the stated range of epsilon.
As epsilon decreases to zero, Ccrit tends to
5log2(3)/(4log2(3)-5), approximately 5.9147012625. This optimizes the
displayed endpoint upper-bound calculation only.

For J=3r,K=4r the condition reduces to

```text
C+epsilon*(16log2(3)-45/4)<20-9log2(3).
```

At C=5,epsilon=1/100 the margin is greater than 5939/10000, using
the exact inequality 3^200<2^317. The conditional conclusion follows.

The original must be a positive ordinary integer for positivity, complete
integer banks and nondegenerate integer arithmetic. Finite positive
residue lifts only test finite formulas. The fixed-1895 profile control
does not have these internal fixed-S exponential terms. The signed and
quinary native cycles have no proved representation by this complete
quadratic source, so the premise cannot be transferred to them.
