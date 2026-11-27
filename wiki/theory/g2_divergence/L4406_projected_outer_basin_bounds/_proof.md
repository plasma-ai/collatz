---
name: theory/g2_divergence/L4406_projected_outer_basin_bounds/_proof
title: Simple cycle zeros bound the spatial projection error
desc: A uniform spatial L1 estimate for the time outer factor gives a square-integrable logarithmic time majorant, including the preperiod and terminal terms.
tags: []
sources: []
created: 2026-10-26T20:30:00Z
updated: 2026-10-26T20:30:00Z
---

# Simple cycle zeros bound the spatial projection error

All circle measures are normalized. We prove
[[theory/g2_divergence/L4406_projected_outer_basin_bounds/_index|the
complete-basin projection bound]]. For each finite N the logarithmic
weight is smooth on the two-torus. Its time outer factor is analytic
in s and has boundary values satisfying

$$
|b_N|^2=(1+|F_N|^2)^{-1},\qquad
|b_N|\leq1,\qquad |b_NF_N|\leq1.
\tag{1}
$$

The first identity follows by taking the real part of the defining
Poisson integral. The two inequalities hold on the time boundary and
then in its disk by the maximum principle. Spatial projection commutes
with time coefficients. Thus h_N and P_+(b_NF_N) belong to bidisk H2;
multiplication by the finite polynomial F_N is legitimate there.

## The same source and all terminal terms

Let K be a time at which the orbit has entered the 1,2 cycle. For
N>=K, write N-K=2M+epsilon, where epsilon is zero or one. Then

$$
F_N=A_N+s^K Q(s,u)D_M(s^2),\qquad
D_M(z)=\sum_{j=0}^{M-1}z^j,\quad D_0=0.
\tag{2}
$$

Here Q=u+s u^2 or Q=u^2+s u, according to the entry state.
A_N contains the fixed preperiod and, when epsilon=1, the last
cycle monomial. Consequently |A_N|<=H=K+1 on the torus, and all
spatial exponents of F_N are at most the maximum height X of this
same complete orbit. Constants below may depend on H and X.

On the time circle, away from the roots of 1-s^2,

$$
|D_M(s^2)|\leq\frac{2}{|1-s^2|},\qquad
|F_N|\leq H+\frac4{|1-s^2|}.
$$

The time integral of log(1+(H+4/|1-s^2|)^2) is finite: each of
the two exceptional points is a logarithmic singularity. This is an
N,u-independent upper bound for
m_N(u)=integral_(T_s)log(1+|F_N|^2). Since
b_N(0,u)=exp(-m_N(u)/2), it proves inf_N c_N>0 for these prefixes.
The finitely many N<K are absorbed in the constant.

## Spatial integration before estimating the projection

Fix a time boundary value s and put R=|D_M(s^2)|. The two possible
cycle polynomials satisfy respectively

$$
|Q(s,u)|=|1+su|\quad\hbox{or}\quad |u+s|.
$$

Each has one simple spatial zero on the unit circle. We claim

$$
I_N(s):=\int_{\mathbb T_u}|b_N(s,u)|\,du
\leq C_H\frac{\log(2+R)}{1+R}.
\tag{3}
$$

For R>=2(H+1), the set |Q|<=2(H+1)/R has measure O_H(1/R).
On its complement, (2) gives |F_N|>=R|Q|-H>=R|Q|/2. By (1),
|b_N|<=2/(R|Q|) there. The integral of 1/|Q| outside the displayed
small interval is O_H(log(2+R)). The small interval contributes at
most its length. For bounded R, use I_N<=1 and enlarge C_H. This
proves (3), allowing arbitrary cancellation by A_N.

Write P_-b_N=sum_(k>=1) beta_k(s)u^(-k), and
F_N=sum_(m<=X)F_(N,m)(s)u^m. Coefficientwise projection gives

$$
C_N=\sum_{m\leq X}F_{N,m}(s)
                 \sum_{k=1}^{m}\beta_k(s)u^{m-k}.
\tag{4}
$$

For almost every time boundary value, |beta_k(s)|<=I_N(s), while
sum_m|F_(N,m)(s)|<=H+2R by (2). Hence

$$
|C_N(s,u)|\leq I_N(s)\sum_{m\leq X}m|F_{N,m}(s)|
             \leq C_{H,X}\log(2+R).
\tag{5}
$$

The square of log(2+2/|1-s^2|) is time integrable. Equations (5)
and (2) therefore bound ||C_N||_2 uniformly in N. Again only finitely
many earlier prefixes remain, and each has finite norm.

## The signed control

For the signed cycle beginning at 5, take
Q=u^5+s u^7+s^2u^10 and the denominator 1-s^3. The preperiod and
at most two terminal monomials still have a fixed uniform bound.
To repeat (3), it suffices to prove

$$
\sup_{|s|=1}\operatorname{meas}\{u\in\mathbb T:|Q(s,u)|\leq\epsilon\}
\leq C\epsilon\qquad(0<\epsilon\leq1).
\tag{6}
$$

Factor u^5 from Q. At any zero of 1+s u^2+s^2u^5, its derivative
in the spatial angle has modulus
|2s u^2+5s^2u^5|>=3. Cover the compact zero set in the two-torus
by finitely many product patches on each of which a fixed real
component of that derivative has absolute value bounded away from
zero. In each spatial interval that component is strictly monotone,
so its preimage of an interval of length 2epsilon has length
O(epsilon), uniformly in the time parameter in the patch. Outside
the patches, |Q| has a positive minimum. Summing proves (6).

Dyadic subdivision of |Q|>=2(H+1)/R now bounds its reciprocal
integral by O(log(2+R)), so (3)-(5) apply with new constants.
The finitely many logarithmic singularities of 1-s^3 are still
square integrable. This proves the signed assertion.

## Scope

The proof uses a finite spatial support for the entire same-source
orbit and simple spatial zeros of its cycle polynomial. It does not
establish these properties for a source of unknown boundedness.
Replacing X by a growing prefix maximum would lose uniformity.
No infinite quinary behavior or ternary-specific coercive estimate
is inferred from this control theorem.
