---
name: berg_meinardus_1994_functional_equations
title: "Berg–Meinardus (1994): functional equations for Collatz"
desc: |
  Berg–Meinardus (1994): forward-orbit generating functions and the linear
  functional equations equivalent to the Collatz conjecture. Publisher's
  PDF read; the map t, Lemma 5, the series (13), (14) and (20), Theorems
  2–5 and Conjectures 1–3 claims checked on the page images; no proof
  read.
tags: []
sources: []
license: reserved
created: 2026-09-09T14:08:18Z
updated: 2026-12-05T07:11:38Z
---

# Berg–Meinardus (1994): functional equations for Collatz

[[_index|..]]

***

## Source and access

Lothar Berg and Günter Meinardus, *Functional equations connected with the
Collatz problem*, Results in Mathematics **25** (1994), 1–12. DOI:
[10.1007/BF03323136](https://doi.org/10.1007/BF03323136). Follow-up: Berg
and Meinardus, *The 3n+1 Collatz Problem and Functional Equations*,
Rostocker Mathematisches Kolloquium **48** (1995), 11–18, on
[[berg_meinardus_1995_collatz_functional_equations/_index|its own card]]. The
first page prints the running head "Results in Mathematics Vol. 25
(1994)", the journal's article code, "(c) 1994 Birkhäuser Verlag,
Basel", the title, the authors, the abstract, "Math.
Subject Classification: 11B37, 39B32" and the keywords "3n + 1 problem,
Collatz Conjecture, generating functions"; the last page prints the
authors' addresses (Fachbereich Mathematik, Universität Rostock; Fakultät
für Mathematik und Informatik, Universität Mannheim) and "Eingegangen am
1. Juni 1993". The copy read is the publisher's PDF, Springer's
per-article download, fetched 2026-09-22 through
`https://doi.org/10.1007/BF03323136` (the paper is not open access; the
file prints no license notice, and this card claims no redistribution
right). It has 12 PDF pages
carrying the printed pages 1–12, a 2013 Acrobat Paper Capture scan with an
OCR text layer that garbles the displays, so statements must be read on
the page images; no download stamp or license notice is printed. The copy read
was `berg_meinardus_1994_functional_equations.pdf`
(910,631 bytes).

## Digest and reading status

Berg and Meinardus study the Collatz iteration through generating functions.
They work throughout with the shortcut map t on all of Z (n/2 at even n, (3n +
1)/2 at odd n; display (1), page 1), which is the corpus's shortcut map T
extended to the negative integers; the unshortened τ on N is shown on page 1
only to motivate t, and page 2 sends the reader to Meinardus's 1987 Mannheim
preprint [10] for the same ideas with the main results formulated for τ. For
the iterates t_m (display (3): t_0(n) = n and t_m = t ∘ t_{m−1} for m ≥ 1) the
paper builds three series: f_m(z) = Σ_{n≥0} t_m(n) z^n over the seeds at a
fixed iterate (13) and g_n(w) = Σ_{m≥0} t_m(n) w^m along the orbit of a fixed
seed (14), both on page 4, and F(z, w) = Σ_{m,n≥0} t_m(n) z^n w^m combining
them (20, page 6). Its results are the rationality of every f_m (Theorem 2,
page 4), the linear functional equations that f_m, g_n and F satisfy (Theorem
4, pages 6–7), and two restatements of the Collatz conjecture: rationality of
every g_n with denominator 1 − w² (Conjecture 2, page 5, equivalent to the
conjecture by Theorem 3) and a two-parameter solution set for the functional
equation (29) on the unit disk (Conjecture 3, page 9, equivalent by Theorem
5). Section 5 (pages 9–12) studies the numerator polynomials of Theorem 2 at
roots of unity. The file's twelve pages are the printed pages 1–12 one to one
(the running heads of pages 2–12 print their numbers), so one page number
below serves for both.

**The map and its cycles (pages 1–3).** Conjecture 1 (page 1) asks, for each n
∈ N, for an index m(n) with t_{m(n)}(n) = 1 (display (4)); since 0 is a fixed
point of t (page 2), the corpus reads the print's N as the positive integers.
Page 2 records that 0 and −1 are the only fixed points of t on Z, lists three
cycles of t on Z, of periods 2, 3 and 11 (1, 2; then −5, −7, −10; then the
eleven-term cycle through −17, −25, …, −34), and states the generalized
conjecture that every positive orbit enters the period-2 cycle and every
negative orbit ends at −1 or in one of the two negative cycles, with a "cf."
to Böhm–Sontacchi [2]; the same page reports the conjecture verified to 5.6 ×
10^13 [8]. Lemma 3 (page 3) states that 1, 2 is the only proper cycle of t
with period 2. Lemma 5 (page 3) bounds the iterates: for every pair of natural
numbers m and n, t_m(n) ≤ (3/2)^m (n + 1) − 1 (display (12)). No statement of
the paper counts or bounds the number of cycles.

