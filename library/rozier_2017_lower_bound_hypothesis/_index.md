---
name: rozier_2017_lower_bound_hypothesis
title: "Rozier (2017): the 3x+1 problem, a lower bound hypothesis"
desc: |
  Rozier (2017): the Lower Bound Hypothesis n ≥ j^{-C} 2^{(1−H(q/j))j}
  for integers with q odd terms among their first j iterates (Hypotheses
  2.2/2.3), its proved fragments Lemma 2.4 (min I_0(j,q) = 2^{j−2q} for
  2q ≤ j), Theorem 2.6 (the entropy floor on distinct-term windows with
  q/j ≤ r_H ≈ 0.609) and Lemma 6.1 (I_0(j, j−1) explicit, floor
  2^{j/(1+log₂3)} − 2), Lemma 3.1 (LBH implies Collatz), Theorem 4.1
  (LBH bounds stopping times) and the discrete-log display (36).
tags: []
sources: []
license:
  rozier_2017_lower_bound_hypothesis_arxiv_v4.pdf: reserved
  rozier_2017_lower_bound_hypothesis_journal.pdf: reserved
created: 2026-09-09T18:03:29Z
updated: 2026-12-04T02:04:50Z
---

# Rozier (2017): the 3x+1 problem, a lower bound hypothesis

[[_index|..]]

[[rozier_2017_lower_bound_hypothesis/hypothesis_2_3|hypothesis_2_3]]: There is a constant C ≥ 0 such that every positive integer n with q odd
terms among n, T(n), …, T^{(j−1)}(n) satisfies
n ≥ j^{-C} 2^{(1−H(q/j))j} (j, n not both 1); equivalently
min I_0(j, q) ≥ j^{-C} 2^{(1−H(r))j} for j ≥ 2. A conjecture, with
C ≥ 0.9809 forced by the integers below 10^9.

[[rozier_2017_lower_bound_hypothesis/lemma_2_4|lemma_2_4]]: For all 0 ≤ 2q ≤ j, the least integer n ≤ 2^j with exactly q odd terms
among n, T(n), …, T^{(j−1)}(n) is 2^{j−2q}; page 11. Hence LBH holds with
any C ≥ 0 when the ones-ratio is at most 1/2.

[[rozier_2017_lower_bound_hypothesis/lemma_2_5|lemma_2_5]]: For 1 ≤ q ≤ j and n ∈ I(j, q), T^{(j)}(n)/n = 2^{-j} ∏_{k=0}^{q−1}
(3 + m_k^{-1}), the m_k being the odd terms among the first j iterates;
page 11, display (11), a generalization of Eliahou's cycle formula.

[[rozier_2017_lower_bound_hypothesis/lemma_3_1|lemma_3_1]]: The Lower Bound Hypothesis implies that the trajectory of any positive
integer leads to the trivial cycle; page 14, proved on page 15 from
Lemma 2.5 through the ones-ratio floor r ≥ log 2/log(3 + 1/3) = 0.575…
on a trajectory never reaching 1.

[[rozier_2017_lower_bound_hypothesis/lemma_6_1|lemma_6_1]]: For j ≥ 2, I_0(j, j − 1) = {n_{j,k}}_{k=0}^{j−1} with n_{j,0} = 2^j − 2
and n_{j,k} = (2/3)^k (b_k(j − k) 2^{j−k} − 1) − 1, b_k(l) = 2^{-l} mod
3^k, and I_0(j, j − 1) ≥ 2^{j/(1+log₂3)} − 2; page 21. Display (36),
b_k(l) ≥ 3^k/(e (l + k)^D), is the conjectural discrete-log floor LBH
roughly amounts to here.

[[rozier_2017_lower_bound_hypothesis/theorem_2_6|theorem_2_6]]: For 1 ≤ q < j with r = q/j ≤ log₃ 2 = 0.630… and n ∈ I(j, q) whose
terms n, T(n), …, T^{(j)}(n) are all distinct, n ≥ j^{-1/6} 2^{(1−ρr)j}
(ρ = log₂ 3); if also r ≤ r_H = 0.609089767…, then
n ≥ j^{-1/6} 2^{(1−H(r))j}, the LBH shape; pages 11–12.

