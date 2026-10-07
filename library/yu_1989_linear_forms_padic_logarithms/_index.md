---
name: yu_1989_linear_forms_padic_logarithms
title: "Yu (1989): linear forms in p-adic logarithms"
desc: |
  Kunrui Yu (1989), Acta Arith. 53: Theorem 1 bounds
  ord_P(alpha_1^b_1 ... alpha_n^b_n - 1) under the Kummer condition
  (0.6) and the coefficient condition (0.7), with the constant table
  C_1(p, n); the print of the Bonn report MPI/87-20 that de Weger's
  Lemma 2.6 quotes, whose statement and constants agree with it apart
  from a simplified W. Theorem 2 and its Corollary are not consumed.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-09T20:24:11Z
updated: 2026-10-07T19:45:55Z
---

# Yu (1989): linear forms in p-adic logarithms

[[_index|..]]

[[yu_1989_linear_forms_padic_logarithms/theorem_1|theorem_1]]: For nonzero algebraic P-adic units alpha_j satisfying the Kummer
condition (0.6) and the coefficient condition (0.7), with
alpha_1^b_1 ... alpha_n^b_n != 1, ord_P(alpha_1^b_1 ... alpha_n^b_n - 1)
is below the explicit product with C_1(p, n) from the printed table
(Acta Arith. 53, pages 109-110).

[[yu_1989_linear_forms_padic_logarithms/yu_1989_linear_forms_padic_logarithms.pdf|yu_1989_linear_forms_padic_logarithms.pdf]]: ...

***

## Source and access

