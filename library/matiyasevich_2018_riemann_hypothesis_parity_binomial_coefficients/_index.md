---
name: matiyasevich_2018_riemann_hypothesis_parity_binomial_coefficients
title: "Matiyasevich (2018): the Riemann hypothesis as the parity of special binomial coefficients"
desc: |
  Matiyasevich, Chebyshevskii Sb. 19(3) (2018) 46–60, in Russian with an
  English abstract, read in the journal's PDF: Theorem 1, a system of nine
  conditions on nine positive integers, one of them that a binomial
  coefficient C(t, r) is odd, has no solution if the Riemann hypothesis
  holds (A) and infinitely many if it fails (B). With the hypothesis a
  theorem, part (A) is unconditional. Claims checked; proof not verified.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-11-25T05:23:46Z
updated: 2026-11-25T08:35:43Z
---

# Matiyasevich (2018): the Riemann hypothesis as the parity of special binomial coefficients

[[_index|..]]

***

## Source and access

Yu. V. Matiyasevich, *Гипотеза Римана как чётность специальных биномиальных
коэффициентов* (The Riemann hypothesis as the parity of special binomial
coefficients), Chebyshevskii Sbornik 19 (2018), no. 3, 46–60, DOI
[10.22405/2226-8383-2018-19-3-46-60](https://doi.org/10.22405/2226-8383-2018-19-3-46-60).
The copy read is the journal's PDF, from
<https://www.chebsbornik.ru/jour/article/download/490/424>: 15 pages with the
journal's page numbers 46–60, the text in Russian with an English title,
abstract and reference list. The journal's article page, read on 2026-11-25,
states that its content is available under the Creative Commons Attribution
4.0 License, so the term is `CC-BY-4.0`.

No file of this source is held; the card cites the journal print it names
above.

## Digest and reading status

Section 1 recalls arithmetical reformulations of the hypothesis: Turing's
Π^0_2 form, Kreisel's Π^0_1 form, the Diophantine equation that the DPRM
theorem yields, and the register-machine and Turing-machine encodings,
[[yedidia_aaronson_2016_small_turing_machine_independent_set_theory/_index|Yedidia–Aaronson's]]
5,372-state machine and its 744-state successor among them (page 48). Page 49
attributes the criterion behind the Diophantine equation of
Davis–Matiyasevich–Robinson (1976) and behind the 5,372-state machine to
H. Shapiro, as given in Section 2 of the 1976 paper: with ψ_1(n) the sum of
ψ(m) over 1 ≤ m < n, the hypothesis is equivalent to the inequality
|ψ_1(m) − m^2/2| < 6m√m, (8), printed without a range for m. The same page
credits the reduction to 744 states to Schoenfeld's explicit form of the
hypothesis, |ψ(n) − n| < (1/(8π)) √n ln(n)^2 for n ≥ 74, (9). The section
also states Kummer's theorem and its consequence (14): C(a, b) is odd exactly
when a masks b digit by digit in binary (page 51). Section 2 (page 51) starts
from two conditions on Chebyshev's ψ: if the hypothesis
holds, then ψ(n) > n − √n log_2^2(n) for every n > 1 (16), from Schoenfeld's
explicit bound for n ≥ 74 and direct computation for n = 2, ..., 73; if it
fails, then ψ(n) < n − 20 √n log_2^2(n) for infinitely many n (17), from
Schmidt's Ω± theorem.

Theorem 1 (pages 51–52) states a system (18)–(26) of nine conditions on
positive integers l, m, n, p, q, r, s, t, u, with B = 2^(l+m+1). The
conditions use addition, multiplication, powers of 2, remainders, congruences,
inequalities and one binomial-parity condition, (22): C(t, r) ≡ 1 (mod 2).
Part (A): if the Riemann hypothesis holds, the system has no solution in
positive integers. Part (B): if it fails, the system has infinitely many
solutions. The proof runs from page 52 to page 55. A remark on page 55
replaces (22), at the cost of powers with bases other than 2, by an inequality
between a remainder and a power of 2, (58), and notes that the system then
becomes one exponential Diophantine equation whose unsolvability is
equivalent to the hypothesis.

**Read status: claims checked; proof not verified.** Conditions (14), (16),
(17) and (18)–(26) and both parts of Theorem 1 were read clause by clause on
the page images of pages 51–52, and the attributions above on those of pages
48–49. The proof of part (A) was read in part as exposition, from (27) to
(34), and was not verified. The proof of part (B) was not read, and the
remaining sections were skimmed in the text layer only.

**Hooks.** With the Riemann hypothesis a theorem of
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof that the corpus accepts on its public verification record]], part
(A) makes the system an unconditionally unsolvable one, at the grade of this
paper's proof. That is one settled Π^0_1 instance of the binomial-parity
language, which
[[margenstern_matiyasevich_1999_binomial_representation_3x1/_index|Margenstern–Matiyasevich
(1999)]] used for the 3x+1 conjecture as a Π^0_2 sentence.
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|L566's
complexity_transfer_ledger]], with
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/complexity_transfer_ledger/_index|its
L417 copy]], and
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's
hardness_frontier_register]] file it as a calibration that transfers nothing
to the conjecture. No claim consumes the paper.
