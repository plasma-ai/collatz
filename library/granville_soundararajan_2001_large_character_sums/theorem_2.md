---
name: granville_soundararajan_2001_large_character_sums/theorem_2
title: "Theorem 2: on GRH every nonprincipal character sum up to x <= q is at most a smooth-number count"
desc: |
  On GRH, for a nonprincipal character chi mod q and 1 <= x <= q, the sum
  of chi(n) over n <= x equals Psi(x, y; chi) up to O(Psi(x, y)/(log log q)^2)
  for y >= (log q)^2 (log x)^2 (log log q)^12, and is
  << Psi(x, (log q)^2 (log log q)^20). Claims checked; proof read only for
  the hypothesis it uses.
tags: []
sources: []
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T06:50:42Z
---

# Theorem 2: on GRH every nonprincipal character sum up to x <= q is at most a smooth-number count

[[granville_soundararajan_2001_large_character_sums/_index|Source digest]]

***

## Statement

Use the source card's notation: $\Psi(x,y;\chi)$ sums $\chi(n)$ over the
$y$-smooth $n\le x$, and $\Psi(x,y)$ counts those $n$.

**Theorem 2** (p. 4). Assume GRH, and let $\chi$ be a nonprincipal character
mod $q$. If $1\le x\le q$ and $y\ge(\log q)^2(\log x)^2(\log\log q)^{12}$,
then

$$
\sum_{n\le x}\chi(n)=\Psi(x,y;\chi)+O\Bigl(\frac{\Psi(x,y)}{(\log\log q)^2}\Bigr).
$$

Further, for $1\le x\le q$,

$$
\Bigl|\sum_{n\le x}\chi(n)\Bigr|\ll\Psi\bigl(x,(\log q)^2(\log\log q)^{20}\bigr),
$$

and so $\sum_{n\le x}\chi(n)=o(x)$ when $\log x/\log\log q\to\infty$ as
$q\to\infty$. The implied constants are not made explicit.

The corpus consumes the second display and its consequence; the first is
recorded because the second is deduced from the same estimate.

## Proof pointer and use

**Read status: claims checked; proof not verified.** The statement was
checked clause by clause on the page image of arXiv v1, p. 4. The proof is
§ 8 (pp. 27–30): Lemmas 8.1 and 8.2 bound $\log L(s,\chi)$ and express it
through a short sum over prime powers when $L(z,\chi)$ has no zero to the
right of $\operatorname{Re}z=\sigma_0$ in a rectangle; the Riemann
hypothesis for $L(s,\chi)$ gives $\sigma_0=1/2$; the section then derives
an estimate (8.4), from which the first part follows with
$y=(\log q)^2(\log x)^2(\log\log q)^{12}$ and the second with
$y=(\log q)^2(\log\log q)^{14}$ and the smooth-number Lemma 3.7 (p. 30). The proof was read only for the
hypothesis it uses; the
[[granville_soundararajan_2001_large_character_sums/_index|source digest]]
records why the statement holds without assumption, a reading that is the
corpus's own and not independently reviewed.

[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]]
uses the second display, for every nonprincipal character mod $D$, in the
count-control part (b) of its row 3; a bound valid for all such characters
meets the orthogonality barrier recorded there.
