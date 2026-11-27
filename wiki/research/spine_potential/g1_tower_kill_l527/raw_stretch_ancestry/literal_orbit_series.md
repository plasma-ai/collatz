---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/literal_orbit_series
title: Integral orbit coefficients and paid evaluated images
desc: The exact original-exit convention identifies escape with an integral coefficient; a paid image closes the fixed-profile implication without a real convergence premise.
created: 2026-10-28T23:00:00Z
updated: 2026-10-29T07:46:42Z
---

# Integral orbit coefficients and paid evaluated images

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/source_kernels|complete literal series]]
has no additional leading constant:
$F(z)=\sum_{\text{even letters}}2^Ez^O$.
Start at the original odd-run exit $x_0=3^{d_0}M-1$ and put
$C=x_0+1=3^{d_0}M$. If $x_k$ is the state after every even letter
at odd count $k$, immediately before the next odd letter, then

$$
C+F_{\leq k}(2/3)=2^{E_k}(2/3)^k(x_k+1).           \tag{1}
$$

Thus $F(2/3)=-C$ in $\mathbb Q_2$ for one ordinary infinite orbit.
Its first even block already contributes $c_0=2^{r_0}-1$.
Adding a separate $1$ while keeping this $C$ would be false: the
seed-seven exit is $26$, $C=27$, $c_0=1$, and it would give
$(C+c_0+1)/2=29/2$ in place of the integral coefficient $14$.
The different convention $1+F$ has dyadic value $-x_0$ and must use
that different source. For multiplier $a$, the canonical variable is
$(a-2)x+1$ and the evaluation point is $2/a$. At multiplier five,
starting at $7$ gives canonical source $22$, not $21$.

## The integral filtered coefficient

Define $G=(F+C)/(2-3z)=\sum g_kz^k$. Coefficient comparison gives

$$
g_k=\frac{3^k}{2^{k+1}}\bigl(C+F_{\leq k}(2/3)\bigr),\qquad
g_k\in\mathbb Z\ (\forall k)\ \Longleftrightarrow\ F(2/3)=-C
\text{ in }\mathbb Q_2.                              \tag{2}
$$

Only powers of two occur in the denominators of $g_k$; the equivalence
follows because the omitted tail has valuation at least $k+1$.
For the literal orbit, (1) gives $g_k=2^{E_k-1}(x_k+1)$.
Let $\deg Q\leq n$, $P=[QF]_{\leq n}$, with the full gap
$[z^k]QF=0$ for $n<k\leq n+m$. Put $Y=QG$ and
$A=3^nP(2/3)$, $B=3^nQ(2/3)$. Multiplication by $2-3z$ gives

$$
A+CB=2^{n+1}Y_n,\qquad 3^mY_n=2^mY_{n+m}.         \tag{3}
$$

Escape is precisely $Y_n\ne0$. This identity does not bound its cost.
The same ordinary $C$ is used in every order and every absorbed prefix.

## Real identities and their limited role

On a divergent positive integer orbit,
[[theory/g1_tower/L10463_finite_real_source_mass/_index|L10463 proves real convergence]]
and the positive limit is

$$
\Phi=C+F_{\mathbb R}(2/3)
=C\prod_{\text{even letters}}\left(1+\frac1{x+1}\right).       \tag{4}
$$

An odd letter leaves the normalized quantity in (1) unchanged; an even
letter multiplies it by the displayed factor. For positive $x$, finiteness
is equivalent to convergence of the sum of $1/(x+1)$ over even letters.
The prefactor is $C$. For an actual divergent ordinary orbit, the
finite-prefix reciprocal theorem bounds every suffix of this product.
An arbitrary formal H1 word need not have finite real mass: the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/affine_selection_obstructions|geometric literal-word control]]
has divergent mass and no fixed ordinary realizer. This distinction
cannot be removed by choosing separate finite realizers.

