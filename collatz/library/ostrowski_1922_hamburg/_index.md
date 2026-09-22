---
name: library/ostrowski_1922_hamburg
title: "Ostrowski (1922): remarks on the theory of Diophantine approximation"
desc: |
  Ostrowski, Bemerkungen zur Theorie der Diophantischen Approximationen,
  Abh. Math. Sem. Univ. Hamburg 1 (1922) 77-98: the original source of the
  Ostrowski numeration system L187 (tier 0) consumes -- every non-negative
  integer is uniquely sum b_i q_i over the convergent denominators of an
  irrational alpha, with 0 <= b_0 < a_1, 0 <= b_i <= a_{i+1} and
  b_i = a_{i+1} forcing b_{i-1} = 0 -- read here only as Allouche-Shallit's
  Theorem 3.9.1. Publisher's PDF held, its display (1) on page 78; unread.
tags: []
sources: []
created: 2026-09-09T20:48:36Z
updated: 2026-09-22T19:22:22Z
---

# Ostrowski (1922): remarks on the theory of Diophantine approximation

[[library/_index|..]]

[[library/ostrowski_1922_hamburg/ostrowski_1922_hamburg.pdf|ostrowski_1922_hamburg.pdf]]: ...

[[library/ostrowski_1922_hamburg/ostrowski_numeration|ostrowski_numeration]]: Ostrowski's numeration system, unread in the paper and recorded in its
carrier form, Theorem 3.9.1 of Allouche-Shallit (page 106): for an
irrational alpha with convergent denominators q_n, every non-negative
integer N is uniquely N = sum_{0 <= i <= j} b_i q_i with 0 <= b_0 < a_1,
0 <= b_i <= a_{i+1} for i >= 1, and b_i = a_{i+1} forcing b_{i-1} = 0;
equivalently b_0 q_0 + ... + b_i q_i < q_{i+1} for every i.

***

## Source and access

