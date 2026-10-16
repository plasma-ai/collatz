---
name: feng_2026_semi_autonomous_mathematics_discovery_gemini_case
title: "Feng et al. (2026): Semi-Autonomous Mathematics Discovery with Gemini"
desc: |
  A case study of a Gemini-based research agent run on 700 then-open Erdős
  problems with expert vetting: thirteen responses judged meaningful, four
  with apparently new proofs, and the authors' cautions on intended
  statements and novelty. Context for agent-driven research; its Lemmas 3-4
  settle small equations in powers of 2 and 3.
tags: []
sources: []
license: CC-BY-NC-ND-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-16T00:44:01Z
---

# Feng et al. (2026): Semi-Autonomous Mathematics Discovery with Gemini

[[_index|..]]

[[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/solution_p10|solution_p10]]: The least constants alpha_k for which some n-point planar set has its k-th
poorest point spanning fewer than alpha_k n^(1/2) distances satisfy
alpha_k = Omega(k^(1/4)), so alpha_k tends to infinity, as a preprint
claim.

[[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/solution_p18|solution_p18]]: Two countable compact sets of transfinite diameter zero, one with
mu(F) at least pi/4 and one with mu(F) as small as desired, show that
mu(F) is not determined by the transfinite diameter.

[[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/solution_p22|solution_p22]]: For every l >= 2 the powerful part of n(n+1)...(n+l), divided by n^2, has
infinite limsup, by Pell solutions n = 8y^2, n+1 = x^2 and Lemma 5 for
primes 5 mod 8; the same construction appeared earlier in an online
comment on an almost identical question.

[[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/solution_p24|solution_p24]]: The n points nearest the origin in the lattice of integers of Q(sqrt(-7))
determine O(n / sqrt(log n)) distinct distances while every four of them
determine at least three, found earlier in part in the literature.

[[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/source_digest|source_digest]]: Records selected source statements, reported experiment results, and
verification scope for the Feng et al. preprint, arXiv v3.

[[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_14|theorem_14]]: Assuming the continuum hypothesis, a shift graph of chromatic number
aleph_1 in which every n-vertex subgraph has an independent set of size at
least n/4; the graph is not asserted to have aleph_1 vertices, which the
intended strengthened question also demands.

[[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_2|theorem_2]]: For a strictly increasing sequence of positive integers with
liminf a_n^(1/2^n) > 1, the sum of 1/(a_n a_(n+1)) is irrational.

[[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_3|theorem_3]]: For n = 4m with m >= 10, signed powers of 3 on one axis and of 2 on the
other give n points, no four on a circle (Lemma 3), each spanning fewer
than 3n/4 distinct distances.

[[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_4|theorem_4]]: For every k >= 3 the sets {k, 2k-2, 8k^2-8k+2} and {k-1, 2k, 8k^2-8k+1}
have equal products of central binomial coefficients, giving infinitely
many such pairs, found earlier in the literature.

[[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_5|theorem_5]]: The least g_d(n) such that every g_d(n) points of R^d determine at least
n distinct nonzero distances has g_d(1) = 2 and g_d(n)/d^(n-1) -> 1/(n-1)!
for n >= 2, found earlier by Bannai and Bannai.

***

