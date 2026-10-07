---
name: ostrowski_1922_hamburg
title: "Ostrowski (1922): remarks on the theory of Diophantine approximation"
desc: |
  Ostrowski, Bemerkungen zur Theorie der Diophantischen Approximationen,
  Abh. Math. Sem. Univ. Hamburg 1 (1922) 77-98: the source of the
  Ostrowski numeration L187 (tier 0) consumes. The paper expands a positive
  integer greedily in the convergent denominators of a positive irrational
  (display (1), page 78), each digit at most a_{i+1} (page 80); uniqueness
  and the carry rule are stated only in the carrier, Allouche-Shallit's
  Theorem 3.9.1. PDF held; expansion and digit bound claims checked.
tags: []
sources: []
license: unstated
created: 2026-09-09T20:48:36Z
updated: 2026-10-07T08:24:55Z
---

# Ostrowski (1922): remarks on the theory of Diophantine approximation

[[_index|..]]

[[ostrowski_1922_hamburg/ostrowski_1922_hamburg.pdf|ostrowski_1922_hamburg.pdf]]: ...

[[ostrowski_1922_hamburg/ostrowski_numeration|ostrowski_numeration]]: Ostrowski's numeration in its carrier form, Theorem 3.9.1 of
Allouche-Shallit (page 106): for an irrational alpha with convergent
denominators q_n, every non-negative integer N is uniquely
N = sum_{0 <= i <= j} b_i q_i with 0 <= b_0 < a_1, 0 <= b_i <= a_{i+1}
for i >= 1, and b_i = a_{i+1} forcing b_{i-1} = 0; equivalently
b_0 q_0 + ... + b_i q_i < q_{i+1} for every i. The paper prints the
expansion (1) and the digit bound, claims checked, but neither
uniqueness nor the carry rule.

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
per-article download, fetched 2026-09-22 through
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
bytes. The scan prints no notice, and the publisher's page for the article,
read on 2026-10-02, shows no copyright line or license
(https://link.springer.com/article/10.1007/BF02940581); the term is unstated.
The note and the reprint are not held. The consumed statement is read in its
carrier, section 3.9 of the held
[[allouche_shallit_2003_automatic_sequences/_index|Allouche–Shallit
(2003)]] (Theorem 3.9.1 on page 106 with its proof on pages 106–107, the
notes on page 126 and the bibliography entry on page 536 of that book), which
attributes the theorem to this paper; the paper's own form of the expansion
is located below. The other carriers the consumers name, Rockett and Szüsz,
*Continued Fractions* (World Scientific, 1992), and V. Berthé, *Autour du
système de numération d'Ostrowski* (Bull. Belg. Math. Soc., 2001), both
listed in Allouche–Shallit's bibliography, are neither held nor carded.

## Digest and reading status

The paper is written as communications to Hecke in three sections; its
printed pages 77–98 are PDF pages 1–22 (printed page = PDF page + 76).
It was read here in full on the page images, the expansion statements
clause by clause and the other results at statement level; the OCR text
layer was not relied on. Throughout, alpha is a real irrational, positive
in Section I (page 77) and any real irrational from Section II on (page
85), with continued fraction a_0 + 1/(a_1 + 1/(a_2 + ...)), convergents
p_i/q_i with q_{i+1} = a_{i+1} q_i + q_{i-1}, q_0 = 1, q_1 = a_1, and
alpha - p_i/q_i = theta_i/(q_i q_{i+1}) with |theta_i| < 1 (page 77; the
paper prints a script theta); R(beta) = beta - [beta] is the fractional
part and S(x) = sum_{n=1}^{x} (R(n alpha) - 1/2) for integers x >= 1
(page 77). Section I (pages 77–85) proves the Hardy–Littlewood assertion
that S(x) = O(log x) when the partial quotients are bounded, in the
explicit form |S(x)| <= (3/2) A log x for x > 10 when every a_i <= A
(page 81), and extends the method: |S(x)| < c_6 x^{1 - 1/r} when
q_{i+1} < c q_i^r for fixed c > 0 and r > 1 (page 82), hence the exponent
1 - 1/(2 sqrt(n) - 1) for a real algebraic alpha of degree n through
Siegel's approximation theorem (page 82); |S(x)| < c x/log x and
|S(x)| < c x/sqrt(log x) under Störmer's two lower bounds
|alpha - p/q| > e^{-lambda q} and > e^{-lambda q^2} (page 83); and the
same orders for the alternating sums sum_{n <= x} (-1)^n R(n alpha)
(pages 83–85; at most 27 A log x in absolute value for bounded a_i and
x > 10, page 85), through a lemma turning a growth bound
q_{i+1} < phi(q_i) for alpha, phi non-decreasing with phi(y) >= y and
phi(2y) >= 2 phi(y) for y > 1, into qbar_{i+1} < phi(4 qbar_i) for the
barred denominators qbar_i of the convergents of 2 alpha (page 84).
Section II (pages 85–92) answers Hardy–Littlewood's question whether
log x is the true order: for every real irrational alpha,
limsup |S(x)|/log x >= 1/720 (page 90, announced on page 85); for
bounded a_i <= A both
limsup S(x)/log x >= 1/(8 (A+1)^6) and liminf S(x)/log x <= -1/(8 (A+1)^6)
(page 87); and for every monotone phi(x) -> infinity, however slow, there
are alpha with liminf S(x)/phi(x) >= 0 and alpha with
limsup S(x)/phi(x) <= 0 (pages 90–92), built from continued fractions
whose odd-index (or even-index) partial quotients are all 1 while the
others grow fast (pages 91–92). The section closes by leaving open whether
S(x) can stay bounded on one side for some alpha (page 92). Section III
(pages 92–98) counts the R(n alpha), n <= x, in an interval of length rho:
N(x) = x rho + Theta_5 sum_e b^{(e)} with |Theta_5| <= 12 (page 95), hence
x rho + Theta_6 A log x with |Theta_6| <= 36 for a_n <= A and x > 10, and
x rho + O(x^{1 - 1/r}) when q_{i+1} = O(q_i^r) (page 95), with the
Störmer-type orders on page 96; Weyl differencing then gives
sum_{n <= x} e^{2 pi i (alpha n^2 + beta n)} = O(x^{3/4}) whenever
q_{i+1} = O(q_i^2), in particular for bounded partial quotients and, by
Siegel, for real algebraic alpha of degree 2 and 3, and the weaker orders
O(x^{1 - 1/(2r)}), O(x/sqrt(log x)) and O(x/(log x)^{1/4}) under the
weaker growth conditions (pages 96–98). The paper is signed Hamburg, July
1921. The JFM review names the S(x) bounds, the limsup and liminf results
and the exponential-sum estimate, agreeing with the print, and does not
mention the expansion. No page of the corpus consumes any of these
results.

**The expansion the corpus consumes.** The numeration is the paper's
working tool, never a labelled theorem. Page 78 takes the index i with
q_i <= x < q_{i+1} and writes x by the greedy scheme, display (1):
x = b q_i + x', x' = b' q_{i_1} + x'', ..., x^{(k)} = b^{(k)} q_{i_k} +
x^{(k+1)}, where the digits b = b^{(0)}, b', ..., b^{(k)} are, in the
paper's words, "ganze positive Zahlen" (page 78), each remainder satisfies
q_{i_e} <= x^{(e)} < q_{i_e + 1} with q_{i_e + 1} <= q_{i_{e-1}} (so the
indices i > i_1 > i_2 > ... strictly decrease), and the remainders end in
x^{(k+1)} = 0. Read clause by clause, this is the existence half of the
system: every positive integer x is a sum of convergent denominators with
positive digits at strictly decreasing indices, each digit the integer part
of its remainder divided by its denominator, and x < q_{m+1} puts the top
index at or below m. Page 80 asserts the digit bound, "da b^{(e)} <=
a_{i_e+1} ist" (page 80), without argument; that it follows in one line
from x^{(e)} < q_{i_e+1} = a_{i_e+1} q_{i_e} + q_{i_e-1}, by the recurrence
and the positivity of the denominators, is this card's remark, not the
paper's. The scheme is reused, among other places, on pages 81, 91 and 95 and
cited as Schema (1) on pages 87 and 93 (page 94 continues the page-93
expansion, and pages 97–98 use the digit sums sum_e b^{(e)} again, beside
barred copies for the convergents of -2 alpha); page 95 uses the digit sum
sum_e b^{(e)} q_{i_e} = x, and page 89 writes such a sum in its own notation;
and page 89 runs the other direction once, in a special case: a prescribed
digit vector with digits
b_k = [a_{i_k}/2] for a_{i_k} >= 2 and b_k = 1 for a_{i_k} = 1, at indices
i_k - 1 at least eight apart (page 88 prints the gap condition on the
a_{i_k}, a misprint for the indices, which the construction and the
page-89 induction resolve), is shown, by downward induction on the
remainders, to be the scheme-(1) expansion of the integer it defines.
Two pieces of the carrier theorem are not in the print: uniqueness of the
expansion is nowhere stated, and the carry rule (a digit equal to
a_{i_e+1} forces the digit at index i_e - 1 to vanish) is nowhere stated,
although it is implicit in the scheme (a full digit leaves a remainder
below q_{i_e-1}, so the next index is at most i_e - 2; again this card's
remark). The lowest digit's bound b < a_1 is likewise implicit only: index
0 carries q_0 = 1 and a remainder x^{(e)} < q_1 = a_1. Conventions that
matter to the consumers: alpha is positive on page 78, where the scheme is
introduced (Sections II and III reuse it for any real irrational), and x
is a positive integer; zero digits do not occur (an unused denominator is
a skipped index, so the paper's k + 1 digits are the corpus's nonzero
c_j); a_0 is the integer part and a_1 >= 1 the first partial quotient; the
last digit's index is k on page 78 and k - 1 on pages 91 and 93; the sign
rule sign theta_n = (-1)^n is invoked on page 87; and page 79 computes
R(b q_i alpha) = b q_i theta_i/(q_i q_{i+1}), that is b theta_i/q_{i+1},
equivalently b (q_i alpha - p_i) by the page-77 definition of theta_i, for
a single digit when theta_i > 0. The recurrence
beta_{j+1} = beta_{j-1} - a_{j+1} beta_j and the digit-sum identity for
b theta - sum_j c_j p_j that L187 states are not in the paper, which
prints only the q-recurrence (page 77) and the
single-digit identity just named.

**Carrier.** The statement the corpus cites is Theorem 3.9.1 of the held
[[allouche_shallit_2003_automatic_sequences/_index|Allouche–Shallit
(2003)]], page 106, restated: for an irrational real alpha with continued
fraction [a_0, a_1, a_2, ...] and convergent denominators (q_n)_{n >= 0},
where p_{-2} = 0, p_{-1} = 1, q_{-2} = 1, q_{-1} = 0 and
p_n = a_n p_{n-1} + p_{n-2}, q_n = a_n q_{n-1} + q_{n-2} for n >= 0, each
integer N >= 0 has exactly one expansion N = sum_{0 <= i <= j} b_i q_i
with integer digits satisfying (1) 0 <= b_0 < a_1, (2) 0 <= b_i <= a_{i+1}
for i >= 1, and (3) for i >= 1, b_i = a_{i+1} forces b_{i-1} = 0. The
proof (pages 106–107) reduces the theorem to the book's general Theorem
3.1.1 by showing that the three conditions are equivalent to the
inequality b_0 q_0 + b_1 q_1 + ... + b_i q_i < q_{i+1} (3.33) for every i.
The notes (page 126) attribute Theorem 3.9.1 to this paper, point to
Fraenkel (1985, Theorem 3) and Berthé (2001), and name Dupain (1979) and
Ramshaw (1981) as applications to the discrepancy of (k theta)_{k >= 0}.
Theorem 3.9.1 was read clause by clause on the page image of page 106 of
the held Allouche–Shallit PDF, its proof and the inequality (3.33) on the
text layer of pages 106–107, and the notes (page 126) and the bibliography
entry (page 536) on the text layer; the carrier's positive-digit
expansion, read against display (1), is the paper's scheme with zero
digits written in and the carrier's uniqueness and carry clauses added.
The other carriers the consumers name, Rockett–Szüsz (1992) and Berthé
(2001), are not held.

**Consumers.**
[[../wiki/theory/g0_cycles/L187_rung_sum_completeness/_index|L187]] (tier 0)
cites the system as its one classical input, naming this paper with
Rockett–Szüsz and Allouche–Shallit chapter 3 and recording this card's
reading limit, and its
[[../wiki/theory/g0_cycles/L187_rung_sum_completeness/_proof|proof]] states it,
"cited, not re-proved", as: every integer 0 < b < q_{m+1} has a unique
representation b = sum_{j=0}^{m} c_j q_j with 0 <= c_0 <= a_1 - 1,
0 <= c_j <= a_{j+1} for j >= 1, and c_j = a_{j+1} forcing c_{j-1} = 0.
Against the print: existence, the positivity and range of the digits, the
vanishing of every digit above index m when b < q_{m+1}, and the bound
c_j <= a_{j+1} agree with display (1) and page 80 (the paper's b^{(e)} at
index i_e is the corpus's c_{i_e}, and c_0 <= a_1 - 1 is the remainder
condition at index 0); uniqueness and the carry rule are the carrier's,
not the paper's, which the consumer's link label discloses. The sign
alternation of q_j theta - p_j that L187 certifies numerically is the
paper's sign rule on page 87. The two further facts L187 uses, the
identity E(b) := b theta - sum_j c_j p_j = sum_j c_j (q_j theta - p_j) and
the recurrence beta_{j+1} = beta_{j-1} - a_{j+1} beta_j for
beta_j = |q_j theta - p_j|, are in neither the paper nor Theorem 3.9.1;
L187's proof derives the recurrence itself and the identity is the
definition of E(b), as L187 says.
[[../wiki/theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_proof|L188's proof]]
takes the same digits and recurrence "as on L187". On the research side
[[../wiki/research/g0_cycles/area1_shell_l372/doors/unexplored_leads_shell_ascent/_index|unexplored_leads_shell_ascent]]
says that classical Ostrowski numeration, in Rockett–Szüsz and Berthé,
proves the digit-bound shape by positivity induction from a three-term
recurrence, positivity and a Wronskian, a route this card has not checked
against those unheld texts; in this paper the digit bound is asserted
without argument (page 80) and needs only the recurrence and the
positivity of the denominators, as remarked above, while the carrier's
proof runs through (3.33). That door's sentence and the shelf page
[[dynamics_symbolic|dynamics_symbolic]]'s row carry the present
reading; L187's link label "card unread" described this card before it
and now reads "card claims checked for the expansion scheme, display (1),
page 78, and the digit bound, page 80; uniqueness and the carry rule read
in Allouche-Shallit Theorem 3.9.1". The
[[allouche_shallit_2003_automatic_sequences/_index|Allouche–Shallit
card]] refers to the page-106 check retained above. The
[[dupain_sos_1980_one_sided_discrepancy_boundedness/_index|Dupain–Sós
(1980)]] card names this paper as that paper's reference [13], a
bibliographic hook that consumes no statement. The shelf's
Ostrowski-automata cards,
[[hieronymi_terry_2014_ostrowski_addition_automata/_index|Hieronymi–Terry
(2014)]] and
[[baranwal_schaeffer_shallit_2021_ostrowski_automatic/_index|Baranwal–Schaeffer–Shallit
(2021)]], build on the same numeration and are separate sources.

**Read status: claims checked** for the statements the corpus consumes as
the paper prints them: the setting on page 77 (continued fraction,
convergents, the q-recurrence with q_0 = 1 and q_1 = a_1, theta_i with
|theta_i| < 1, R and S), the expansion scheme (1) with its digit, index
and remainder conditions on page 78, the digit bound on page 80 and the
sign rule on page 87, each read clause by clause on the page images.
Uniqueness and the carry rule are not statements of the paper; for them
this card records no grade against the paper. They are clauses of the
carrier, Theorem 3.9.1 on page 106 of the held Allouche–Shallit PDF, read
clause by clause as recorded above, and the
[[allouche_shallit_2003_automatic_sequences/_index|Allouche–Shallit
card]]'s claims-checked grade for that theorem covers them. Everything
else in the paper is unread in the anatomy's sense: the results of
Sections I–III were read at statement level on the page images and are
listed above, but no
page consumes them, none was checked against a consumer, and no proof in
the paper or in the carrier was followed or verified.

## Extracted result

- [[ostrowski_1922_hamburg/ostrowski_numeration|Ostrowski's numeration system, in the carrier form of Allouche–Shallit's Theorem 3.9.1]].
