---
name: allikvere_2026_almost_bounded_natural_density
title: 'Allikvere (2026): almost all Collatz orbits attain almost bounded values in natural density'
desc: |
  Zenodo preprint in two versions: for every f tending to infinity,
  Col_min(N) < f(N) on a set of natural density one (version 1, July 13,
  2026); version 2 (July 22) adds a witness within fewer than 12 ln N
  ordinary steps for large N and, at a fixed target N_0, a timed exceptional
  proportion O((log N_0)^(-1/29) + x^(-1/2000)). Statements checked against
  the print. One independent reading of the proof of Theorem 1.3 is on
  record; the proof is not otherwise verified here.
tags: []
sources:
- Jaan Allikvere, Almost all Collatz orbits attain almost bounded values in
  natural density, Zenodo preprint, version 2, July 22, 2026,
  doi:10.5281/zenodo.21499244, 29 pages.
- Jaan Allikvere, the same title, Zenodo preprint, version 1, July 13, 2026,
  doi:10.5281/zenodo.21340151, 25 pages.
license: CC-BY-4.0
created: 2026-11-25T08:35:25Z
updated: 2026-12-04T02:17:36Z
---

# Allikvere (2026): almost all Collatz orbits attain almost bounded values in natural density

[[_index|..]]

[[allikvere_2026_almost_bounded_natural_density/corollary_1_4|corollary_1_4]]: Version 2: for every f tending to infinity, almost all N in natural density
have m <= (3/ln(4/3) + 1/ln 2) ln N + O((ln N)^0.8), below 12 ln N for
large N, with Col^m(N) < f(N), and almost all odd N have k <= K(N) with
Syr^k(N) < f(N); the clocks do not depend on f. As statements it implies
Mazur's Theorem 1.1.

[[allikvere_2026_almost_bounded_natural_density/theorem_1_2|theorem_1_2]]: For every f : N+1 -> R with f(N) -> infinity, Col_min(N) < f(N) for all N
outside a set of natural density zero: Tao's Theorem 1.3 with natural in
place of logarithmic density, with no time bound. It reads the same in
versions 1 and 2. Mazur's Theorem 1.1 (ii) and Corollary 1.4 imply it.

[[allikvere_2026_almost_bounded_natural_density/theorem_1_3|theorem_1_3]]: Version 2: there are absolute C_K, C_0 such that, with the Syracuse clock
K(N) = ln N/ln(4/3) + C_K (ln(N+2))^0.8, for all x >= 2 and N_0 >= 2 at
most C_0((log N_0)^(-1/29) + x^(-1/2000)) x odd N <= x have no k <= K(N)
with Syr^k(N) <= N_0. It gives Mazur's Theorem 1.2 for d <= 1/29 only;
the constants are not computed.

***

## Source and access

