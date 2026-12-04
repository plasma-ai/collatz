---
name: theory/models_computation/L9654_odd_triple_shadow_counterexample/_proof
desc: "Exact argument, source conventions, coefficient costs and limits."
tags: []
sources: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9654_odd_triple_shadow_counterexample/_proof

***

Write sigma(y)=|y|_infinity |y|_2 |y|_3. PS_3 has the coefficient
convention stated in the claim. Every source
numerator is retained over the original D; sigma is only defined on
nonzero images. The pair-index convention for q_j is used throughout.

## Complete source and original conductor

Let n>=2 and t>=1, and set

    w = (1,2) repeated n times, with its last 2 replaced by 2+t,
    K=2n, A=3n+t, D=8^n 2^t-9^n,
    lambda=9/8,
    Z=5*2^(3n-2)*(2^t-1)/D
     =5(2^t-1)/(4(2^t-lambda^n)).

For D>0 the entire list is

    q_j       = lambda^j Z-1,
    x_(2j)    = 4 lambda^j Z-5,
    x_(2j+1)  = 6 lambda^j Z-7,             0<=j<n.             (P1)

There are exactly n maximal blocks, all of length two, so this includes
every required block quotient. The usual edges have exponents 1,2; the
last edge has exponent 2+t. Substitution verifies every edge, including
the closing one. In particular rho_0=5(9^n-8^n), and

    D q_j=5*2^(3(n-j)-2)*9^j*(2^t-1)-D.

These and all rotation numerators are odd. D is odd and prime to three.
The unique largest exponent makes w primitive. Its thinness is exactly
t<n/2. Large Z makes every rotation >5 and every q_j>1. The fixed offsets
5,7,1 come from the native (1,2) control, but (P1) is a complete positive
3x+1 rational source with its own positive D, not a control source used
under the wrong map.

For an allowed PS_3 coefficient vector, write its image as

    y=ZS-B,
    S=sum d_i lambda^(j_i),
    B=sum c_i b_i,

where each coordinate type has (a_i,b_i)=(1,1),(4,5),(6,7), and d_i=c_i a_i.
There are at most three terms, c_i is in {+-1,+-2}, and sum c_i is odd.
Consequently B is odd, 0<|B|<=35, and v_3(B)<=3. The possible nonzero d_i
are in {+-1,+-2,+-4,+-6,+-8,+-12}.

If 54 divides t, then v_3(Z)>=4, whereas S has nonnegative 3-adic valuation.
It follows that

    v_3(y)=v_3(B)<=3.                                      (P2)

This is exact, including S=0. Odd source numerators also give v_2(y)=0.
Thus sigma(y)=|y|/3^v_3(B). The odd parity excludes zero, but here it also
prevents cancellation of the fixed offsets. This bounds the available
3-adic saving independently of the length of the word.

## Finite real separation, with a complete coverage proof

The following finite calculation covers all exponents j_i, however large.
Normalize by the smallest exponent, so a three-term S is a power of lambda
times

    d_1+d_2 lambda^h+d_3 lambda^(h+r),       h,r>=0.

Put R=27. The exact checks are

    lambda^R>24,  lambda^(R+1)-24>1,
    mu=min{|a lambda^r+b|:0<=r<=R, a,b in the displayed d-alphabet,
                              a lambda^r+b != 0}
      =7153/262144,
    mu lambda^58>24.

If r>27, the largest term dominates the other two and |S|>1 after
normalization. Otherwise combine the two largest terms into
C=d_2+d_3 lambda^r. If C=0, the remaining term has magnitude at least one.
If C!=0 and h>58, then |lambda^h C+d_1|>12. Thus the only nonzero S with
small magnitude occur among 0<=r<=27, 0<=h<=58. One- and two-term cases are
covered by the same alphabet and the r<=27 table, or the same domination
bound. Multiplication back by lambda^min(j_i)>=1 only increases magnitude.

The exact coefficient calculation retains c_i and b_i as well as d_i.
For every odd-sum case in these finite tables with S!=0, it verifies

    (|B|+3^v_3(B))/|S| <= T,
    T=549755813888/6139997 < 89537.                         (P3)