***

## Source and access

Olivier Rozier, *The 3x+1 problem: a lower bound hypothesis*, Functiones et
Approximatio Commentarii Mathematici **56** (2017), no. 1, 7–23, DOI
[10.7169/facm/1583](https://doi.org/10.7169/facm/1583); received 29 September
2015, revised 28 September 2016, as printed on page 23; MSC 11B37, 11B75, 60G50,
94A17 (arXiv record). The inspected copy is the journal's open file at Project
Euclid
(`https://projecteuclid.org/journals/functiones-et-approximatio-commentarii-mathematici/volume-56/issue-1/The-3x1-problem-a-lower-bound-hypothesis/10.7169/facm/1583.pdf`),
17 pages, its first-page header reading "Functiones et Approximatio",
"56.1 (2017), 7–23" and "doi: 10.7169/facm/1583" on three lines; PDF page n
is printed page n + 6, and page numbers below are the printed ones. The copy
read was `rozier_2017_lower_bound_hypothesis_journal.pdf`
(554,430 bytes). The preprint
[arXiv:1510.01610](https://arxiv.org/abs/1510.01610) (v1 6 October 2015 to v4 17
November 2016, "to appear in Functiones et Approximatio") was also fetched
(`https://arxiv.org/pdf/1510.01610v4`): 18 pages, stamp
"arXiv:1510.01610v4 [math.NT] 17 Nov 2016". The copy read was
`rozier_2017_lower_bound_hypothesis_arxiv_v4.pdf` (211,826 bytes). For the
journal file, Project Euclid's article page shows "Rights: Copyright © 2017 Adam
Mickiewicz University" and names no license (https://doi.org/10.7169/facm/1583,
read 2026-10-02); for the arXiv file, the arXiv record names arXiv's
non-exclusive distribution license (arXiv:1510.01610); every other right is
reserved for both. The statements consumed below carry the same numbers in both
versions, and the same wording up to three changes: Hypothesis 2.2 counts "q odd
integers" in v4 and "q odd terms" in print, Lemma 2.5 runs over the odd terms of
"the finite sequence" in v4 and of "the sequence" in print, and the proof of
Lemma 2.4 says "any integer m" in v4 and "any odd integer m" in print. Neither
file prints a usage notice.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

Rozier's other items cited in the corpus are different sources: the
parity-sequences paper (Integers 19 (2019), A8; arXiv:1805.00133) is not
held, and
[[rozier_terracol_2026_paradoxical_behavior/_index|Rozier–Terracol (2026)]]
and [[rozier_2023_abc/_index|Rozier (2023)]] have their own
cards.

## Digest and reading status

