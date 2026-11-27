---
name: theory/g2_divergence/L4306_three_return_phase_elimination/_proof
title: Proof of L4306
desc: |
  Complete author argument for L4306, with its scope and controls.
tags: []
sources: []
created: 2026-10-26T14:51:00Z
updated: 2026-10-26T14:51:00Z
---

# Proof of L4306

***

**Verification.** Author-recorded; no independent review is claimed.


Write $F_1(z)=3z/2$, $F_0(z)=(z+1)/2$ and
$P_i=3^{O_i}/2^i$, $R_i=E_i/2^i$. All coefficients of

\[
X=2^u(P_s-P_t,R_s-R_t),\qquad
Y=2^u(P_u-P_t,R_u-R_t)
\]

are integers. At the **same ordinary source** $z_0$ their evaluations
are $2^u\delta_s$ and $2^u\delta_u$, where $\delta_i=z_i-z_t$.

## Rank beyond the first mismatch

The first coordinates satisfy $v_2(X_A)=u-s$ and $Y_A$ is odd:

\[
X_A=2^{u-s}(3^{O_s}-2^{s-t}3^{O_t}),\qquad
Y_A=3^{O_u}-2^{u-t}3^{O_t}.
\]

Replacing the second coordinate by its evaluation at $z_0$ preserves
the determinant, giving

\[
\det(X,Y)=2^u(X_A\delta_u-Y_A\delta_s).
\]

If $u-s>v_2(\delta_s)=v$, the two terms in parentheses have
different valuations, the second exactly $v$. Thus

\[
v_2(\det(X,Y))=u+v. \tag{1}
\]

In particular the lattice has rank two. The hypothesis is the actual
first-mismatch condition; rank is not inferred from two formally
different words alone.

## Exact projection through the odd modulus

Bezout's identity gives a unimodular basis $U,V$ as in the statement,
with $U_A=a>0$ and $V_A=0$. Every old lattice vector evaluates to a
multiple of $q$. Because $z_0$ is an integer, divisibility of its first
coordinate by $q$ is equivalent to simultaneous divisibility of both
coordinates. For $cU+fV$ the first condition is $q\mid ca$, or
$q/d\mid c$. Dividing the entire eligible sublattice by $q$ gives

\[
L_q=\mathbb Z(U/d)+\mathbb Z(V/q). \tag{2}
\]

Both generators are integral: $d\mid U_A,U(z_0)$ and
$q\mid V(z_0)=V_B$. Their determinant is $\det(X,Y)/(qd)$,
so the enlargement index is exactly $qd$. Odd division preserves
every known two-adic evaluation divisibility and (1).

This includes the three-primary component. If $q=3^rq_0$ with
$(q_0,6)=1$ and $O_t\ge r$, then $3^r\mid a,d$, so the
covolume gain includes $3^{2r}$. No factor of $a$ is discarded.

## Evaluation scale versus zero direction

For an integral basis $B_1,B_2$ of $L_q$, its evaluation ideal is
$2^ue\mathbb Z$. A unimodular Bezout change of basis makes the
evaluations $2^ue,0$. The kernel of evaluation on $\mathbb Z^2$
is $\mathbb Z(1,-z_0)$; its intersection with $L_q$ is
$m\mathbb Z(1,-z_0)$ for some positive integer $m$. Computing
the determinant in this basis proves

\[
|\det L_q|=2^uem. \tag{3}
\]

Every nonzero evaluation has absolute value at least $2^ue$, while
$|Az_0+B|\le z_0(|A|+|B|)$. Thus its height is at least
$2^ue/z_0$. The zero direction has height $m(1+z_0)$.
A determinant saving can reduce the second quantity without reducing
the first. Rank ensures some nonzero evaluation, not a short one.

## Complete odd saturation

Set $M=u+v$ and $\nu=-Y_B/Y_A\pmod{2^M}$, legitimate because
$Y_A$ is odd. The row $Y$ satisfies $A\nu+B\equiv0$;
equation (1) makes $X$ satisfy it too. Its congruence kernel has index
$2^M$, the two-primary part of the original determinant. Consequently
the complete odd saturation, consisting of all vectors whose odd
multiple lies in the original lattice, is exactly

\[
\Lambda=\{(A,B)\in\mathbb Z^2:A\nu+B\equiv0\pmod{2^M}\}.
\tag{4}
\]

This is the concrete two-return instance of the general odd-saturation
calibration in
[[theory/g2_divergence/L1015_order_image_odd_saturation/_index|L1015]];
the equality needed here has been proved directly.

The basis $(1,-\nu),(0,2^M)$ shows that evaluation at $z_0$ has
ideal $\gcd(z_0-\nu,2^M)\mathbb Z$. Since
$Y_Az_0+Y_B=2^u\delta_u$ and $Y_A$ is odd, this ideal is
$2^{u+\min(v,v_u)}\mathbb Z$. The least multiplier of
$(1,-z_0)$ belonging to (4) is

\[
2^{\max(0,v-v_u)}\le2^v. \tag{5}
\]

For fixed first pair and source, the height of this zero vector is
bounded by $2^v(1+z_0)$, whereas every nonzero vector has height at
least $2^u/z_0$. Hence every shortest vector is eventually zero as
$u$ grows. The same conclusion holds for Euclidean norm, by the
equivalent elementary evaluation bound. Moving all cuts remains open.

## Occurrence and controls

On a hypothetical divergent positive H2 orbit, infinitely many shallow
pd cuts share an endpoint class modulo $q2^j$. Fix two of them and
choose a third beyond the first mismatch. Equations (1)--(2) then
apply without any multiplier-phase equality. They give no occurrence
time bound or useful minimum off the kernel.

For $3x-1$, the shifted cycle $4,6,9$ gives zero evaluations and rank
one at $(t,s,u)=(0,3,9)$, so it fails the nonzero-difference hypothesis.
For $5x+1$ the same odd-multiplier algebra works on $z=3x+1$;
finite checks start at $z_0=22\equiv1\pmod3$. This algebra alone
excludes neither control. The written proof and the finite checks
retain the common ordinary source throughout.
