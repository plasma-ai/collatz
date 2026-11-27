---
name: theory/models_computation/pair_trace/L7751_negative_carry_potential/_proof
desc: "Nonnegative word sums give finite logarithmic control and exact critical, ball and terminal-term formulas."
tags: []
sources: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T08:41:12Z
---

# theory/models_computation/pair_trace/L7751_negative_carry_potential/_proof

***

This is an author-recorded proof. Use $x_u=T^u(m)$,
$o_u=\#\{v<u:x_v\text{ odd}\}$, $\lambda_u=3^{o_u}/2^u$,
$\sigma=\min\{u\ge1:\lambda_u<1\}$, and $a_m(u)=1_{\sigma>u}$.
Every series below is nonnegative and may be infinite unless finiteness
is proved. In particular no identity subtracts two infinite quantities.

## The measure and its logarithmic moment

The fair estimate proved in
[[theory/models_computation/pair_trace/L7750_tight_word_integer_renewal/_index|L7750's factorization proof]]
gives $p_H=|S_H|/2^H\le\rho^H$ with $\rho<1$. Thus
$Z=\sum_Hp_H$ and $Z_1=\sum_HHp_H$ are finite.
All centers $z_w=-B_w/P_w$ lie in $\mathbb Z_2$ and in the nonpositive
real half-line. No center equals a positive integer $m$.

For a positive word, its normalized carry satisfies

$$
\frac{B_w}{P_w}
=\sum_{\substack{0\le i<H\\w_i=1}}\frac1{3\lambda_i}
\le \frac H3.
$$

Since $P_wm+B_w$ is a positive integer,

$$
\begin{aligned}
v_2(m-z_w)&=v_2(P_wm+B_w)\le\log_2(P_wm+B_w)\\
&\le\log_2(m+1)+(\log_2 3+1)H.
\end{aligned}
$$

Here $P_w\le3^H$, $m+H/3\le(m+1)(H+1)$, and
$\log_2(H+1)\le H$. Integrating proves the asserted bound on $W$.
The use of a positive integer is essential in the valuation-versus-size
inequality. Real separation alone is not a valuation bound.

## Ordered potential

By the unique factorization of L7750 and the identity
$z_{wv}=F_w^{-1}(z_v)$,

$$
\nu=\delta_0+\sum_{w\ {\rm tight}}2^{-|w|}(F_w^{-1})_*\nu,\qquad
F_w^{-1}(z)=\frac{2^{|w|}z-B_w}{P_w}.
$$

This is a word decomposition, not a disjoint decomposition of source
cylinders; tight cylinders can overlap.

Put $\zeta=r/2$. For a nonmatching tight word of length $L$, let
$t_w=v_2(P_wm+B_w)<L$. Since every $z\in\operatorname{supp}\nu$
is 2-adically integral,
$v_2(P_wm+B_w-2^Lz)=t_w$. For a matching word, $F_w(m)$ is the
actual positive integer $T^L(m)$ and the valuation is
$L+v_2(F_w(m)-z)$. It follows that

$$
\begin{aligned}
U_r(m)={}&r^{v_2(m)}
 +\sum_{\substack{w\ {\rm tight}\\w\ {\rm matches}\ m}}
    \zeta^{|w|}U_r(T^{|w|}(m))\\
&+Z\sum_{\substack{w\ {\rm tight}\\w\ {\rm does\ not\ match}\ m}}
    2^{-|w|}r^{t_w}.
\end{aligned} \tag{1}
$$

At $r=2$, the first term is at least one, so
$U_2\ge1+K_1U_2$. Equation (1) constructs an explicit extended potential;
it does not prove that the potential is finite.

## Fair lifetime

Let $V(s)$ be the expected time until the fair walk starting at $s\ge0$
first becomes negative, with increments $a=\log(3/2)$ and $-b=-\log2$.
Equivalently $V(s)$ sums its survival probabilities, including time zero.
The terminal-state majorant gives
$\mathbb P_s(\tau>l)\le e^{s/2}\rho^l$, so the mean is finite.
Let $d=(b-a)/2>0$. Bounded increments and finite mean lifetime justify
summing the expected stopped increments. The final overshoot $R$ is in
$(0,b]$, hence

$$
V(s)=\frac{s+\mathbb E R}{d},\qquad
\frac{s}{d}\le V(s)\le\frac{s+b}{d}. \tag{2}
$$

This stopped-drift argument concerns the fair walk only.

## Balls and the short-word boundary

For $k\ge1$, let $B_k(m)=\{z:v_2(m-z)\ge k\}$ and put
$s_k=\log\lambda_k$. Splitting word lengths at $k$ gives

$$
\nu(B_k(m))=
 2^{-k}a_m(k)V(s_k)
 +\sum_{0\le h<k}2^{-h}a_m(h)
      1_{v_2(x_h)\ge k-h}. \tag{3}
$$

The first term is zero when $a_m(k)=0$. A word of length at least $k$
is in the ball exactly when its first $k$ parities match $m$. The remaining
fair mass then sums to $V(s_k)$. For a word of length $h<k$, the
congruence first forces its whole word to match $m$ and then requires
$2^hx_h$ to be divisible by $2^k$. These are the second terms. They
represent padding a terminal word with even letters, even if that padding
would cross the coefficient boundary.

In particular the exact phase remains available at every conductor:

$$
1_{P_wm+B_w\equiv0\ ({\rm mod}\ 2^k)}
=2^{-k}\sum_{j=0}^{2^k-1}
 \exp\!\left(\frac{2\pi i j(P_wm+B_w)}{2^k}\right).
$$

This includes $k>|w|$.

The identity $r^v=1+(1-1/r)\sum_{k=1}^v r^k$ and (3) imply

$$
\begin{aligned}
U_r(m)&=\widetilde U_r(m)+E_r(m),\\
\widetilde U_r(m)&=Z+(1-1/r)\sum_{k\ge1}
     \zeta^k a_m(k)V(s_k),\\
E_r(m)&=\sum_{h\ge0}\zeta^h a_m(h)
          \bigl(r^{v_2(x_h)}-1\bigr).
\end{aligned} \tag{4}
$$

All quantities in (4) are defined by their nonnegative series.
For $r<2$, (2) and $s_k\le ak$ on live prefixes prove
$\widetilde U_r<\infty$. No finiteness of $E_r$ is needed for this conclusion.
Likewise, integrating $v=\sum_{k=1}^v1$ gives

$$
W(m)=\sum_{k\ge1}2^{-k}a_m(k)V(s_k)
     +\sum_{h\ge0}2^{-h}a_m(h)v_2(x_h).
$$

These discounts explain why finite $W$ does not control the critical moment.

## Critical classification

Every actual surviving prefix of length $h$ contributes an atom with
$v_2(P_hm+B_h)=h+v_2(x_h)\ge h$. Its contribution to $U_2$ is
therefore at least one, counting multiplicities in the measure. Thus
$U_2(m)\ge\sum_ha_m(h)=\sigma(m)$.
Conversely, if $\sigma(m)<\infty$, both orbit sums in (4) have finitely
many nonzero terms, each finite by (2). Hence $U_2(m)<\infty$.
This proves the classification without proving that either condition holds
for every positive integer.

For the finite measure retaining lengths through $D$, replace $Z$ by
$Z_D$, replace $V(s_k)$ by its fair lifetime sum through $D-k$, and
truncate live orbit indices at $D$. The short-word sum in (3) still
retains every $h\le D$ with $h<k$. In (1), each length-$L$ term uses the
measure truncated at $D-L$. These are the formulas checked by the finite
evidence.