With $T_Q=\sum_{k>n+m}[z^k]\,(QF)(2/3)^k$, absolute convergence gives
$A+CB=3^n(Q(2/3)\Phi-T_Q)$. If
$q_j=2^{\lfloor\beta j\rfloor}r_j$ and
$\beta\leq\log_2(3/2)$, then
$|T_Q|\leq\|r\|_1\sum_{k>m}c_k(2/3)^k$.
Under $W_\beta$, for $\beta<\beta'<\log_2(3/2)$ a uniform constant
also bounds it by
$\mathrm{const}\,\|r\|_1(2^{1+\beta'}/3)^{n+m+1}$.
These follow by interchanging the finite $Q$ sum with the absolute tail.

There is an exact finite version without real convergence. For
$L\geq n+m$, multiply the entire polynomial $F_{\leq L}$ by $Q$.
Use $\Phi_L=C+F_{\leq L}(2/3)$ and retain its entire product tail
above $n+m$, including degrees $L+1$ through $L+n$. The same identity
holds. Omitting those boundary terms gives an approximation only.

## A paid image closes the profile-class implication

Write $H_0=\max(\log_2 3,1+\beta)$,
$m=\lfloor\rho n\rfloor$ and
$\eta=(1+\beta)(1+\rho)-H_0>0$. The proof of
[[theory/g1_tower/L10446_weighted_source_kernel_price/_index|L10446's weighted price]]
gives, uniformly in every integer weighted kernel vector $r$,

$$
|A|+|B|\leq2^{H_0n+o(n)}\|r\|_1,\qquad
v_2(A+CB)\geq(1+\beta)(n+m+1)-o(n).                 \tag{5}
$$

Suppose that at unbounded **same** orders there are two independent
evaluated pairs from vectors of norm at most
$2^{(\eta-\varepsilon)n}$, for a fixed $\varepsilon>0$.
At least one $A+CB$ is nonzero. Its integer size is then at least
its dyadic divisibility and at most
$(|C|+1)2^{H_0n+o(n)}\|r\|_1$, contradicting (5) for large $n$.
A single pair with equal weak signs, not both zero, suffices for $C>0$.
The [[theory/g1_tower/L10451_cofinal_integral_ternary_head/_index|ternary-head selector]]
offers a different one-vector nonvanishing condition, still with its
price open. Dividing an evaluated pair by its complete gcd preserves the
contradiction; no ternary divisor is omitted.

This closure requires no real convergence, real-distance estimate, angle
bound, or full short basis. Cofinal rank from
[[theory/g1_tower/L10449_cofinal_kernel_evaluation_rank/_index|L10449]]
and a price at a separately unspecified cofinal set cannot silently be
intersected. The price must hold at the supplied rank or head orders.

For completeness, a sufficient full-basis angle estimate has an elementary
rounding proof. If independent lattice vectors $v_1,\ldots,v_r$ have
norm at most $\lambda$, put $R=\sqrt r\lambda/2$.
Independent unbiased rounding of their real coordinates has expected
squared error at most $R^2$, so their sublattice has covering radius at
most $R$. For nonzero projected evaluation vector $e_V$, round the
point $2Re_V/\|e_V\|$. This gives
$\|v\|\leq3R$ and
$\langle v,e\rangle\geq R\|e_V\|\geq\|v\|\|e_V\|/3$.
The center with denominator $\|e_V\|^2$ would be wrong: already
$\Lambda=\mathbb Z$, $e=1/10$, $R=1/2$ gives center $10$ and
violates the claimed $3R$ norm bound. This repaired sufficient estimate
still requires the unpaid full-basis price.

## Controls and integrality

The native finite polynomial remains $\Delta(s)=9(s-7)/4096$.
The native cycle has $F=1/(1-2z)$ and $C=3$; its evaluated image
has rank one and its root persists. For the negative-three cycle, after
conjugation to the signed native map, $F=1/(1-2z^2)$ and $C=-9$.
Here the real sum is $9$, so $\Phi=0$. Positive real source bounds
fail, as do the raw positive-toll comparisons. For multiplier five,
$H_0$ in (5) becomes $\max(\log_2 5,1+\beta)$; the unit-profile
margin is negative for every $\rho<1$ because $4<5$.

The use of an ordinary integer is the nonzero integer size comparison in
(5), with one fixed ordinary magnitude $|C|$. A two-adic source has no
such bound, and separate finite realizers may grow with the tested order.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector/_index|exact evidence]]
replays (1)--(3), the full finite-tail identity, the convention error,
and the native and changed-multiplier controls.
