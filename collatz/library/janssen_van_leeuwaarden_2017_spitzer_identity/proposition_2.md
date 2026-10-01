---
name: library/janssen_van_leeuwaarden_2017_spitzer_identity/proposition_2
desc: Discrete maximum-transform identity, its finite-support application scope, and a displayed sign defect.
tags: []
sources: []
created: 2026-09-15T06:53:01Z
updated: 2026-09-15T06:53:01Z
---

# library/janssen_van_leeuwaarden_2017_spitzer_identity/proposition_2

***

For iid integer increments bounded below, let $S_j$ be their partial sums
and $M_n=\max(0,S_1,\ldots,S_n)$. Proposition 2, equation (1.4),
printed page 3, states

$$
\sum_{n\ge0}u^n\mathbb E[z^{M_n}]
=\exp\left(\sum_{j\ge1}\frac{u^j}{j}
\mathbb E[z^{\max(0,S_j)}]\right),\qquad |u|<1,\ |z|\le1.
$$

The source's reversed maximum has the same distribution. Its proof also
assumes the shifted increment generating function is analytic beyond the
unit disk; finite support satisfies that condition.

**Author observation, not a source assertion.** On page 8, (2.29) has the
wrong sign: the coefficient of $w^{-2}$ is $z-1$ on its left and $1-z$
on its right. Integration by parts in (2.28) also needs a minus sign.
Correcting both preserves the subsequent (2.31). The unchanged source
bytes are retained; no full-proof verification is claimed.
