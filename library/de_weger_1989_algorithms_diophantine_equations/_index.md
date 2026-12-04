---
name: de_weger_1989_algorithms_diophantine_equations
title: "de Weger (1989): Algorithms for Diophantine Equations"
desc: |
  de Weger (1989), CWI Tract 65: Yu's p-adic linear-forms lemma with its
  explicit constant table (Lemma 2.6, the 2-adic carrier of L591), and the
  S-unit inequality chapter that quotes Tijdeman's gap theorem.
tags: []
sources: []
license: reserved
created: 2026-09-09T15:23:06Z
updated: 2026-12-04T02:09:50Z
---

# de Weger (1989): Algorithms for Diophantine Equations

[[_index|..]]

[[de_weger_1989_algorithms_diophantine_equations/lemma_2_6|lemma_2_6]]: Yu's explicit upper bound on the p-adic valuation
ord_P(alpha_1^b_1 ... alpha_n^b_n - 1) under a Kummer independence condition,
restated with its constant table from pages 31-32 of the tract.

[[de_weger_1989_algorithms_diophantine_equations/sunit_census_statement_interfaces|sunit_census_statement_interfaces]]: Labeled S-integer bounds and census statements from CWI Tract 65,
with prime sets, exponent conventions, table scope, dependencies and
a comparison with the L579 citation; missing source clauses remain explicit.

***

## Source and access

Benne M. M. de Weger, *Algorithms for Diophantine Equations*, CWI Tract
**65**, Centrum voor Wiskunde en Informatica, Amsterdam, 1989, 212 pages,
ISBN 90 6196 375 3. The tract publishes the author's Leiden research of
1983–1987 under R. Tijdeman and F. Beukers (Acknowledgments), Chapter 4
being joint work with A. Pethő and Chapter 8 with N. Tzanakis; "The
results of this chapter have been published in de Weger [1987]." opens
both Chapter 5 (page 102) and Chapter 6 (page 115), and the bibliography
(page 212) lists an erratum to that paper in J. Number Theory 31 (1989),
88–89. No DOI is recorded, and a Crossref bibliographic
query returned nothing usable. The paper of de Weger [1987], J. Number
Theory 26 (1987) 325–367, is carded at
[[de_weger_1987_exponential_diophantine_lattice_reduction/_index|de Weger (1987)]],
claims checked there for its six theorems and Lemmas 2.1–2.3; by position
and role its Theorem 4.3 (parts (a) and (b) on printed page 342, invoked
as "Theorem 4.3a and Table II" on printed page 356) is the tract's
Theorem 5.2, whose own text stays unread with printed pages 104–105.

The inspected copy is the CWI repository scan reached from the
[record](https://ir.cwi.nl/pub/13190) through its PDF link
(`https://ir.cwi.nl/pub/13190/13190D.pdf`). The copy read was
`de_weger_1989_algorithms_diophantine_equations.pdf`
(14,251,605 bytes). It has 216 PDF pages. The scan is not complete: seven pages
of front matter are followed by printed pages 1–103 (PDF pages 8–110), 106–203
(PDF pages 111–208) and 205–212 (PDF pages 209–216). Printed pages 104–105, the
start of Section 5.3 with the end of Theorem 5.1's proof and the
statement of Theorem 5.2, are absent; so is printed page 204, which
falls between the end of Chapter 8 (page 203) and the References (page
205). The pages this card reads are present: printed page 24 is PDF
page 31, printed pages 31–32 are PDF pages 38–39 and printed page 102
is PDF page 109. Its text layer is a February 2022 Acrobat OCR pass over
the 2012 scan that garbles the displays, so the statements below were
read on the page images. The same copy is the source
[[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591]] reads for
its import row. The imprint page prints "Copyright © 1989, Stichting
Mathematisch Centrum, Amsterdam. Printed in the Netherlands"; no license is
inferred from it.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

The tract turns Gelfond–Baker lower bounds for linear forms in logarithms
into algorithms that find all solutions of several classes of Diophantine
equations, reducing the astronomical Baker-type bounds by continued
fractions and lattice-basis reduction. Chapter 1 introduces the method,
Chapter 2 collects preliminaries, Chapter 3 gives the Diophantine
approximation algorithms, and Chapters 4–8 treat S-integral elements of
binary recurrence sequences, the inequality 0 < x − y < y^δ in
S-integers (Chapter 5), the equation x + y = z in S-integers (Chapter 6),
the sum of two S-units being a square (Chapter 7) and the Thue equation
(Chapter 8).

Section 2.4, "Lower bounds for linear forms in logarithms" (pages
29–32), quotes without proof the Gelfond–Baker theorems the book uses,
with fully explicit constants: Lemma 2.4 (Waldschmidt 1980) for real and
complex linear forms, Lemma 2.5 (Schinzel 1967) for the two-term p-adic
case over quadratic fields, and Lemma 2.6 (Yu 1987) for the general
p-adic case. The height h(α) is the absolute logarithmic height defined
in Section 2.1 (page 24), h(α) = (1/D) log(a_0^{D/d} ∏_σ max(1, |σ(α)|)),
so that h(p/q) = log max(|p|, |q|) for a rational in lowest terms.
[[de_weger_1989_algorithms_diophantine_equations/lemma_2_6|Lemma
2.6]] bounds ord_𝔭(α_1^{b_1} ⋯ α_n^{b_n} − 1) for nonzero algebraic
𝔭-adic units α_j under the Kummer condition (2.1),
[L(α_1^{1/q}, …, α_n^{1/q}) : L] = q^n for an auxiliary prime q not
dividing p(p^{f_𝔭} − 1), and the coefficient condition
ord_p(b_n) ≤ ord_p(b_j); the constants C_1(2, n), C_1(3, n) and
C'_1(p, n) for n = 2, …, 7 and n ≥ 8 are tabulated on page 32, and the
remark that follows says Yu [1989] removes condition (2.1) "with more or
less the same constants". Chapter 5 opens (page 102) by quoting Tijdeman
[1973]: for S the set of positive integers composed of primes from a
fixed finite set {p_1, …, p_s}, s ≥ 2, there is a computable c depending
on max(p_i) only such that x − y > y/(log y)^c for all x, y ∈ S with
x > y ≥ 3.

The corpus consumes the lemma through one theory page:
[[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591's import row
transcribes Lemma 2.6 as its section B, the Yu-lineage 2-adic source
statement (B.1)–(B.2), specializes it to p = 2 over Q as the cap (B.3),
and consumes it as published at tier 0, single-source]]; its
[[../wiki/theory/g1_tower/L591_linear_forms_import_row/evidence/_index|evidence]]
checks the row's specializations and interval arithmetic and reads neither
this copy nor the theorem. The research copy of that row,
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/linear_forms_import_row/_index|the
linear_forms_import_row route]], carries the same section, and
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/_index|the
dlog_linear_forms_trichotomy route]] and
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/_index|the
coset_minimum_duality route]] consume the lemma only through L591's
interface (I.4). The Tijdeman quotation of page 102 is the per-hop gap
input read by
[[../wiki/research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|the
bounded_type_hop_ceiling route]] and
[[../wiki/research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/_index|the
pillai_source_pass lead]], which also names Theorems 5.1, 5.5, 6.1 and
6.2 in its bounds-and-censuses citation. The
[statement interfaces](sunit_census_statement_interfaces.md) distinguish the
four labeled statements, their exact domains and the limited scope of their
printed tables, and compare only that lead's six-line citation. Chapter 3's
inhomogeneous lattice reduction, also named as transportable machinery,
remains unread here;
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/cycle_lineage_prior_pass/_index|the
cycle_lineage_prior_pass lead]] names the same reduction technology, and
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|the
pair_rigidity_saturation route]] cites Sections 3.9 and 3.11 as the
pure-form frame. The neighboring cards on the linear-forms shelf are
[[bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud–Laurent
1996]], L591's two-logarithm 2-adic leg, and
[[palojarvi_seppala_2022_padic_linear_form/_index|Palojärvi–Seppälä
2022]], the Yu-line bench that L591 does not substitute for this lemma.

