---
name: theory/g2_divergence/L4271_shallow_pd_boundary_escape/_proof
title: Proof of shallow pd boundary escape
desc: Complete orbit formulas, exact depth bounds, and the noncommuting boundary trace.
tags: []
sources: []
created: 2026-10-26T07:10:52Z
updated: 2026-10-26T07:10:52Z
---

# Proof of shallow pd boundary escape

***

Let n_j=(4^j-1)/3. It is a positive odd integer, and

$$
T(n_j)=2^{2j-1},\qquad
T^t(n_j)=2^{2j-t}\quad(1\leq t\leq2j).
$$

After time 2j the orbit alternates 1,2. The initial depth is one because
n_j+1=2(2^{2j-1}+1)/3. Every subsequent depth is zero at an even power
of two and one at 1. Thus all depths are at most one and the initial
depth is one. In particular
3*v2(T^t(n_j)+1)-2t<=3 for every t, with equality at zero:
the initial point is pd.

The exact orbit function is

$$
F_j(s,u)=u^{n_j}
+\sum_{t=1}^{2j-1}s^t u^{2^{2j-t}}
+s^{2j}\frac{u+s u^2}{1-s^2}.
\tag{1}
$$

Fix |s|<=sigma<1 and |u|<=r<1. For j>=2 every value at times
0<=t<j is at least 2^j. The remaining time tail is bounded geometrically,
so

$$
|F_j(s,u)|\leq\frac{r^{2^j}+\sigma^j}{1-\sigma}\longrightarrow0.
\tag{2}
$$

The odd-time indicator series is exactly

$$
P_j(s)=1+\frac{s^{2j}}{1-s^2}.
$$

Since (-1)^x=1-2*(x mod 2), its parity trace is

$$
F_j(s,-1)=\frac1{1-s}-2-\frac{2s^{2j}}{1-s^2}.
\tag{3}
$$

The limit is not the zero function; at s=1/3 it equals -1/2. Equations
(2)-(3) prove the claim.

This family has changing initial integers. For a hypothetical divergent
orbit of one fixed n the same interior collapse occurs for its tail
functions F_{T^k(n)}: for each fixed t, T^{k+t}(n)->infinity, and a
geometric time-tail estimate proves compact convergence to zero.
Their boundary traces have constant coefficients (-1)^{T^k(n)} of
absolute value one. This conditional observation identifies the same
loss of information when one replaces a fixed forcing monomial u^n by
tail forcings; it is not a construction of a divergent orbit.

The example does not disprove a uniform time-arc estimate. For instance,
away from the two roots 1 and -1, (1) has a uniformly bounded trace for
u=-r, even as j and r vary: the coefficients r^(2^(2j-t)) in the
finite even portion are increasing and bounded by one, so summation
by parts bounds that portion by 2/|1-s|; the cycle denominator is
1-s^2. What fails is a proposed passage from compact convergence in u
to the parity boundary u=-1.
