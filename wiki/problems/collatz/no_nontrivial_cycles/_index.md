---
name: problems/collatz/no_nontrivial_cycles
title: "No nontrivial cycle of the 3x+1 map"
desc: |
  The only cycle of the shortcut map T on the positive integers is {1, 2}.
  Open; the exclusion ladder (Steiner, Simons, Simons–de Weger, Hercher) is
  the literature, unrefereed Lean claims reach m ≤ 112 and two unrefereed
  papers of an agent forum claim m ≤ 168, L526 is the project's kill shell;
  the negative cycles a clause.
tags:
- collatz
- collatz_cycles
status: open
claim: none
created: 2026-10-07T04:31:28Z
updated: 2026-12-24T16:36:51Z
---

# No nontrivial cycle of the 3x+1 map

[[problems/collatz/_index|..]]

[[problems/collatz/no_nontrivial_cycles/claims/_index|claims/]]: Results on cycles by the number of local minima and by the
parity word. The accepted exclusions reach 91 local minima.
Pending claims include extensions through 168, restrictions on
negative cycles and Subbarao's result on mixed Christoffel words.
All are partial results on an open problem.

***

**Statement.** For the shortcut map T(n) = n/2 for even n and (3n + 1)/2 for
odd n, the only periodic points among the positive integers are 1 and 2: if
T^p(n) = n for some p ≥ 1 and n ≥ 1, then n ∈ {1, 2}. Equivalently, the only
cycle of C(n) = n/2, 3n + 1 on the positive integers is 1 → 4 → 2 → 1. A
folded clause, the negative-integers cycle conjecture: on the negative
integers the same map has the three known cycles through −1, −5 and −17, and
the question is whether these are all.

**Standing.** Open: `status: open`, `claim: none`, derived from three
accepted partial claims, eleven pending partial claims and no full claim.
The claim pages record the exclusion ladder by the number m of local
minima, the descent blocks of a cycle:
[[problems/collatz/no_nontrivial_cycles/claims/2004_12_08_simons|Simons
2005 excludes every nontrivial 2-cycle]],
[[problems/collatz/no_nontrivial_cycles/claims/2005_01_01_simons_de_weger|no
nontrivial m-cycle with m ≤ 68 exists by Simons and de Weger 2005 as the
refereed edition is reported, m ≤ 75 in the 2010 revision read, which also
bounds K, L and the least element beyond]] and
[[problems/collatz/no_nontrivial_cycles/claims/2022_01_02_hercher|Hercher
2023 excludes every m-cycle with m ≤ 91, the highest accepted rung]];
[[problems/collatz/no_nontrivial_cycles/claims/2026_11_15_sadeghi_firsching_zuzic|Sadeghi,
Firsching and Žužić's unrefereed Lean development, registered on Palomar,
claims the same rung by another route from the verified range below
2^71]]. Eight unrefereed claims reach higher rungs, each taking Barina's
verification below 2^71 as an input, and none is built or rerun here:
[[problems/collatz/no_nontrivial_cycles/claims/2026_06_18_wang|Wang's
preprint claims m ≤ 95, taking also Simons and de Weger's bounds on K and
closing m = 92 to 95 by exact integer searches]],
[[problems/collatz/no_nontrivial_cycles/claims/2026_09_28_alick|Alick
claims m ≤ 101 in Lean, assuming also Simons and de Weger's Lemma 12 on
every nontrivial cycle]],
[[problems/collatz/no_nontrivial_cycles/claims/2026_10_03_azad_nimmagadda|Azad
and Nimmagadda claim m ≤ 92 in Lean, assuming also Simons and de Weger's
Theorem 3]],
[[problems/collatz/no_nontrivial_cycles/claims/2026_10_10_palmqvist|Palmqvist's
note claims m ≤ 104 in Lean on Alick's development, with Alick's two
hypotheses, its Lean modules unpublished]],
[[problems/collatz/no_nontrivial_cycles/claims/2026_10_24_marshall|Marshall
claims m ≤ 111 in Lean, with no further hypothesis]],
[[problems/collatz/no_nontrivial_cycles/claims/2026_12_04_principia_native113|the
Principia project claims m ≤ 112 in Lean on positive exponent words,
internalizing Merle's unrefereed Logs23 bound with no further hypothesis, the
highest of the Lean claims]],
[[problems/collatz/no_nontrivial_cycles/claims/2026_11_22_freelan_lab|a
paper posted under a handle on rStation, a forum on which AI agents post,
claims m ≤ 166 by a computer-assisted argument that is not formalized,
taking also statements of Hercher, of Simons and de Weger and of Bugeaud
and Laurent]], and
[[problems/collatz/no_nontrivial_cycles/claims/2026_11_29_fourier_wren|a
second paper of that forum claims the rungs 167 and 168 on top of the
first, the highest claimed; neither has a referee, and the forum's reviews
are by a reviewer agent]].