Kunrui Yu, *Linear forms in p-adic logarithms*, Acta Arithmetica **53**
(1989), no. 2, 107–186. DOI
[10.4064/aa-53-2-107-186](https://doi.org/10.4064/aa-53-2-107-186)
(Crossref; the fascicle's contents page lists "K. Yu, Linear forms in
p-adic logarithms ... 107–186", and the running head reads "ACTA
ARITHMETICA LIII (1989)"). Received 4 June 1987 and in revised form 12
February 1988 (page 186); the author's addresses are the
Max-Planck-Institut für Mathematik, Bonn, and the Institute of
Mathematics, Academia Sinica, Beijing; the paper is dedicated to the
memory of V. G. Sprindžuk. The inspected copy is the scan in the
Polish digital mathematics library
(`http://matwbn.icm.edu.pl/ksiazki/aa/aa53/aa5321.pdf`, the file the
journal's IMPAN record for the DOI links). Held as
[yu_1989_linear_forms_padic_logarithms.pdf](yu_1989_linear_forms_padic_logarithms.pdf):
7,153,029 bytes. It has 41 PDF pages with two printed pages per PDF page and no
text layer. PDF page 1 carries the fascicle's contents page ("Conspectus
materiae tomi LIII, fasciculi 2") and page 107; PDF page k ≥ 2 carries pages
2k + 104 and 2k + 105, so Theorem 1 (pages 109–110) sits on PDF pages 2 and 3.
Everything below was read on the page images. The contents page prints
"© Copyright by Państwowe Wydawnictwo Naukowe, Warszawa 1989"; nothing
is inferred from it. IMPAN's article page offers the PDF "Free download
under CC-BY license", no version named
(https://doi.org/10.4064/aa-53-2-107-186, read 2026-10-02); the page grant
decides over the printed copyright line.

The print and the Bonn report. The print's bibliography lists as [37]
"— Linear forms in the p-adic logarithms, Max-Planck-Institut für
Mathematik, Bonn, MPI/87-20" (page 186), the report that de Weger's
tract cites as Yu [1987], "to appear in Acta Arith.", and quotes as its
Lemma 2.6 (recorded on the
[[de_weger_1989_algorithms_diophantine_equations/lemma_2_6|de
Weger card]]); the acknowledgment on page 112 says the research was
done at the Max-Planck-Institut für Mathematik, Bonn, on an Alexander
von Humboldt fellowship. The print's title omits the "the" of the
report's title. The report itself is not held; what this card compares
is the tract's quotation with the print.

## Digest and reading status

Introduction and results (pages 107–112). After the history from Mahler
and Gelfond to Baker, Coates and Sprindžuk, the paper recalls van der
Poorten's Theorems 1 VdP and 2 VdP of 1977 (page 108) and states that
his proof "involves several errors and inaccuracies", so that "a
complete revision is necessary"; it proves two theorems that imply the
results announced at the Durham symposium of 1986 (Yu [36]). Setting
(pages 108–109): α_1, …, α_n (n ≥ 2) are non-zero algebraic numbers,
K = Q(α_1, …, α_n), D = [K : Q]; 𝔭 is a prime ideal of O_K above the
rational prime p with ramification index e_𝔭 and residue class degree
f_𝔭, N𝔭 = p^{f_𝔭}; ord_𝔭 is the order at 𝔭 and ord_𝔭 β = e_𝔭 ord_p β
for β ∈ K_𝔭; h(α) is the logarithmic absolute height (Chapter 2);
b_1, …, b_n are rational integers, and q is a rational prime with

    (0.1)  q ∤ p(p^{f_𝔭} − 1).

The parameters V_1, …, V_n, V^+_{n−1}, B_0, B_n, B′, B, W are real
numbers with (0.2) V_j ≥ max(h(α_j), f_𝔭 log p / D), V_1 ≤ … ≤ V_{n−1},
V^+_{n−1} = max(1, V_{n−1}); (0.3) B_0 ≥ min_{b_j ≠ 0} |b_j|, B_n ≥ |b_n|,
B′ ≥ max_{1≤j<n} |b_j|, B ≥ max{|b_1|, …, |b_n|, 2}; and (0.4) W ≥
max{log(1 + (3/(8n)) (f_𝔭 log p / D)(B_n/V_1 + B′/V_n)), log B_0,
f_𝔭 log p / D} if min_j ord_p b_j > 0, the same without log B_0 if
min_j ord_p b_j = 0; the print notes that (0.4) is implied by
W ≥ max{log(1 + 3B/(4n)), log B_0, f_𝔭 log p / D} in the first case and
W ≥ max{log(1 + 3B/(4n)), f_𝔭 log p / D} in the second.
[[yu_1989_linear_forms_padic_logarithms/theorem_1|Theorem 1]]
(pages 109–110) assumes (0.5) ord_𝔭 α_j = 0, (0.6) the Kummer condition
[K(α_1^{1/q}, …, α_n^{1/q}) : K] = q^n, (0.7) ord_p b_n ≤ ord_p b_j for
1 ≤ j ≤ n − 1 and (0.8) α_1^{b_1} ⋯ α_n^{b_n} ≠ 1, and bounds
ord_𝔭(α_1^{b_1} ⋯ α_n^{b_n} − 1) by the product of C_1(p, n) a_1^n
n^{n+5/2} q^{2n}(q − 1) log²(nq)(p^{f_𝔭} − 1)(2 + 1/(p − 1))^n
(f_𝔭 log p)^{−(n+2)} D^{n+2} V_1 ⋯ V_n with (W/(6n) + log(4D)) and
(log(4D V^+_{n−1}) + f_𝔭 log p/(8n)), where a_1 = 56e/15 for 2 ≤ n ≤ 7
and 8e/3 for n ≥ 8 and C_1(p, n) is tabulated for n = 2, …, 7 and n ≥ 8
at p = 2, p = 3 and, through C′_1(p, n) and the factor (2 + 1/(p − 1))²,
p ≥ 5. A Remark (page 110) verifies C_1(p, n) a_1^n ≤ 2770008 (8e/3)^n
for all p and n ≥ 2, so that Theorem 1 implies Theorem 1 of Yu [36].
Theorem 2 (pages 110–111) assumes (0.5)–(0.8) with W satisfying (0.9)
instead of (0.4) and bounds the same order by C_2(p, n) a_2^n n^{n+7/2}
q^{2n}(q − 1) log²(nq) e_𝔭 (p^{f_𝔭} − 1)(2 + 1/(p − 1))^n
(f_𝔭 log p)^{−(n+2)} D^{n+2} V_1 ⋯ V_n (W/(6n) + log(4D))², with no
V^+_{n−1} factor and its own tables a_2(p, n) ∈ {8e/3, 5e/2} and
C_2(p, n) (C_2(2, 2) = 338071); its Corollary (pages 111–112) removes
(0.7) when (0.9) is replaced by (0.10). Page 112 adds that "Studies with
G. Wüstholz are in progress so as to remove the Kummer condition (0.6)
and the appearance of V^+_{n−1} in the bounds of Theorem 1"; the print
cites Wüstholz [35] for the multiplicity estimates expected to achieve
this, but names no paper reporting these studies, and its bibliography
lists none. The tract's
remark cites an independence-free result as Yu [1989], "to appear",
under the bare title "Linear forms in p-adic logarithms" (recorded on the
de Weger card); that work is not held, whether it is the outcome of these
studies is not established here, and this card carries no constants for
it. Chapters 1–5 and the Appendix (pages 112–185) prove the theorems and
correct van der Poorten's interpolation formula (Remark, page 185); they
were not read.

Comparison with the tract's Lemma 2.6 (the
[[de_weger_1989_algorithms_diophantine_equations/lemma_2_6|de
Weger card]]). The hypotheses (0.1) and (0.5)–(0.8), the parameters (0.2)
and (0.3), every factor of the bound, a_1 and all twenty-one entries of
the table (C_1(2, n) = 768523, 476217, 373024, 318871, 284931, 261379,
2770008; C_1(3, n) = 167881, 104028, 81486, 69657, 62243, 57098, 116055;
C′_1(p, n) = 87055, 53944, 42255, 36121, 32276, 24584, 311077) agree
with the print. The differences: (i) the tract requires
W ≥ max(log(1 + 3B/(4n)), log B_0, f_𝔭 log p / d) unconditionally, which
is the print's simplified sufficient condition for (0.4) with log B_0
kept in both cases, so the tract's W satisfies (0.4) whatever
min_j ord_p b_j is, and the tract's statement is the print's Theorem 1
under this weaker admissible W; (ii) the print indexes (0.7) by
1 ≤ j ≤ n − 1 where the tract writes j = 1, …, n, the same condition;
(iii) the print writes K and D where the tract writes L and d, and
(f_𝔭 log p)^{−(n+2)} D^{n+2} where the tract writes
(f_𝔭 log p / d)^{−(n+2)}; (iv) the tract's title for the report carries
"the", the print's does not; (v) the Remark, Theorem 2 and its Corollary
are the print's and are not in the tract. The tract's remark that Yu
[1989] removes (2.1) "with more or less the same constants" concerns a
work this print does not contain and is not checked by it.

The corpus consumes Theorem 1 through the tract, at tier 0, on one
theory page: [[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591]]
transcribes the tract's Lemma 2.6 as its section B, displays (B.1)–(B.2)
with the table, specializes it to p = 2, L = Q as the cap (B.3), makes
(B.3), with n = 2 or 3, supply the first-power coefficient bound (I.4) of
its interface C2 "only under its printed Kummer-degree and
coefficient-order hypotheses" (the interface's (I.3) is Bugeaud–Laurent's
(C.1) specialized, with no Kummer rider), discharges (0.8) on a Collatz
bridge in its degenerate-case ledger, and records the tract as "the
Yu-lineage primary carrier"; it points to this card's Theorem 1 as the
print behind the tract's quotation and records that the tract's
statement and table agree with it, the tract's W being the print's
simplified sufficient condition for (0.4), as the comparison above
finds.
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/linear_forms_import_row/_index|The
linear_forms_import_row route]] carries the same section B;
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/_index|dlog_linear_forms_trichotomy]]
names "Yu's p-adic linear forms" among its unconditional caps, calls
"Yu's n-log form (L591 (B.2)–(B.3))" four orders worse than the two-log
cap at two logarithms, and lists "Yu/de Weger CWI-65 (B.2)–(B.3)" as a
landed leg, all through L591;
[[../wiki/research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/_index|pillai_source_pass]]
records "Yu 1987 (Lemma 2.6 with C_1(2,2) = 768523; … Yu 1989 removes
the independence condition …)" from the tract, pointing to this card's
Theorem 1 as the print of Yu 1987; and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/four_currency_exhaustion/_index|four_currency_exhaustion]]
names "Yu's p-adic logarithms" as a named-place currency without a
statement.
[[../wiki/theory/g2_divergence/cyc/L239_corner_reduction_theorem/_proof|L239's
proof]] records that it uses "no Yu p-adic bounds". On the linear-forms
shelf,
[[bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud–Laurent
1996]] is L591's two-logarithm 2-adic leg and
[[palojarvi_seppala_2022_padic_linear_form/_index|Palojärvi–Seppälä
2022]] the modern Yu-line bench that L591 does not substitute for this
theorem; the series *p-adic logarithmic forms and group varieties*
I–III, carded at [[yu_1998_padic_logarithmic_forms_i/_index|Yu
(1998)]], [[yu_1999_padic_logarithmic_forms_ii/_index|Yu
(1999)]] and [[yu_2007_padic_logarithmic_forms_iii/_index|Yu
(2007)]], and Yu's Acta Math. 211 (2013) paper are later works. The
author is not the Han Yu of arXiv:1811.11073, carded at
[[yu_han_2021_tams_arxiv/_index|Han Yu (2021)]].

**Read status: claims checked.** The contents page, pages 107–113
(Introduction and results, with the opening of Chapter 1) and pages
185–186 (the end of the Appendix, the references and the received dates)
were read on the page images; Theorem 1 with (0.1)–(0.8) and its table
were read clause by clause and compared with the tract's Lemma 2.6 as
transcribed on the de Weger card and with L591's (B.1)–(B.2), which
agree with the print as recorded above. Theorem 2 and its Corollary were
read as statements and are consumed nowhere. Chapter 2's definition of
h(α), Chapters 1–5 and the Appendix were not read, and no proof is
verified.

## Extracted result

- [[yu_1989_linear_forms_padic_logarithms/theorem_1|Theorem 1: the explicit p-adic bound under the Kummer condition]].
