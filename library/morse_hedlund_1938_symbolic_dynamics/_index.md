---
name: morse_hedlund_1938_symbolic_dynamics
title: "Morse–Hedlund (1938): Symbolic dynamics"
desc: |
  Morse–Hedlund (1938), the paper the 1940 sequel cites as SD: symbolic
  trajectories, blocks, permutation numbers P(n) and recurrency functions
  R(n); Theorem 7.3 (P(m + 1) = P(m) for some m forces a period
  omega <= P(m)) with its corollary, and Theorem 7.4 (a non-periodic
  trajectory on mu generating symbols has P(n) >= n + mu - 1), the
  complexity theorem the research pages cite as Morse-Hedlund; stated for
  two-sided trajectories.
tags: []
sources: []
license: unstated
created: 2026-09-09T20:49:41Z
updated: 2026-10-13T05:32:04Z
---

# Morse–Hedlund (1938): Symbolic dynamics

[[_index|..]]

[[morse_hedlund_1938_symbolic_dynamics/theorem_7_4|theorem_7_4]]: Theorem 7.4 (page 830): a non-periodic trajectory involving mu
generating symbols has P(n) >= n + mu - 1 for its number P(n) of
different n-blocks; with Lemma 7.1, Theorem 7.3 (P(m + 1) = P(m) for
some m gives a period omega <= P(m)) and its corollary (pages 828-829).
For two-sided trajectories; mu = 2 gives p(n) >= n + 1.

***

## Source and access

Marston Morse and Gustav A. Hedlund, *Symbolic Dynamics*, American
Journal of Mathematics **60** (1938), no. 4, 815–866. DOI
[10.2307/2371264](https://doi.org/10.2307/2371264) (Crossref: issue 4,
October 1938, first page 815). The first page prints the title and "By
Marston Morse and Gustav A. Hedlund" above § 1.

