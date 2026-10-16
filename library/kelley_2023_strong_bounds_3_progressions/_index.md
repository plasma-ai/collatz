---
name: kelley_2023_strong_bounds_3_progressions
title: "Kelley–Meka (2023): Strong bounds for 3-progressions"
desc: |
  Proves that a subset of {1,...,N} with no nontrivial three-term
  progression has density at most 2^{-Omega((log N)^beta)}, by density
  increments onto Bohr sets and generalized progressions of bounded rank;
  a possible technique for the Bohr-regularity and pin-class Freiman leads
  on L528's shallow-hover and DIV/CARRY doors.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T01:29:58Z
---

# Kelley–Meka (2023): Strong bounds for 3-progressions

[[_index|..]]

[[kelley_2023_strong_bounds_3_progressions/theorem_1_1|theorem_1_1]]: The quasipolynomial Roth bound of Kelley and Meka: for some absolute
exponent beta, a progression-free subset of the first N integers has
density at most 2 to the minus a power of log N; with the quantitative
form Theorem 1.2.

***

Zander Kelley, Raghu Meka, Strong Bounds for 3-Progressions. arXiv:2302.05537
(2023).

The main result (Theorem 1.1) is that for some absolute constant beta > 0, any A
contained in {1,...,N} with density delta > 2^{-Omega((log N)^beta)} contains a
nontrivial three-term arithmetic progression, a threshold below every power of
1/log N: the previous best was Bloom and Sisask's delta = O(1/(log N)^{1+c}),
which had already broken the logarithmic barrier of density 1/log N, and the
bound is now of Behrend type up to the exponent, Behrend's construction giving
progression-free sets of density about 2^{-(log N)^{1/2}}. The quantitative form
is Theorem 1.2: a set of density at least 2^{-d} has at least 2^{-O(d^12)} N^2
triples with x + y = 2z, so a nontrivial progression exists unless log N =
O(d^12). The finite-field analog, Theorem 1.3, gives q^{-O(d^9)}|F_q^n|^2 such
triples for density 2^{-d} sets in F_q^n; this is weaker than the O(d) exponent
obtainable from the cap-set polynomial method via Fox-Lovasz (Theorem 1.4), but
is proved by purely analytic means and is the model for the integer case. The
method is new analytic machinery, developed first in the finite-field setting
with structural results about sumsets and minimal affine spans, then adapted to
the integers. This paper establishes a quasipolynomial upper bound on the
density of a set of integers with no three-term progression.

Source: <https://arxiv.org/abs/2302.05537>.

The copy read for this card is the arXiv v6 of 28 October 2024 (79 pages;
the listing read 2026-09-18 shows v1 of 10 February 2023 through v6); a
proceedings version appeared in the 2023 IEEE 64th Annual Symposium on
Foundations of Computer Science, pp. 933--973, DOI
10.1109/FOCS57990.2023.00059 (Crossref record read 2026-09-18), and no
journal version was found; locators are preprint pages. Read status: claims
checked for Theorems 1.1 and 1.2 and the introduction's comparison with
Behrend's construction, read clause by clause on the page images of
pp. 1--2; apart from the plan of the proof on pp. 11--12, read for the result
page's proof pointer, nothing else was read.
Result page:
[[kelley_2023_strong_bounds_3_progressions/theorem_1_1|theorem_1_1]].
The arXiv record names arXiv's non-exclusive distribution license
(arXiv:2302.05537), every other right reserved.

**Results.**

- Theorem 1.1: For some beta > 0, any A in {1,...,N} of density delta with no
  nontrivial 3-progression satisfies delta <= 2^{-Omega((log N)^beta)}.
- Theorem 1.2: A set A in {1,...,N} of density at least 2^{-d} has at least
  2^{-O(d^12)} N^2 triples (x,y,z) with x + y = 2z.
- Theorem 1.3: A set A in F_q^n of density at least 2^{-d} has at least
  q^{-O(d^9)}|F_q^n|^2 triples with x + y = 2z, proved analytically.
- Comparison: Behrend's construction gives progression-free sets of density
  about 2^{-(log N)^{1/2}}, so the exponent beta is the remaining gap.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a possible technique, not a consumed result. Two
dormant leads on the L528 doors call for the density-increment dichotomy of
additive combinatorics:
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_shallow_hover/_index|the shallow-hover door's Bohr-regularity squeeze]]
would run it on the switching-time set of a schedule (Bohr-structured,
pseudorandom, or a density increment and a recursion), and
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_div_carry/_index|the DIV/CARRY door's pin-class Freiman dichotomy]],
devalued there to sharpening only, asks its inverse step for quantitative Bohr
almost-periodicity; both would end at the kernel schedule floor
[[../wiki/theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]]. This
paper is a sharp instance of that dichotomy: by its plan (p. 12) the integer
case takes density increments onto Bohr sets or generalized arithmetic
progressions of bounded rank, with Freiman homomorphisms and a
translation-invariance lemma of Schoen and Sisask. It concerns three-term
progressions in dense sets of integers and says nothing about switching-time
sets or pin sets; carrying its increment to either lead, with a floor or toll
that survives passage to a Bohr set, would be new work. Only the statements
and the plan were read, neither lead has been pushed past its first test, and
no claim cites the source.
