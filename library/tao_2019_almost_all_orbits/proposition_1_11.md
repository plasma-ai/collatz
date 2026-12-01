---
name: tao_2019_almost_all_orbits/proposition_1_11
desc: |
  Tao Proposition 1.11: stabilisation of the first passage of the Syracuse orbit below a threshold, for logarithmically distributed starts, with the convention for an orbit that never passes.
tags: []
sources:
  - https://arxiv.org/abs/1909.03562v7
created: 2026-12-01T11:19:04Z
updated: 2026-12-01T11:19:04Z
---

# tao_2019_almost_all_orbits/proposition_1_11

***

Source: Terence Tao, *Almost all orbits of the Collatz map attain almost
bounded values*, arXiv:1909.03562v7, 16 July 2026. The
copy read is identified on the
[source card](_index.md). All page numbers below are both printed and
one-based file pages. The 2022 publisher edition has not been compared.

## Definitions

$\operatorname{Syr}$ is the Syracuse map on the odd positive integers:
$\operatorname{Syr}(N)$ is the largest odd divisor of $3N+1$ (page 4). For a finite
nonempty set $R$ of positive integers, $\mathbf{Log}(R)$ is a random
variable with values in $R$ and probabilities proportional to $1/N$
(Definition 1.2, page 2).

For a threshold $x\geq1$ and an odd positive integer $N$, page 8 defines
the first passage time

$$
T_x(N)=\inf\{n\in\mathbb N:\operatorname{Syr}^n(N)\leq x\},
$$

with $T_x(N)=+\infty$ when $\operatorname{Syr}^n(N)>x$ for every $n$, and
the first passage location

$$
\operatorname{Pass}_x(N)=\operatorname{Syr}^{T_x(N)}(N),
$$

with the convention $\operatorname{Syr}^{\infty}(N)=1$. So
$\operatorname{Pass}_x(N)$ is the first term of the Syracuse orbit of $N$
in $[1,x]$, and it is 1 when there is none. The constant is

$$
\alpha=1.001. \tag{1.18}
$$

## Statement

**Proposition 1.11, pages 8 and 9.** For $y$ such that
$[y,y^\alpha]$ contains an odd positive integer, let $\mathbf N_y$ have
the distribution of $\mathbf{Log}$ on the odd positive integers of
$[y,y^\alpha]$. There is an absolute constant $c>0$ such that, for all
sufficiently large $x$,

$$
\mathbb P\bigl(T_x(\mathbf N_y)=+\infty\bigr)\ll x^{-c}
\qquad(y=x^\alpha,\ x^{\alpha^2}), \tag{1.19}
$$

$$
d_{\mathrm{TV}}\bigl(\operatorname{Pass}_x(\mathbf N_{x^\alpha}),
\operatorname{Pass}_x(\mathbf N_{x^{\alpha^2}})\bigr)\ll\log^{-c}x. \tag{1.20}
$$

The implied constants are absolute. The total variation distance is that
of (1.9), page 6, the sum of the absolute differences of the two laws,
with no factor of one-half, as recorded on the page of
[Proposition 1.14](proposition_1_14.md).

Two points of the statement matter to a consumer.

- **The convention at infinity.** A start whose orbit never passes below
  $x$ is sent to 1. The law of $\operatorname{Pass}_x$ therefore has an
  atom at 1 that is not a real landing; (1.19) bounds its mass.
- **What is compared.** (1.20) compares the laws of the landing places of
  two families of starts. It says nothing of the time $T_x$ at which a
  start lands, nor of the exponents met on the way.

## Reading coverage and proof pointer

**Read status: claims checked; proof not verified.** The definitions of
$T_x$ and $\operatorname{Pass}_x$, the convention at infinity, the
constant (1.18) and the two displays (1.19) and (1.20), with their ranges
and the dependence of the constants, were compared with the page images
of pages 8 and 9 on 2026-12-01. This is author statement checking, not
independent acceptance.

The proof is in Section 5 of the paper, which derives the proposition
from Proposition 1.9 and [Proposition 1.14](proposition_1_14.md). It was
not read.

The statement is consumed by
[[../wiki/theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527, for a first passage with a clock]]:
that claim iterates (1.20) along the thresholds $Y^{\alpha^j}$, as
Section 3 of the paper does for Theorem 1.6, and adds a count of the
steps and of the gaps on each passage. The addition is that claim's own
argument and is not covered by the reading recorded here.