A. Ostrowski, *Bemerkungen zur Theorie der Diophantischen
Approximationen*, Abhandlungen aus dem Mathematischen Seminar der
Universität Hamburg (in 1922 "der Hamburgischen Universität") **1**
(1922), 77–98, DOI
[10.1007/BF02940581](https://doi.org/10.1007/BF02940581) (Crossref
record, issued December 1922; the zbMATH/JFM records 48.0185.01 and
48.0197.04 date the volume 1921). The same volume carries the author's
note *Zu meiner Note: „Bemerkungen zur Theorie der Diophantischen
Approximationen“ im 1. Heft dieses Bandes*, DOI
[10.1007/BF02940595](https://doi.org/10.1007/BF02940595), on pages
249–250 by the Crossref record and 250–251 by JFM 48.0185.02 and by
Allouche–Shallit's bibliography; a further correction notice stands in
volume 4 (1925), page 224, DOI
[10.1007/BF02950729](https://doi.org/10.1007/BF02950729) (Crossref).
Both pieces are reprinted in A. Ostrowski, *Collected Mathematical
Papers*, vol. 3, Birkhäuser, 1984, pages 57–78 and 79–80 (Crossref DOIs
10.1007/978-3-0348-9339-8_6 and 10.1007/978-3-0348-9339-8_7; the
Allouche–Shallit entry gives "pp. 57–80").

The held file is the publisher's PDF of the paper, Springer's
per-article download, sponsor-purchased 2026-09-22 through
`https://doi.org/10.1007/BF02940581` (the paper is not open access; the
file prints no license notice, and this card claims no redistribution
right). It has 22 PDF pages
carrying the printed pages 77–98, a 2008 digitization (PageGenie
PDFGenerator) with an OCR text layer that garbles the umlauts, the
displays and much of the German text, so the paper must be read on the
page images; the first page prints the title, "Von Alexander Ostrowski
in Hamburg. (Aus Mitteilungen an Herrn E. Hecke.)" and the section mark
I, the last page "Hamburg, Juli 1921. Mathematisches Seminar der
Universität"; no running head names the journal or the year, and no
download stamp or license notice is printed. Held as
[ostrowski_1922_hamburg.pdf](ostrowski_1922_hamburg.pdf): 798,583
bytes, SHA-256
`0ae331f562c0183ee5ea2fc2d48690426effe671683bda047b4afd4825653b6b`. The
note and the reprint are not held. The consumed statement is read in
its carrier, section 3.9 of the held
[[library/allouche_shallit_2003_automatic_sequences/_index|Allouche–Shallit
(2003)]] (Theorem 3.9.1 on page 106 with its proof on pages 106–107, the
notes on page 126 and the bibliography entry on page 536 of that book),
which attributes the theorem to this paper; the paper's own form of the
expansion is located below. The other carriers the
consumers name, Rockett and Szüsz, *Continued Fractions* (World
Scientific, 1992), and V. Berthé, *Autour du système de numération
d'Ostrowski* (Bull. Belg. Math. Soc., 2001), both listed in
Allouche–Shallit's bibliography, are neither held nor carded.

## Digest and reading status

The JFM review (zbMATH 48.0185.02 displays it) describes the paper as
sharpening results on the sums S(x) of the work reviewed before it "by
using the simplest theorems of continued-fraction theory": for a positive
irrational alpha = [a_0; a_1, a_2, ...] with a_i <= A, |S(x)| <
(3/2) A log x for x > 10; under q_{i+1} = O(q_i^r) with r > 1,
S(x) = O(x^{1 - 1/r}); for every positive irrational alpha,
limsup |S(x)|/log x > 0, and for bounded a_i both limsup S(x)/log x > 0
and liminf S(x)/log x < 0; and, for bounded a_i, the exponential sum
sum_{0 < m <= x} exp(2 pi i alpha m^2) is O(x^{3/4}). The review does not
restate the definition of S(x) and does not mention the numeration
system. On the print, located on the page images of pages 77–81 when
the file was filed and read at statement level only: Section I (pages
77–85) defines, for a positive irrational alpha with convergents
p_i/q_i and R(xi) the non-negative number xi - [xi], the sum
S(x) = sum_{n=1}^{x} (R(n alpha) - 1/2) (page 77); page 78 takes the
index i with q_i <= x < q_{i+1} and writes x in the form (1)
x = b q_i + x', x' = b' q_{i_1} + x'', ..., x^{(k)} = b^{(k)} q_{i_k} +
x^{(k+1)}, with b = b^{(0)}, b', ... positive integers and
q_i <= q_{i_1+1} > x' >= q_{i_1}, q_{i_1} <= q_{i_2+1} > x'' >= q_{i_2},
..., the sequence of the x^{(e)} ending in an x^{(k+1)} = 0 -- the
greedy expansion of x in the convergent denominators, displayed without
a theorem label; page 80 bounds |S(x)| by (1/2) sum_e b^{(e)} <=
(1/2) sum_e a_{i_e+1}, "da b^{(e)} <= a_{i_e+1} ist", and page 81 states
the bound |S(x)| <= (3/2) A log x for x > 10 under a_i <= A that the
review describes. Neither uniqueness of the expansion nor the carry
condition (b_i = a_{i+1} forcing b_{i-1} = 0) is stated on those pages;
whether the paper states them elsewhere was not read. Section II
begins on page 85.

The consumed statement is that representation,
[[library/ostrowski_1922_hamburg/ostrowski_numeration|Ostrowski's
numeration system]], read in Allouche–Shallit's form. Theorem 3.9.1 (page
106): let alpha be an irrational real number with continued fraction
[a_0, a_1, a_2, ...] and convergent denominators (q_n)_{n >= 0}, with
p_{-2} = 0, p_{-1} = 1, q_{-2} = 1, q_{-1} = 0 and p_n = a_n p_{n-1} +
p_{n-2}, q_n = a_n q_{n-1} + q_{n-2} for n >= 0; then every non-negative
integer N can be represented uniquely as N = sum_{0 <= i <= j} b_i q_i
with integers b_i satisfying (1) 0 <= b_0 < a_1, (2) 0 <= b_i <= a_{i+1}
for i >= 1, and (3) for i >= 1, if b_i = a_{i+1} then b_{i-1} = 0. The
proof (pages 106–107) reduces the theorem to the book's general Theorem
3.1.1 by showing that the three conditions are equivalent to the
inequality b_0 q_0 + b_1 q_1 + ... + b_i q_i < q_{i+1} (3.33) for every i.
The notes (page 126) read: "Theorem 3.9.1 is due to Ostrowski [1922].
Also see Fraenkel [1985, Theorem 3]; Berthé [2001]", and name Dupain
(1979) and Ramshaw (1981) as applications to the discrepancy of
(k theta)_{k >= 0}.

[[theory/g0_cycles/L187_rung_sum_completeness/_index|L187]] (tier 0)
cites the system as its one classical input, "(Ostrowski 1922;
Rockett-Szuesz, Continued Fractions; Allouche-Shallit ch. 3, the held
citation base for exactly these expansion and carry rules)", and its
[[theory/g0_cycles/L187_rung_sum_completeness/_proof|proof]] states it,
"cited, not re-proved", as: every integer 0 < b < q_{m+1} has a unique
representation b = sum_{j=0}^{m} c_j q_j with 0 <= c_0 <= a_1 - 1,
0 <= c_j <= a_{j+1} for j >= 1, and c_j = a_{j+1} forcing c_{j-1} = 0.
That is Theorem 3.9.1 with the digits above index m excluded by (3.33),
for theta = log_2 3 (a_1 = a_2 = 1, so c_0 = 0). The proof's next two
facts, E(b) := b theta - sum_j c_j p_j = sum_j c_j (q_j theta - p_j) and
the recurrence beta_{j+1} = beta_{j-1} - a_{j+1} beta_j for
beta_j = |q_j theta - p_j|, are not part of Theorem 3.9.1 or of the two
carrier pages read; the proof derives the recurrence itself from the
integer recurrences, and the identity is the definition of E(b).
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_proof|L188's proof]]
takes the same digits and recurrence "as on L187". On the research side
[[research/g0_cycles/area1_shell_l372/doors/unexplored_leads_shell_ascent/_index|unexplored_leads_shell_ascent]]
says that "classical Ostrowski numeration (Rockett-Szusz; Berthé) proves
exactly the needed digit-bound shape by positivity induction from a
three-term recurrence + positivity + a Wronskian", a description of a
proof route this card has not checked against any print;
Allouche–Shallit's proof proceeds through the inequality (3.33). The
shelf's Ostrowski-automata cards,
[[library/hieronymi_terry_2014_ostrowski_addition_automata/_index|Hieronymi–Terry
(2014)]] and
[[library/baranwal_schaeffer_shallit_2021_ostrowski_automatic/_index|Baranwal–Schaeffer–Shallit
(2021)]], build on the same numeration and are separate sources.

**Read status: unread.** The paper was not read beyond the first pages
of Section I; its expansion (1) on page 78 and the digit bound on page
80 are located, not checked clause by clause against the carrier
theorem, and nothing here verifies the paper's proofs. Theorem 3.9.1
was read clause by clause on the page image of page 106 of the held
Allouche–Shallit PDF, its proof and the inequality (3.33) on the text
layer of pages 106–107, and the notes (page 126) and the bibliography
entry (page 536) on the text layer; the corpus's consumed form agrees
with that carrier statement as recorded above.

## Extracted result

- [[library/ostrowski_1922_hamburg/ostrowski_numeration|Ostrowski's numeration system, in the carrier form of Allouche–Shallit's Theorem 3.9.1]].
