---
name: tao_2019_almost_all_orbits/theorem_1_3
desc: |
  Tao Theorem 1.3: logarithmic-density-one almost bounded minima, with the original Col convention.
tags: []
sources:
  - https://arxiv.org/abs/1909.03562v7
created: 2026-09-11T00:00:00Z
updated: 2026-10-05T06:03:24Z
---

# tao_2019_almost_all_orbits/theorem_1_3

***

Source: Terence Tao, *Almost all orbits of the Collatz map attain almost
bounded values*, arXiv:1909.03562v7, 16 July 2026. The
[held PDF](tao_2019_almost_all_orbits.pdf) is identified byte-for-byte on the
[source card](_index.md). All page numbers below are both printed and
one-based file pages. The 2022 publisher edition has not been compared.


## Statement and definitions

Tao's notation is $\mathbb N=\{0,1,2,\ldots\}$ and
$\mathbb N+1=\{1,2,3,\ldots\}$. On the positive integers, the map is

$$
\operatorname{Col}(N)=
\begin{cases}
3N+1,&N\text{ odd},\\
N/2,&N\text{ even}.
\end{cases}
$$

The orbit minimum includes the starting value:

$$
\operatorname{Col}_{\min}(N)
=\min\{N,\operatorname{Col}(N),\operatorname{Col}^{2}(N),\ldots\}
=\inf_{n\in\mathbb N}\operatorname{Col}^{n}(N).
$$

These definitions are on page 1. Definition 1.2 on page 2 assigns a finite,
nonempty set $R\subseteq\mathbb N+1$ the logarithmic sampling law

$$
\mathbb P(\mathbf{Log}(R)\in A)
=\frac{\sum_{N\in A\cap R}1/N}{\sum_{N\in R}1/N},
\qquad A\subseteq\mathbb N+1.
$$

The logarithmic density of $A$ is the following limit, when it exists:

$$
\lim_{x\to\infty}
\frac{\sum_{N\in A\cap[1,x]}1/N}
     {\sum_{N\in(\mathbb N+1)\cap[1,x]}1/N}.
$$

A property holds for almost all positive integers in this source if it holds
on a set of logarithmic density one.

**Theorem 1.3 (page 3).** For every function
$f:\mathbb N+1\to\mathbb R$ satisfying
$\lim_{N\to\infty}f(N)=+\infty$, one has

$$
\operatorname{Col}_{\min}(N)<f(N)
$$

for almost all $N\in\mathbb N+1$ in the sense of logarithmic density.

The quantified function is arbitrary subject to that limit: the theorem
imposes neither monotonicity nor positivity at every input. Its density-one
conclusion is for each such function; no single exceptional set uniform over
all functions is specified. The conclusion uses strict $<$; the abstract on
page 1 instead states the weaker $\leq$ form. No bound on the time at which
the orbit attains the value is supplied by this statement.

## Conventions and consumer scope

Page 3 also defines the shortcut map $\operatorname{Col}_2$ to be
$(3N+1)/2$ on odd $N$ and $N/2$ on even $N$, and explicitly states
$\operatorname{Col}_{\min}(N)=(\operatorname{Col}_2)_{\min}(N)$.
Here $\operatorname{Col}_2$ is the source's name for the shortcut map, not
an assertion that it is the second iterate at every input. This is a
source-stated convention comparison; no proof of it is audited here.

[[../math/theory/g2_divergence/b2/L437_tao_grade_boundary/_index|L437 uses the
almost-bounded-values conclusion in its witness clauses]]. Its
[Step 3 of (alpha-3)](../../math/theory/g2_divergence/b2/L437_tao_grade_boundary/_proof.md)
imports this theorem through a convention bridge. The source's map and
quantifiers are pinned above; L437's model transfer, logarithmic-density
translation and proof remain separate consumer work. This extraction does
not replace or independently verify that argument.

The relationship of
[[../math/theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433's Ax4/Ax5 interface]]
and [[../math/theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434's mechanism
inventory]] to the source is contextual here: Theorem 1.3 does not assert a
conclusion for every abstract member of their class. No claim about all
positive integers or natural density is substituted for its logarithmic
almost-all conclusion.

## Reading coverage and proof pointer

**Read status: claims checked; proof not verified.** The statement on page 3
and the definitions on pages 1–2 were compared clause by clause with the held
page images, including the domains, quantifier order, strict inequality,
time zero and exact harmonic normalization. The source-stated shortcut
comparison on page 3 was also checked as a statement. This is author
statement checking, not independent acceptance.

Page 9 points to Section 3 for the deduction of Theorem 1.6, and hence
Theorem 1.3, from Proposition 1.11. This identifies the source's proof route;
it is not a verification of Proposition 1.11 or of the deduction. The
proofs, Remark 1.4's threshold reformulation, and any further strengthening
are outside this extraction. In particular, this statement check does not
retire [[../math/theory/wall/wallb/d4_d5/L302_tao_mechanism/_index|L302's source fence
or its stale verification]].
