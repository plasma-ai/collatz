---
name: theory/models_computation/tao_power_rate/notation
title: "Offset, size and stopped-triangle notation"
desc: "Definitions of the joint Fourier hypothesis, black triangles, and the stopped crossing depths used in the power-rate argument."
tags: []
sources: []
created: 2026-10-24T10:51:25Z
updated: 2026-10-24T13:16:06Z
---

# Offset, size and stopped-triangle notation

***

All logarithms are natural unless a base is displayed. The Syracuse map on
positive odd integers is $\operatorname{Syr}(N)=(3N+1)/2^{v_2(3N+1)}$;
$\operatorname{Syr}_{\min}$ includes time zero. Put
$T_x(N)=\inf\{k\geq0:\operatorname{Syr}^k(N)\leq x\}$ and
$\operatorname{Pass}_x(N)=\operatorname{Syr}^{T_x(N)}(N)$ when the time is finite.

## Offset and size

Let $a_i$ be independent with $\Pr(a_i=a)=2^{-a}$ for integers $a\geq1$.
Write $A_j=a_1+\cdots+a_j$, $S_j=A_j\log2-j\log3$, and $\mu=\log(4/3)>0$.
The forward affine offset is

$$F_k(a)=\sum_{i=1}^k3^{k-i}2^{-(a_i+\cdots+a_k)}.$$

Thus an actual valuation word satisfies
$\operatorname{Syr}^k(N)=3^k2^{-A_k}N+F_k(a)$, and $0<F_k\leq C3^k$.
Reverse the word to obtain the equally distributed pair

$$X_n=\sum_{j=1}^n3^{j-1}2^{-A_j}\pmod{3^n},\qquad A_n.$$

The size-twisted exponential Fourier hypothesis **(H)** is the existence of
$C,\gamma>0$ such that for all $n\geq1$,

$$\sup_{3\nmid\xi,\ \tau\in\mathbb R}
 \left|\mathbb E\exp(-2\pi i\xi X_n/3^n+i\tau A_n)\right|
 \leq Ce^{-\gamma n}.$$

This is an open hypothesis. For a complex measure $\lambda$ on
$\mathbb Z/3^n\mathbb Z$, use the full-sum norm
$\|\lambda\|_1=\sum_r|\lambda(r)|$. Let $P_{m,n}$ project it to level $m$
and lift uniformly back to level $n$:

$$P_{m,n}\lambda(r)=3^{m-n}\sum_{s\equiv r\ (3^m)}\lambda(s),\qquad
 \operatorname{Osc}_{m,n}(\lambda)=\|\lambda-P_{m,n}\lambda\|_1.$$

## Black triangles and marked crossings

Fix $0<\epsilon<1/100$ and $3\nmid\xi$. For
$1\leq j\leq\lfloor n/2\rfloor$ and $l\in\mathbb Z$ put

$$\vartheta(j,l)=\left\{\xi3^{2j-2}2^{1-l}/3^n\right\},$$

where braces mean the centered representative modulo one. A point is black
when $|\vartheta|\leq\epsilon$, and is white otherwise. Modular inverses give
the powers of two. Tao's Section 7 lemma *Structure of black set* expresses
this set as disjoint maximal lattice triangles

$$\Delta_i=\{(j,l):j\geq j_i,\ l\leq l_i,
 (j-j_i)\log9+(l_i-l)\log2\leq s_i\},$$

with top-left corner $(j_i,l_i)$ and

$$N_i=n-2j_i+2,\quad \vartheta(j_i,l_i)=\rho_i/3^{N_i},\quad
 s_i=N_i\log3-\log|\rho_i|+\log\epsilon.$$

Here $\rho_i$ is odd and prime to three. For sufficiently small fixed
$\epsilon$, distinct triangles and the right boundary have a gap at least
$\frac1{10}\log(1/\epsilon)$. This is the geometric input from
[[../library/tao_2019_almost_all_orbits/black_triangle_geometry|Tao's black-set and stopped-crossing lemmas]].
The fixed-depth arithmetic budget uses only disjointness and maximality;
the mixing bridge uses the separation as well.

Pair the $a_i$ into $b_j=a_{2j-1}+a_{2j}$, so
$\Pr(b_j=b)=(b-1)2^{-b}$ for $b\geq2$, and set $B_j=\sum_{h\leq j}b_h$.
The marked points are $(j,B_j)$ with $b_j=3$. Their successive increments
$(J,L)$ are independent, with means $(4,16)$ and an exponential moment.
The initial artificial point is $(0,0)$.

The stopped exploration takes the first black marked point as its first
entry. After entering a triangle with top $l_i$, it ignores further entries
until the walk first rises above $l_i$, and then takes the next black marked
point. Stop new entries at horizontal coordinate $\lfloor n/2\rfloor$.
Write $R_n$ for their number, $e_i$ for entry height, and
$u_i=(l_i-e_i)\log2$ for the remaining vertical depth in logarithmic units.
Then $e_i>l_{i-1}$ and $0\leq u_i\leq s_i$.

A stopped chain means a chain produced by this rule from a finite possible
sequence of the $b_j$; no probability lower bound is imposed. Let $W_n$ be
the number of white marked points up to the horizontal horizon. The paired
character argument gives

$$|\Phi_n(\xi,\tau)|\leq\mathbb E e^{-\epsilon^3 W_n}.$$

Indeed, conditioning on all pair sums fixes the size twist, and each pair
with sum three contributes a cosine of $\pi\vartheta(j,B_j)$ in absolute
value. A white marked pair therefore contracts by at most $e^{-\epsilon^3}$.
For odd $n$, condition also on the final unpaired increment and discard its
unit-modulus factor.

The constant **20** in the sparse-chain statement is a convenient fixed
height-span bound. Among the first $\lfloor n/2\rfloor+1$ holding increments
the expected total height is $8n+O(1)$; Chernoff gives total height at most
$18n$ outside $Ce^{-cn}$. Every encountered top lies at most
$n\log_2 3$ above its entry, so the span of all tops is at most $20n$ on
that event, for all sufficiently large $n$.

For the mixing application,
[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|L1154 gives a stronger absolute-height reduction]]:
the original pair sum $B_{\lfloor n/2\rfloor}$ is at most $(21/10)n$
outside an exponential exception, so every actual top is below $4n$.
The relative-span formulation of (SC) remains a sufficient stronger
premise; this reduction supplies a separate criterion for the probability
argument.