Tony Feng, Trieu Trinh, Garrett Bingham, Jiwon Kang, Shengtong Zhang, Sang-hyun
Kim, Kevin Barreto, Carl Schildkraut, Junehyuk Jung, Jaehyeon Seo, Carlo Pagano,
Yuri Chervonyi, Dawsen Hwang, Kaiying Hou, Sergei Gukov, Cheng-Chiang Tsai,
Hyunwoo Choi, Youngbeom Jin, Wei-Yuan Li, Hao-An Wu, Ruey-An Shiu, Yu-Sheng
Shih, Quoc V. Le, Thang Luong, *Semi-Autonomous Mathematics Discovery with
Gemini: A Case Study on the Erdős Problems*. arXiv preprint (2026), version 3
(submitted 2026-02-05), arXiv:2601.22401v3. The arXiv record
(https://arxiv.org/abs/2601.22401, read 2026-10-02) names the Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 license.

The paper reports a December 2–9, 2025 deployment of the Aletheia research agent
on 700 then-open Erdős problems, followed by human mathematical evaluation. It
classifies 13 meaningful responses as two autonomous cases, two partial cases,
four independent rediscoveries, and five literature identifications. The exact
problem statements and the selected source results are collected in [the source
digest](source_digest.md), together with the paper's cautions about intended
statements, literature searches, and novelty attribution.

**Formalization report.** Remark 2.2 (p. 11) states that the solution of
Theorem 2 "has been formalised in Lean 4 by Barreto". The paper supplies no
formal file, version, or build result; the paper's source and version are the
authority for the result summary.

**Reported verification.** The experiment dates, model classifications, human
evaluation, and AI roles below are the authors' report. The paper notes that
some solutions it counts as correct contained minor inaccuracies or
omissions, which made informal verification slightly subjective (Remark 1.1,
p. 4).

**Local verification.** The copy read for this card is the arXiv v3 PDF, dated
February 6, 2026. Rendered pages 1, 3–7, 9, 11–12, 15–19, 21–28, and 29–33 were inspected for the
taxonomy, selected problem statements and results, and the disclosure. The digest
records which statements are source-reported and which checks were local. Pages
9--39 were read on the print for the result pages listed below.

**Provenance context.** For the powerful-part result of Section 4.2,
Addendum 4.1 records that van Doorn's 2025-11-20 online comment on an almost
identical question gives the same construction.

**Appendix A.** Beyond the thirteen, Appendix A (pp. 34--39) documents a
question on graphs of chromatic number $\aleph_1$ whose finite subgraphs have
large independent sets: Theorem 12 (p. 35) answers the $n^{1-\epsilon}$
question as then listed, by reduction to a 2020 theorem of Lambie-Hanson, and
Theorem 14 (p. 37) answers, under the continuum hypothesis, the strengthened
$\gg n$ version as the paper poses it. Neither wording (pp. 35, 37) requires
the graph to have $\aleph_1$ vertices, and neither theorem asserts it. The
paper states that the question as listed was not the intended formulation
(p. 34) and that the correct strengthened statement also demands cardinality
$\aleph_1$ (p. 37).

**Results.**

- [[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/solution_p10|Section 2.1 solution]]
  (p. 10): $\alpha_k=\Omega(k^{1/4})$.
- [[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_2|Theorem 2]]
  (pp. 11--12): irrationality of $\sum1/(a_na_{n+1})$ under
  $\liminf a_n^{1/2^n}>1$.
- [[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_3|Theorem 3]]
  (p. 17), with Lemma 3 (p. 16): the two-axis construction.
- [[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/solution_p18|Section 3.2 solution]]
  (pp. 18--19): two capacity-zero sets with different $\mu$.
- [[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_4|Theorem 4]]
  (p. 20): infinitely many equal central binomial products.
- [[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/solution_p22|Section 4.2 solution]]
  (pp. 22--23), with Lemma 5 (p. 22): the unbounded limsup.
- [[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/solution_p24|Section 4.3 solution]]
  (pp. 24--26): the $\mathbb Q(\sqrt{-7})$ lattice construction.
- [[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_5|Theorem 5]]
  (pp. 26--27): $g_d(n)/d^{n-1}\to1/(n-1)!$.
- [[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_14|Theorem 14]]
  (p. 37): the CH shift graph of Appendix A.

**Source artifact.** [arXiv:2601.22401v3](https://arxiv.org/abs/2601.22401v3),
submitted 2026-02-05.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context in two ways; no claim or lead consumes the paper. First,
it reports agent-found mathematics vetted by people, with cautions that bear
on how the corpus records results found in its own agent-driven research:
a response may answer a statement other than the intended one, novelty
classifications are upper bounds, and a reasoning trace cannot exclude an
argument reproduced from training (pp. 5-7). The corpus's review rules in
`docs/verification.md` apply whether people or isolated AI agents perform the
review. Second, Lemmas 3 and 4 of
[[feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_3|the axis construction]]
(pp. 16-17) settle elementary equations in powers of 2 and 3: a power of 3
equals a power of 2 only at exponent zero, and the proof of Lemma 4 solves
3^k + 1 = 2^m and 2^m + 1 = 3^k by factoring a difference of squares and
reducing mod 3 and mod 4, the only solutions in its range being 3 + 1 = 4 and
8 + 1 = 9. These are the cases |2^n - 3^k| = 1 of the denominator of the
cycle equation x_0 = rho_n/(2^n - 3^k) of
[[../wiki/theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]], and
two-term equations of the kind the
[[diophantine_s_unit|S-unit shelf]] collects. The results are classical, and
the paper adds nothing the cycle question needs.