**Misprints in the print.** Read once against the PDF and not checked again.
Each item gives the page, what the print has and the intended reading.

- Page 65: the print has `Σ_{i=1}^{n−1} x_i·ϑ_i − (x_n − β′^{(μ)})`. The
  intended reading has the primed `ϑ′_i` in the sum.
- Page 78: the print has `v_0·(a_{m+1} + 2) ≤ v_0·(A_m + 2)`. The intended
  reading is `v_0·(a_{m+1} + 2) ≤ v_0·(A_i + 2)`.
- Page 91: the print has `g_1 = 0`, `g_1 = 1`. The intended reading is
  `g_1 = 0`, `g_2 = 1`.
- Page 96, three times: the print has `γ_t`, `γ′_t` and the square of
  `γ′_t`. The intended subscript is τ in each.
- Pages 138 and 158: the print has `ord_{p_i}(𝔭_i) > 0`, the order of the
  prime ideal at the rational prime. The intended reading is
  `ord_{𝔭_i}(p_i) > 0`.
- Page 145, twice: the print has `(π/π′)^{n_i}` and `(π′/π)^{n_i}`. The
  intended reading is `(π_i/π′_i)^{n_i}` and `(π′_i/π_i)^{n_i}`.
- Page 189: the print has `A < (1/K_2)·log(K_1/L)`. The intended reading
  is `A < (1/K_2)·log(K′_1/L)`.

**Read status: claims checked.** Lemma 2.6 with its constant table and
the following remark (pages 31–32), the height definition (page 24) and
the Tijdeman quotation of page 102 were read clause by clause on the page
images of the CWI scan, with the opening sentences of Chapters 5 and 6
(pages 102 and 115) and the bibliography entries for de Weger [1987] and
Yu (page 212); L591's transcription (B.1)–(B.2) and its table
match the print. Section 2.4 quotes the lemma from Yu [1987] without
proof, and Yu's proof is not verified here.

The [S-integer statement interfaces](sunit_census_statement_interfaces.md)
add clause-by-clause image reading of Theorems 5.1, 5.5, 6.1 and 6.2,
their local domain/exponent definitions, and the specified bounds and table
headers on printed pages 102–103, 106–109, 114–118, 120 and 127–129
(file pages 109–114, 119–123, 125 and 132–134), together with the
valuation definition on printed 28 / file 35. This is author statement
reading, not proof verification. Theorem 6.1's printed `C_1 = U/6·t`
leaves a grouping issue explicit in that account; its imported Lemma 2.6
constants are retained by reference, not re-extracted. The original numerical
example at the missing end of Section 5.2 and the missing Theorem 5.2(a)
remain unread. The readable quotation on printed 108 gives a starting bound
`X < 1.35·10^36`, without supplying a direct comparison of the consumer's
literal `C_2 < 1.35·10^36` display. Chapter 3 algorithms and all four
selected theorem proofs remain unverified; no census has been rerun.

## Extracted results

- [[de_weger_1989_algorithms_diophantine_equations/lemma_2_6|Lemma 2.6 (Yu): the explicit p-adic linear-forms bound]].
- [Theorems 5.1, 5.5, 6.1 and 6.2: exact S-integer statement interfaces](sunit_census_statement_interfaces.md), including the numerical-bound/census distinction and the qualified comparison with the L579 citation.
