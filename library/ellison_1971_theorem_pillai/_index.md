---
name: ellison_1971_theorem_pillai
title: "Ellison (1971): On a theorem of S. Sivasankaranarayana Pillai"
desc: |
  W. J. Ellison, Sém. Théorie des Nombres de Bordeaux 1970–71, exposé no.
  12: Baker's bound made explicit for Pillai's |a·m^x − b·n^y| ≥
  m^{(1−δ)x} or a·m^x = b·n^y (Theorem 1, Corollary 1), the count of
  0 < |m^x − n^y| ≤ c (Corollary 2), and |2^x − 3^y| > 2^x·e^{−x/10} off
  an explicit exceptional set (the first of two theorems labeled 3). The
  published supply ceiling and 1/D-dip wall of the L428 routes and L527's
  valuation_axis_ceiling lead. PDF read; claims checked, proofs not
  verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:01:28Z
updated: 2026-10-19T07:38:05Z
---

# Ellison (1971): On a theorem of S. Sivasankaranarayana Pillai

[[_index|..]]

***

## Source and access

W. J. Ellison, *On a theorem of S. Sivasankaranarayana Pillai*, Séminaire
de Théorie des Nombres [de Bordeaux], Année 1970–1971, exposé no. 12,
dated 10 December 1970, 10 pp. (pages 12-01 to 12-10), Université de
Bordeaux I. Numdam lists it as exposé no. 10, pp. 1–10, item
`STNB_1970-1971____A10_0`
(<https://www.numdam.org/item/STNB_1970-1971____A10_0/>); Zbl 0276.10012.
It has no DOI. The typescript's own header prints "exposé n° 12" and
numbers its pages 12-01 to 12-10; this card cites those page numbers.

The file read is Numdam's PDF, fetched from
<https://www.numdam.org/article/STNB_1970-1971____A10_0.pdf>: a Numdam
cover sheet (file page 1) and a 300 dpi bilevel scan of the ten typescript
pages (file pages 2–11) with a text layer, so displays are read on the
page images. No download stamp is printed.

Terms: the cover sheet prints "© Université Bordeaux 1, 1970-1971, tous
droits réservés.", followed by the notice that access to the séminaire's
archives implies agreement with Numdam's general conditions of use
(http://www.numdam.org/conditions), that commercial use or systematic
printing is a criminal offense, and that every copy or printing of the
file must carry the copyright notice. Numdam's item page (read
2026-10-18) names no license. The term is `reserved`.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Printed page 12-k is file page k + 1; every page number below is a
printed page. All ten printed pages were read on the page images.

**Pillai's theorem and the plan (pages 12-01–12-02).** Page 12-01 quotes
Pillai's theorem: for given positive integers m, n, a, b and δ > 0, if
a·m^x − b·n^y ≠ 0 for all positive integers x, y, then
|a·m^x − b·n^y| > m^{(1−δ)x} for all integers x > x_0(δ, m, n, a, b) and
all integers y; Pillai's proof rests on the Thue–Siegel theorem, so x_0 is
not effective, and Hardy's *Ramanujan* (pages 78–81) applies the case
a = b = 1, m = 2, n = 3 to lattice points in a right triangle. Page 12-02
announces an explicit x_0 from Baker's work (Corollary 1 to Theorem 1),
the Hardy case as "theorem 2", and a partial answer to Littlewood's
problem 1 as "theorem 3".

**Lemmas and Theorem 1 (pages 12-02–12-04).** Lemma 1 (page 12-02) passes
from 0 < |A^x B^y − C| ≤ e^{−ΔH} to 0 < |x log A + y log B − log C| ≤
e^{−ΔH/2} when e^{ΔH/2} ≥ 2C^{−1}. Lemma 2 (page 12-03, Baker): for
algebraic α_1, …, α_n of degree at most d ≥ 4 and height at most A ≥ 4,
0 < δ ≤ 1, and rational integers b_i with |b_i| ≤ H and
0 < |Σ b_i log α_i| < e^{−δH}, one has
H ≤ (4^{n²} δ^{−1} d^{2n} log A)^{(2n+1)²}. Theorem 1 (page 12-03): for
positive integers a, b, c, m, n, A = max{4, a, b, m, n} and
0 < Δ < min{2, log n, log m}, every positive solution of
0 < |a·m^x − b·n^y| ≤ c has max(x, y) at most the largest of
(2^{31} log A/Δ)^{49}, log(c/q)/((log n) − Δ) and log(c/b)/((log m) − Δ);
the printed "log(c/q)" reads as log(c/a), and the proof (page 12-04) also
meets a case x < 2 log(b/a)/Δ that the statement omits. Corollary 1 (page
12-04): if m ≤ n and δ > 0, then for all x ≥ x_0(δ, a, b, m, n) either
|a·m^x − b·n^y| ≥ m^{(1−δ)x} or a·m^x = b·n^y, and x_0 = (2^{31} log A/Δ)^{49}
with Δ = min{2, δ log m, δ log n} is a possible choice.

**Corollary 2 (pages 12-04–12-05).** With N(c) the number of solutions
of 0 < |m^x − n^y| ≤ c, Corollary 2 states

    lim sup_{c→∞} N(c)·(log m)(log n)/(log c)² ≤ 1.

Page 12-05 adds that the second main theorem of Pillai's paper (J. Indian
Math. Soc. 19 (1931), 1–11) shows N(c) asymptotic to
(log c)²/((log m)(log n)); Ellison reports that theorem and does not prove
it.

