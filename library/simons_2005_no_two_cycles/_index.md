---
name: simons_2005_no_two_cycles
title: "Simons (2005): nonexistence of two-block cycles"
desc: |
  Historical two-cycle exclusion preceding the general m-cycle literature.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-10-13T05:32:04Z
---

# Simons (2005): nonexistence of two-block cycles

[[_index|..]]

***

John L. Simons, *On the nonexistence of 2-cycles for the 3x+1 problem*,
Mathematics of Computation **74**(251) (2005), 1565–1572. DOI:
[10.1090/S0025-5718-04-01728-4](https://doi.org/10.1090/S0025-5718-04-01728-4).
The journal header states first electronic publication December 8, 2004; the
volume year is 2005. An author-uploaded copy is dated July 25, 2016 on its
hosting page; that upload is not a new mathematical revision.

**Read status: claims checked** for the map and cycle conventions of Section 1
(printed page 1565, PDF page 1; a printed page p sits on PDF page p − 1564
throughout), the trivial-cycle convention that opens Section 2 (page 1566), the
statements of Lemmas 1–7 and Main Theorem 1 (pages 1566–1570) and Remarks 1–3
(pages 1570–1571). Each was read clause by clause on the page images of the
print, with the text layer as a check. No proof is verified: the proofs
were read only far enough to name the instrument each lemma applies, and the
computed inputs they cite (the search at or below 100 in Lemma 5, Steiner's
partial-quotient table in the main proof, the cycle-length floor cited in
Remark 1) are taken as printed. Remarks 4 and 5 (pages 1571–1572) were
inspected, not checked. No result page is extracted and no claim consumes this
card; the corpus reads it as a shelf and lineage source.

**What the source proves.** Main Theorem 1 (page 1570): the shortcut map, which sends an even natural number x to x/2 and an odd one to (3x + 1)/2 (page 1565), has no nontrivial 2-cycle. The paper's cycle parameter counts blocks, not steps. A cycle is an m-cycle when its members fall into m runs, each a run of odd numbers followed by a run of even numbers; the print defines it as a cyclic solution whose numbers appear in "m sequences, each consisting of a subsequence of odd numbers followed by a subsequence of even numbers" (page 1565). A 2-cycle therefore has k_1 odd members, then ℓ_1 even, then k_2 odd, then ℓ_2 even. The paper writes K = k_1 + k_2 for the odd count and L = ℓ_1 + ℓ_2 for the even count, so K + L is the period under the shortcut map and m = 2 the block count: three separate parameters. The one cycle the theorem allows is the one it names trivial, the cycle (1, 2) traversed twice and read as (1, 2, 1, 2), the solution with every a_i, k_i and ℓ_i equal to 1 (pages 1566–1567). Every other cycle whose members form two such runs is excluded; a one-block cycle other than (1, 2) traversed twice would be a nontrivial 2-cycle in this sense, so the statement covers it. Logarithms are natural except log_2 3, which carries its base; Λ stands for (K + L) log 2 − K log 3.

**The chain of lemmas (pages 1566–1570).** Lemma 1 (page 1566) is the cycle equation in two-block form: a 2-cycle exists exactly when the pair of equations (1), −3^{k_1} a_1 + 2^{k_2 + ℓ_1} a_2 = 2^{ℓ_1} − 1 and 2^{k_1 + ℓ_2} a_1 − 3^{k_2} a_2 = 2^{ℓ_2} − 1, has a solution (a_i, k_i, ℓ_i). The statement leaves the domain of the unknowns to its proof, which takes a_i and k_i positive with a_i odd, reads a_i 2^{k_i} − 1 as the first odd member of block i and a_i 3^{k_i} − 1 as the even number reached after its k_i odd members, the first of the ℓ_i even members that close the block. Lemma 2 (page 1567) rewrites (1) as the relation (2): 1 < 2^{K + L}/3^K = ∏_{i=1}^{2} (a_i − 3^{−k_i})/(a_i − 2^{−k_i}). Lemma 3 (page 1567) turns (2) into the linear form (3): 0 < Λ < Σ_{i=1}^{2} 1/(a_i 2^{k_i} − 1), the two-block counterpart of Steiner's bound by 1/(2^k − 1). Lemma 4 (page 1568) bounds that sum for a nontrivial 2-cycle by 1.19 · 2^{(L − K)/2}; the point is to work with the average block length, since a large K does not stop one k_i from being small. Section 2 opens (page 1566) by announcing one crucial lemma for the continued fraction part of the proof without naming it; this card reads it as Lemma 4, whose bound is what the proof of Lemma 5 needs. Lemma 5 (pages 1568–1569): for a nontrivial 2-cycle, (K + L)/K is a convergent of the continued fraction of log_2 3. Its proof records a computation that no 2-cycle other than the trivial one has a start at or below 100 or has k_1 + k_2 ≤ 100, then works above that range and derives K + L < 1.6K on the way. Lemma 6 (page 1569): for a nontrivial 2-cycle, K < 86 000, from the Laurent–Mignotte–Nesterenko bound for a linear form in two logarithms with D = 1, A_1 = 3, A_2 = e and the coefficient 24.34, split into two cases at the value 20.86 of the logarithmic size term. Lemma 7 (page 1570): for a nontrivial 2-cycle, the partial quotient that follows the convergent (K + L)/K in the continued fraction of log_2 3 exceeds 3 500, by Legendre's inequality. The proof of Main Theorem 1 (page 1570) assembles them: a nontrivial 2-cycle would give a convergent with 100 < K < 86 000 and Λ > 0, and Steiner's table puts the next partial quotient of each such convergent below 25, against Lemma 7.

**A repository observation on the printed enumeration.** The proof of Main Theorem 1 names (306, 485) and (15601, 24727) as the only pairs (K, K + L) with 100 < K < 86 000, (K + L)/K a convergent of log_2 3 and Λ > 0. The convergent 125743/79335 also qualifies: 79335 < 86 000, and 2^{125743} > 3^{79335} by exact integer comparison, so Λ > 0 there as well. The partial quotient that follows it is 1 (the expansion of log_2 3 begins [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, …], with 485/306, 24727/15601 and 125743/79335 the convergents before the terms 2, 2 and 1 respectively), so the omitted case meets the same contradiction with Lemma 7 and the theorem's conclusion stands. This is an author-recorded reading of one sentence of the printed proof, checked with the standard continued fraction of log_2 3; it is not a verification of the proof.

**Remarks (pages 1570–1572).** Remark 1: the published cycle-length floor K +
L > 357 638 239, cited from Guy's problem book and Wirsching's lecture notes,
together with Lemma 6 already excludes 2-cycles; the author expects this
shortcut to fail at some m > 2, because the analogue of Lemma 6's ceiling grows
with m. Remark 2: the exclusion also follows from a bound in the CWI tract
carded as
[[de_weger_1989_algorithms_diophantine_equations/_index|de Weger's Algorithms for Diophantine Equations]], which the paper restates as the one-block linear form (k + ℓ) log 2 − k log 3 lying strictly between 0 and 2^{−0.158 k} for no k ≥ 32; Lemmas 4 and 5 deliver the sharper exponent −0.2K + 1/4. Remark 3: the author sees no straightforward extension to m ≥ 3; the m = 3 analogue of Lemma 4 comes out only under three linear inequalities on the block lengths whose exception class is large, and the general case is deferred to the joint paper carded as [[simons_de_weger_2010_mcycles_bounds/_index|Simons–de Weger's m-cycle bounds]], which the reference list records as accepted by Acta Arithmetica in 2004. Remark 4 (inspected only) sketches the same route for the maps px + (p − 2)r and lists cycles of 3x + 5 to show that small m-cycles do occur there. Remark 5 (inspected only) repeats the caveat the introduction attributes to [[lagarias_1985_generalizations/_index|Lagarias's 1985 survey]]: the result is weak relative to the number theory it uses.

**Consumers.** Two shelf pages hook the card as the two-block exclusion: [[collatz_cycles|the cycle shelf]] and [[reading_routes|the reading routes]]. Both place it between Brox's few-descents finiteness and the Simons–de Weger and Hercher ladder, and the cycle shelf adds that block count, odd period and shortcut period are separate parameters; the print agrees with both, its 2-cycle being a two-block cycle and its parameters m, K and K + L. The lineage lead [[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/cycle_lineage_prior_pass/_index|L580's cycle_lineage_prior_pass]] names the paper among the fetched sources of the Steiner, Simons–de Weger and Hercher lineage and asserts of the whole lineage that every load-bearing step is closed on the cycle equation, that nothing in it applies to non-periodic trajectories, and that the transportable part is the reduction technology, the convergent and partial-quotient steps. For this paper the print bears that out: Lemma 1's system is the cycle closure, every later lemma and the theorem carry the hypothesis that a nontrivial 2-cycle exists, and Lemmas 5 and 7 are the convergent and partial-quotient steps. The lead transcribes no statement of this paper, so there is no transcription to compare, and no difference between a consumer and the print was found.

**Limits.** The argument is closed on the two-block shape and on the natural numbers: it says nothing about cycles with three or more blocks (Remark 3 says where the method stalls), about divergent trajectories, or about negative integers. The bounds it proves are specific to m = 2; the general ladder, through [[hercher_2023_no_mcycles_91/_index|Hercher's exclusion of every m-cycle with m ≤ 91]], covers the two-block case at its own claims-checked standing, and this card is kept as the original account of the step from Steiner's one-block case to the general m-cycle method.

The [publisher
record](https://www.ams.org/journals/mcom/2005-74-251/S0025-5718-04-01728-4/) is
the canonical publication link. The copy read is the publisher's PDF, fetched
2026-09-21 from
`https://www.ams.org/journals/mcom/2005-74-251/S0025-5718-04-01728-4/S0025-5718-04-01728-4.pdf`;
8 PDF pages carrying the printed pages 1565–1572, with a text layer; no
redistribution license has been verified. The copy read was
`simons_2005_no_two_cycles.pdf` (149,405 bytes).
Page 1 prints "©2004 American Mathematical Society"; no license is stated. The
digest above was read from this print.


No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
