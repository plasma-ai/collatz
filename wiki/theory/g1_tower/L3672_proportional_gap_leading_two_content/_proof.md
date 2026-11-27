---
name: theory/g1_tower/L3672_proportional_gap_leading_two_content/_proof
desc: The canonical descended leading coefficient has minimum two-adic order exactly one at
  every order. Proof and scope.
tags: []
sources: []
created: '2026-10-27T19:00:00Z'
updated: '2026-10-27T19:00:00Z'
---

# theory/g1_tower/L3672_proportional_gap_leading_two_content/_proof

***

Use $F=\mathbb Q(t)$, $t^{20}=2$, $r=t^{26}/a$,
$z_0=t^{295}/a^{11}$, $z_1=(a/2)z_0$, and $m=4h+4$.
The root polynomial and auxiliary are

$$H(v)=\prod_{s=0}^1\prod_{k=m+1}^{m+h}(v-r^{-k}/z_s),\qquad
A_U(z)=\sum_i\operatorname{coeff}_{v^i}(HU)\,r^{-i(i+1)/2}z^i.$$

Here $U\in\mathbb Z[t][v]$ has degree at most two. Put

$$\alpha_0=h(2h+1),\quad
d=\left\lceil\frac{234h^2+804h+78}{20}\right\rceil,\quad
\overline A_U=2^d a^{-\alpha_0}A_U(1).$$

All coefficients of $\overline A_U$ are integral. Indeed the node
coefficients have only powers of two as denominators and at least the
common factor $a^{\alpha_0}$; the stated $d$ clears their dyadic
orders after the $r$ factors. For $U=v^2$, the constant coefficient
of $H$ gives the unique least term, of $t$-order
$-234h^2-804h-78$ before the factor $2^d$.
For its $i$th further term the order increment is at least
$i(26m+236-13i)>0$, $1\le i\le2h$.
The minimum orders for $U=1,v$ exceed this least order by $78,52$.
Multiplication by an integral power-basis coefficient cannot lower it.
Consequently every $\overline A_U$ lies in $t\mathbb Z_2[t]$, while

$$v_t(\overline A_{v^2})=\epsilon_h
=20d-(234h^2+804h+78),\qquad0<\epsilon_h<20.$$

For $h=0,\ldots,9$ modulo ten the residues are
$(2,4,18,4,2,12,14,8,14,12)$, which proves the strict range at all orders.
The coefficient-order comparison is also obtained directly by replacing
each selected node in $H(0)$ by its inverse: for $i$ replacements the
smallest possible added order is at least $i(26(m+1)+275)$,
and the change in $r^{-j(j+1)/2}$ for $j=i+2$ subtracts
$13(i^2+5i)$, giving the stated bound.

Write $\overline A_U=\sum a_jt^j$ in the power basis. The projection
uses weights $1,1,2,2,2,2$ on $0,3,8,11,15,16$, so modulo two

$$\pi(\overline A_U)=a_0+a_3,\qquad
\pi(t^3\overline A_U)=a_0.$$

The $t^3$ descent equation makes $a_3$ even, and membership in
$t\mathbb Z_2[t]$ makes $a_0$ even. The leading coefficient
$c_1=a^{\alpha_0+28h+60}\pi(\overline A_U)$ is therefore even.

Conversely $2/\overline A_{v^2}$ is integral at two, since
$\epsilon_h<20$. The Eisenstein power basis is an integral basis
over $\mathbb Z_2$, so its rational coordinates have odd denominators.
Choose an odd integer $J$ clearing them and set

$$U=(2J/\overline A_{v^2})v^2.$$

This input is integral and makes $A_U(1)$ rational. It satisfies all
five descent equations and has
$c_1=2J a^{\alpha_0+28h+60}$, of order exactly one.
This proves attainment, not only a lower bound. It gives no bound on
$v_2(\rho-M)$ for a hypothetical integer bank.
