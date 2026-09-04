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
updated: 2026-09-04T06:53:36Z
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

Read status: claims checked — Theorem 21 read at proof level against both the arXiv v3 and the JIS version of record (its printed proof found broken at the window-minima step and repaired as Theorem 21' on L183, whose evidence re-runs the seven printed calibration rounds exactly), its inventory [H] Lemma 8, Lemma 20, Remark 7, Theorem 14, Theorem 16 and Lemma 22 each re-read at proof level there (Lemma 22 re-implemented in L183's evidence), and Definition 4, Corollary 19, Theorem 23, Corollary 24 Table 1, Corollary 29 and Remark 31 read against both texts on L4's proof page with the load-bearing constants cross-checked by two independent extractions; the computational corollaries (19, 24, 29) are consumed as printed statements with their C++ proofs unverified (the Corollary 29 program is recorded defective as a certifier), so the card stops short of proof verified.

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

Read status: unread — no consumer: the paper is held as the prior-art boundary against which L375's novelty deltas are drawn and as the second leg of L411's owed literature pass; its high-cycle exclusion sits on no proof path, and neither page records a read of that statement against the text. The one statement of the paper the corpus has looked at is Lemma 3.3 (the intermediate linear-form floor), which L428's dlog_linear_forms_trichotomy route read closely enough to decline — context-conditioned by the surrounding cycle argument, one-sided, its printed chain closing only with the unrounded constant — and consumes nothing from; the owed pass is prospective until it runs.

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

Read status: unread — the only statement of the paper the corpus takes is the counting-function recursion phi(u0) = phi(u), phi(u1) = 3 phi(u) + 2^{l(u)} (with Phi_R(u) = -phi(u)/3^{h(u)}), used as a definitional convention in L528's gap_b_parity_bit_event evidence (lopez_stoll_barrier.py) and attributed to the paper there without a read against its text — the fixtures that program replays are López–Stoll's printed values, not this paper's. Nothing else is consumed: the paper is held for the Lemma-9 leg of L411's owed literature pass, which has not run; L46 records the Eliahou-style neighborhood as consistency-only with no source on the proof path; and L526's corner-window door, L528's Lopez–Stoll route and L580's lineage lead name it as adjacent prior art or a catalog witness. No page records a read of any of its statements against the text.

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

Read status: unread — the consumed statement is the verified floor (every starting value below 2^68 converges), taken by L4, L46, L9, L83 and the W92* chain L227–L230 as a named conditional hypothesis, cited and not re-run; no page records reading that statement against the held text (the cards and consumers restate the headline), and the floor the chain actually prices, X0 = 2^71 − 1, is read on L4's proof page from Barina 2025 (Section 6), a distinct paper the shelf does not hold.
