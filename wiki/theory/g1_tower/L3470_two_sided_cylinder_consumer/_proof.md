---
name: theory/g1_tower/L3470_two_sided_cylinder_consumer/_proof
desc: Exact contraction of two-sided marked contexts, its conditional height-shell consumer, and shallow valleys defeating constant endpoint charge.
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:00:00Z
---

# theory/g1_tower/L3470_two_sided_cylinder_consumer/_proof

***

## Weighted two-sided contexts

A past word with $S_p$ odd letters fixes the current integer modulo
$3^{S_p}$, while a future word of length $\ell_f$ fixes it modulo
$2^{\ell_f}$. The Chinese remainder theorem fixes one class modulo
$N=3^{S_p}2^{\ell_f}$. These are actual contexts of the same integer.

For one fixed mask and split, weight each parity word by $1/N$.
A free past bit contributes $4/3$, a marked past bit $1/3$, a free
future bit 1, and a marked future bit $1/2$. Let $p$ be the past
fraction and $F_p,F_f$ the marked fractions of the whole interval.
The base-two logarithm of the total weight, divided by $\ell$, is

$$
 p\log_2(4/3)-2F_p-F_f.
$$

Under $F_p+F_f\ge2/5$, $F_p\le p$ and $F_f\le1-p$, its maximum
occurs at $p=3/5,F_p=0,F_f=2/5$. Indeed for $p\le3/5$ one may
place all required marks in the future and the expression increases
with $p$; for $p\ge3/5$ at least $p-3/5$ marks must be in the past,
and the resulting expression decreases. Thus each mask contributes
at most $(16/27)^{\ell/5}$.

With $\lambda=65/64$ and $r=15/16$,

$$
 \lambda^5(16/27)<r^5<1.
$$

L3468 and the assumed polynomial mask factor bound the weighted sum
at length $\ell$ and a fixed split by $C\ell^k r^\ell$.
Summing over the $\ell+1$ splits costs one further polynomial factor.

## The height condition is a separate supplier

Consider values $X\le x<2X$. Every supplied modulus is at least $X$
and at most $C'(2X+1)^{1+\epsilon}$. A context therefore accounts
for at most two distinct values in the shell. Also $N\le3^\ell$,
so $\ell\ge\log_3X$. Multiplying the weighted context sum by
the common upper bound on $N$ yields

$$
 \#\{t:X\le T^t(n)<2X\}
 \le C'' X^{1+\epsilon-\delta}(1+\log X)^{k+1},
 \qquad \delta=\log_3(16/15).
$$

Here the exponential tail $\sum_{\ell\ge\log_3X}\ell^{k+1}r^\ell$
is bounded by a constant times
$X^{-\delta}(1+\log X)^{k+1}$. Dividing the shell bound by $X$
and summing over dyadic $X$ proves reciprocal summability when
$\epsilon<\delta$.

The mask count and its weighted contraction do not supply the height
condition. From a shallow point, the delay to the next pd exit may be
too long to keep the future modulus near its value. Extending the past
only increases the product modulus. For larger moduli, the estimate
that a distinguished class contributes roughly $X/N$ small integers
is unproved; weighted word counting does not warrant it. The actual-H1
window supplier, or a suitable bound for those small residue classes,
is open.

## A failed uniform endpoint charge

For $D=20k$ consider the finite word

$$
 1^D0^{3D/5}(110)^{D/4}1^D0.
$$

Its gap between designated deep runs is $G=27D/20$, with clearance
$Q=3D-2G=3D/10$. Each intervening depth-two anchor is dominated by
the right deep anchor. The finite word has an infinite positional H1
extension: repeat each designated depth twice, then raise it by 20,
using the same gap rule. The designated anchor scores $3d-2t$
strictly decrease, the shallow scores are beaten by the next deep
score, and their clearances tend to infinity. These facts concern
positions, not an infinite integer realization.

Let $n,v,z$ be the values at the left deep anchor, the first shallow
anchor, and the right deep anchor. Let $n$ grow through the positive
integer residue class realizing the finite word. Its affine offsets
become negligible, giving

$$
 \frac vn\longrightarrow a_D=(3/2)^D2^{-3D/5},\qquad
 \frac zv\longrightarrow b_D=(9/8)^{D/4}.
$$

Consequently

$$
 \frac{1/v}{1/n+1/z}\longrightarrow
 \frac1{a_D+1/b_D}\longrightarrow\infty.
$$

The last limit follows from
$a_D=(3^{20}/2^{32})^k\to0$ and
$b_D=(9/8)^{5k}\to\infty$; also
$a_Db_D=(3^{30}/2^{47})^k\to\infty$.
Already one shallow reciprocal defeats any constant endpoint charge.

The executable evidence chooses $n=r+2^{2N}$, where $r$ is the word's
residue modulo $2^N$ and $N$ its length. For
$D=20,40,80,160,320,640$ it verifies every parity letter and a relative
error below $2^{-D}$ from the homogeneous charge ratio. The actual
ratios are approximately $0.732,1.034,1.890,5.059,28.027,789.060$.
These increasing finite banks do not refute a charge restricted to
one actual infinite H1 orbit, or a nonconstant paid gap estimate.

## Finite arithmetic test of the repair

The evidence also searches every two-sided window inside eligible
neighboring pd runs of the terminating orbits starting at
27, 703, 871 and 6171. It verifies the two residue constraints and
their CRT combination, and records frames too short to reach $N\ge x+1$.
Among successful windows the worst overshoots $N/(x+1)$ are respectively
$16/13,128/99,1024/675,16/13$, with 7, 5, 14 and 13 tested shallow
values. These are small-depth finite contexts, not checks of the eventual
depth-600 premise, H1, or the cofinal height supplier.
