---
name: library/de_weger_1987_exponential_diophantine_lattice_reduction
title: "de Weger (1987): solving exponential Diophantine equations using lattice basis reduction algorithms"
desc: |
  B. M. M. de Weger (1987), J. Number Theory 26, 325–367: algorithms
  finding all solutions of 0 < x − y < y^δ (Section 4: Theorems 4.1, 4.3
  and 4.6) and of x + y = z (Section 5: Theorems 5.1, 5.3 and 5.4) in
  integers composed of fixed primes, from Gelfond–Baker bounds reduced by
  the L³ lattice basis reduction algorithm; the paper in which the held
  1989 tract says its Chapter 5 results were published. Publisher's
  open-archive PDF held; unread.
tags: []
sources: []
created: 2026-09-22T09:30:58Z
updated: 2026-09-22T09:30:58Z
---

# de Weger (1987): solving exponential Diophantine equations using lattice basis reduction algorithms

[[library/_index|..]]

[[library/de_weger_1987_exponential_diophantine_lattice_reduction/de_weger_1987_exponential_diophantine_lattice_reduction.pdf|de_weger_1987_exponential_diophantine_lattice_reduction.pdf]]: ...

***

## Source and access

B. M. M. de Weger, *Solving exponential Diophantine equations using
lattice basis reduction algorithms*, Journal of Number Theory **26**
(1987), 325–367. DOI
[10.1016/0022-314X(87)90088-6](https://doi.org/10.1016/0022-314X(87)90088-6).
The running head reads "JOURNAL OF NUMBER THEORY 26, 325-367 (1987)"; the
first page gives the author's affiliation as the Mathematisch Instituut,
Rijksuniversiteit Leiden, with a footnote naming a present address at the
Department of Applied Mathematics, University of Twente, and records
"Communicated by M. Waldschmidt" and "Received June 5, 1986". The held
file is the publisher's PDF, fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/0022314X87900886/pdf`
(the article's open-archive PDF link on ScienceDirect, whose per-request
query string is not recorded), served without charge. It has 43 PDF
pages carrying the printed pages 325–367, a 2003 Acrobat Capture scan
with an OCR text layer that garbles the displays and some letters, so
statements must be read on the page images; the first page prints
"Copyright © 1987 by Academic Press, Inc. All rights of reproduction in
any form reserved." and no license notice. Held as
[de_weger_1987_exponential_diophantine_lattice_reduction.pdf](de_weger_1987_exponential_diophantine_lattice_reduction.pdf):
1,811,806 bytes, SHA-256
`f9cf0b9cd537d260484235232be715c7ed45984e375f72e20e0b5b1d2c5c3c2b`.

The held tract carded at
[[library/de_weger_1989_algorithms_diophantine_equations/_index|de Weger (1989)]]
opens its Chapter 5 with "the results of this chapter have been published
in de Weger [1987]" (page 102) and says on page 116 that de Weger [1987]
used van der Poorten [1977] in place of Yu's lemma and refers to a
Correction to de Weger [1987]; that card's
[[library/de_weger_1989_algorithms_diophantine_equations/sunit_census_statement_interfaces|S-integer statement interfaces]]
record both. Which theorem of this paper corresponds to the tract's
Theorem 5.2, whose statement falls on the tract scan's missing printed
pages 104–105, was not checked, and the Correction is not held.

## Digest and reading status

The abstract, the introduction, the section headings and the theorem
statements named below were read on the page images and in the text
layer when the file was filed, to identify it and locate its results;
nothing else was read. The abstract: for S the set of all positive
integers with prime divisors from a fixed finite set of primes,
algorithms are given for solving the Diophantine inequality
0 < x − y < y^δ in x, y ∈ S for fixed δ ∈ (0, 1) and the Diophantine
equation x + y = z in x, y, z ∈ S, by multi-dimensional Diophantine
approximation in the real and the p-adic case respectively, the main
computational tool being the L³-basis reduction algorithm, with
elaborate examples. Section 1 (page 325) introduces the method: the
Gelfond–Baker method gives effectively computable upper bounds for the
solutions, too large for enumeration, and the reduction algorithm
lowers them, usually to about the logarithm of the initial bound.
Section 2 (page 328) quotes the linear-forms bounds used, Lemma 2.1
(Waldschmidt) for the real case and Lemma 2.2 (van der Poorten) for the
p-adic case; Section 3 (page 329) describes the L³-basis reduction
algorithm of Lenstra, Lenstra and Lovász (Lemma 3.1) and the
Fincke–Pohst enumeration of short lattice vectors. Section 4 (page 335),
on the inequality (4.1), 0 < x − y < y^δ in coprime x, y ∈ S, quotes
Tijdeman's theorem that x − y > y/(log y)^c for x > y ≥ 3 in S, with c
computable from the largest prime, and gives the upper bound Theorem
4.1 (page 335), then the two-prime case in Section 4.B with Theorem 4.3
(page 342), which lists the solutions of the two-prime inequality (4.8)
under its conditions (4.9): 77 for primes p_1 < p_2 < 200 (Table II)
and 74 for non-powers 2 ≤ p_1 < p_2 ≤ 50 (Table III), and the case of
the six primes 2, 3, 5, 7, 11, 13 in Section 4.C with Theorem 4.6 (page
347): 0 < x − y < y^{1/2} in x, y ∈ S with (x, y) = 1 has exactly 605
solutions, 571 of them within stated bounds on ord_p(xy) and the other
34 listed in Table IV. Section 5 (page 347), on the equation (5.1),
x + y = z in S, gives the upper bound Theorem 5.1 (page 348) on
m(xyz) = max_i ord_{p_i}(xyz), introduces p-adic approximation lattices
in Section 5.B, solves in Theorem 5.3 (page 360) the three-prime
equations x ± y = wz with (p, p_0, p_1) = (2, 3, 5), (3, 2, 5) or
(5, 2, 3), |w| ≤ 10^6 and p not dividing w (291, 412 and 570 solutions
for p = 2, 3, 5), and in Theorem 5.4 (page 363) the six-prime equation:
x + y = z in x, y, z ∈ S with (x, y) = 1 and x ≤ y has exactly 545
solutions, 514 within stated bounds on ord_p(xyz) and 31 listed in
Table IX; Section 5.E remarks on the conjecture of Oesterlé and Masser.
These statements were located and read at statement level on the page
images, not checked clause by clause against any consumer; no result
page is extracted, and no proof was read.

**Hooks.** No corpus page cites this paper directly; the corpus reaches
it through the tract.
[[library/de_weger_1989_algorithms_diophantine_equations/_index|The de Weger (1989) card]]
names it as the publication of its Chapter 5, whose Tijdeman quotation
[[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|the bounded_type_hop_ceiling route]]
and
[[research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/_index|the pillai_source_pass lead]]
read from the tract, not from this paper; the same theorem of Tijdeman
is quoted here at the head of Section 4 (page 335). The paper's two
Diophantine problems sit beside the S-unit shelf's
[[library/evertse_1984_sums_of_s_units/_index|Evertse (1984)]] and
[[library/gyory_yu_2006_s_unit_decomposable_form_bounds/_index|Győry–Yu (2006)]],
and its linear-forms lemmas beside
[[library/yu_1989_linear_forms_padic_logarithms/_index|Yu (1989)]] on the
linear-forms shelf. Prospective: no page consumes any statement of this
paper.

**Read status: unread.** The abstract, the introduction and the section
and theorem headings were read to identify the file and locate its
results; no statement was checked clause by clause, no proof was read,
and this card extracts no result.