**The Hardy case: the first "Theorem 3" (pages 12-05–12-07).** With
S = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 16, 19, 27} (sixteen
elements, largest 27), the theorem on page 12-05 states
|2^x − 3^y| > 2^x·e^{−x/10} for all pairs of positive integers (x, y) with
x ∉ S. The proof bounds max(x, y) below 10^{160} by Lemma 2 at Δ = 1/10;
Lemma 3 (pages 12-05–12-06) lists every solution with 0 ≤ x ≤ 10^{160} of
0 < |x log 2 − y log 3| < e^{−x/20}; Lemma 4 (page 12-06) recalls
Legendre's criterion (a) and the convergent bounds (b)
1/((a_{n+1} + 2)q_n²) < |θ − p_n/q_n| < 1/(a_{n+1} q_n²); and page 12-07
reports the continued fraction of θ = log 2/log 3 computed until q_n
exceeds 10^{160}, with no partial quotient above 700. The proof closes
"This completes the proof of theorem 2" and names the exceptional set "X":
this theorem is the "theorem 2" page 12-02 announces. Remark (a) (page
12-07) lists the least c = |2^x − 3^y| for x ∈ S and the smallest ratio
c/2^x, 0.0136… at (x, y) = (19, 12), with |2^{27} − 3^{17}| = 5077565 the
largest entry. Remark (b) reports the continued fraction computed to
denominators beyond 10^{550}, so Δ may be taken in 10^{−16} < Δ < 10^{−1}
with "the figures given in the appendix"; the file read has no appendix.
Remark (c) (page 12-08) says that for given δ, a, b, m, n with |ab| ≠ 1,
x_0 can always be computed, and points to references [1] and [3] (the
latter Baker–Davenport) for reducing it.

Three printed slips were found by exact computation for this card. Remark
(a) prints |2^{14} − 3^9| = 2299, where the value is 3299. S contains 9,
though at x = 9 the inequality holds (the least |2^9 − 3^y| is 217, above
2^9·e^{−0.9} ≈ 208.2), so S is not minimal at exactly x = 9, the one member
Remark (a) also leaves out; every other member of S fails the inequality,
and no x ∉ S below 400 does. And page 12-07's "no partial quotients which
exceed 700" is false: the continued fraction of log 2/log 3 has a_231 =
964, with convergent denominators near 10^{114}, inside the range below
10^{160} the page reports. The theorem survives, since the e^{−x/10} margin
absorbs the larger quotient, but a constant derived from the bound 700 does
not rest on the print.

**Littlewood's problem: the second "Theorem 3" (pages 12-08–12-10).** For
positive integers a, b, m, n with (log m)/(log n) irrational, page 12-08
defines ω(x) = min over positive integers y of |a·m^x − b·n^y|. The
theorem there assumes in addition m ≤ n and states: (1) ω(x) <
a·m^x(n^{3/x} − 1) for infinitely many integers x, a consequence
of Kronecker's theorem (the cited page of Hardy and Wright is left blank
in the print); (2) there are effectively computable K = K(a, b, m, n) and
x_0 = x_0(K) with ω(x) ≥ m^x·x^{−K} for all integers x > x_0. Part (2)
rests on Fel'dman's bound, Lemma 5 (page 12-09), whose constant c_0 is an
unspecified absolute constant.