The paper works with T(n) = (3n + 1)/2 for odd n and n/2 for even n on
the positive integers (display (1), page 7), the shortcut map of this
corpus, and with parity vectors V_j(n) = (n, T(n), …, T^{(j−1)}(n)) mod 2
(display (2)). By Terras's theorem (Theorem 2.1, page 8) two positive
integers share V_j exactly when they are congruent mod 2^j. I(j, q) is
the set of positive integers whose V_j has exactly q ones and
I_0(j, q) = I(j, q) ∩ {1, …, 2^j} (display (3), page 9), of cardinality
binomial(j, q) (display (4)). A uniformity heuristic (displays (5)–(6))
leads to
[[rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Hypothesis 2.2 and its equivalent Hypothesis 2.3, the Lower Bound Hypothesis (LBH)]]
(pages 9–10): there is a constant C ≥ 0 such that every positive integer
n with q odd terms among its first j iterates satisfies
n ≥ j^{-C} 2^{(1−H(q/j))j}, j and n not both 1, with H the binary entropy
function and r = q/j the ones-ratio. The proved fragments follow:
[[rozier_2017_lower_bound_hypothesis/lemma_2_4|Lemma 2.4]]
(page 11), min I_0(j, q) = 2^{j−2q} for 0 ≤ 2q ≤ j, so LBH holds with
any C ≥ 0 for r ≤ 1/2;
[[rozier_2017_lower_bound_hypothesis/lemma_2_5|Lemma 2.5]]
(page 11), T^{(j)}(n)/n = 2^{-j} ∏_{k<q} (3 + m_k^{-1}) over the odd terms
m_k, generalizing Eliahou's cycle formula; and
[[rozier_2017_lower_bound_hypothesis/theorem_2_6|Theorem 2.6]]
(pages 11–12): for 1 ≤ q < j with r ≤ ρ^{-1} = 0.630… (ρ = log₂ 3) and
n ∈ I(j, q) whose terms n, T(n), …, T^{(j)}(n) are all distinct,
n ≥ j^{-1/6} 2^{(1−ρr)j}, and for r ≤ r_H = 0.609089767… (the non-zero
root of H(r) log 2 = r log 3) the LBH form n ≥ j^{-1/6} 2^{(1−H(r))j};
the distinctness hypothesis is "mandatory to ensure that no cycle
appears" (page 13). Section 2.3 reports that LBH holds with C = 0 for
n ≤ 10^9 in all cases where j ≠ q except for the integers of Table 1
(page 14), with records c(27) = 0.472, c(159487) = 0.574,
c(319804831) = 0.980, so that LBH forces C ≥ 0.980916600… (display
(19)), and that the omitted case j = q gives
c(2^j − 1) ≥ −log(1 − 2^{-j})/log j (display (20)).
[[rozier_2017_lower_bound_hypothesis/lemma_3_1|Lemma 3.1]]
(page 14) states that LBH implies that every positive integer's
trajectory reaches the trivial cycle. Theorem 4.1 (page 16) derives from
LBH the bounds σ_∞(n) ≤ γ_H log n + O(log log n) on the total stopping
time and log t(n) ≤ 2 log n + O(log log n) on the maximum excursion, for
integers n ≥ 2, with γ_H = (log 2 − r_H log 3)^{-1}, and Corollary 4.3
(page 19) identifies γ_H with the random-walk constant γ_RW ≈ 41.677647
of the stochastic models. Section 5 (pages 19–20) analyzes a uniform
random model that suggests C > 3/2 suffices and lists three reasons the
model may mislead; reason (ii) reads: "The values min I_0(j, q) and
min I_0(j + 1, q) are often equal, and thus, correlated. For example,
min I_0(50, 30) = min I_0(51, 30) = 103." Section 6 treats the case
q = j − 1:
[[rozier_2017_lower_bound_hypothesis/lemma_6_1|Lemma 6.1]]
(page 21) lists I_0(j, j − 1) = {n_{j,k}}_{k=0}^{j−1} explicitly through
b_k(l) = 2^{-l} mod 3^k and bounds it below by 2^{j/(1+ρ)} − 2 (display
(32)); display (35) is LBH's assertion in this case and display (36),
b_k(l) ≥ 3^k/(e (l + k)^D) for all positive k, l with D ≈ C + 1, is the
"roughly equivalent" lower bound, "a non-trivial problem in number
theory" that the paper relates to the distribution of the discrete
logarithms b_k^{-1} in base 1/2 modulo 3^k (page 22). Section 6.2's
numerics (c(n_{85,56}) = 0.865…) support "the idea that LBH may hold
with C near 1" (page 22).