Jaan Allikvere, *Almost all Collatz orbits attain almost bounded values in
natural density*, a preprint posted on Zenodo in two versions of 25 and 29
pages, with the author's address as an independent researcher in Estonia. The
Zenodo records, read through Zenodo's public API on 2026-11-25, give version 1
(https://zenodo.org/records/21340151, doi:10.5281/zenodo.21340151) the
publication date 2026-07-13 and version 2 (https://zenodo.org/records/21499244,
doi:10.5281/zenodo.21499244, whose record title ends in "v2") the publication
date 2026-07-22; they are the only versions under the concept record
doi:10.5281/zenodo.21340150. Both records state the license cc-by-4.0, which
Zenodo's license list names Creative Commons Attribution 4.0 International
(https://creativecommons.org/licenses/by/4.0/legalcode), the term recorded here;
neither PDF prints a license or copyright notice. The copies read are the file
paper.pdf of each record. Printed pages are file pages in both versions, and
every page number on this card and its result pages names the version it refers
to. Each record also holds the paper's LaTeX source, a README and an archive,
numerics.zip, which the paper and the version 2 record describe as three Python
scripts for the numerical checks of Appendix A, which the paper says are not
part of the proofs; none of these was opened or run.

The description on the version 2 record says that version 2 adds Theorem 1.3,
Corollary 1.4 and a section deriving them, and that the main theorem and the
argument of Sections 3–6 are unchanged from version 1; the corpus has not
compared those sections; Remark 6.7 (version 2, page 22), which makes the
exponent explicit, has no counterpart in version 1, whose Section 6 ends with
Remark 6.6 and Section 6.4 (page 21). Theorem 1.2 reads the same on page 1 of
both versions. Version 2's Note added (page 27) says that version 1 contained
Theorem 1.2 and the untimed argument of Sections 6–7, that after submission the
author learned of independent concurrent work on the natural-density upgrade,
which the note does not name, and that the refinements of version 2 were derived
independently within the framework of version 1 and use its two-sided
first-passage concentration (Section 6.1) unchanged. Both versions close with an
AI usage disclosure (version 1, page 25; version 2, page 29): the author used
Cursor with large language models for mathematical drafting, language editing,
LaTeX formatting, checking the citations to Tao's paper and writing the
numerical scripts, and reviewed and approved every mathematical statement,
computation and reference. Neither record lists a journal, a community, a review
or a related work, and the paper describes no formal proof.

No file of this source is held. The CC BY 4.0 license that the Zenodo
records state is open, but no file is held, and the card cites the editions
it names above.

## Checks on record

**An independent reading of Theorem 1.3 and its proof, 2026-12-01.** It was
made by the model Claude Fable 5.2 in a fresh session, from the version 2 PDF
and TeX source as Zenodo serves them. It is not a review filed under the
corpus's verification rules.

- **The statement.** Theorem 1.3 is as
  [[allikvere_2026_almost_bounded_natural_density/theorem_1_3|its page here]]
  states it: absolute constants, every real x ≥ 2 and every integer N_0 ≥ 2,
  a clock that depends on N only.
- **The proof.** The reading went through the TeX source in full and checked
  Sections 2, 5, 6 and 8, and the paper's own steps in Sections 3 and 4, line
  by line. It found no defect in them. The proof is not self-contained. It
  rests on results of
  [[tao_2019_almost_all_orbits/_index|Tao's paper]] (the decay estimate of
  its Proposition 7.3 with Section 7.1, its Proposition 1.9, and the
  definitions and Corollary 6.3 of its Section 6) and on Rhin's 1987 measure
  for linear forms in log 2 and log 3 with exponent 7.616. The reading did not
  open those sources and states them from memory.
- **The exponent 1/29** uses the value of the irrationality measure,
  μ = 8.616, and survives for every μ < 13.5. Rhin's explicit bound with
  exponent 13.3 for all heights, the form used for cycles, would not give it.
  The paper's sentence that only the finiteness of μ is used is true of
  Theorem 1.2 and not of Theorem 1.3.
- **A constant taken from Tao's paper.** The paper calls the coefficient in
  Tao's range (6.7)–(6.8) immaterial. The reading finds that the injectivity
  step needs it above about 0.603; the paper takes the value 0.99 from arXiv
  versions of Tao's paper dated July 2026, which the reading could not
  confirm, and the published version has 1/2. The reading derives the larger
  coefficient from the stopping rule, so the step holds on its account.
- **What the statement gives in numbers:** nothing. The constants are not
  computed, the argument needs N_0 above exp(3 · 10^19), and the bound falls
  below the trivial one only for log N_0 of the order of 10^129.
- **The clock's second term is needed.** With C_K = 0 and N_0 fixed, the
  share of odd N without a witness tends to one half in the reading's data.

**The imports, as the reading lists them.** From one reading; not checked a
second time. The reading opened neither Tao's paper nor Rhin's. Each
statement below is given as the preprint uses it, and the last column says
what the reading did with it. Equation and result numbers in the first table
are those of Tao's paper as the preprint cites them. Pages are those of
version 2.

| No. | Statement as the preprint uses it | Where it is used | How the preprint treats it | The reading's check |
| --- | --- | --- | --- | --- |
| T1 | (1.7): `Syr^n(N) = 3^n 2^(-s) N + F_n(a)`, with s the sum of the entries of the tuple a and `F_n(a)` the sum over i of `3^(n-i) 2^(-a_[i,n])` | throughout | restated as its display (1) | elementary |
| T2 | Lemma 2.1: `a^(n)(N)` is the only tuple a for which `Aff_a(N)` is an odd positive integer | pages 13 and 15 | cited without proof | tested by enumeration in small cases |
| T3 | (1.10): total variation as a supremum over events | pages 13, 22 and 25 | cited without proof | standard |
| T4 | Proposition 1.9: if `N mod 2^(n')` is within `O(2^(-n'))` of uniform on the odd classes, and n' exceeds 2n by a fixed factor, then `a^(n)(N)` is within `O(2^(-c_1 n))` of `Geom(2)^n` | page 11 | cited without proof | not checked |
| T5 | Definitions (5.1) `n_0 = floor(log x/(10 log 2))`, (5.2) `m_0 = floor((α - 1) log x/100)`, (5.9) the interval `I_y`, (5.10) the range of M between `e^(-log^0.7 x) (4/3)^(m_0) x` and `e^(log^0.7 x) (4/3)^(m_0) x`, and (5.11) the set `A^(n)` | Section 6 | quoted, with (5.11) not written out | (5.11) recalled from memory as the condition that each block sum `a_[i+1,j]` is within `log^0.6 x` of `2(j - i)` |
| T6 | (5.12): the valuation event has probability `1 - O(log^(-10) x)`, and `Geom(2)^(n')` lies outside `A^(n')` with probability `O(exp(-c log^0.2 x))` | pages 11 and 13 | cited without proof | follows from the preprint's Lemma 2.1 and from T4 |
| T7 | (5.13) to (5.15): on the valuation event `Syr^j(N) = N e^(-dj + O(log^0.6 x))` and `T_x(N) = log(N/x)/d + O(log^0.6 x)`, with `d = ln(4/3)` | pages 12 and 24 | cited without proof | derived again by the reading |
| T8 | Lemma 5.3: `3^(n-m_0)` times the sum of `1/M` over the M in `E'` with `M = X mod 3^(n-m_0)` is `O(1)` | pages 16, 17 and 18 | cited without proof | the two consequences that the preprint uses were derived again |
| T9 | Proposition 5.2 | not used | proved again as the preprint's Proposition 6.2 | checked |
| T10 | Section 6: the event (6.2) with (6.3) `P(E^c) = O(n^(-B))`, the stopping time k, the ranges (6.5) and (6.7) to (6.8), (6.12), and Corollary 6.3, that each residue comes from at most one tuple | pages 6 to 8 | the definitions and Corollary 6.3 cited without proof, the Fourier argument run again | injectivity derived again when the upper coefficient of the range (6.7) to (6.8) exceeds 0.603 |
| T11 | Section 7.1, Lemma 7.2 and Proposition 7.3: given the pair sums `b_j`, the conditional expectation of `χ(X_n)` is at most `exp(-ε^3 W_n)` in modulus, where `W_n` counts the j with `b_j = 3` at a white point, and the expectation of that bound is `O_A(n^(-A))` uniformly in ξ not divisible by 3 | pages 5 and 6 | cited without proof | not checked |
| T12 | (1.22), (1.23), (1.27) and (1.29): the definitions of `Geom(2)`, `Syrac` and `Osc`, and the fact that `Syrac(Z/3^n)` reduces modulo `3^m` to `Syrac(Z/3^m)` | Sections 2 to 4 | used as definitions | the reading computed the law modulo 9 exactly from the preprint's definition: weights 8, 16, 11, 4, 2, 22 over 63 at the residues 1, 2, 4, 5, 7, 8; it compared them with Tao's values from memory |
| T13 | The iteration of Section 3 | not used | run again in the preprint's Sections 7 and 8 | checked |

| No. | Statement as the preprint uses it | Source the preprint names | How the preprint treats it | The reading's check |
| --- | --- | --- | --- | --- |
| R1 | The absolute value of `x_0 + x_1 log 2 + x_2 log 3` exceeds `H^(-7.616)` for integers `x_0, x_1, x_2` with H large, where H is the larger of the absolute values of `x_1` and `x_2` | Rhin, Progr. Math. 71 (1987), pages 155 to 164 | cited without proof | from memory only |
| R2 | An effective irrationality measure is finite | Baker (1975) and Fel'dman (1968) | cited without proof; not needed once R1 is given | none |
| K1 | The Erdős–Turán inequality | Kuipers and Niederreiter, Chapter 2, Theorem 2.5 | cited without proof | standard |
| K2 | Koksma's inequality | Kuipers and Niederreiter, Chapter 2, Theorem 5.1 | cited without proof | standard |
| S1 | Stirling's formula | Petrov (1975), Chapter VII, named as an alternative | proved again in the preprint | checked |

The reading took on trust T4, T11, the exact form of the definitions in
T5 and T10, R1, K1 and K2. It derived again T7, T8, T9, T13 and the
injectivity part of T10, although the preprint cites them.

A later reader should open Tao's Sections 6 and 7 and Rhin's paper, and read
Lemma 6.3 and the remainder bounds of Section 6.2 a second time.

## Digest and reading status

**Read status: claims checked.** Read clause by clause on the page images:
in version 1, page 1 (the abstract, the map and orbit minimum, Tao's theorem
as the paper restates it, and Theorem 1.2), page 3 (the scope of the result
and the notation of Section 2), page 21 (the end of Section 6: Remark 6.6
and Section 6.4), pages 22–23 (Section 7, the proof of Theorem 1.2, and the
concluding remarks) and page 25 (the disclosures and references); in
version 2, pages 1–4 (the abstract, Theorems 1.2 and 1.3,
Corollary 1.4 and the paragraph after them, the strategy, the scope and the
conventions of Section 2), page 22 (Remark 6.7), pages 24–26 (Section 8:
Proposition 8.1, the proofs of Theorem 1.3 and Corollary 1.4, Lemma 8.2 and
Remark 8.3), page 27 (Section 9 and the Note added) and page 29 (the
disclosures and references). Section 7 of version 2 (pages 22–24) was
followed in the text layer only. Sections 3–6, which carry the Fourier,
mixing, equidistribution and first-passage estimates, were not read for this
digest in either version beyond the introduction's summary of them; the
independent reading under "Checks on record" went through them in version 2.
No proof is verified here.

**Results.**

- [[allikvere_2026_almost_bounded_natural_density/theorem_1_2|Theorem 1.2]]
  (page 1 of both versions): for every f : ℕ + 1 → ℝ tending to +∞,
  Col_min(N) < f(N) for all N outside a set of natural density zero.
- [[allikvere_2026_almost_bounded_natural_density/theorem_1_3|Theorem 1.3]]
  (version 2, page 2): with absolute constants C_K, C_0 and the clock
  K(N) = ln N/ln(4/3) + C_K (ln(N + 2))^{0.8}, for all real x ≥ 2 and
  integers N_0 ≥ 2 the odd N ≤ x with no k ≤ K(N) such that
  Syr^k(N) ≤ N_0 number at most C_0((log N_0)^{−1/29} + x^{−1/2000}) x.
- [[allikvere_2026_almost_bounded_natural_density/corollary_1_4|Corollary 1.4]]
  (version 2, page 2): for every f tending to +∞, almost all N in natural
  density have some m ≤ (3/ln(4/3) + 1/ln 2) ln N + O((ln N)^{0.8}), below
  12 ln N for large N, with Col^m(N) < f(N), and almost all odd N have some
  k ≤ K(N) with Syr^k(N) < f(N); the clocks do not depend on f.

**Maps and conventions.** Col(N) = 3N + 1 for odd N and N/2 for even N on
ℕ + 1, the positive integers (the corpus's C), so ℕ contains 0 and
Col_min(N) = inf_{n∈ℕ} Col^n(N) includes the start (page 1 of both
versions). For odd N, Syr(N) = (3N + 1)/2^{ν_2(3N+1)} is the Syracuse map
and Syr_min(N) = inf_{n∈ℕ} Syr^n(N) (Section 2: version 1, page 3; version
2, page 4); by Tao's identity (1.2), which the paper cites,
Col_min(N) = Syr_min(N/2^{ν_2(N)}) (version 1, page 23). Version 2 says that
log, and ln in displays, is the natural logarithm and that base-2
logarithms are written log_2 (pages 3–4); version 1 states no convention.
Natural density one means that the proportion of N ≤ x in the set tends
to 1 (Theorem 1.2).

**Architecture.** The paper follows Tao's architecture and cites many of
its estimates by number (version 2, pages 2–3). Its replacement for Tao's
Proposition 1.11 is Theorem 6.1, first-passage stabilization for the uniform
measure on the odd integers in [y, y^α] in place of the logarithmic one.
Under the uniform measure the fiber computation counts valuation tuples, so
the paper states, by its introduction's account (version 2, pages 2–3), a
Fourier decay bound for the Syracuse random variable
conditioned on its total 2-valuation (Theorem 3.1) and a conditioned
fine-scale mixing property of the random affine map (Theorem 4.1 and
Corollary 4.4, with Lemma 4.3). After an exact combinatorial identity the
fiber sum becomes a local-limit sum along the Kronecker orbit
{n′ log_2 3}, whose quantitative equidistribution needs a finite effective
irrationality measure of log_2 3 (Lemma 5.1, μ = 8.616 from Rhin's
measure). Section 7 runs Tao's Section 3 iteration with the uniform
measure. On the way it states, unnumbered, that for all N_0 ≥ 2 and x ≥ 2
the odd N ≤ x whose Syracuse orbit never comes down to N_0 have proportion
O((log N_0)^{−c}) + O(x^{−0.0009}) for an unspecified absolute c > 0
(version 1, page 22), and it passes from the Syracuse map to Col through
the odd part (page 23). Both versions set c := 1/(3(μ + 1)) in display (24)
(version 1, page 21; version 2, page 22), but version 1 lets c change from
line to line and calls the c of (D.2) unspecified (Remark 8.1, page 23).
Remark 6.7 of version 2 (page 22) states that every c < 1/(2(μ + 1)) is
admissible in (D.2) and that the value of (24), which exceeds 1/29, carries
through the iteration to (25). Section 8 reruns the iteration with
timed target sets, using the two-sided passage-time estimate of Section 6.1
(Proposition 8.1, page 24), to give Theorem 1.3; its Lemma 8.2 counts the
ordinary steps of k Syracuse steps from an odd M as k + s_k with
s_k ≤ 2k + log_2 M, which gives Corollary 1.4 (page 26). The references are
Allouche, Baker, Everett, Fel'dman, Korec, Kuipers–Niederreiter, Petrov,
Rhin, Tao and Terras.

**Limits.** The statements concern density-one sets of starts and say
nothing about any single orbit; the paper says that the "bounded C_0"
question of Tao's Remark 1.4 is untouched (version 2, Remark 9.3, page 27).
Theorem 1.2 and Corollary 1.4 concern thresholds tending to infinity, not
arrival at 1. Section 8 calls its constants absolute and effective, none
optimized (version 2, page 24), but C_K, C_0 and the constant in Corollary
1.4's error term are not given numerically, so Theorem 1.3 gives no
numerical bound at a named N_0. Remark 8.3 (page 26) expects the leading
Syracuse clock term ln N/ln(4/3) to be optimal and does not prove it.

**Relation to other sources.** The paper presents Theorem 1.2 as the answer to
the question of Tao's Remark 1.16 whether logarithmic density can be replaced by
natural density in [[tao_2019_almost_all_orbits/theorem_1_3|Tao's Theorem 1.3]]
(page 1); natural density one implies logarithmic density one, so Theorem 1.2
implies Tao's theorem. The paper cites no other natural-density preprint.
[[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's Theorem 1.1]] (version
2, July 21, 2026) part (ii) implies Theorem 1.2, and Corollary 1.4 implies both
parts of it, since its two clocks fall below C_Syr log N and C_Coll log N for
all large N; Mazur's longer clocks do not give Corollary 1.4's. Against
[[mazur_2026_natural_density_log_time/theorem_1_2|Mazur's Theorem 1.2]], Theorem
1.3 has the shorter clock and the exponent 1/29, below Mazur's cap 5/143: it
gives Mazur's bound for every d ≤ 1/29 and not beyond, and Mazur's does not give
it.
[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/corollary_1_2|Al-Jammas,
Kolpakov and Luo's Corollary 1.2]] and
[[nashida_2026_fixed_barrier_power_saving/corollary_1_2|Nashida's Corollary
1.2]] (ii) state the conclusion of Theorem 1.2, and Corollary 1.4 implies them.
Their [[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/theorem_1_1|Theorem
1.1]] and [[nashida_2026_fixed_barrier_power_saving/theorem_1_1|Theorem 1.1]]
bound only the untimed event, over all starts, faster than every power of
1/log N_0 and by a power of N_0 respectively, where Theorem 1.3 bounds, among
odd starts, a timed event that contains the odd starts of theirs, at the rate
(log N_0)^{−1/29}; neither of them implies Theorem 1.3, and Theorem 1.3 implies
neither. [[shaik_2026_polylogarithmic_descent_natural_density/_index|Shaik's
polylogarithmic-descent paper]] cites version 2 (page 3 of its Hexagon copy,
reference 14) for descent below every diverging threshold in natural density
with ordinary time eventually below 12 log n, and Theorem 1.3 as a fixed-target
rate for a different event from its own;
[[shaik_2026_polylogarithmic_descent_natural_density/theorem_1_1|its Theorem
1.1]] reaches only polylogarithmic thresholds, but within a two-sided ordinary
time near (3/log(4/3)) log n, shorter than Corollary 1.4's clock, so neither of
the two implies the other. The result pages give the reason for each comparison.

**Bearing on the corpus.**
[[../wiki/theory/g2_divergence/L13525_finite_horizon_converse/_index|L13525
is conditional on Theorem 1.3, which it uses as stated]]. The paper's other
hooks are prospective. Like
[[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's Theorem 1.1]],
Theorem 1.2 and Corollary 1.4 concern thresholds tending to infinity, so
they do not reach the constant-threshold bad set of
[[../wiki/research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|L9's
density-zero door]]. Theorem 1.3 is stated at a fixed threshold and every x,
but its constants are not computed, so it gives no numerical bound on that
set either. [[../wiki/problems/collatz/collatz_conjecture/claims/2026_07_13_allikvere|The
claim page on the Collatz conjecture]] records the result as an unrefereed
partial claim.
