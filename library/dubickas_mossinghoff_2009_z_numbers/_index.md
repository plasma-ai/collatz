---
name: dubickas_mossinghoff_2009_z_numbers
title: "Dubickas--Mossinghoff (2009): lower bounds for Z-numbers"
desc: |
  Section 1 poses the 4/3 termination problem and its rational-multiplication
  generalization. An explicit three-CT instance is equivalent to the 4/3 case.
tags:
- collatz_computation
sources: []
license: reserved
created: 2026-11-04T00:00:00Z
updated: 2026-11-04T01:55:22Z
---

# Dubickas--Mossinghoff (2009): lower bounds for Z-numbers

[[_index|..]]

***

Artūras Dubickas and Michael J. Mossinghoff, *Lower bounds for Z-numbers*,
Mathematics of Computation 78 (2009), 1837--1851.
[DOI](https://doi.org/10.1090/S0025-5718-09-02211-X);
[author-hosted published PDF](https://mif.vu.lt/~dubickas/files/dvifai/1znumbers.pdf).
The PDF records copyright American Mathematical Society, 2009. No
redistribution permission is established, and no PDF is retained.

Section 1 asks whether every positive starting integer terminates under

    n -> 4n/3       when n=0 modulo 3,
         (4n+1)/3   when n=2 modulo 3,
         STOP       when n=1 modulo 3.

The
[[../wiki/research/models_computation/ct_finite_orbits/four_thirds|three-transposition
argument]] consumes this exact formulation. It proves an equivalence, not
termination. Section 1 also asks about iteration of ceil(pn/q) restricted
to a nonempty proper subset of residue classes modulo q.

**Read scope.** Printed pages 1837--1838 were read as text; page 1837 was
also inspected visually. The remaining Z-number results are not consumed.

[Andrieu--Eliahou--Vivion, arXiv:2510.11723v2](https://arxiv.org/abs/2510.11723v2),
posted 7 April 2026, still presents this termination question as unresolved
(Question 3.12, page 14). Its proposed rational-base normality conjecture
would imply termination (Proposition 3.13). That page was read as text and
image. This is a source-version status check, not an exhaustive later search.