Inspected copy: the 52 article pages (printed pages 815–866) of the
Internet Archive's microfilm digitization of the issue, item
[sim_american-journal-of-mathematics_1938-10_60_4](https://archive.org/details/sim_american-journal-of-mathematics_1938-10_60_4)
("American Journal of Mathematics 1938-10: Vol 60 Iss 4"; the article is
PDF pages 43–94 of the 187-page issue file). The copy's retrieval date was not
recorded. Those page objects were copied
unchanged into a separate file of 52 pages. The copy read was
`morse_hedlund_1938_symbolic_dynamics.pdf`
(9,485,897 bytes). The issue file it was cut from is not held:
`sim_american-journal-of-mathematics_1938-10_60_4.pdf`, 33,836,163 bytes. The
scan's OCR text layer garbles formulas; the statements below were read on the
page images. The pages read carry no printed usage notice. The Crossref record
carries no license field, and the publisher's page could not be read on
2026-10-02 (DOI 10.2307/2371264); the term is unstated.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

This card exists because the sequel
[[morse_hedlund_1940_sturmian_trajectories/_index|Morse–Hedlund (1940)]]
invokes the complexity lower bound from "SD § 7" (its pages 11–12)
without printing it, while the corpus credits that bound to
"Morse–Hedlund" without a year.

## Digest and reading status

§ 1 (pages 815–817) sets the program: symbolic trajectories as
sequences of generating symbols under admissibility rules from the
Poincaré fundamental group; recurrence and transitivity; the
recurrency index R(n), "a minimum number m such that each block of m
successive symbols of T contains every block of n successive symbols
of T", with T recurrent if R(n) exists for each n; the announced
condition R(n) > 2n for every non-periodic recurrent T (§ 7), the
evaluation of R(n) for the Morse trajectory (§ 8), almost periodicity,
derivation methods (§ 9), and transitive rays (§§ 11–12).

§ 2 (page 817). A finite set of μ > 1 distinct *generating symbols*;
indexed sequences (I-sequences) of the forms (2.1) ⋯a_{−1}a_0a_1⋯
(*I-trajectories*, two-sided), (2.2′) a_r a_{r+1}a_{r+2}⋯ and (2.2″)
⋯a_{m−2}a_{m−1}a_m (*I-rays*, one-sided) and (2.3)
a_{r+1}a_{r+2}⋯a_{r+n} (*I-blocks* of length n, *n-blocks*). Two
I-sequences are identical if their index ranges and values agree, and
*similar* (A ∼ B, B ≡ D_r A) if one is the other shifted by an integer
r. The class of I-sequences similar to an I-trajectory, I-ray or
I-block is a *trajectory*, *ray* or *block*, written without indices;
"⋯121212⋯ is a trajectory but not an I-trajectory". §§ 3–5 (pages
818–824; admissibility, the metric on symbolic elements, limit
trajectories) were not read.

§ 6 (pages 824–827). The number of different n-blocks of an admissible
trajectory s is finite; it is denoted P_s(n) and termed the n-th
*permutation number* of s (page 825, text layer). A limit trajectory t
of s has P_t(n) ≤ P_s(n) (6.4); s is *minimal* if equality holds for
every n and every limit trajectory, periodic trajectories counting as
minimal. Theorem 6.1: among the limit trajectories of an admissible
non-periodic trajectory there is an admissible minimal one. Theorem 6.3
(page 827): a set of trajectories which is the derived set of each of
its members consists of non-periodic minimal trajectories.

§ 7 (pages 827–831). For an admissible sequence h, finite or infinite,
and a positive integer n, a least integer m (if any exists) such that
each m-block of h contains every n-block of h is the n-th *recurrency
index* R_h(n); a ray or trajectory with R_h(n) for each n is
*recurrent*, and R_h(n) its *recurrency function* (page 827). Theorem
7.1: a limit trajectory t of a recurrent trajectory s is recurrent,
s is a limit trajectory of t, and R_s(n) = R_t(n). Theorem 7.2 (page
828): a trajectory is recurrent if and only if it is minimal (the
symbolic analog of a theorem of Birkhoff). Lemma 7.1: P(n + 1) ≥ P(n)
for the number P(n) of different n-blocks of a trajectory. Theorem 7.3
(page 828): a trajectory t for which P(m + 1) = P(m) for some m has a
period ω ≤ P(m); Corollary (page 829): for a non-periodic trajectory
P(m + 1) > P(m) for each m > 0, and this is best possible since
trajectories with P(n + 1) = P(n) + 1 exist ("An example of a recurrent
trajectory for which P(n + 1) = P(n) + 1 for each n > 0 will be given
in a later paper" — the Sturmian trajectories of the 1940 sequel).
Lemma 7.2: a trajectory involving μ generating symbols with no period
less than ω has P(n) ≥ n + μ − 1 (7.5) for all n with P(n) < ω.
[[morse_hedlund_1938_symbolic_dynamics/theorem_7_4|Theorem 7.4]]
(page 830): a non-periodic trajectory involving μ generating symbols
has P(n) ≥ n + μ − 1. Lemma 7.3 (page 830): a recurrent trajectory
with no period less than ω has R(n) ≥ P(n) + n ≥ 2n + μ − 1 (7.6) for
each n with P(n) < ω (μ as in Lemma 7.2); Theorem 7.5 (page 830): a
non-periodic recurrent trajectory involving μ generating symbols has
R(n) ≥ P(n) + n ≥ 2n + μ − 1 (7.8). Theorem 7.6 (pages 830–831): a
trajectory involving μ generating symbols with a minimum period ω has
R(n) ≤ n + ω − 1 (7.9) for n = 1, 2, ⋯; its further clauses (7.10) and
(7.11), on the largest m with P(m) < ω, are not extracted.
§§ 8–14 (pages 832–864: § 8 the Morse recurrent trajectory and its
recurrency function, § 9 the derivation of recurrent trajectories, § 10
deferred recurrence, §§ 11–12 transitive rays, their ergodic functions
and category, § 13 trajectories with the separation property — the
two-symbol type-S trajectories announced without proof (page 861), with
their rotation number θ, recurrence, minimal sets and common recurrency
function R_θ(n) (pages 862–863), the material the 1940 sequel proves —
and § 14 typical open questions (pages 863–864), whose question (3),
the least k with R(n) ≥ kn for every non-periodic recurrent trajectory,
the sequel's page 2 says it solves) and the bibliography (pages
864–866) were not read beyond their section and theorem headings; the
§ 13–14 sentences named here were read on the page images.

**Hooks.** All consumers are research pages, and all consume Theorem 7.4
at μ = 2, p(n) ≥ n + 1 for an aperiodic binary word.
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/mechanism_reach_ceiling/_index|mechanism_reach_ceiling]]
uses Morse–Hedlund's p_w(K) ≥ K + 1 ≥ 2 for an aperiodic word as the
lower edge of its firing window, and its evidence scripts
`main.py` and `firing_window.py` check the inequality on a Sturmian
word and its failure on a periodic control;
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/complexity_amplification_floor/_index|complexity_amplification_floor]]
states the bridge that, by Morse–Hedlund, "complexity < n+1 at any n
forces the stream eventually periodic", the contrapositive of Theorem 7.4 in
its one-sided, eventually-periodic form;
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/collision_firing_boundary/_index|collision_firing_boundary]]
names "Morse–Hedlund/rotation-word complexity" as classical contact.
The sequel's Theorems 3.5–3.7 invoke § 7 for cell-chains, Lemma 7.2's
bound below the period for the periodic series of Theorem 3.5 and
Theorem 7.4's bound for non-periodic ones
([[morse_hedlund_1940_sturmian_trajectories/theorem_3_7|Theorem 3.7 there]]),
and Greenfeld–Moreira–Zelmanov cite it as their [20] for a complexity
function being either bounded or at least n + 1, as recorded on
[[greenfeld_moreira_zelmanov_2024/_index|their card]]. The
textbook form for one-sided words is Theorem 1.3.13 of Lothaire's
chapter 1, cited, unread, on [[lothaire_2002_algebraic_combinatorics_words/_index|the Lothaire card]].

**Read status: claims checked.** The definitions of § 2 (page 817), the
recurrency function, Theorems 7.1–7.3, Lemma 7.1 and the Corollary
(pages 827–829), Lemma 7.2 and Theorems 7.4–7.6 with Lemma 7.3 (pages
829–831) were read clause by clause on the page images; page 815 was
read on the image and pages 816 and 825 (the introduction's summary and
the permutation number) on the text layer only. No proof is verified.

## Extracted result

- [[morse_hedlund_1938_symbolic_dynamics/theorem_7_4|Theorem 7.4: non-periodic trajectories have P(n) ≥ n + μ − 1]].
