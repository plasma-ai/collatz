---
name: theory/g2_divergence/pole_excursions/L4631_constant_offset_two_block_closure/_proof
title: "Constant-offset two-block closure \u2014 argument"
desc: "Exact rotation classification, original guard, inverse identity and full prefix price."
tags: []
sources: []
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# Constant-offset two-block closure — argument

Write $\tau=(1-\alpha)/2$ and
$c_k=(3^k-2^k)/2^{k+1}$. For an input block $1^d0$ and output
$1^{d-k_d}01^{k_d}$, direct composition in the coordinate $x+1$ gives

$$
\gamma'=\frac{3^d}{2^{d+1}}\gamma+\tau+c_{k_d}.
$$

For constant $\gamma$, the two fixed-point equations are

$$
\gamma=-8(\tau+c_{k_2})
=-\frac{16}{11}(\tau+c_{k_3}),\qquad
9\tau=2c_{k_3}-11c_{k_2}.
$$

Set $m_d=d-k_d$. Between adjacent output zeros the run has length
$k_d+m_{d'}$. For all four transitions to stay in $\{2,3\}$, it is
necessary and sufficient that $m_3-m_2\in\{0,1\}$.
If the difference is one, $k_2=k_3=k$ and $\tau=-c_k$.
Since $0<\alpha\le1$ requires $0\le\tau<1/2$, only $k=0$ remains:
$\alpha=1$, $\gamma=0$.

If the difference is zero, write $m_2=m_3=m\in\{0,1,2\}$.
Using $c_0=0,c_1=1/4,c_2=5/8,c_3=19/16$ in the displayed equation,
only $m=2$ gives $0\le\tau<1/2$. It gives
$\tau=1/18$, $\alpha=8/9$, $\gamma=-4/9$ and
$(k_2,k_3)=(0,1)$. This exhausts the twelve possible rotation pairs.

The second map is $F(x)=(8x-5)/9$. The input block maps are
$(9x+5)/8$ and $(27x+19)/16$. Each maps an ordinary integer to
$4\pmod9$ whenever its literal block occurs. Thus after at least one
whole input block, $F(x)$ is integral. The guard is not being inferred
at the original initial cut from an infinite future alone.
For positive odd $x\equiv4\pmod9$, $F(x)>0$ has literal word $110$
and $T^3(F(x))=x$. This follows either by the three direct parity checks
or by the inverse identity $T_{110}(F(x))=(9F(x)+5)/8=x$ together
with ordinary integrality at every step.

On a divergent ordinary input, finite completion obeys
$\kappa(T^t n)=P_n(t)\kappa(n)$ and
$\kappa(F(x))=(8/9)\kappa(x)$. Each input block has multiplier
at least $9/8$. Hence a nonempty whole-block prefix from an original
source in this language gives

$$
\frac{\kappa(F(T^t n))}{\kappa(n)}
=\frac89 P_n(t)\ge1.
$$

This inverse merge is therefore not a strictly cheaper original
completion. A changed earlier entrance would have to pay its own whole
prefix. The argument does not classify nonconstant offsets or other
finite-state affine banks.

With the unchanged map $F$ and word $110$, the $3x-1$ endpoint is
$x-5/4$, so the identity fails. For $5x+1$ the linear coefficient is
$25/9$ rather than one. The literal positive guard and the original
prefix price are essential; formal coefficient closure alone supplies
neither an ordinary infinite source nor strict descent.
