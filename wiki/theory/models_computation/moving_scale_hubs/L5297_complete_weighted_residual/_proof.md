---
name: theory/models_computation/moving_scale_hubs/L5297_complete_weighted_residual/_proof
title: "Complete dyadic occupation and residual transport"
desc: "A superharmonic clipped reciprocal function controls every visit, while exact signed exit grouping retains the unpaid arithmetic."
created: 2026-10-27T14:00:00Z
updated: 2026-10-27T14:10:11Z
---

# Complete dyadic occupation and residual transport

***

Write \(T_c(n)=n/2\) for even \(n\), and \((3n+c)/2\) for odd
\(n\), where \(c\in\{-1,1\}\). Set

\[
a(x)=\lfloor x/2\rfloor,\qquad b(x)=\lfloor(3x+1)/2\rfloor,
\qquad g(x)=x(x+1).
\]

The same \(b\) is used for both signs. The auxiliary kernel has probabilities
\(g(a)/g(x)\) and \(g(b)/(3g(x))\), which sum to one. It is stopped
at 1 or at least \(H\). This chain normalizes an exact integer counting
identity; it is not a stochastic model for an individual Collatz orbit.

## Every visit is paid

The reciprocal identity of L5977 is

\[
P[(x+1)^{-1}]-(x+1)^{-1}
=-\frac{\mathbf1_{x\ {
m odd}}}{3g(x)}.
\]

For an integer \(Y\ge2\), define
\(\psi_Y(x)=\min(1,5Y/[4(x+1)])\). The increasing concave cap
preserves superharmonicity. On \(Y\le x<2Y\) its defect is at least
\(1/24\). Indeed, if \(x+1\le5Y/4\), its current value is 1,
its up value is at most \(5/6\), and its up probability is at least
\(2/3\); the defect is at least \(1/9\). Otherwise compare with
the uncapped reciprocal multiple. At the down state \(a+1\le Y\),
so capping removes at least \(1/4\). The down probability is at least
\(1/6\) for every \(x\ge2\), proving the stated defect. The uncapped
defect and any additional cap loss are nonnegative.

Telescope up to the stopping time or a finite time, whichever comes first.
The terminal value is nonnegative. Monotone convergence gives

\[
\mathbb E_x\#\{t<\tau_H:Y\le X_t<2Y\}
\le24\psi_Y(x)\le30\min\left(1,\frac{Y}{x+1}\right).       \tag{1}
\]

There is no truncation of auxiliary time, and the estimate is uniform in
\(H\). Values of the barrier at absorbing states are retained until stopping.

## Complete signed residual

For \(H\ge4\), let \(f_H(n)=\mathbf1_{\sup_tT_c^t(n)\ge H}\),
\(F_H(x)=\sum_{n\le x}f_H(n)\), \(h_H=F_H/g\), and
\(r_H=h_H-Ph_H\). For \(x<H\), the integer coefficients of
\(3g(x)r_H(x)\) are \(-1\) on \([1,a]\), \(+2\) on
\((a,x]\), and \(-1\) on \((x,b]\).

Follow each source until its first value at least \(H\) or an internal
repeat. A source already at least \(H\) is its own exit. An internal
repeat certifies a cycle below \(H\). The finite graph therefore gives
a complete classification without assuming boundedness of an unboxed orbit.
Let \(D_z(x,H)\) be the summed coefficients, divided by 3, at exit
\(z\). Every such exit has flag 1, so

\[
g(x)r_H(x)=\sum_zD_z(x,H),\qquad
(r_H(x))_+\le\frac{C(x,H)}{g(x)},\qquad
C(x,H)=\sum_z(D_z(x,H))_+ .                                  \tag{2}
\]

Each original source contributes once. Taking the positive part after the
sum over all exits gives the sharper actual reward; doing so at a smaller
ceiling \(K<H\) would require information about the different remaining
flags. The raw positive mass is at most \((x+1)/3\), whence
\(C(x,H)/g(x)\le1/(3x)\).

