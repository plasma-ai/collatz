---
name: beck_1980_remark_concerning_arithmetic_progressions
title: "Beck (1980): A remark concerning arithmetic progressions"
desc: |
  Proves, by compactness and Spencer's weighted local lemma, that some
  2-coloring of the integers has, for every large d, no monochromatic
  progression of difference d longer than (1 + epsilon) log_2 d; a
  counterexample pattern for claims about long monochromatic progressions in
  parity words, beside Tao's discrepancy theorem.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T14:29:35Z
---

# Beck (1980): A remark concerning arithmetic progressions

[[_index|..]]

[[beck_1980_remark_concerning_arithmetic_progressions/theorem|theorem]]: Beck's upper bound on Cohen's function: some two-coloring of the integers
has, for every large d, no monochromatic progression of difference d and
length above (1 + epsilon) times the binary logarithm of d; proved by
compactness and Spencer's weighted local lemma.

***

József Beck, A remark concerning arithmetic progressions. Journal of
Combinatorial Theory, Series A 29 (1980), 376-379.
doi:10.1016/0097-3165(80)90035-7.

Beck addresses a question of F. Cohen, who asked for a function F(d) such that
any 2-coloring of the integers yields, for infinitely many d, a monochromatic
arithmetic progression of common difference d and length F(d). The single
Theorem proves F(d) <= (1 + epsilon) log_2 d once d is large in terms of
epsilon, improving the O(d^epsilon) bound the paper credits to Petruska
and Szemerédi (unpublished). The proof reduces to a finite interval by a
compactness argument (Lemma 1), then 2-colors the set system of arithmetic
progressions of length at least l(epsilon) = 100[1 + 1/epsilon^2] and
difference d <= 2^{l/(1+epsilon)} using Spencer's non-uniform
generalization of the Lovász local lemma (Lemma 2), packaged as
Lemma 3: a finite set system whose edges all have at least r >= 2 points is
2-chromatic when, at every point p, the sum over the edges E through p of
(1 - 1/r)^{-|E|} 2^{-|E|+1} is at most 1/r. Beck notes the estimate is best
possible in the sense that any improvement would improve the then-best upper
bound W(n) <= log_2 n for van der Waerden's function, and records Spencer's
question of whether a recursive 2-coloring achieves the same bound. The paper
was read in full.

Source: <https://doi.org/10.1016/0097-3165(80)90035-7>.

The copy read for this card is the publisher's four-page scan (J. Combin.
Theory Ser. A 29 (1980), no. 3, 376--379, received May 21, 1980; printed
p. n is PDF p. n - 375) whose text layer garbles the symbols; the
statements were read on the page images, the Theorem and Lemma 3 at 300 dpi.
As printed, the Theorem reads F(d) <= (1 + epsilon) log_2 d, the abstract
the same, Lemma 3's hypothesis is r >= 2, and the Petruska–Szemerédi bound
is credited as F(d) = O(d^epsilon) (unpublished), with the same letter
epsilon as the theorem's; Beck's reference [2] for Cohen's question is
Erdős, Problems and results on combinatorial number theory II, J. Indian
Math. Soc. 40 (1976), 285--298. Read status: claims checked for the
abstract, the introduction, the Theorem, the two remarks (pp. 376--377) and
Lemmas 1--3 as statements, read clause by clause on the page images; the
proof (pp. 378--379) was read for its structure and not checked. Result
page:
[[beck_1980_remark_concerning_arithmetic_progressions/theorem|theorem]].
The scan prints "Copyright © 1980 by Academic Press, Inc. All rights of
reproduction in any form reserved." in the footer of its first page (printed p.
376; the text layer prints the sign as "0"), every other right reserved.

**Results.**

- Theorem: F(d) <= (1 + epsilon) log_2 d for all d large enough depending only
  on epsilon, where F(d) is Cohen's function for monochromatic progressions
  of difference d under any 2-coloring of the integers (the relation is
  printed as a less-than-or-equal sign in the theorem and in the abstract).
- Lemma 1: Compactness: if every 2-coloring of Z produces a finite subset with
  property P, then some N exists for which every 2-coloring of {-N, ..., N}
  already does.
- Lemma 2 (Spencer): A weighted local lemma: given a simple graph G on
  {1, ..., n}, events A_i with each A_i independent of the set of all A_j for
  j not adjacent to i, and reals 0 < x_i < 1 with P(A_i) <= (1 - x_i)
  prod_{ij in G} x_j for i = 1, ..., n, the events can all be avoided with
  positive probability.
- Lemma 3: A finite set system in which every edge has at least r points
  (r >= 2) and in which, for every point p, the sum over the edges E through p
  of (1 - 1/r)^{-|E|} 2^{-|E|+1} is at most 1/r, is 2-chromatic.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a counterexample pattern, not a consumed result.
The [[dynamics_symbolic|symbolic-dynamics shelf]] places
[[tao_2016_erdos_discrepancy/_index|Tao's Erdős discrepancy theorem]] under
discrepancy across time indices: a sign encoding of any infinite Collatz
parity word has unbounded sums along some homogeneous progressions of
indices. Beck's theorem bounds the monochromatic side: for each
$\varepsilon>0$ some 2-coloring of the integers has, for every large $d$, no
monochromatic progression of difference $d$ longer than
$(1+\varepsilon)\log_2d$, and its restriction to the nonnegative integers is
an infinite binary word with the same property. So no argument can show that
every infinite binary word has, for infinitely many $d$, a monochromatic
progression of difference $d$ longer than $(1+\varepsilon)\log_2d$, and a
claim of that shape about parity words must use what is special to them. The
coloring is not shown to be the parity word of any orbit, and Beck's argument
is probabilistic and uses compactness: the paper records Spencer's question
whether a recursive 2-coloring achieves the same bound. The source says
nothing about Collatz orbits, and no claim or lead cites it.