**The series and their radii (pages 4–6).** The series (13) and (14) are
introduced on page 4 "with integers m, n" as indices, and the same page draws
their convergence from Lemma 5 in one sentence, quoted here because the
corpus's attribution of the radius 2/3 turns on its exact scope: "In view of
Lemma 5, the first series converges for |z| < 1, and the second one for |w| <
2/3" (page 4). The remark covers every seed n at once and singles out no
divergent orbit; apart from the polydisk of F on page 6, the paper says
nothing else about where the series (14) converge. Theorem 2 (page 4): each
f_m is the rational function p_m(z)/(1 − z^{2^m})² (15), where p_m (16) has
the coefficients (17), namely t_m(ν) at z^ν for 1 ≤ ν ≤ 2^m and −t_m(ν −
2^{m+1}) for 2^m < ν < 2^{m+1}; page 5 adds that the leading coefficient is
−t_m(−1) = 1, so that p_m has exact degree 2^{m+1} − 1 (its coefficients (17)
are iterate values, so integers, which the print leaves unsaid), and prints
f_0(z) = z/(1 − z)². Conjecture 2 (page 5): each g_n of (14) is
rational of the form q_n(w)/(1 − w²) (19) with q_n a polynomial with integer
coefficients. The print gives Conjecture 2 no seed range; its examples have
seeds 0 to 5 (g_1 = (1 + 2w)/(1 − w²)), and Theorem 3 (page 5) states that
Conjectures 1 and 2 are equivalent, so the corpus reads Conjecture 2 over the
N of Conjecture 1. The corpus's gloss: the denominator 1 − w² reflects the
period 2 of the cycle 1, 2 that a positive orbit is conjectured to enter. The double
series F (20) is holomorphic on the polydisk |z| < 1, |w| < 2/3 (page 6) and
equals both Σ_m f_m(z) w^m (21) and Σ_n g_n(w) z^n (22).

