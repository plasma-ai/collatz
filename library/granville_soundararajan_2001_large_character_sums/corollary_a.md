---
name: granville_soundararajan_2001_large_character_sums/corollary_a
title: "Corollary A: character sums are o(x) once log x / log log q tends to infinity, and that range is best possible"
desc: |
  On GRH, the sum of a nonprincipal character mod q up to x is o(x) when
  log x / log log q tends to infinity; without any hypothesis, for each
  fixed A > 0 and every prime q some nonprincipal character mod q has a
  sum >>_A x at x = (log q)^A. Claims checked; proofs not verified.
tags: []
sources: []
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T06:50:42Z
---

# Corollary A: character sums are o(x) once log x / log log q tends to infinity, and that range is best possible

[[granville_soundararajan_2001_large_character_sums/_index|Source digest]]

***

## Statement

**Corollary A** (p. 2). Two parts.

1. Assuming GRH, $\sum_{n\le x}\chi(n)=o(x)$ for nonprincipal characters
   $\chi$ mod $q$ whenever $\log x/\log\log q\to\infty$ as $q\to\infty$.
2. This is best possible: for each fixed $A>0$ and every prime $q$ there is
   a nonprincipal character $\chi$ mod $q$ with
   $\bigl|\sum_{n\le x}\chi(n)\bigr|\gg_A x$, where $x=(\log q)^A$.

The paper puts "best possible" in quotation marks and reads it in the sense
of part 2 (p. 2).

## Proof pointer and use

**Read status: claims checked; proofs not verified.** The statement was
checked clause by clause on the page image of arXiv v1, p. 2. Part 1 is the
last clause of
[[granville_soundararajan_2001_large_character_sums/theorem_2|Theorem 2]]
(p. 4), and its hypothesis is that theorem's. Part 2 follows from Theorem 3
(p. 5), which takes no hypothesis: for large $q$ and $\log x$ up to about
$(\log\log q)^2/(\log\log\log q)^2$ it produces characters whose sum up to
$x$ points in any prescribed direction with size about
$\Psi(x,\log q;\chi_0)$, which for prime $q$ is about
$x\,\rho(\log x/\log\log q)$, with $\rho$ Dickman's function (p. 5). Theorem 3's proof
(§ 7) was not read. The
[[granville_soundararajan_2001_large_character_sums/_index|source digest]]
records why part 1 holds without assumption, a reading that is the
corpus's own and not independently reviewed.

[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]]
cites both parts in the count-control part (b) of its row 3: part 1 for
the range of per-character cancellation on initial intervals, part 2 for
the fact that at length $(\log q)^A$ some character mod a prime $q$ has no
cancellation, so no bound valid for every character is $o(x)$ there.
