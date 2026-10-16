---
name: kaneko_2026_refinements_erdos_s_irrationality_criterion_certain
title: "Kaneko–Suzuki–Tachiya (2026): Refinements of Erdős's irrationality criterion for certain sparse infinite series"
desc: |
  Proves irrationality criteria for sparse power series at Pisot and Salem
  bases, with an integer-base specialization that supplies the proof of
  Erdős's 1957 criterion. Context for the lacunary tape-seed irrationality
  question and the Pisot-ray lane of the tower kill; not consumed.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T01:29:58Z
---

# Kaneko–Suzuki–Tachiya (2026): Refinements of Erdős's irrationality criterion for certain sparse infinite series

[[_index|..]]

[[kaneko_2026_refinements_erdos_s_irrationality_criterion_certain/corollary_2|corollary_2]]: Sufficiently sparse nonnegative algebraic-integer coefficients at a
Pisot or Salem base exclude every algebraic degree up to a prescribed
integer; satisfying the criterion for all degrees gives transcendence.

[[kaneko_2026_refinements_erdos_s_irrationality_criterion_certain/corollary_3|corollary_3]]: Nonnegative integer weights, infinitely many nonzero, whose partial sums
up to x are at most a constant times x times a fixed power of log x give
irrational series with totient or divisor-sum exponents at every integer
base.

[[kaneko_2026_refinements_erdos_s_irrationality_criterion_certain/theorem_1|theorem_1]]: Sparse algebraic-integer coefficients at a Pisot or Salem base give a
value outside the base field when their averaged complete tails are
small and a positive sequence enters sufficiently large signed gaps.

[[kaneko_2026_refinements_erdos_s_irrationality_criterion_certain/theorem_2|theorem_2]]: A conjugate-size root bound and two auxiliary growth estimates imply the
averaged complete-tail condition in the Pisot and Salem criterion.

[[kaneko_2026_refinements_erdos_s_irrationality_criterion_certain/theorem_3|theorem_3]]: Integer coefficients with root growth below the base, sparse support,
sufficiently small mass and a support-interlacing condition give an
irrational value at every integer base satisfying those hypotheses.

***

Hajime Kaneko, Yuta Suzuki and Yohei Tachiya, *Refinements of Erdős's
irrationality criterion for certain sparse infinite series*,
arXiv:2601.20743v1, submitted 28 January 2026. The manuscript displays
29 January 2026. The paper was published online in *International Journal
of Number Theory* on 26 June 2026 (doi:10.1142/S1793042126501137; Crossref
record read 7 October 2026). This record reads arXiv version one, whose
labels and page numbers the result pages cite; the journal version was not
compared.

The paper generalizes Erdos's 1957 irrationality criterion (his Lemma 4', quoted
here as Theorem A) from integer bases to arbitrary Pisot or Salem numbers q of
degree d. Theorem 1 is the fundamental criterion: for sequences a, b of
algebraic integers in Q(q) with a(n) >= 0, growth, counting and tail-decay
conditions (i)-(v) on auxiliary sequences x_n, y_n, z_n force sum
(a(n)+b(n))/q^n to lie outside Q(q); Theorem 2 replaces the awkward tail
condition (iv) by the more usable (iv-1)-(iv-3). Corollary 1 and Example 1 apply
this to sumsets A+B of sparse index sets, and the abstract's headline
application shows that for all integers t >= 2 and k >= 0 both sum
d(n)^k/t^{sigma(n)} and sum d(n)^k/t^{phi(n)} are irrational, where d, sigma,
phi are the divisor, divisor-sum and totient functions. The method is a
quantitative Pisot/Salem conjugate-norm argument on truncated tails, and it
supplies the proof Erdos omitted.

Source: <https://arxiv.org/abs/2601.20743>.

## Source identity