There are 1,429,350 retained odd coefficient cases, including 34 cases
S=0. Repeated coordinate types at the same exponent are allowed in the
table, so it overcovers, rather than omits, actual distinct-coordinate
vectors. The maximum is attained by

    -2 x_1 -2 q_10 +x_26,
    S=-12-2 lambda^10+4 lambda^13
     =-18419991/137438953472,   B=-11.

Here q_10 denotes the quotient of the pair indexed 10 in (P1), whose start index is
20 in the start-index convention. The table's labels use pair index j.

Outside the finite table |S|>=1 and |B|+3^v_3(B)<=62<T, so (P3) still holds.
Therefore, if Z>T, every allowed vector with S!=0 has sigma(y)>1. If S=0,
y=-B is a nonzero odd integer and sigma(y)>=1. This is the full PS_3
family, not merely adjacent or short-window vectors.

## An explicit thin primitive nonintegral counterexample

Take

    n=2,119,641,  t=360,180=54*6670,
    K=4,239,282,  A=6,719,103,
    D=2^6719103-3^4239282.

Let eta=t log 2-n log(9/8) and delta=D/2^A=1-exp(-eta). Certified rational
logarithm intervals give

    1/100000 < eta < 1/80000.

The intervals use the positive expansion

    log((1+z)/(1-z))=2 sum_(j>=0) z^(2j+1)/(2j+1),

with z=1/3, 70 terms for log 2, and z=1/17, 30 terms for log(9/8). The tail
is less than 2 z^(2m+1)/((2m+1)(1-z^2)); every comparison is rational.
Since delta<eta and t>=5,

    Z=5(1-2^-t)/(4 delta)>6/(5 eta)>96000>T.

Also delta>eta/2>1/200000, so D>5(2^t-1). As D is odd, q_0 could be integral
only if D divided 5(2^t-1), which this strict size inequality forbids. Thus
the source is demonstrably nonintegral; no hypothetical integer cycle is
being assumed as the counterexample. The inequality t<n/2 verifies
thinness, and the unique exceptional exponent verifies primitivity.

Equations (P1)--(P3) show that **every PS_3 vector has sigma>=1**. The value
one is actually attained: for 0<=j<n-1,

    2 x_(2j+2)-2 x_(2j)-q_j=1.                            (P4)

Its coefficient sum is -1, its mass is five and its height is two. Hence
the exact minimum over PS_3 is one. Universal PS_3 on thin primitive
positive words is **false**, even with all rotations >5. This does not
refute L526; the displayed source is rational and nonintegral.

The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|shared exact evidence]] checks the finite table,
the rational logarithm intervals, source calibrations and literal costs.
It is author evidence, not independent verification of the reduction.

## Repair: the same source has an explicit pair supplier

The counterexample lies outside the class on which PS fails. Indeed,

    q_1-q_0=Z/8
      = 2^(3n-5)*3^4*s/D,
    s=5(2^t-1)/81,
    0<s<D.                                                (P5)

For these parameters v_3(2^t-1)=4, verified modulo 3^5. Thus sigma(q_1-q_0)
=s/D<1. The pair is strictly nonzero by (P1), and has even coefficient sum.
Its large 2-adic valuation is precisely what the odd coefficient restriction
removed. Replacing PS_3 by the alternative PS OR PS_3 repairs
this example. It does not establish that alternative universally.

The pair also gives a literal even residual with explicit costs.
Let c=e_(q_1)-e_(q_0), M=2^(3n-5)*3^4, u=-3e_(x_0)+2e_(x_1), so u.a=1.
Take a centered inverse m of M modulo D, and k=(mM-1)/D. Then

    v=(1+ks)u-mc,
    v.a=1-s/D in (0,1),
    sum(v) even,
    support(v)<=4,
    ||v||_1=5|1+ks|+2|m|,
    ||v||_infinity<=3|1+ks|+|m|,
    |m|<D/2, |k|<=M/2+1/D.                               (P6)

Parity follows because M is even and D,s are odd, hence k is odd. This
specifies an actual finite integer vector for the compressed source, by
the ordinary extended Euclidean algorithm. It needs no noncollision
assumption. The same formula was executed exactly for n=317,t=54: support
four, mass of 997 bits, and numerator exactly D-s. Its size is a cost of
the repair; it is not an ordinary-source supplier.