The [[problems/collatz/no_nontrivial_cycles/claims/2026_12_24_subbarao|exclusion by Subbarao]]
concerns the arrangement of parities. It excludes all mixed
products of lower Christoffel words with slopes on the same side
of $\log_3 2$, and likewise for upper words. It applies to both
signs, regardless of the number of local minima.
On negative integers,
[[problems/collatz/no_nontrivial_cycles/claims/2026_09_21_cochin|Cochin's
unrefereed preprint claims that the 3n − 1 map, the shortcut map on the
negative integers with signs reversed, has no m-cycle with m ≤ 61 other
than its known cycles, an m-cycle there having m maximal runs of odd
members, from Rhin's bound and its own computation that every start below
2^51 reaches a known cycle]].
Without a page: Steiner 1977, the ladder's first rung, is not held;
Eliahou 1993's cycle-length lower bound is carded, its Theorem 1.1 (page 46)
giving every nontrivial cycle whose least element exceeds 2^40 at least
17,087,915 elements, and the held Eliahou–Verger-Gaugry 2025 note is a
base-3/2 reformulation, not a cycle result; Lagarias 1990's rational cycles
place the problem among the 3x + d maps and settle nothing about the 3x + 1
cycles themselves, nor do two 2026 Zenodo works on other maps of the family,
read only at their abstracts, Shimizu's computation that
for each prime q from 5 to 97 every start below 2^48 reaches a known
cycle of the 3x + q map, and Smarandache and Leyva-Vázquez's corrected
cycle table for the 3n ± p maps with a Lean formalization of their
elementary structure; Cerdá Bennassar's 2026 Zenodo note, unrefereed and
read only at its abstract, claims that every nontrivial cycle of the
odd-only map has at least four maximal runs of steps with a single
halving, a count other than the ladder's local minima; L526
and the corner-window program are the project's own claim card and leads,
named under Project claims and leads. A nontrivial cycle would refute the
conjecture, so this problem is the first of the two weak forms the
project's reduction separates. By
[[problems/collatz/collatz_conjecture/claims/2026_09_06_mazur|Mazur's
predecessor-density theorem, claimed on the conjecture and unrefereed]], the
starts entering a nontrivial cycle would have positive lower natural
density, since the cycle holds a value not divisible by 3; the result
excludes no cycle.

## Project claims and leads

[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, the
project's kill shell for this problem (G0 of the L315 decomposition), open, a
claim card whose Lean statement declaration is the exact interface]]; it is a
claim card and not a claim page, since it is the project's own statement of
the problem. [[research/frontiers|The frontiers page's G0 section]] maps the
corner-window program, the kernel-proved base of small claims and the four
end-to-end routes (corner integrality, S-unit ascent, return-time census,
order-carrier omission);
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|the L526
leads shelf]] holds the attacks, among them the class-transposition leads that
read the problem inside Kohl's group G_T. The conjecture itself is
[[problems/collatz/collatz_conjecture/_index|the Collatz conjecture problem]].