The copy read for this card is the 20-page
[version-one manuscript](https://arxiv.org/pdf/2601.20743v1). The version and
date were checked against the [arXiv
record](https://arxiv.org/abs/2601.20743v1). Printed and PDF page numbers agree.
The arXiv record names arXiv's non-exclusive distribution license
(arXiv:2601.20743), every other right reserved.

## Canonical results and proof routes

- [[kaneko_2026_refinements_erdos_s_irrationality_criterion_certain/theorem_1|Theorem 1]],
  p. 3: an averaged complete-tail criterion at Pisot and Salem bases,
  with a sparsity hypothesis and an interlacing condition for signed support.
  Its proof on p. 11 uses the norm and tail lemmas on pp. 6–11.
- [[kaneko_2026_refinements_erdos_s_irrationality_criterion_certain/theorem_2|Theorem 2]],
  p. 3: explicit coefficient and auxiliary growth conditions replace the
  averaged tail hypothesis. Lemma 4 and the proof are on pp. 11–13.
- [[kaneko_2026_refinements_erdos_s_irrationality_criterion_certain/theorem_3|Theorem 3]],
  p. 5: the integer-base specialization removes the auxiliary factors
  involving the degree minus one. Both positive and signed supports must
  satisfy the stated sparsity bound.
- [[kaneko_2026_refinements_erdos_s_irrationality_criterion_certain/corollary_2|Corollary 2]],
  p. 4: sufficiently sparse nonnegative coefficients exclude a prescribed
  algebraic degree. Its polynomial-relation proof is on pp. 14–17.
- [[kaneko_2026_refinements_erdos_s_irrationality_criterion_certain/corollary_3|Corollary 3]],
  p. 5: irrationality with totient or divisor-sum exponents and small
  nonnegative weights. The proof on pp. 18–19 groups terms by exponent
  and uses two external inputs cited on p. 18: the Maier--Pomerance bound
  on the number of totient and divisor-sum values (Lemma 7) and a lower
  bound for the totient (Lemma 6, cited from Montgomery--Vaughan's book).

Theorem A on p. 2 restates Erdős's 1957 Lemma 4', whose omitted proof
is supplied on p. 18 from Theorem 3. It and the sumset statement
Corollary 1 on p. 4 remain unextracted here. The boxed coefficient size
in the algebraic-base results is the maximum absolute value over
conjugates, not the value in a single embedding; the result pages make
that distinction explicit.

## Reading coverage and relevance

The complete manuscript was read as extracted text. The five result
statements, definitions and inherited gap condition were compared with the
source; Theorem 3 and Corollaries 2–3 were also checked against their page
images. This filing records statements, proof pointers and disclosed
proof-route reading, not a complete source-proof reconstruction or
independent review. No native tier is assigned. Full compilation and its
independent review remain outstanding.

The original external proofs used in Corollary 3 were not read here:
Montgomery--Vaughan's lower totient estimate and the Maier--Pomerance
image-count estimate, with Ford cited for an improvement.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only, not a consumed result. Two lines of the tower kill
need irrationality or non-integrality for values of lacunary series.
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|L527's Tschakaloff ramp-seed lead]]
gives a tier-0 candidate proof that the 2-adic tape seed of the depth-ramp
words is irrational, by collapsing it to one Tschakaloff value and a
specialized 2-adic Tschakaloff lemma, and its literature scope locates no
print for p-adic values of series whose exponent words are constrained only
by growth conditions of that kind.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pisot_collar_skeleton/_index|The Pisot collar skeleton route]]
isolates the finitely many rays whose exponent streams satisfy a recurrence
with Pisot dominant root in (1, L3) and asks for a 2-adic value statement for
each. This paper's criteria are archimedean: they place the real number
sum (a(n)+b(n))/q^n outside Q(q) when q itself, a Pisot or Salem number, is
the base and the coefficients are sparse. They give no 2-adic statement, and
in the route the Pisot number is the growth rate of the exponents, not the
base of the series; a transfer would need both changes, which the paper does
not supply.
