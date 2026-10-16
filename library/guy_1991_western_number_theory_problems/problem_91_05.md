---
name: guy_1991_western_number_theory_problems/problem_91_05
title: "Problem 91:05 (p. 10): prolonging Sidon sequences, dense infinite Sidon sequences and Sidon subsequences"
desc: |
  Erdős's four 1991 Sidon questions: can a finite Sidon sequence be
  prolonged to a perfect difference set, or to one with a_n < (1+o(1))n^2;
  is there for each ε an infinite Sidon sequence with a_n < n^(2+ε); and
  does every n-term sequence contain a Sidon subsequence of (1+o(1))n^(1/2)
  terms.
created: 2026-10-08T14:17:40Z
updated: 2026-10-08T14:17:40Z
---

***

## Statement

**Problem 91:05** (p. 10), attributed "(Paul Erdős)", on a Sidon sequence
$a_1<a_2<\ldots<a_k$, that is, one whose sums $a_i+a_j$ are all distinct
(the definition of 91:04, p. 9). It asks four questions.

1. *Perfect difference sets*, quoted as printed: "Can it be prolonged to a
   **perfect difference set**, i.e.,
   $a_1<a_2<\ldots<a_k<a_{k+1}<\ldots<a_{p+1}=p^2+p+1$ so that the
   differences $a_u-a_v$, $1\le u,v\le p+1$, $u\ne v$, represent every
   nonzero residue mod $p^2+p+1$ exactly once?" The print does not say
   whether $p$ is a prime, a prime power or any integer.
2. *Asymptotically densest prolongation*, quoted as printed: "I could not
   even decide if it can be prolonged to
   $a_1<a_2<\ldots<a_k<a_{k+1}<\ldots<a_n$, $a_n<(1+o(1))n^2$, i.e., if it
   can be made as dense as possible asymptotically." The $o(1)$ is as
   $n\to\infty$, so the prolongation is an infinite Sidon sequence beginning
   with the given terms.
3. *Dense infinite Sidon sequences*, quoted as printed: "Is it true that for
   every $\epsilon>0$ there is an infinite Sidon sequence $a_n<n^{2+\epsilon}$
   for $n>n_0(\epsilon)$ ?" As worded, the sequence may depend on
   $\epsilon$. The item reports two results without proof: Rényi and Erdős
   proved, citing Halberstam and Roth, *Sequences* (Oxford, 1966), p. 111,
   Theorem 2, that there is a sequence with $a_n<n^{2+\epsilon}$ for which
   every $t$ has at most $k$ representations $a_i+a_j=t$ (the print does
   not say how $k$ depends on $\epsilon$); and Ajtai, Komlós and Szemerédi
   proved that there is a Sidon sequence with $a_n<cn^3/\ln n$.
4. *Sidon subsequences*, quoted as printed: "Let $a_1<\ldots<a_n$ be any
   sequence of integers. Is it true that it contains a Sidon subsequence
   $a_{i_1},\ldots,a_{i_m}$ with $m=(1+o(1))n^{\frac12}$ ? Komlós, Sulyork
   [sic] & Szemerédi proved this with $m>cn^{\frac12}$."

**Source.** *Western Number Theory Problems, 1991-12-19 & 22*, edited by
Richard K. Guy (Department of Mathematics and Statistics, The University of
Calgary; dated 92-08-20), problem 91:05, printed p. 10. The edition is
identified in the
[[guy_1991_western_number_theory_problems/_index|source digest]].

**Read depth.** Claims checked: the four questions and the three reported
results were read clause by clause on the page image. The reported results
are cited, not proved, in the set and were not checked against their
sources here. Nothing here is independently reviewed.

## Proof pointer

None. The set poses the questions; the reported results are attributed to
their authors without proof.

## Dependencies

None.
