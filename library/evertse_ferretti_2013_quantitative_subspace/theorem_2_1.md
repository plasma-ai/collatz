---
name: evertse_ferretti_2013_quantitative_subspace/theorem_2_1
title: "Theorem 2.1: large-parameter absolute subspace count"
desc: "The explicit large-Q count with its full determinant, height, dimension and saving dependence."
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Theorem 2.1: large-parameter absolute subspace count

[[evertse_ferretti_2013_quantitative_subspace/_index|Source and edition]]

***

## Statement

Assume all the
[[evertse_ferretti_2013_quantitative_subspace/definitions|common twisted-height hypotheses (2.4)–(2.10)]],
including $n\ge2$, fixed $K,\mathcal L,c$, $0<\delta\le1$ and $R\ge r$.
Write

$$
C_0=\max\{H_{\mathcal L}^{1/R},n^{1/\delta}\},\qquad
S_Q=\{x\in\overline{\mathbb Q}^{n}:
H_{\mathcal L,c,Q}(x)\le\Delta_{\mathcal L}^{1/n}Q^{-\delta}\}.
$$

There is a list of proper $\overline{\mathbb Q}$-linear subspaces
$T_1,\ldots,T_{t_0}$ defined over $K$, with

$$
t_0\le 10^6\,2^{2n}n^{10}\delta^{-3}
 \log(3\delta^{-1}R)\log\bigl(\delta^{-1}\log(3R)\bigr),
$$

such that **for every real $Q\ge C_0$, some $T_i$ contains the entire
set $S_Q$**. The finite list is chosen before $Q$; the index can depend on
$Q$, but not on the point at that $Q$. Endpoint equality $Q=C_0$ is
included. The ambient domain is all algebraic vectors, not just $K^n$.

The count contains no separate $[K:\mathbb Q]$ or support-size parameter.
This does not remove coefficient costs: the actual forms determine the
height, $H_{\mathcal L}$, $\Delta_{\mathcal L}$ and the output spaces.
The theorem gives no numerical heights of all those spaces and no upper
bound on $Q$ or on the heights of all solutions. Reapplying it with new
forms, weights or dimension yields a new list.

## Coverage and dependencies

**Read status: claims checked; proof not verified.** The journal statement,
printed p 520 (file 8), (2.16)–(2.18), and all definitions (2.4)–(2.15) were
checked clause by clause on page images. The distinction between $Q\ge C_0$
here and $Q<C_0$ in
[[evertse_ferretti_2013_quantitative_subspace/theorem_2_2|Theorem 2.2]]
is retained.

The proof on pp 528–529 (files 16–17) derives this from
[[evertse_ferretti_2013_quantitative_subspace/theorem_2_3|Theorem 2.3]]
and Proposition 4.2's large-parameter gap principle. That short deduction
was read for its quantifiers; the long proof of Theorem 2.3 was not verified.
The small-Q single-space defect concerns Theorem 2.2 and Proposition 4.4;
it is not used in this large-Q deduction and gives no counterexample here.

The preceding paragraph of the source restates the earlier
[[evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_2_1|two-author result]].
Its threshold is not substituted for the exact selected 2002 preprint's
threshold, and its citation does not establish journal-version identity.
