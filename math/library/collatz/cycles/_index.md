---
name: library/collatz/cycles
desc: |
  Cycle exclusion for the 3x+1 problem: Hercher's m-cycle exclusion
  for m <= 91 (the current frontier), Knight's high-cycles
  exclusion, the Halbeisen-Hungerbuhler optimal bounds for the
  length of rational Collatz cycles, and Barina's computational
  convergence verification. The map-convention caution of library/collatz applies
  with force -- every cycle bound travels with its map (C, T, or
  Syr).
tags: []
sources: []
created: 2026-07-25T02:24:57Z
updated: 2026-07-25T02:36:45Z
---

# library/collatz/cycles

[[library/collatz/_index|..]]

[[library/collatz/cycles/barina_2020_convergence_verification.pdf|barina_2020_convergence_verification.pdf]]:
Barina (2020): the record computational convergence verification -- the printed
source behind the corpus's verified-floor input.

[[library/collatz/cycles/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds.pdf|halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds.pdf]]:
Halbeisen-Hungerbuhler (1997): optimal estimates for the length of a rational
Collatz cycle in terms of its minimum.

[[library/collatz/cycles/hercher_2023_no_mcycles_91.pdf|hercher_2023_no_mcycles_91.pdf]]:
Hercher (2023): there are no Collatz m-cycles with m <= 91 -- the current
frontier of the Diophantine exclusion ladder.

[[library/collatz/cycles/knight_2026_high_cycles.pdf|knight_2026_high_cycles.pdf]]:
Knight (2026): exclusion of Collatz high cycles.

***

## Card catalog

### hercher_2023_no_mcycles_91.pdf

Christian Hercher, *There are no Collatz m-cycles with m <= 91*,
arXiv:2201.00406v3 (2023; published J. Integer Seq. 26 (2023),
Article 23.3.5; 22 pp.). Works with the shortcut map T -- the map
convention is pinned from this primary text. Extends the
Simons-de Weger ladder from m <= 75 to m <= 91: sharpened
continued-fraction and linear-form estimates for the cycle equation's
2^K - 3^L quantities plus large-scale computation exclude every
m-cycle with at most 91 local minima. The most-consumed source of the
g0 area -- [[g0_cycles/L183_hercher_thm21_repair/_index|L183's
in-tree Theorem 21 repair]],
[[g0_cycles/L119_hercher_ladder_stall/_index|L119's stall
certificate]],
[[g0_cycles/L136_q7_ladder_anatomy/_index|L136's ladder anatomy]],
the Corollary-5/Lemma-22 chain from
[[g0_cycles/L227_w92_cor5_population/_index|L227's candidate
population]] through
[[g0_cycles/L230_w92_closing_price/_index|L230's exact closing
price]], and
[[g0_cycles/L4_conditional_cycle_length_floor/_index|L4's hardened
Corollary-29 rerun]], which needs the exact printed form. On the wall
it feeds the corner enclosure 2^26 < Lambda(q') x_max(92) < 2^27 in
[[wall/adelic/L221_deep_agreement_rigidity/_index|L221's
deep-agreement pin]] and the wild-places pricing; on the spine it
feeds [[spine_potential/L526_no_nontrivial_t_cycles/_index|L526's
corner-window door on band-scale gaps above m = 92]].

### knight_2026_high_cycles.pdf

Kevin Knight, *Collatz High Cycles Do Not Exist*, HAL hal-04261183
(preprint dated September 2023; published Discrete Math. 349(3),
2026; 10 pp. with HAL cover). Works with the shortcut map T. Among
the smallest members of all cycles sharing a given number of odd
terms, the *circuit* is the smallest and the *high cycle* the
largest; circuits of positive integers were already excluded (except
1-2-1), and this paper excludes high cycles. The named prior art
against which the corpus's novelty deltas are recorded on
[[g0_cycles/L375_c1_kernel/_index|L375's Christoffel-kernel card]],
and the second leg of the owed literature pass that
[[g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|L411's
roadmap declares binding]].

### halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds.pdf

Lorenz Halbeisen and Norbert Hungerbuhler, *Optimal bounds for the
length of rational Collatz cycles*, Acta Arith. 78 (1997) 227-239
(author copy, people.math.ethz.ch/~halorenz/publications; 13 pp.).
Studies Collatz cycles over the rationals with odd denominator,
proving optimal estimates for the length of a positive cycle in terms
of its minimum via a sharpened counting-function argument; derives an
improved version of Eliahou's criterion and a lower bound of
102 225 496 on the length of any nontrivial integer cycle from the
then-verified range. Held because
[[g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|L411's
roadmap names the owed Lemma-9 literature pass]] as binding before
any mint-grade consumption of Theorem TP.

### barina_2020_convergence_verification.pdf

David Barina, *Convergence verification of the Collatz problem*,
J. Supercomput. 77 (2021) 2681-2688 (author postprint from the Brno
University of Technology FIT publication repository; 8 pp.; online
2020). Presents the verification algorithm — small O(N) lookup tables
in place of O(2^N) precomputed tables — behind the record
computational check that every starting value below 2^68 converges
(the distributed project it reports has since pushed the checked
floor onward). The printed source for the verified-floor conditional
input X0 = 2^71 - 1 consumed by the entire W92* chain from
[[g0_cycles/L227_w92_cor5_population/_index|L227's candidate
population]] through
[[g0_cycles/L230_w92_closing_price/_index|L230's closing price]], by
[[g0_cycles/L4_conditional_cycle_length_floor/_index|L4's
conditional length floor]], and by
[[g0_cycles/L46_records_are_rungs/_index|L46's rung-certified
thresholds]].
