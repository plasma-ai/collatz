---
name: berg_meinardus_1995_collatz_functional_equations/theorem_3
title: "Theorem 3 (p. 14): every entire solution of the functional equation (18) is constant"
desc: |
  Theorem 3 of Berg–Meinardus (1995), read on the page images with
  its proof: an entire function h with h(z^3) = h(z^6) + (1/3z) sum
  of lambda^nu h(lambda^nu z^2) is constant. The proof bounds the
  maximum modulus by a multiple of log r and ends with Cauchy's
  estimate; it was followed step by step. The theorem is not among
  the 1994 results that the paper reports.
tags: []
sources: []
created: 2026-12-05T07:05:00Z
updated: 2026-12-05T07:05:00Z
---

# Theorem 3 (p. 14): every entire solution of the functional equation (18) is constant

[[berg_meinardus_1995_collatz_functional_equations/_index|Source digest]]

***

## Statement

**Source.** L. Berg and G. Meinardus, *The 3n+1 Collatz Problem and
Functional Equations*, Rostock. Math. Kolloq. 48 (1995), 11–18. Theorem 3 is
on p. 14 and its proof runs from p. 14 to p. 15. The edition read is
identified on the
[[berg_meinardus_1995_collatz_functional_equations/_index|source card]].

**The theorem** (p. 14). Let $\lambda=e^{2\pi i/3}$. If $h$ is an entire
function and

$$
h(z^3)=h(z^6)+\frac1{3z}\sum_{\nu=0}^{2}\lambda^\nu h(\lambda^\nu z^2)
$$

(display (18)), then $h$ is constant. The print's words: "Every entire
solution of the functional equation (18) is constant." It has no further
hypothesis. Conversely every constant solves (18): it is the case $h_1=0$
of the solutions (19) on the
[[berg_meinardus_1995_collatz_functional_equations/conjecture_3|page of Conjecture 3]].

**Where it stands in the paper.** The print introduces it as "A first step
to an analytic discussion of the functional equation (18)". It is not one
of the results of the 1994 paper that this one reports:
[[lagarias_2003_annotated_bibliography_1/_index|Lagarias's annotation]]
(item 21) calls it the first new result, and the 1994 card's digest has no
such statement. Conjecture 3 concerns solutions holomorphic on the unit
disk; the theorem settles the smaller class of entire functions, where the
second solution $z/(1-z)$ of (19) does not live.

## Proof sketch

The print's proof (pp. 14–15) was followed step by step; in the corpus's
words it runs as follows. Write $M(r)$ for the maximum of $|h|$ on
$|z|\le r$. It is non-decreasing and attained on $|z|=r$.

1. For $r>1$, reading (18) on $|z|=r$ as an expression for $h(z^6)$ gives
   $M(r^6)\le M(r^3)+\frac1rM(r^2)\le2M(r^3)$, since each of the three
   terms of the sum is at most $M(r^2)\le M(r^3)$.
2. Applying step 1 to $r^{1/2},r^{1/4},\ldots$, all above 1, gives
   $M(r^6)\le2^{k+1}M(r^{3\cdot2^{-k}})$ for every integer $k\ge0$.
3. For $r>2^{1/3}$ take $k=1+[\log(3\log r)]$ with logarithms to the base 2.
   Then $3\log r<2^k\le6\log r$, so $r^{3\cdot2^{-k}}<2$ and
   $M(r^6)\le12M(2)\log r$.
4. Replacing $r^6$ by $r$: $M(r)\le2M(2)\log r$ for $r>4$. By Cauchy's
   estimate the $n$-th Taylor coefficient of $h$ at 0 is at most
   $M(r)/r^n$ in modulus, which tends to 0 for every $n\ge1$.

Each step is as printed, and no step uses anything outside the paper beyond
the maximum principle and Cauchy's estimate.

**Read depth.** Claims checked for the statement; the proof was read on the
page images of pp. 14–15 and followed step by step as above. This is one
reading by the page's author and not an independent review.

## Bears on

- [[../wiki/research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/neklyudov_index_twin_audit/_index|L269's Neklyudov index-twin audit lead]]
  asks what Berg–Meinardus contribute to the Hardy-space operator and the
  index bound of
  [[neklyudov_2021_functional_analysis_collatz/_index|Neklyudov (2021)]].
  This theorem is the 1995 paper's one new statement on the fixed-point
  equation of his operator $\mathcal F$: on entire functions its fixed
  space is the constants. It is a statement about one function class, with
  no operator, no index and no count of cycles, and Neklyudov does not cite
  the paper. It gives no support to the co-attribution that the lead
  weighs.
