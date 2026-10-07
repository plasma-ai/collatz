---
name: ddamulira_luca_rakotomalala_2017_matveev_carrier
title: "Ddamulira–Luca–Rakotomalala (2017): Pillai's problem for F_n − 2^m"
desc: |
  Ddamulira–Luca–Rakotomalala (arXiv:1707.07229v1): all integers with two
  representations F_n − 2^m; its §2 Theorem 2 restates Matveev's bound
  log|Λ| > −1.4·30^{l+3} l^{4.5} d_L² (1 + log d_L)(1 + log D) A_1 ··· A_l for
  Λ = ∏ η_i^{d_i} − 1 over a real field L, with the A_j called positive
  integers -- the frozen quotation carrier of L591's archimedean leg, checked
  here against the carrier only.
tags: []
sources: []
license: reserved
created: 2026-09-09T18:00:49Z
updated: 2026-10-07T19:25:34Z
---

# Ddamulira–Luca–Rakotomalala (2017): Pillai's problem for F_n − 2^m

[[_index|..]]

[[ddamulira_luca_rakotomalala_2017_matveev_carrier/ddamulira_luca_rakotomalala_2017_matveev_carrier.pdf|ddamulira_luca_rakotomalala_2017_matveev_carrier.pdf]]: ...

[[ddamulira_luca_rakotomalala_2017_matveev_carrier/theorem_2|theorem_2]]: As printed on page 2 of arXiv:1707.07229v1 and attributed to Matveev: for
η_1, ..., η_l in a real algebraic number field L of degree d_L, not 0 or 1,
nonzero integers d_i, D = max{|d_i|, 3}, Λ = ∏ η_i^{d_i} − 1 ≠ 0 and
"positive integers" A_j ≥ max{d_L h(η_j), |log η_j|, 0.16},
log|Λ| > −1.4·30^{l+3} l^{4.5} d_L² (1 + log d_L)(1 + log D) A_1 ··· A_l.

***

## Source and access

