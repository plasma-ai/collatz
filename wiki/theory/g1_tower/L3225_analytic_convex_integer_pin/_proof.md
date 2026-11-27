---
name: theory/g1_tower/L3225_analytic_convex_integer_pin/_proof
desc: "Positive analytic moments with convex two-place valuations can retain an integer pin. Proof."
tags: []
sources: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:00:00Z
---

# theory/g1_tower/L3225_analytic_convex_integer_pin/_proof

***

Set $z=4/3$, $C=2^{14}$, and $S_0=1$. For $j\ge1$ put

$$
A_j=(j+1)(j+3),\quad B_j=j(j+1),\quad
\delta_j=2^{A_j}/3^{B_j}.
$$

Choose the least integer $k_j\equiv1\pmod6$ for which
$S_j=-39+\delta_jk_j>C(1-2^{-j})$.
The interval

$$
C(1-2^{-j})<S_j<C(1-2^{-j-1})
$$

has width $C2^{-j-1}>6\delta_j$.
Indeed the ratio of successive values of
$6\delta_j/(C2^{-j-1})$ is
$(64/9)(4/9)^j$. It exceeds one for $j=1,2$ and is
less than one thereafter. The maximum is at $j=3$, where
the required inequality is $6\cdot2^{14}<3^{12}$.
Thus the required residue class meets every interval, and
$S_j$ increases to $C$ in the real numbers.

Define $f_0=1$ and $f_j=(S_j-S_{j-1})/z^j$.
They are positive. Since
$\nu_2(S_0+39)=3=A_0$ and
$\nu_2(S_j+39)=A_j$, while $\nu_3(S_j)=-B_j$,

$$
\nu_2(f_j)=j^2,\qquad \nu_3(f_j)=-j^2.
$$

Only primes two and three occur in their denominators.
Consequently $u_j=f_j/(2/3)^{j^2}$ is a positive integer
coprime to six. For $j\ge2$, the interval bounds give

$$
0<f_j\le(3C/2)(3/8)^j.
$$

This proves the real radius bound. The partial sums of
$\sum f_j z^j$ telescope to $S_j$, whose real limit is
$C$ and whose two-adic limit is $-39$.
The two limits prove the asserted identities.

At depth one the empty-prefix coordinate is
$\alpha=-3(M+1)/2$, so $\alpha=-39$ gives $M=25$.
For a nonzero integer evaluation,

$$
2^{\nu_2(25A+B)}\le|25A+B|
\le25(|A|+|B|).
$$

Taking logarithms proves the ceiling.
The construction shows the insufficiency of the listed conditions,
not a counterexample to any orbit statement. It permits variable
odd units $u_j$; actual fixed-word coefficient identities or
complete H1 toll identities impose additional structure.
