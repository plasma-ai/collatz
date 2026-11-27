---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/finite_geometry
title: Finite source geometry with the lift scale retained
desc: Quotient-body rounding, conditional minima pricing and an exact slicing lemma retain their finite content without a cheap-direction converse.
tags: []
sources: []
created: 2026-10-27T09:21:54Z
updated: 2026-10-27T09:21:54Z
---

# Finite source geometry with the lift scale retained

These elementary author-recorded statements clarify the optional lattice
route in the [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/_index|whole-target sketch]]. The
[[theory/g1_tower/L3504_volume_confinement_rank/_index|cheap-rank inference]] fails; the finite facts below do not use it.

## Literal fibers and rounding

Let $S$ be a rational real vector space of source coefficient tuples
satisfying every original contact equation, and let $\Lambda_S$ be its
integer-point lattice. The numerator truncation is a linear function of
the tuple. Equip $S$ with the literal graded norm $U_b$ from
[[theory/g1_tower/L3498_graded_source_ceiling/_index|L3498]]. Let $\Phi:S\to V$ be the actual cleared evaluation map,
where $V$ is the space of real bank polynomials of degree at most $D$.
Assume the image lattice $\Lambda=\Phi(\Lambda_S)$ has full rank
$D+1$. This is a hypothesis on this map, not a consequence of an unrelated
formal column-rank calculation.

The quotient norm

$$
\|R\|_b=\min_{\Phi(A)=R}U_b(A)
$$

is attained: a minimizing sequence can be restricted to a compact norm
ball, and the fiber is closed. It is positive for nonzero $R$ and has
the usual norm properties. It is not a free endpoint gauge.

The fiber lattice $\Lambda_0=\Lambda_S\cap\ker\Phi$ has full
rank in $\ker\Phi\cap S$ by rationality. Write $\rho_0$ for its
covering radius in $U_b$. For $R\in\Lambda$, choose an integer
lift $A_0$ and a minimizing real lift $A_*$. A lattice element
$\lambda\in\Lambda_0$ can be chosen with
$U_b(A_*-A_0-\lambda)\le\rho_0$. The lift $A_0+\lambda$ then
has cost at most $\|R\|_b+\rho_0$. This additive covering-radius
cost is not optional.

## Conditional minima pricing and confinement

Let the known bank ball be $a+2^\sigma\mathbb Z_2$, choose
$0\le K\le\sigma$, and set

$$
\Lambda^{(K)}=\{R\in\Lambda:R(a)\equiv0\pmod{2^K}\}.
$$

Its index in $\Lambda$ is at most $2^K$, since evaluation modulo
$2^K$ is a homomorphism. Suppose $r_0=2^K-\rho_0>0$, and let
$\mathcal K=\{R:\|R\|_b<r_0\}$ with successive minima
$\nu_1\le\cdots\le\nu_{D+1}$ relative to $\Lambda^{(K)}$.
Every lattice point of this body has an integer lift of cost below $2^K$.

If an integer $N\in[1,b]$ lies in the known bank ball, then
$2^K\mid R(N)$. The literal inequality $|R(N)|\le U_b(A)$
forces $R(N)=0$ for every such cheap lift. In particular all points
of $\Lambda^{(K)}\cap\mathcal K$ lie in the hyperplane
$H_N=\{R:R(N)=0\}$, and $\nu_{D+1}\ge1$.

Conversely, any finite family of such cheap lifts with no common integer
root in $[1,b]$ excludes that bound. In particular $D+1$ independent
polynomials suffice: their real span contains the constant polynomial.
Thus $\nu_{D+1}<1$ is a sufficient exclusion criterion.

For clarity, the minima-pricing step can be stated conditionally on the
usual minima-product bound

$$
\nu_1\cdots\nu_{D+1}\operatorname{vol}\mathcal K
\le2^{D+1}\det\Lambda^{(K)}.                                  \tag{M}
$$

Writing $X=\operatorname{vol}\mathcal K/(2^{D+1}\det\Lambda^{(K)})$,
(M) implies $\nu_{D+1}\le1/(X\nu_1^D)$. A direction at this
scale has a literal lift of cost at most

$$
\frac{r_0}{X\nu_1^D}+\rho_0+\epsilon
$$

for every $\epsilon>0$. The factor $r_0$ must remain. If a realizer
exists, the further consequence is only
$\nu_1\cdots\nu_D\le1/X$, since $\nu_{D+1}\ge1$.
It does not put each of these minima below one; L3504 refutes that inference.
No application of (M) alone gives an H1-specific bound on any quantity here.

## Exact slicing lemma

Let $\Lambda$ be a full lattice, $\mathcal K$ a bounded open convex
symmetric body, and $\ell(\Lambda)=d\mathbb Z$ for a nonzero
linear form and $d>0$. Put $H=\ker\ell$,
$w=\sup_{P\in\mathcal K}\ell(P)$, and let $\tau$ be the
covering radius of $\Lambda\cap H$ in the gauge of $\mathcal K\cap H$.
If $\Lambda\cap\mathcal K\subset H$ and $\tau<1$, then

$$
d\ge(1-\tau)w.
$$

Otherwise choose $\tau'>\tau$ with $d<(1-\tau')w$,
$\mu\in\Lambda$ with $\ell(\mu)=d$, and $P\in\mathcal K$
with $\ell(P)>d/(1-\tau')$. Set $s=d/\ell(P)<1-\tau'$ and
$Q=sP$. Since $\mu-Q\in H$, some $\eta\in\Lambda\cap H$
has $(\mu-Q)-\eta\in\tau'(\mathcal K\cap H)$. Hence
$\mu-\eta\in(s+\tau')\mathcal K\subset\mathcal K$ while
$\ell(\mu-\eta)=d\ne0$, a contradiction.

Applied to evaluation at $N\in[1,b]$, the quotient-norm inequality
$|R(N)|\le\|R\|_b$ gives $w_N\le r_0$. The resulting divisor
estimate is comparable to the width only if $\tau_N$ is bounded
uniformly below one. Mere confinement, rank or volume excess does not give
that hypothesis, nor does it control the divisor's dyadic part at a
nonrealizer.

Finally, a nonzero integer polynomial with all coefficients of one sign
has no positive root. If its exact value at $b$ is smaller than its
certified dyadic divisor, it excludes every bank in $[1,b]$. This is a
sufficient sign construction, not a requirement on every useful source.
The missing arbitrary-H1 input remains a quantitatively cheap family with
root separation; the absence of a realizer does not by itself provide
these finite geometric estimates.