**How the consumers use it.** The
[[../wiki/research/g1_tower/shared_break_ledger_l428/leads/quantized_record_improvement/_index|quantized_record_improvement
lead]] takes Corollary 2 with Pillai's asymptotic as the published supply
ceiling: the number of pairs (j, q) with 0 < |2^j − 3^q| ≤ c satisfies
N(c)·(log 2)(log 3)/(log c)² → 1. That matches the print at m = 2, n = 3,
with one qualifier: Corollary 2 proves only the upper bound lim sup ≤ 1,
and the limit 1 is Pillai's theorem as Ellison reports it on page 12-05.
The
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/_index|dlog_linear_forms_trichotomy
route]]'s fidelity facts match the print: two theorems carry the label
"THEOREM 3"; the page-12-05 statement is |2^x − 3^y| > 2^x·e^{−x/10}, its
proof closes "of theorem 2"; the page-12-08 theorem is the Fel'dman-based
ω(x) ≥ m^x·x^{−K} law with an unspecified absolute constant; S has
sixteen elements, largest 27; 5077565 is Remark (a)'s largest exceptional
value; S is non-minimal at exactly x = 9; Lemma 4(b) and the 10^{550}
extension with its missing appendix are as printed, and so is the claim of
partial quotients at most 700 to denominators 10^{160}, which is false
(a_231 = 964, above); and part (1) of the page-12-08 theorem
is the published infinitely-often 1/D dip. The route also records that
the printed theorem gives Rozier–Terracol's Lemma B.1
(|2^j − 3^q| > 2.56^q/2 for q > 12) at every q ≥ 13 except q = 17, where
j = 27 lies in S, so the finite patch is needed exactly there; this is
not a statement of the paper, and an exact recomputation for this card
agrees: with j = ⌊q log₂ 3⌋ or j + 1, both outside S once q ≥ 18,
2^j·e^{−j/10} exceeds 2.56^q/2 for every q from 18 to 3000, and for
13 ≤ q ≤ 16 both exponents (20 to 26) lie outside S and the bound holds as
well. The route records
[[rozier_terracol_2026_paradoxical_behavior/_index|Rozier–Terracol
(2026)]]'s own split as Ellison applied at j ≥ 28, the band 13 ≤ q ≤ 18
handled numerically. The
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor
route]] compares its constants with 1932 = 2(964 + 2), the value over
the denominators up to 10^{160} that page 12-07 covers, and says that the
1404 = 2(700 + 2) computed from the print's partial-quotient bound 700 is
wrong, since a_231 = 964 lies in that range. It records the dip as
F(D) = O(1/D) infinitely often, part (1) of the page-12-08 theorem, with no
matching lower bound in print. The
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/valuation_axis_ceiling/_index|valuation_axis_ceiling
lead]] cites the same 1/D-dip wall. The
[[../wiki/research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/_index|pillai_source_pass
lead]] says the Baker-era line, Ellison included, bounds every single
solution: Theorem 1 bounds max(x, y) for every solution of
0 < |a·m^x − b·n^y| ≤ c. The
[[../wiki/research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|bounded_type_hop_ceiling
route]] lists the paper among its sources in hand and consumes no
statement of it. The
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|hardness_frontier_register
lead]] cites the constants as printed — Corollary 1's
x_0 = (2^{31} log A/Δ)^{49} and the page-12-05 bound 2^x·e^{−x/10} off the
sixteen-element exceptional set — which matches the print. Prospective: no
claim row
consumes a statement of this paper.

**Read status: claims checked** — Pillai's theorem as quoted (page
12-01), Lemmas 1 and 2 (pages 12-02–12-03), Theorem 1 (page 12-03),
Corollaries 1 and 2 (page 12-04), the report of Pillai's asymptotic (page
12-05), the first Theorem 3 with S, Lemma 3's list and Lemma 4 (pages
12-05–12-06), the continued-fraction claims and Remarks (a)–(c) (pages
12-07–12-08), the second Theorem 3 and Lemma 5 (pages 12-08–12-09), read
clause by clause on the page images; the exceptional set and Remark (a)'s
values were also recomputed exactly. No proof is verified: the proofs of
Theorem 1, both theorems labeled 3 and the corollaries were read as
exposition, and Lemma 3's continued-fraction computation was not rerun.
This card extracts no result page.
