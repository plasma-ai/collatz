---
name: caravenna_2005_positive_local_limit/theorem_2
desc: |
  Theorem 2 on printed page 2: a uniform conditioned local limit on
  a translated lattice. The Bernoulli tilt meets the hypotheses,
  but the additive error does not supply a bounded-height ballot bound.
tags: []
sources: []
created: 2026-09-15T08:47:00Z
updated: 2026-10-07T19:24:19Z
---

# caravenna_2005_positive_local_limit/theorem_2

***

The [held source](./_index.md), printed page 2, Theorem 2, assumes
span one and $S_n/a_n$ converging to a standard normal law without
additional centering. With support $b+\mathbb Z$ and
$\mathcal C_n=\{S_1>0,\ldots,S_n>0\}$, its statement specializes to

$$
a_n\mathbb P(S_n=bn+j\mid\mathcal C_n)
=\varphi^+((bn+j)/a_n)+o(1),\qquad j\in\mathbb Z,
$$

uniformly in $j$, where $\varphi^+(u)=u e^{-u^2/2}1_{u\ge0}$.
The source omits a separate lattice proof, referring to modifications
of its Theorem 1 argument. Only the statement is checked here.

For the survival tilt, take $b=-\beta$ and
$a_n=\sqrt{\beta(1-\beta)n}$. This is a translated lattice of span
one even when $\beta$ is irrational. At bounded positive heights the
display's main term is $O(n^{-1/2})$; its stated $o(1)$ error does
not control that scale. The
[[../wiki/research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/positive_walk_toolkit|direct toolkit proves the required uniform endpoint bound and renewal expansion]]
(author-recorded) without importing a sharper source remainder.