The corpus consumes the paper at research standing, and its three theory
mentions import nothing:
[[../wiki/theory/spine_potential/L609_lifetime_occupancy_density/_index|L609]]'s
survey of the published frontier names LBH as conjectural;
[[../wiki/theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980
names LBH as the conjectural statement that would carry its occupation exponent
further]]; and
[[../wiki/theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984's
explicit form follows from any weak form of LBH at ones-ratios near one]].
[[../wiki/research/g2_divergence/growth_ceiling_l984/counting_methods|The page
on counting methods for the growth ceiling]] derives that weak-form consequence and sets LBH among L984's
reformulations.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/deficit_ceiling_reformulation/_index|L527's deficit_ceiling_reformulation route]]
lists Hypotheses 2.2/2.3, Theorem 2.6, Lemma 6.1 and display (36) as its
sources, restates LBH as printed, prices the proved zone r ≤ 0.609 of
Theorem 2.6 as disjoint from its divergence window, reads (36) as the
2^{-l} mod 3^k floor of the simplest open stratum, and reads Lemma 6.1 as
the minimal-lift dictionary for one-even-letter words (the print's lemma
covers the even letter at every position k, not only the last).
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor/_index|L527's sustainable_class_residue_floor lead]]
cites Theorem 2.6 (the entropy floor for r ≤ r_H on distinct-term
windows), Lemma 2.4, Lemma 6.1's floor and Lemma 3.1 as the printed
shelf its fixed-t generalization sits beside, and
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/_index|pin_deficit_ledger]]
names Lemma 6.1's mechanism as the t = 1 prior art.
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/published_frontier_baseline/_index|L528's published_frontier_baseline lead]]
quotes Section 5's reason (ii) as the one published trace of the
least-representative stall phenomenon and Lemmas 2.4 and 6.1 as the
published floor grammar, and
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import/_index|the lopez_stoll_criticality_import route]]'s
evidence replicates Lemma 2.4 exhaustively through j = 14.
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|face_freeze_anchor_form]]
names Lemma 2.5 as the odd-clock bank-product identity and reads the
proof of Theorem 2.6 (displays (15)–(18): the harmonic bound
∏(1 + 1/(3m_k)) ≤ j^{1/6} over distinct odd terms) as the published
sibling of its distinct-values telescope.
[[../wiki/research/wall/wallk/backward_walk_duality_certificates_l564/routes/minima_growth_law/_index|L564's minima_growth_law route]]
poses a 3-adic mirror of Hypothesis 2.3 (minima at the average gap
within polynomial corrections, with "C ~ 1" as the mirror of Section
6.2's remark), reads Theorem 2.6's harmonic-product control as the
fragment that does not transfer, and names Section 6's discrete-log
remarks as the published form of its obstruction;
[[../wiki/research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_prior_art_docket/_index|its walk_prior_art_docket]]
reads the paper at theorem level for its clause-by-clause novelty
verdicts (the Lower Bound Hypothesis is the minima-law shape at the
prime 2, the I_0(2q, q)/Lemma 6.1 results the same species at the other
prime), quotes reason (ii) as the one published trace of the
least-representative stall phenomenon (an observation on the random
model, no theorem, no rate), and mints the citation obligation that the
minima growth law cite LBH as the published shape.
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/novelty_pass_mn_family/_index|novelty_pass_mn_family]]
lists the paper among its sources without citing a statement in its
body.

**Read status: claims checked.** Hypotheses 2.2–2.3 with displays
(5)–(9) (pages 9–10), Lemmas 2.4–2.5 and Theorem 2.6 with displays
(11)–(14) (pages 11–12), Lemma 3.1 (page 14), Section 5's reasons
(i)–(iii) (page 20), Lemma 6.1 with displays (32)–(34) (page 21) and
displays (35)–(36) with the discrete-logarithm remark (page 22) were
read clause by clause on the page images of the journal copy; Theorem
4.1, Corollary 4.3 and the numerical sections in the text layer, and the
arXiv v4 statements in its text layer for the version comparison. No
proof is verified: the proofs of Theorem 2.6 (pages 12–13), Lemma 3.1
(page 15), Theorem 4.1 and Lemma 6.1 were located, and their mechanisms
are described above only as printed.

## Extracted results

- [[rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Hypothesis 2.3: the Lower Bound Hypothesis, with Hypothesis 2.2]].
- [[rozier_2017_lower_bound_hypothesis/lemma_2_4|Lemma 2.4: min I_0(j, q) = 2^{j−2q} for 2q ≤ j]].
- [[rozier_2017_lower_bound_hypothesis/lemma_2_5|Lemma 2.5: the product formula for T^{(j)}(n)/n]].
- [[rozier_2017_lower_bound_hypothesis/theorem_2_6|Theorem 2.6: the entropy floor on distinct-term windows]].
- [[rozier_2017_lower_bound_hypothesis/lemma_3_1|Lemma 3.1: LBH implies the 3x+1 conjecture]].
- [[rozier_2017_lower_bound_hypothesis/lemma_6_1|Lemma 6.1: I_0(j, j−1) explicitly, with displays (35)–(36)]].
