---
name: theory/g2_divergence/L4311_primitive_prefix_pullback/_proof
title: Proof of exact primitive prefix pullback
desc: |
  Direct coefficient gcd elimination and cancellation of its exact dyadic precision cost.
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# Proof of exact primitive prefix pullback

This is the author proof of
[[theory/g2_divergence/L4311_primitive_prefix_pullback/_index|L4311]].
Let $\gcd(u,v)=1$ and use the notation in the statement. Substitution
of the actual prefix gives $F(z_0)=2^tL$.

A prime other than two or three dividing both coefficients of $F$
would divide both $u$ and $v$, which is impossible. At two,

$$
\gcd(Au,Eu+2^tv)\quad\hbox{has valuation}\quad
\min\{v_2(u),t\}.
$$

Indeed $A$ is odd; if $u$ is even, $v$ is odd, and the same valuation
is that of $\gcd(u,2^tv)$. The formula also includes $u=0,v=\pm1$.

If $3\mid u$, primitivity gives $3\nmid v$, and both $L$ and the
second coefficient of $F$ are units at three. If $3\nmid u$, the
first coefficient has valuation $O$. The identity

$$
Eu+2^tv=2^tL-Auz_0
$$

shows that its second coefficient has capped valuation
$\min\{O,v_3(L)\}$. Together these statements prove

$$
g=\gcd(F)=2^b3^c,\qquad
b=\min\{t,v_2(u)\},\quad c=\min\{O,v_3(L)\}.
$$

For $L\ne0$, the primitive evaluation has valuation
$t+v_2(L)-b$, and the primitive height is
$2^t(P|u|+|Ru+v|)/g$. Their quotient is

$$
\frac{3^c2^{v_2(L)}}{P|u|+|Ru+v|}.
$$

The two-primary content has paid an equal precision cost; the
three-primary content remains. For a nonprimitive local image, first
divide by its complete local content and then apply this formula.

If $L=0$, the integer $z_t$ and primitivity force
$(u,v)=\pm(1,-z_t)$. Substitution yields $F=uA(1,-z_0)$.
Such forms vanish and cannot enter a nonzero integer consumer.

## Control and a failed contraction

The argument works with $A=p^O$ for the prime $p=5$, using $p$ in
place of three. It also works with the signed deposit of the $3x-1$
shift. The actual shifted lattices remain $z=x-1$ for $3x-1$ and
$z=3x+1\equiv1\pmod3$ for $5x+1$. A vanishing control form stays
vanishing under pullback.

Even a primitive local form can gain a large ratio. On $z_0=704$,
the actual cut $t=8$ has $z_t=6015$, $A=2187$, $E=192$. For
$(u,v)=(-4,3)$ one has

$$
L=-24057,\quad F=(-8748,0),\quad \gcd(F)=8748.
$$

The local ratio is $1/7$ while the original ratio is $64$, an
amplification of $448$. Thus a local unweighted estimate cannot be
substituted for the stated functional. Both ratios still obey their
own nonzero integer bounds; this example supplies no divergent orbit.