**The functional equations (pages 6–9).** Section 4 sets λ = e^{2πi/3} (23)
and introduces the operator it calls the "Hecke operator" H_3 (page 6, with a
pointer to Andrews's partitions book [1]): for a function u of z, H_3 u is the
mean of u over the three cube roots, (1/3) Σ_{ν=0}^{2} u(λ^ν z^{1/3}); no
function space is named, and no other operator appears on the twelve pages.
Theorem 4 (page 6), stated for the map t and for no other map, asserts that
the three series satisfy (24) f_{m+1}(z³) = f_m(z⁶) + (1/(3z)) Σ_{ν=0}^{2} λ^ν
f_m(λ^ν z²); (25) g_{2n}(w) = 2n + w g_n(w); (26) g_{2n−1}(w) = 2n − 1 + w
g_{3n−1}(w); and, on page 7, (27) F(z³, w) = z³/(1 − z³)² + w F(z⁶, w) +
(w/(3z)) Σ_{ν=0}^{2} λ^ν F(λ^ν z², w). Since t(2n) = n and t(2n − 1) = 3n − 1,
the corpus reads (25) and (26) together as the single recursion g_k(w) = k + w
g_{t(k)}(w) for k ≥ 1, the generating function of one step of the orbit.
Corollary 2 (page 7) states that (27) determines F uniquely, and (28) f_m(z) +
f_m(−z) = 2 f_{m−1}(z²) for m ≥ 1 is drawn from (24). The equation (29), h(z³)
= h(z⁶) + (1/(3z)) Σ_{ν=0}^{2} λ^ν h(λ^ν z²), is the homogeneous form of (27)
at w = 1 (pages 7–8). Page 8 splits (29) into the equivalent pair (30) h(z) +
h(−z) = 2 h(z²) and (31), and Lemma 6 (page 8) characterizes the solutions
among power series h(z) = Σ_{n≥0} h_n z^n (32) convergent on |z| < 1 through
their coefficients: h solves (30) exactly when h_{2n} = h_n (33), solves (31)
exactly when h_{2n−1} = h_{3n−1} (34), and solves (29) exactly when h_n =
h_{t(n)} (35), each condition for all n ∈ N; the two halves answer to the even
and odd branches of t. Page 9 records that h_0 + h_1 z/(1 − z) (39) solves
(29) for arbitrary constants h_0 and h_1; Conjecture 3 (page 9) says that (29)
has no solution holomorphic on |z| < 1 beyond (39), and Theorem 5 (page 9)
makes it equivalent to Conjecture 1. The abstract (page 1) presents Theorems 3
and 5 as the paper's two equivalent analytic versions of the conjecture;
neither is a sufficient condition, and the paper claims no partial result
toward the conjecture.

**Consumers.** The corpus takes attribution and reformulations from the paper
and no load-bearing step. Each difference below is a fact about two records,
and every consumer is left as written.
[[../wiki/theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172's
Corollary C3]] calls h_{k,n}(w) = Σ_m T_k^m(n) w^m, for the shortened maps T_k
with k = ±1, the Berg–Meinardus forward-orbit generating function, and the
attribution ledger on its proof page credits the paper with the series (13),
(14), (20) and their functional equations, and with the assertion, relayed
through Bell–Lagarias's section 7, that a divergent orbit's series converges
on a disk of radius at least 2/3. Against the print: at k = 1 the object is
the print's g_n under Bell–Lagarias's letter, and the credit for (13), (14),
(20) and Theorem 4 is right, with page 2's pointer to the earlier preprint
[10] as the one qualification; the k = −1 member (the 3n − 1 map) is the
consumer's own extension through Bell–Lagarias's family, since the print has
no 3n − 1 map; and the radius statement is the page-4 remark quoted above, made
for every seed, so the print asserts convergence for |w| < 2/3 and nothing
further in the divergent case, which is what Bell–Lagarias's "only assert"
says.

The [[../wiki/theory/g2_divergence/_index|g2_divergence chapter]]'s attribution ledger
says that its F_n is exactly the Berg–Meinardus series h_n, that their
functional equation is the z-transform of the shift recursion, and that the
Theorem-4 packaging holds for the shortened map only, its charter-norm version
being false with witness n = 3. Four facts about the two records. The letter:
the print writes the orbit series g_n and uses h_n for the coefficients of the
power series (32) that Lemma 6 tests against (29). The map: the chapter's
F_n(z) = Σ_k C^k(n) z^k runs over the charter map C (odd n ↦ 3n + 1), so its
orbits carry the period-3 cycle 1, 4, 2 and the chapter's reformulation is
that (1 − z³) F_n is a polynomial, whereas the print's g_n runs over the
shortened t, carries the period-2 cycle 1, 2 and has the denominator 1 − w² in
(19); for every seed n ≥ 1 the two power series differ, because the charter
orbit inserts an even value after each odd one, so "exactly" holds only once
the chapter's series is read at the shortened normalization, as L172's C3
reads it. The functional equation: the shift-recursion description fits the
print's (25) and (26) for the print's own g_n and t, as glossed above; the
corresponding recursion for the charter series is the chapter's own and is not
printed. The packaging: Theorem 4 is stated for t alone, and the print states
no charter (τ) version of any result, pointing τ formulations to the unheld
preprint [10]; "shortened only" therefore matches the print's hypotheses,
while the falsity claim and the witness n = 3 are the chapter's statements, at
its own standing, about an equation the print does not write.

[[../wiki/theory/g1_tower/L699_mahler_genre_no_escape_strip/_index|L699]] names the
paper as the nearest published art applying Mahler operators to Collatz, with
a generating function as unknown and no p-adic value statement. The print
never writes "Mahler": its equations (24), (27) and (29) relate a function's
values at z³, z⁶ and λ^ν z², the shape the corpus files under the Mahler
genre, and the print's own name for its operator is the Hecke operator of page
6. The unknowns are the generating functions f_m, g_n, F and the power series
h of (32), as L699 says, and no p-adic statement appears on the twelve pages.

[[../wiki/research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/neklyudov_index_twin_audit/_index|L269's
Neklyudov index-twin audit lead]] records that the 1994 half of a
co-attribution to Berg–Meinardus (1994/95) of Neklyudov's Hardy-space operator
and index bound on the number of cycles fails, and that Neklyudov credits the
paper with the adjoint F = T^* of Neklyudov's Definition 4.1, not with the bound; its
desc, mirrored on the L269 research collection and its leads shelf and in the
research leads register, calls Neklyudov's bound "built on a Berg-Meinardus
operator", and the L66 atom_count_reference lead names the audit the
"Berg-Meinardus/Neklyudov audit". The 1994 print agrees with the lead: no Hardy
space, no composition or transfer operator, no Fredholm index and no bound on
the number of cycles; its only operator is the cube-root mean H_3, and its
only statements about cycles are the fixed points, the three cycles and the
generalized conjecture of page 2 and Lemma 3. The
[[berg_meinardus_1995_collatz_functional_equations/_index|1995 Rostock paper]],
read whole, has no Hardy space, no index, no bound and no statement about
cycles at all, and its one named operator, the T of its page 15, is the
odd-branch term of the functional equation: the second half of "1994/95"
fails with the first. The
[[../wiki/research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|operator_fredholm_promotion
door]], and
[[../wiki/theory/g2_divergence/zeta/L269_realized_zeta_atomicity/_index|L269]]'s card
pointing to it, close the Berg–Meinardus functional-equation route as a
re-encoding of the same quantity; that is the door's judgement, and it agrees
with the print's own framing, which offers Theorems 3 and 5 as equivalent
versions of the conjecture and nothing toward a proof.

[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency/_index|integrality_floor_sufficiency]]
(its item 5) credits the paper with two exact analytic equivalents, one
through forward generating functions and one through a linear functional
equation, says the follow-up develops the same frame, and adds that
Meinardus's Dirichlet-series version has a one-dimensional nullspace generated
by ζ. The two equivalents are Theorems 3 and 5 as the print states them; the
follow-up, on its own card, restates both without proof; and the
Dirichlet-series clause concerns the Meinardus preprint [10], which is not
held: the 1994 print has no Dirichlet series and no
zeta function, and its own conjectured solution set (39) of (29) is spanned by
two constants, h_0 and h_1, so the clause cannot be read off this print, nor
off the follow-up, which has neither. Its
DOI link matches this card.
[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/anchor_coordinate_sufficiency/_index|anchor_coordinate_sufficiency]]
calls the paper's results functional-equation equivalents and global analytic
reformulations, which Theorems 3 and 5 are. The research frontiers map and the
two shelf guides that list the card cite it bibliographically and transcribe
nothing.

