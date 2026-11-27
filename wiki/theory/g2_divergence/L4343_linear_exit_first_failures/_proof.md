---
name: theory/g2_divergence/L4343_linear_exit_first_failures/_proof
title: Genuine delayed linear exit banks and exact first failures — proof
desc: |
  Exact argument, full coefficient accounting and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:58:14Z
---

# Genuine delayed linear exit banks and exact first failures — proof

***

## Complete rows of a linear exit root

Use \(P_t=(a_t,E_t)\), \(P_t(z)=2^tz_t\). At an exit T from a nonempty
expanding run (so \(z_{T-1}\) is even and \(z_T\) is odd), put
\(y=z_T\), \(a=a_T\), \(b=E_T-2^T\), and

\[
 n=az+b=2^T(y-1)=2^uq,\qquad k=u-T\ge1,\qquad q\text{ odd}.
\]

Under divergence y>1. Define \(K_{T,j}=(1+y)P_{T+j}-yP_{T+j+1}\).
At j=0 this equals \(a(1,-z)\); its raw original price is 2y+1.
For \(j<k\), the complete row is

\[
 K_{T,j}=(a,-az-(2^j-1)n).
\]

At j=k subtract \(y(2a,2b+2^u)\) from that formal continuation.
All leading coordinates are odd, since the first raw coefficient is even
and the second odd.

For the sign and quinary controls, replace E by p and C by
\((z+\beta)/2\), \(\beta=\pm1\). Put \(b=E_T-\beta2^T\),
\(n=az+b=2^T(y-\beta)=2^uq\), and use
\(K=(1+\beta y)P_T-\beta yP_{T+1}\). The branch correction becomes

\[
 \beta y\big((p-1)a,(p-1)b+\beta(p-2)2^u\big).
\]

## Two exits and tied first branches

For two exits in increasing time, \(u_1>u_0\), and take
\(w=(n_1/g,-n_0/g)\), \(g=\gcd(n_0,n_1)\). The genuine multiplier
\(\sum w_i a_i\) is odd. The mixed row equals that multiplier times
\((1,-z)\) until \(k=\min(k_0,k_1)\). If the minimum is unique, the
first correction is nonzero of exact evaluated valuation u_1. If
\(k_0=k_1=k\), its full evaluated first failure is

\[
 -\beta\frac{2^{u_1}}{\gcd(q_0,q_1)}(q_0-q_1)
       \big((p-1)2^kq_0q_1-(p-2)\big).
\]

The last factor is odd. On a divergent orbit two exit states cannot be
equal, since equality would create a cycle. In the tied case this means
\(q_0\ne q_1\), proving nonvanishing and exact precision
\(u_1+v_2(q_0-q_1)\). The full row must still be divided by its entire
odd numerical content when computing height.

The positive z=2 cycle at exits 1,3 has weights (4,-1) vanishing at every
shift. The signed z=4 cycle at exits 2,5 has weights (8,-1) with the same
property. Equal-phase evaluated prefix sequences are proportional, so these
are exact infinite controls. Divergence is essential to the distinct-state
nonvanishing inference.

## Arbitrary prescribed delay on a cofinal exit set

For fixed R, the integer column
\((K_{T,1}(z),\ldots,K_{T,R}(z))\) tends to zero 2-adically as T
tends to infinity: each entry is divisible by \(2^{T+j+1}\). Choose a
rational basis from these columns beyond the cutoff. Coordinates in that
fixed basis of a sufficiently late column are all 2-adically even. Clear
their odd denominators. The resulting relation has even basis weights and
an odd late weight. It uses at most R+1 exits and has odd genuine multiplier.
All its shifts from 0 through R vanish. If the column rank is zero, one
late exit suffices. The same construction works for R=0.

The two-tap exit supports are disjoint: a later exit from an expanding run
requires at least one contracting and one expanding step. The last raw
coefficient belongs only to the latest selected exit and is nonzero. Thus
the shifted output is a
nontrivial fixed finite linear combination of the evaluated prefixes.
If it vanished at all future shifts, dividing the equation by its common
power of two would give an eventual constant-coefficient rational recurrence
for the integer state sequence. [[theory/g2_divergence/L4335_recurrent_integral_shortcut_orbits/_index|L4335 excludes such a recurrence under divergence]]. Hence there is a finite first failure J>R.

To get a rank-two image at a chosen first failure, union its bank with a
bank delayed through J. The latter has odd leading coordinate and zero
evaluation at J; the former has nonzero evaluation. Their output rank is
two. No claim that this union has R+1 exits is made.

## Three-exit index and quantitative scope

For three exits impose \(\sum w_i n_i=0\). If i is the unique shortest
k, with other indices j,l, its full output index at that branch is

\[
 \frac{|y_i2^{u_i}(2q_i+1)(a_jn_l-a_ln_j)|}
       {\gcd(n_0,n_1,n_2)}.
\]

This is the ambient determinant of the two output functionals and the
moment row, divided by the moment gcd, so includes its odd part. In the
quinary case replace \(2q_i+1\) by \((p-1)q_i+p-2\).
The first Smith invariant is odd. The second has valuation u_1 when
i=0 or i=1, and u_2 when i=2: the cross minor on the other two columns
has valuation \(\min(u_j,u_l)\), and the moment gcd has valuation u_0.
For tied k, normalized columns have
\(f_i=a_i(1-(p-1)y_i)/n_i\) and
\(g_i=y_i((p-1)+(p-2)/q_i)\), with valuations \(-u_i\) and 0.
Distinct positive q give distinct g. A line through two such points is
\(f=\lambda g+\nu\); a sufficiently late point with
\(u>\max(-v_2\lambda,-v_2\nu)\) cannot lie on it. This proves
qualitative rank-two occurrence in a cofinal tied-depth class. Unbounded k
instead supplies a unique minimum and two later larger depths.

For raw price B, span \(T_{\max}-T_{\min}\), endpoint
\(L=T_{\max}+j+1\), full content g and
\(\Gamma=B(a_L+E_L)/\|F\|_1\), the exact gain identity is

\[
 Q=\frac{z+C_L}{1+C_L}
       \frac{2^{\mathrm{extra}-\mathrm{span}}g\Gamma}{Bz_L},
 \qquad \mathrm{extra}=v_2(F(z)/g)-(T_{\min}+j+1).
\]

It supplies no lower bound making this quantity grow. Exact finite pair,
branch, tied-level and content tests include signed transient histories and
quinary histories on the proper shifted lattice. They are calibrations of
the formulas, not examples of a divergent ordinary orbit.
