---
name: theory/g1_tower/L3734_source_dilation_balance/controls
title: Exact finite controls for source dilation comparisons
desc: Joint fourth moments, opposite heat orders, normalization losses and complete depth-return products delimit what the dilation identity can supply.
tags: []
sources: []
created: 2026-10-28T02:16:32Z
updated: 2026-10-28T02:16:32Z
---

# Exact finite controls for source dilation comparisons

These controls qualify uses of the owning balance; none is an infinite
positive H1 source or a refutation of a source-dependent constant C(n).
Their exact arithmetic is retained in [evidence](evidence/_index.md).

## Joint laws survive the equal marginals

At the ternary source n=2^D-1, the N=D odd prefix is
x_j=3^j 2^(D-j)-1. At any fixed positive lag p, its increments are
distinct, and 2(x_(i+p)-x_i)=3(x_(j+p)-x_j) holds exactly when i=j+1.
Counting the positive-lag pairs and their conjugates gives

    integral |F_D|^4=2D^2-D,
    integral |F_D(s,u^2)|^2 |F_D(s,u^3)|^2
                       =D^2+(D-1)(D-2), ||R_D||^2=2.    (1)

The independent-marginal mixed fourth moment would be D^2. A common
spatial covering preserves the joint law; independently undilating two
components need not preserve it. Also Cauchy-Schwarz gives
Pr(|F_D|^2>=D/2)>=1/8, hence M_D>=log(1+D/2)/8. A small defect
alone cannot give a seed-uniform mass bound. The sources in (1) vary
with D; no inference against C(n) is made.

For coupling q near zero define P_N(q) by inserting the endpoint B in
2q Re integral B integral_0^1 conjugate(Z)/(1+q|Z|^2) dtheta.
Exact coefficient convolution gives P_5(q)=12q^4+O(q^5) at n=7,
and P_5(q)=-(6/5)q^3+O(q^4) at n=6. These statements concern small
coupling, not signs at q=1. The checker expands both in the Bernstein
basis (G,H) and in powers of (H,R), integrating each power of theta
exactly; every corresponding full R coefficient is zero.

## Scalar division pays an additional obligation

At source 3,N=2, F=u^3+s u^5 and R=u^6-s^2 u^16. The normalized
quotient u^(-3)R/F=(1-s^2u^10)/(1+s u^2) has a noncancelled
boundary pole at s=-u^(-2) for almost every u. It is not time-Hardy.

Let A instead be the outer factor of 1+|F_N|^2. Then
h_R=u^(-2n)R/A is time-Hardy, but its complete energy and normalization
are respectively 2+2e_N and integral log|h_R(0,u)|=-M_N/2.
Restoring zero logarithmic mean multiplies the energy by exp(M_N).
This computes the missing cost; it does not exclude a different correction.

## Actual one-step heat order has both signs

For n=6,N=5 the states through the shifted cut are 6,3,5,8,4,2,
and the fourth moments before and after the shift are 49 and 45.
For n=7,N=10 the states are 7,11,17,26,13,20,10,5,8,4,2,
and the fourth moments are 190 and 198. All these states are distinct.
Both second moments equal N. Taylor's theorem for exp(-tX), using
0<=X<=N^2, gives

    heat_after(t)-heat_before(t)
       =(t^2/2)(fourth_after-fourth_before)+epsilon,
    |epsilon|<=t^3 N^6/3.

At t=1/1000000 the exact remainder bounds preserve the opposite signs.
Thus a universal all-heat inequality in either direction is false on
these actual prefixes. A cumulative signed comparison can still allow
both local losses.

## The complete depth control is different from the original graph

Put Psi_N=sum s^t u^(v2(x_t+1)) and q=(1-s)(1-s/u), with q_0=1.
For a depth word D,D-1,...,1 followed by E zeros,

    q Psi_(D+E)=(1-s)u^D+s^(D+1)(1-u^(-1))
                             -s^(D+E)(1-s/u).           (2)

For E>=2 the product has squared norm six, so its complete energy is
ten. At the isolated odd cut it is eight. Adding the next odd row of
any positive depth gives complete energy fourteen; E=1 can only merge
rows and lower these bounds. These statements follow by expanding (2)
and counting the distinct signed coefficients, including the terminal
rows. Actual sources 2^D-1 with D=8,16,32,60,128,256 realize the
values 8,10,14 at the three indicated cuts.

The Laurent spatial factor is allowed by the parameter-Hardy
normalization. This bounded depth mass is not a bound for the original
graph, nor a bound across arbitrary many returns. It rules out a claim
that every such depth prefix must have Gaussian-sized logarithmic mass.
