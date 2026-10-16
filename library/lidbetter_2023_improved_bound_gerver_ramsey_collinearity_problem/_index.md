---
name: lidbetter_2023_improved_bound_gerver_ramsey_collinearity_problem
title: "Lidbetter (2023): Improved bound for the Gerver-Ramsey collinearity problem"
desc: |
  Shows that the infinite walk W in Z^3 of Gerver and Ramsey, the partial
  sums of a coding of the fixed point of a uniform morphism, has no 189
  collinear points, down from 5^11 + 1, with part of the case analysis
  checked by computer. Context at one remove for the symbolic-dynamics
  line on morphic and Sturmian words.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T15:15:59Z
---

# Lidbetter (2023): Improved bound for the Gerver-Ramsey collinearity problem

[[_index|..]]

[[lidbetter_2023_improved_bound_gerver_ramsey_collinearity_problem/theorem_1|theorem_1]]: Lidbetter's bound that the infinite S-walk W built by Gerver and Ramsey with
unit steps i, j, k contains no 189 collinear points, improving their bound
5^11 + 1, with part of the case analysis checked by computer.

***

Thomas F. Lidbetter, Improved Bound for the Gerver-Ramsey Collinearity Problem.
arXiv preprint (2023). arXiv:2303.14579. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:2303.14579), every other right
reserved. The copy read for this card is arXiv v2 of 7 April 2023 (title-page
date April 11, 2023), 22 pages; the page and section numbers below are its
own. The paper was published as *Improved bound for the Gerver-Ramsey
collinearity problem*, Discrete Math. **347** (2024), no. 1, 113718,
[DOI 10.1016/j.disc.2023.113718](https://doi.org/10.1016/j.disc.2023.113718);
the published version was not compared.

An S-walk is a vector sequence with consecutive differences drawn from a finite
set S; Gerver and Ramsey showed in 1979 that for some S in Z^3 there is an
infinite S-walk with no 5^11 + 1 = 48,828,126 collinear points. Theorem 1
improves this to 189: the same infinite walk W has no 189 collinear points. The
proof reuses the Gerver-Ramsey construction but, to aid some of the proofs,
generates W as the fixed point of a morphism, whose definition the paper
credits to Luke Schaeffer (personal communication); some case-checking is
delegated to a computer search (algorithms in Section 4, implementation at
github.com/FinnLidbetter/avoiding-collinearity). Gerver and Ramsey suggested
three as the true maximum number of collinear points in W (p. 2), but Section 5
(pp. 20--21) exhibits six collinear points of W, at indices 109, 113, 145, 149,
181 and 185 (p. 20), reports no seven collinear points among the first ten
million indices, discusses how the bound might be pushed further, and ends with
open questions (p. 21). The paper states that the 1979 bound had not been
improved in the forty-four years since (p. 2). Since W contains six collinear
points, Theorem 1 does not answer the question whether some infinite S-walk
in Z^3 has no three collinear points. Barnoff and Bright continued the line with
satisfiability solvers on planar north-east lattice paths (arXiv:2511.23226,
November 2025).

Source: <https://arxiv.org/abs/2303.14579v2>.

**Results.** Page numbers are those of arXiv v2 (pp. 1--22). The paper numbers
its theorem and lemmas in one sequence, so there is no Lemma 1.

- [[lidbetter_2023_improved_bound_gerver_ramsey_collinearity_problem/theorem_1|Theorem 1]]
  (p. 2; proof pp. 9--16): the infinite S-walk W of Gerver and Ramsey has no
  189 collinear points, improving their bound 5^11 + 1 = 48,828,126. The page
  also records the six collinear points of W (p. 20) and the open questions
  (p. 21).
- Lemma 2 (p. 7; proof pp. 7--9): the walk generated from the fixed point of
  the morphism of Section 2.2 (pp. 4--5), whose definition the paper credits
  to Luke Schaeffer, is identical to W.
- Lemma 4 (p. 10): in every 16807 = 7^5 consecutive indices of W there are at
  most 6 collinear points; established by an exhaustive computer search over
  the distinct windows of that length, the last new one starting at index
  9,375,904 by the bound of Lemma 3 (p. 9).
- Computer search (Section 4, pp. 17--20): the algorithms for the distance
  ratio bounds and the counts of collinear trapezoids and points used in the
  proof, with a public implementation.

**Read status.** Claims checked for Theorem 1 and the Section 5 example, read
clause by clause on the page images; the proofs and computer checks were not
verified here.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** The walk W is read off a word: its steps are the
letter-to-letter image of the fixed point of a morphism on twelve letters,
each of whose images has length seven (Section 2.2, pp. 4--5, and Lemma 2),
and its point z_p counts the letters i, j and k in the prefix of length p.
Theorem 1 is thus a statement about the Parikh vectors of the prefixes of a
uniform morphic word, the kind of word the
[[allouche_shallit_2003_automatic_sequences/_index|Allouche–Shallit reference]]
on the [[dynamics_symbolic|symbolic-dynamics shelf]] treats. The walk itself is
the construction of Theorem 2 of
[[gerver_1979_certain_sequences_lattice_points/_index|Gerver–Ramsey (1979)]],
whose card ties the planar case to the corpus's Sturmian/balance line on
parity words. What the paper could supply is a technique: Lemma 3 bounds the
index of the last new factor of each length, which turns a statement about
every window of the infinite word into the finite computer search of
Lemma 4. As the shelf warns, a conclusion about a morphic word transfers to
an orbit only once an actual orbit encoding is shown to have that form, and
the paper says nothing about Collatz orbits; the source is context at one
remove, not a consumed result.
