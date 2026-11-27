---
name: theory/g1_tower/L3210_good_reset_primitive_image/_proof
desc: Distinct ternary valuations determine the whole affine gcd; the triangle inequality retains the original slope cost.
tags: []
sources: []
created: 2026-10-27T13:27:35Z
updated: 2026-10-27T13:27:35Z
---

# theory/g1_tower/L3210_good_reset_primitive_image/_proof

***

Use the notation of the [claim](_index.md). In the coordinate \(y=x+1\), an
odd step sends \(y\) to \(3y/2\), and an even step sends it to \((y+1)/2\).
At an anchor, \(y_{c_i}=2^{d_i}m_i\) with \(m_i\) odd. Compose the entire
stretch from its exit to the next anchor, with length \(G_i\), odd count
\(o_i\), and odd positive numerator \(A_i\). Then

$$
2^{K_i}m_{i+1}=3^{D_i}m_i+A_i,
\qquad D_i=d_i+o_i,\quad K_i=G_i+d_{i+1}.
$$

Multiplying by the original clock factor gives

$$
F_{i+1}=3^{D_i}F_i+2^{e_i}A_i,
\qquad J_{i+1}=J_i+D_i.
$$

The two summands of the new constant have ternary valuations at least \(D_i\)
and exactly \(\nu_i<D_i\). Therefore \(v_3(B_{i+1})=\nu_i\). The slope is a
pure power of three, so the full coefficient gcd is exactly \(3^{\nu_i}\).
Its removal gives the stated character and preserves odd slope and positivity.
Also

$$
a_iM+b_i=2^{e_{i+1}}m_{i+1}/3^{\nu_i}.
$$

The left side is an integer and three is coprime to two; its dyadic valuation
is exactly \(e_{i+1}\). The character forbids zero at any integer.

At a normal cut, L3200 gives a unique rational polynomial \(P_z\) with
\(3^nP_z(2/3)=a_i\). Consequently

$$
h_n(z_i)=\sum_{j=0}^n2^j3^{n-j}|[q^j]P_z|
\ge |3^nP_z(2/3)|=a_i.
$$

If \(L\) clears its coefficients, its image is \(Lz_i\), whose full gcd is
\(L\), since \(z_i\) is primitive. Dividing that gcd gives exactly \(h_n(z_i)\).
This applies to the least clearing as well; no extra content dividend follows.
At a normal horizon \(H\le e_{i+1}\), the same row also satisfies the frontier
congruence. Cofinal good endpoints admit cofinal predecessor normal cuts by
cofinality of both sequences. No spacing estimate is required.

Expanding the recurrence from \(r\) through \(s\) gives

$$
F_{s+1}=3^{\sum_{h=r}^sD_h}F_r+
\sum_{i=r}^s2^{e_i}3^{\sum_{h=i+1}^sD_h}A_i.
$$

For \(i<j\), the phases of these unmerged tolls obey

$$
p_i-p_j=\sum_{h=i+1}^jD_h+\nu_i-\nu_j
\ge D_j-\nu_j.
$$

The statement concerns raw phases. It implies neither affine independence nor
survival of every selected toll under subsequent merging.

Finally take an unprefixed SG1 word \(1^{d_0}0\,1^{d_1}0\cdots\), with
\(d_{i+1}-d_i\in\{1,2\}\). Its tolls equal one, \(D_i=d_i\), and

$$
J_{i+1}=\sum_{h=0}^{i}d_h=\Theta(i^2),\qquad
e_{i+1}=J_{i+1}+i+1+d_{i+1}.
$$

The primitive raw pair has exact valuation \(e_{i+1}\) at the word's 2-adic
source. Thus, at any normal cut,

$$
\log_2\frac{2^{e_{i+1}}}{h_n(z_i)}
\le-(\log_2 3-1)J_{i+1}+i+1+d_{i+1}\longrightarrow-\infty.
$$

This formal-word conclusion requires no positive integer realization and
bounds only the specified raw directions. Complete paired optima can have
positive gain at the same finite cuts.