Mahadi Ddamulira, Florian Luca and Mihaja Rakotomalala, *On a problem of
Pillai with Fibonacci numbers and powers of 2*,
[arXiv:1707.07229](https://arxiv.org/abs/1707.07229) [math.NT], version 1,
submitted 22 July 2017 and the only arXiv version (the listing's comment
reads "11 pages"). The arXiv record gives the journal reference
"Proceedings Mathematical Sciences, 2017" and the related DOI
[10.1007/s12044-017-0338-3](https://doi.org/10.1007/s12044-017-0338-3),
which Crossref resolves to Proceedings – Mathematical Sciences (Indian
Academy of Sciences) **127** (2017), no. 3, 411–421, published online 10 May
2017; the version of record was not inspected. The arXiv text thanks the
referee and J. J. Bravo in its acknowledgments.

The inspected copy is the arXiv v1 PDF (`https://arxiv.org/pdf/1707.07229v1`).
Held as
[ddamulira_luca_rakotomalala_2017_matveev_carrier.pdf](ddamulira_luca_rakotomalala_2017_matveev_carrier.pdf):
145,455 bytes. The arXiv record names arXiv's non-exclusive distribution license
(arXiv:1707.07229), every other right reserved. It has 9 pages, and its first
page carries the stamp "arXiv:1707.07229v1 [math.NT] 22 Jul 2017". It is the
copy L591's card reads. The file is LaTeX-produced with a reliable text layer;
Theorem 2 was read on the page image as well. The file prints no usage notice.

## Digest and reading status

The paper (§1, page 1) recalls Pillai's theorem that for coprime a, b the
equation c = a^x − b^y has at most one positive solution once c > c_0(a, b),
Pillai's conjecture for (a, b) = (3, 2) with its three exceptional c
(1 = 3 − 2 = 3² − 2³, −5, −13) confirmed by Stroeker and Tijdeman, and
finds all integers c admitting two representations c = F_n − 2^m with
n ≥ 2, m ≥ 1 (representations with n ∈ {1, 2} counted once; the
introduction says positive integers, but Theorem 1's eight values include
0 and four negative ones): Theorem 1 names them and refers their
representations to display (1). §2 (page 2) states the tool: for an algebraic
number η of degree d with minimal polynomial a_0 ∏ (x − η^{(i)}) over the
integers, the logarithmic height is
h(η) = (1/d)(log|a_0| + Σ log max{|η^{(i)}|, 1}); for L an algebraic number
field of degree d_L, η_1, ..., η_l ∈ L not 0 or 1, nonzero integers
d_1, ..., d_l, D = max{|d_1|, ..., |d_l|, 3}, Λ = ∏ η_i^{d_i} − 1, and
"positive integers" A_1, ..., A_l with
A_j ≥ h'(η_j) := max{d_L h(η_j), |log η_j|, 0.16},
[[ddamulira_luca_rakotomalala_2017_matveev_carrier/theorem_2|Theorem 2]]
("due to Matveev [5]"): if Λ ≠ 0 and L ⊂ R then
log|Λ| > −1.4·30^{l+3} l^{4.5} d_L² (1 + log d_L)(1 + log D) A_1 A_2 ··· A_l.
Reference [5] is Matveev's Izvestiya paper of 2000 (Izv. Ross. Akad. Nauk
Ser. Mat. 64, 125–180; Izv. Math. 64, 1217–1269), held on
[[matveev_2000_linear_forms/_index|the Matveev card]], claims
checked there (printed pages 1217–1220 and 1225–1226). §3 (pages 2–9)
proves Theorem 1: Binet's formula and α^{k−2} ≤ F_k ≤ α^{k−1} give
n − 4 < c_1 m and n − 1 > c_1(m − 1) with c_1 = log 2/log α; a computer
search settles n ≤ 400; for n ≥ 400 Theorem 2 is applied with l = 3,
(η_1, η_2, η_3) = (√5, α, 2), (d_1, d_2, d_3) = (−1, n, −m), L = Q(√5),
d_L = 2 and A_1 = log 5, A_2 = log α, A_3 = 2 log 2 — non-integral choices,
so the paper's own application does not honor the "positive integers"
wording — yielding min{(n − n_1) log α, (m − m_1) log 2} < 1.2 × 10^{12}
(1 + log n); two cases, each a further application of Theorem 2, bound the
maximum by 1.8 × 10^{24}(1 + log n)² (display (11), page 5), a third
application gives n < 7 × 10^{42} (page 6), and Lemma 3 (page 6), a slight
variation of Dujella and Pethő's generalization of Baker–Davenport, applied
on pages 6–9 with Legendre's criterion for the exceptional cases, forces
n < 400. The paper's own theorem has no corpus consumer; the corpus uses
page 2 as a quotation carrier for Matveev's bound.

[[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591's linear-forms
import row]] is the consumer: its archimedean source statement A quotes
Theorem 2 from this copy ("PDF p. 2"), writing D_0 for D and Delta for Λ,
records that the carrier "literally calls the A_j 'positive integers'" while
its own application chooses non-integral A_j such as log α, keeps every
corollary valid under the statement as printed by using integer A_j, and
cites this copy. Its research copy,
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/linear_forms_import_row/_index|the
linear_forms_import_row route]], carries the same quotation and citation;
[[../wiki/research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/_index|the
pillai_source_pass lead]] lists "Matveev (verbatim in arXiv 1707.07229 §2)"
among the engines with all constants; and
[[../wiki/research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|the
bounded-type hop-ceiling route]] names the same carrier in its first bridge
requirement. The other legs of L591 are held on
[[de_weger_1989_algorithms_diophantine_equations/_index|the de Weger
card]] and
[[bugeaud_laurent_1996_padic_distance_powers/_index|the
Bugeaud–Laurent card]].

Against the print, L591's transcription is faithful: "different from 0, 1"
for "not 0 or 1", "nonzero rational integers" for "nonzero integers", the
field described as real where the theorem's hypothesis is L ⊂ R, the
threshold 0.16, the exponent 4.5 and the constant 1.4·30^{l+3}, the factor
(1 + log D) to the first power, and the "positive integers" wording all
match; the renamings D → D_0 and Λ → Delta are silent but harmless. The
carrier's restatement was checked here only against the carrier; the
Matveev card, claims checked for Corollary 2.3 (printed page 1219),
records the carrier's Theorem 2 as a weakened multiplicative restatement
of the real case of that corollary, with six differences listed there.

**Read status: claims checked.** Page 2 — the height definition, the
hypotheses and Theorem 2 — was read clause by clause on the page image and
in the text layer; page 1 and the application on page 3 were read in the
text layer, and the references on page 9; the digest's outline of §3 was
compared with the page images of pages 3–9 on 2026-10-07. The proof of
Theorem 1 is not verified and the list (1) was not checked.

## Extracted result

- [[ddamulira_luca_rakotomalala_2017_matveev_carrier/theorem_2|Theorem 2: the carried Matveev lower bound]].