For dyadic \(Y\ge2\) define \(B_Y(H)\) as on the claim card, with
an empty maximum zero. Summing (1) over shells and using (2) gives

\[
U_+(R-1,H)\le30\sum_{2\le Y<H\atop Y\ {
m dyadic}}
\min(1,Y/R)B_Y(H)=\frac{30}{R}W(R,H).                        \tag{3}
\]

All shell rewards and all times are included. The same inequality holds
with \(B_Y\) replaced by the maximum of the actual \((r_H)_+\).
Under an unbounded orbit, L5977 bounds the left side below by
\(\eta(1/(R-1)-1/H)\), for large \(H\). Thus a cofinal
\(W(R,H(R))\to0\), \(H(R)\ge2R\), contradicts that orbit.

## Zero ceilings and rates

Suppose \(C(x,H)=0\) for every \(2\le x<L\). Only shells with
\(Y>L/2\) can contribute. From (1), even discarding its small-start
factor, and the raw bound,

\[
U_+(u,H)\le10\sum_{Y>L/2\atop Y\ {
m dyadic}}Y^{-1}
\le\frac{40}{L} .                                          \tag{4}
\]

More directly, (3)'s defining sum gives \(W(R,H)\le4R/(3L)\).
Let every state have some finite zero ceiling \(K_x>b(x)\). If
\(K_x=o(x^3)\), then at \(H=R^3\) one may choose \(L/R\to\infty\)
with \(K_x\le H\) for all \(2\le x<L\): for every fixed multiplier
\(J\), the little-o condition eventually controls all \(x<JR\),
and the finitely many smaller exceptions have finite ceilings. A diagonal
choice of \(J\to\infty\) proves the assertion. Therefore (3) applies.
An eventual bound \(K_x\le C(x+1)^\alpha\), \(1\le\alpha<3\),
together with finite ceilings at every state, gives the log-free estimate
\(U_+(R-1,R^3)=O(R^{-3/\alpha})\). These are conditional statements.

If the heights may be chosen freely, existence of a height function satisfying
the criterion in (3) is also necessary for boundedness. Indeed, boundedness
gives a finite zero ceiling at every state by L5286. For each dyadic \(R\)
choose \(L=R^2\) and any integer
\(H(R)\ge\max(2R,\max_{2\le x<L}K_x)\). Then
\(W(R,H(R))\le4/(3R)\to0\). No upper rate on \(H(R)\) is
supplied. Thus the free-height existence criterion is equivalent to the
target, whereas no converse for the prescribed choice \(H(R)=R^3\)
is asserted. Neither version is claimed to be a strictly weaker keystone.

## A nonquantitative norm

For \(0<s<1\), put \(V_s(H)=\sum_Y Y^sB_Y(H)\). On a fixed
finite shell, \(C(x,H)\) is eventually nonincreasing by L5286.
The summable majorant \(Y^{s-1}/3\) gives a finite limit of \(V_s\).
That limit is zero precisely when every fixed-state \(C(x,H)\) tends
to zero. Its values are multiples of \(1/3\), so this is equivalent
to a finite zero certificate at every state, hence to boundedness by L5286.
Moreover

\[
R U_+(R-1,H)\le30R^{1-s}V_s(H),                             \tag{5}
\]

because \(\min(1,Y/R)\le(Y/R)^s\). A rate-free limit zero permits
choosing dyadic \(R\to\infty\) sufficiently slowly with \(H\ge2R\).
It supplies no polynomial orbit-maximum rate. Proving this norm limit or
the weighted estimate in (3) is still the arithmetic gap.

## Controls and standing

Both ternary signs have the same kernel; bounded minus cycles are allowed.
For \(5x+1\) the corresponding normalization is not stochastic: at
\(x=100\), \([g(50)+g(250)/5]/g(100)=151/101>1\).
Thus this occupation proof has no unchanged quinary counterpart. Generic
signed merging also occurs for that control and does not supply the missing
ternary arithmetic estimate. All proofs here have author standing only.
