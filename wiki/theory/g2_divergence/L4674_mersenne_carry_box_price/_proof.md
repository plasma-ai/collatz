---
name: theory/g2_divergence/L4674_mersenne_carry_box_price/_proof
title: Proof of the Mersenne entrance-box obstruction
desc: A valuation split bounds every possible positive integer entrance and every allowed
  cut.
tags: []
sources: []
created: '2026-10-27T18:00:00Z'
updated: '2026-10-27T18:00:00Z'
---

# Proof of the Mersenne entrance-box obstruction

***

For the positive shortcut map $T$, write $x_t=T^t(n)$,
$y_t=T^t(y_0)$, $z_x(t)=x_t+1$ and $z_y(t)=y_t+1$. Let $O_x(t)$ and
$O_y(t)$ count odd steps before clock $t$, and put $\Delta_t=O_y(t)-O_x(t)$.
For any fixed $a_0>0$ define the actual coordinates

$$
a_t=a_0 3^{\Delta_t},\qquad z_y(t)=a_tz_x(t)+b_t.
$$

These coordinates always refer to the same two ordinary positive integers.
With their actual parities $\epsilon_t,\eta_t$, substitution into
$z'=3^\epsilon z/2+(1-\epsilon)/2$ gives

$$
a_{t+1}=a_t3^{\eta_t-\epsilon_t},\qquad
b_{t+1}=\frac{3^{\eta_t}b_t+1-\eta_t-a_{t+1}(1-\epsilon_t)}2.
$$

Set $d(x)=v_2(x+1)$, $J(x)=2^{d(x)}\operatorname{oddpart}(x+1)^9$, and
$D(x)=\sup_{s\ge0}(3d(T^s(x))-2s)$. The last supremum is finite:
$z(T^sx)\le(3/2)^sz(x)$ and $27<32$. H2 means cofinal pd clocks of
bounded depth; a clock at $x$ is pd when $D(x)=3d(x)$.

There is an exact obstruction to extending this particular short-cut recipe
to all depths. Let `n=2^d-1`, `|Delta|<=3`, `|b|<=16`, and let

    y0+1=(43/64)*3^Delta*(n+1)+b

be a positive integer. **For d>=35, none of `T^r(y0)`, 0<=r<=11, is paid.**
This applies to every actual state in that box, not only its graph component.

Proof. Write each cut in the original coordinate as `m+1=A_r*2^d+c_r`.
With K=3, B0=16, R=11, set

    C=(3/2)^R*(B0+1)=3011499/2048,
    h=floor(log2(C*3^K))=15,
    amin=43/(64*3^K*2^R)=43/3538944.

We have `|c_r|<=C` and `A_r>=amin`. Since the pair and cut are integral,
and d>6+R, c_r is a rational 2-adic integer, with odd denominator dividing 3^K.
If c_r is nonzero, `v2(c_r)<=h`; since `v2(A_r*2^d)>=d-6-R>h`,
`d(m)<=h`. The exact inequalities at d=35 are

    amin*2^d >= 2C,
    amin^9*2^(8d) >= 2^(9+8h).

They persist for larger d and give J(m)>=2^d. If c_r=0, integrality
forces `m+1=43*3^j*2^(d-6-r)` with j>=0. Then

    J(m)/J(n) >= 43^9/2^(6+R)>1.

This completes the obstruction. The shared evidence leg `util/mersenne_box.py` checks the exact constants
and all actual integer entrances for depths 3,5,6,9,12,20,34,35,46,64,128.
The general argument, not those finite depths, proves the d>=35 statement.

The valid general Mersenne price bound is

    J(m)<2^d => d(m)<=d-1,
    (m+1)/2^d < 2^(-8(d-d(m))/9) <= 2^(-8/9).

It is not a coefficient bound. For example n=7,m=3 is paid with
`a=43/64,b=-11/8`. Nor does the box obstruction prohibit longer cuts,
larger boxes depending on n, other slopes, or the entire original bank.
The already held half-source `h=(n-1)/2` has `h+1=(n+1)/2` and
`J(h)=J(n)/2` for every odd n>1, including Mersennes. This provides payment but does not supply its continuation. Each Mersenne also has the exact full envelope D(n)=3d,
and its half-source has D(h)=3(d-1), by the universal growth bound starting
at a pure power of two in z. The checker verifies these values on the
prescribed Mersennes. One initial full envelope is not cofinal H2.
Thus universal **payment alone** is not the fundamental gap.