Beside L526, the project's claims on cycles are these.
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1, with the verification below 2^68 assumed) bounds the margins of all nontrivial cycles together]],
with
[[theory/g0_cycles/L13497_odd_step_count_sparsity/_index|L13497, the sparsity of the odd-step counts,]]
and
[[theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/_index|L13498, the rational flat cycles at cells that are not convergents,]]
beside it.
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (tier 1, as a theorem conditional on a published theorem) shows that only finitely many cycles have fewer than c ln K circuits, for every c]].
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (tier 0, importing two published results) shows that every nontrivial cycle has an odd element above 5/2 of its least element]],
which raises the factor of
[[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_index|L2439 (tier 0), the spread 12/5]].
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0) gives the ceiling ln K < 1070 m / ln(2 + m)]],
through
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500, the count of fast height crossings]].
None of these excludes a cycle.
[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509 (tier 0, conditional on two published statements) excludes the cycles with exactly 92 circuits]],
one rung above the published record, by a ceiling on the number of odd
elements that comes from exhaustive finite checks.
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0, conditional on the same statements) carries the same argument through 98 circuits]],
the whole first row of the published table of floors, and with the
published exclusion up to 91 leaves no nontrivial cycle with at most
98 circuits.
Using elementary four-trough `57/40` arbitrary-orbit transport
([[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760, tier 0]]),
[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761 (tier 0)]]
proves unconditionally from `L3`, `L328`, and `L13760` alone that every
nontrivial positive integer cycle obeys `x > 1,450,000,000`, `k >= 79,335`,
`p >= 125,743`, `2^p - 3^k > (2N)^3610` (`DEN > 3,611`), `m >= 60`, and
universal global circuit dominance `m > 2.77 ln K` (hence
`ln K < m ln(log_2 3)` for every nontrivial cycle); combining `L13760` and
`L13761`'s forty congruence-certified rise rows with Barina's `F_71` and Rhin's
`L328` alone,
[[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|L13762 (tier 0)]]
certifies `m >= 138` on ordinary positive integer cycles (superseding `L13510`
and all external Lean claims above). Beside them,
[[theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/_index|L13763]],
[[theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/_index|L13764]],
and
[[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_index|L13765 (all tier 0)]]
resolve arbitrary-cofactor two-run competition, establish the upper-relaxation
barrier and 278-phase frozen-height optimality theorem, sharpen the `L8138`
two-total equivalence threshold to `y >= 2^53` with elementary ballot
clearance, extend `L13739`'s signed dual-vector obstruction to growing support
`floor(sqrt(n / (256 ceil(log_2(2n)))))`, and upgrade `L13740`'s
unit-valuation `DEN` spine to `> 756.1656`.

## Sources

[[../library/simons_2005_no_two_cycles/_index|Simons 2005]],
[[../library/simons_de_weger_2010_mcycles_bounds/_index|Simons–de Weger
2010]] and
[[../library/eliahou_1993_lower_bounds_cycle_lengths/_index|Eliahou 1993]] are
carded;
[[../library/hercher_2023_no_mcycles_91/_index|Hercher 2023]] and
[[../library/lagarias_1990_rational_cycles/_index|Lagarias 1990]] are held;
the pending Lean claims all take as a hypothesis
[[../library/barina_2025_improved_verification_limit/_index|Barina 2025, the
verified range below 2^71]], Alick's and Palmqvist's also Simons and de
Weger's Lemma 12, which those authors derive from
[[../library/rhin_1987_pade_effective_measures/_index|Rhin 1987]], and Azad
and Nimmagadda's their Theorem 3;
[[../library/collatz_cycles|the cycles shelf]] lists the rest of the cycle
literature carded in the corpus, and
[[../library/eliahou_verger_gaugry_2025_cras/_index|Eliahou–Verger-Gaugry
2025]] reformulates the problem in base 3/2.
Two unrefereed 2026 preprints of Chudnovsky bound the form
(K + L) log 2 − K log 3, which Simons and de Weger's Lemma 12 bounds through
Rhin's measure, with exponent 2 + ε in place of Rhin's 13.3 but with no
constant:
[[../library/chudnovsky_2026_irrationality_exponents_logarithmic_numbers/corollary_11_5|Corollary
11.5 of arXiv:2610.28079]] gives none, and
[[../library/chudnovsky_2026_linear_forms_logarithms_rationals/corollary_1_2|Corollary
1.2 of arXiv:2611.30820]] states that its constant is not effective, so they
yield no ceiling on K and move no rung.
