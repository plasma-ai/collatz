---
name: theory/g2_divergence/L4676_completed_carry_excess/_proof
title: Completion and the signed excess identity
desc: Positive deposits, distinct-integer reciprocal summability, and the exact two-source tail split.
tags: []
sources: []
created: 2026-10-27T21:20:00Z
updated: 2026-10-27T21:20:00Z
---

# Completion and the signed excess identity

***

Write $x_t=T^t(n)$, $z_t=x_t+1$, and let $\epsilon_t$ be the actual
parity of $x_t$. The exact coordinate law is

$$
z_{t+1}=\frac{3^{\epsilon_t}z_t+1-\epsilon_t}{2},\qquad
L_n(t)=z_0+\sum_{s<t,\,\epsilon_s=0}\frac1{P_n(s)}.
$$

In particular $L_n$ increases. The multiplicative form is

$$
\log\frac{L_n(t)}{n+1}
=\sum_{s<t,\,\epsilon_s=0}\log\left(1+\frac1{x_s+1}\right).
$$

A divergent positive integer orbit has pairwise distinct states: a repeat
would make it eventually periodic. Applying L6000 to each finite prefix,
then taking increasing limits, gives $\sum_s1/x_s<\infty$.
The displayed logarithmic sum is therefore finite. Thus
$0<n+1\le\Lambda(n)<\infty$, and
$P_n(t)=z_t/L_n(t)\longrightarrow\infty$.

Conversely, if a positive integer orbit does not tend to infinity, it
visits a finite set infinitely often and hence is eventually periodic.
Every positive cycle has an even step. Around a whole cycle, the positive
even deposits give $z=Pz+E$ with $E>0$, so $P<1$. Its accumulated
multiplier decays exponentially while $z$ is positive and bounded.
Consequently $L_n(t)\longrightarrow\infty$. This proves the equivalence.

For two divergent originals the exact algebra gives

$$
\frac{b_t}{P_m(t)}=L_m(t)-a_0L_n(t)
=C+a_0R_n(t)-R_m(t).
$$

The last two terms tend to zero. Since $P_m(t)\to\infty$, either
nonzero sign of $C$ gives the asserted infinite carry limit. A bounded
cofinal subsequence therefore requires $C=0$. In that case the last
display is an identity, not a bound on the product with $P_m(t)$.

For each fixed $r$, shifting the original clock in the definition gives

$$
\Lambda(T^r n)=P_n(r)\Lambda(n).
$$

Subtract the respective coordinate laws to obtain
$H(Tx)=3H(x)/2$ at odd $x$ and $H(Tx)=(H(x)-1)/2$ at even $x$.
Also $H(x_t)=P_n(t)R_n(t)$, which proves
$b_t=CP_m(t)+a_tH(x_t)-H(y_t)$.

Two further consequences identify the exact interface. First,
$\Lambda(m)=a_0\Lambda(n)<\infty$ already implies that $m$ is
divergent, even if this was not assumed separately. Second, a common
future forces $\Lambda(m)/\Lambda(n)$ into the multiplicative group
$\langle2,3\rangle$. Thus equality at $a_0=43/64$ cannot be a
common-future equality for divergent positive originals.

No step compares Lambda at two different integers or selects an
original source from a finite paid bank. On the equality boundary,
negative carry of bounded magnitude requires signed cancellation at
scale $1/P_m(t)$; reciprocal summability alone does not supply it.
The integer distinctness and ternary threshold in L6000 are essential.
The positive-cycle argument uses a positive even deposit, which fails
for the signed map in coordinate $x-1$.