**Unread.** Read once on the page images but not clause by clause, and
consumed nowhere: Lemma 1 (page 2, the Terras–Lagarias representation of t_m
by residue class modulo 2^m; the print's range for the residue reads 0 ≤ ν < n
where the congruence in (6) is modulo 2^m), Lemma 2 (page 3, (8) and the
difference equation (9)), Lemma 4 (page 3, the discrete Fourier form
(10)–(11)), Corollary 1 (page 4, the expansion of f_m outside the unit
circle), the decomposition (18) and the partial fractions of page 5, the
general solutions (36)–(38) of (30) and (31) on pages 8–9, and Section 5
(pages 9–12: (40), Theorem 6 with (41)–(43), the values of p_m at 1, −1 and i
with their printed ranges of m, Corollary 3, the Remarks (48)–(51) and page
12's lacunary polynomials). No proof was read for any grade; the proofs of
Theorems 2–5 and of Lemmas 3, 5 and 6 were passed over. The reference list
(page 12, eleven items) was read to resolve [1], [2], [7], [8], [10] and [11].

**Misprints in the print.** Read once against the PDF and not checked again.
Each item gives the page, what the print has and the intended reading.

- Page 2: the print cites Terras as [10]. In the reference list [10] is
  Meinardus's preprint and Terras is [11], so the intended citation is
  [11].

**Read status: claims checked** for the map t, its iterates and Conjecture 1
(page 1); the fixed points, the three cycles and the generalized conjecture
(page 2); Lemmas 3 and 5 (page 3); the series (13) and (14) with the
convergence remark and Theorem 2 (page 4); the degree of p_m, Conjecture 2 and
Theorem 3 (page 5); F (20) with its polydisk, (21)–(23), H_3 and Theorem 4
(page 6); (27), Corollary 2, (28) and (29) (page 7); (30)–(35) with Lemma 6
(page 8); and (39), Conjecture 3 and Theorem 5 (page 9), each read clause by
clause on the page images of the print, whose text layer garbles the
displays. Everything else named above is **unread**. No proof grade is
claimed, and no result page is extracted: the consumers take attribution and
reformulations, and a page that later consumes a statement of the paper
inherits this claims-checked standing and discloses it.

The [[../wiki/research/basin_section_rigidity/section_span|exact basin-section
sketch]] re-derives the coefficient interface of Lemma 6 and uses Theorem 5
as the published generating-function reformulation. Its additional proposal
of finite joint section dimension is an open supplier, not a consequence
attributed to this paper.


No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
