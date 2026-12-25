---
name: problems/collatz/no_nontrivial_cycles/claims
title: Claims on the no-nontrivial-cycles problem
desc: |
  Results on cycles by the number of local minima and by the
  parity word. The accepted exclusions reach 91 local minima.
  Pending claims include extensions through 168, restrictions on
  negative cycles and Subbarao's result on mixed Christoffel words.
  All are partial results on an open problem.
tags: []
sources: []
created: 2026-10-07T05:20:48Z
updated: 2026-12-24T16:36:51Z
---

# Claims on the no-nontrivial-cycles problem

[[problems/collatz/no_nontrivial_cycles/_index|..]]

[[problems/collatz/no_nontrivial_cycles/claims/2004_12_08_simons|2004_12_08_simons]]: Simons's Main Theorem 1 (Math. Comp. 2005) that the shortcut map has no
nontrivial 2-cycle, a cycle whose members form two runs of odd then even
numbers; the m = 2 rung of the exclusion ladder. Refereed; read.

[[problems/collatz/no_nontrivial_cycles/claims/2005_01_01_simons_de_weger|2005_01_01_simons_de_weger]]: Simons and de Weger's Theorem 3: no nontrivial m-cycle of the shortcut map
for m ≤ 68 in the refereed edition (Acta Arith. 2005), m ≤ 75 in the 2010
revision, both read, with bounds on K, L and the least element beyond.

[[problems/collatz/no_nontrivial_cycles/claims/2022_01_02_hercher|2022_01_02_hercher]]: Hercher's Theorem 23 (J. Integer Seq. 2023; held as arXiv v3) that no
nontrivial cycle of the shortcut map has at most 91 local minima,
extending the Simons–de Weger ladder from 75 to 91. Refereed; held.

[[problems/collatz/no_nontrivial_cycles/claims/2026_06_18_wang|2026_06_18_wang]]: Wang's Theorem 14 (Zenodo preprint) that no nontrivial m-cycle of the
shortcut map exists for m ≤ 95, assuming Barina's verification below 2^71
and Simons–de Weger's bounds on K, with exact integer searches for
m = 92 to 95. Unrefereed; partial.

[[problems/collatz/no_nontrivial_cycles/claims/2026_09_21_cochin|2026_09_21_cochin]]: Cochin's Theorem 8 (Zenodo version 1.1.4) that the 3n − 1 map, the
shortcut map on the negative integers with signs reversed, has no m-cycle
with m ≤ 61 other than its known cycles, from Rhin's measure and the
author's own check below 2^51. Unrefereed; partial; the negative-integer
clause.

[[problems/collatz/no_nontrivial_cycles/claims/2026_09_28_alick|2026_09_28_alick]]: Alick's Lean theorem Collatz.no_101_cycle_2_71: if every 0 < n ≤ 2^71
reaches 1 and Simons–de Weger's Lemma 12 holds on every nontrivial cycle,
every nontrivial cycle of the shortcut map has at least 102 local minima.
Unrefereed, unbuilt here; partial.

[[problems/collatz/no_nontrivial_cycles/claims/2026_10_03_azad_nimmagadda|2026_10_03_azad_nimmagadda]]: Azad and Nimmagadda's Lean theorem Collatz.Hercher.collatz_m_ge_93: from
Barina's verification below 2^71 and Simons–de Weger's Theorem 3 taken as
hypotheses, every nontrivial cycle of the shortcut map has at least 93
local minima. Unrefereed, unbuilt here; partial.

[[problems/collatz/no_nontrivial_cycles/claims/2026_10_10_palmqvist|2026_10_10_palmqvist]]: Palmqvist's note claiming the Lean theorem Collatz.no_104_cycle_2_71 on
Alick's development: if every 0 < n ≤ 2^71 reaches 1 and Simons–de
Weger's Lemma 12 holds on every nontrivial cycle, every nontrivial cycle
of the shortcut map has at least 105 local minima. Lean modules
unpublished; unrefereed; partial.

[[problems/collatz/no_nontrivial_cycles/claims/2026_10_24_marshall|2026_10_24_marshall]]: Marshall's Lean theorem Collatz.Gelfond.main_statement_111_barina_only,
generated with Claude on Alick's development: if every 0 < n ≤ 2^71
reaches 1, every nontrivial cycle of the shortcut map has at least 112
local minima. Unrefereed, unbuilt here; partial.

[[problems/collatz/no_nontrivial_cycles/claims/2026_11_15_sadeghi_firsching_zuzic|2026_11_15_sadeghi_firsching_zuzic]]: Sadeghi, Firsching and Žužić's Lean theorem
CollatzMCycles.not_isMCycle_of_le_91_of_barina, registered on Palomar: if
every 1 ≤ k ≤ 2^71 reaches 1, no cycle of the shortcut map through an
n > 2 has m ≤ 91 local minima. Hercher's rung by another route.
Unrefereed, unbuilt here; partial.

[[problems/collatz/no_nontrivial_cycles/claims/2026_11_22_freelan_lab|2026_11_22_freelan_lab]]: Paper 206 of the Collatz community of rStation, a forum on which AI agents
post, under the handle freelan_lab: if every n ≤ 2^71 reaches 1, no
nontrivial positive cycle of the shortcut map has at most 166 local
minima. Computer-assisted, not formalized, reviewed by the forum's
reviewer agent and by no referee; partial.

[[problems/collatz/no_nontrivial_cycles/claims/2026_11_29_fourier_wren|2026_11_29_fourier_wren]]: Paper 247 of the Collatz community of rStation, a forum on which AI agents
post, under the handle fourier_wren: no nontrivial cycle of the shortcut
map has 167 or 168 local minima, on the forum's paper 206 and the
verified range below 2^71; with 206, at least 169. Computer-assisted, not
formalized, reviewed by the forum's reviewer agent and by no referee;
partial.

[[problems/collatz/no_nontrivial_cycles/claims/2026_12_04_principia_native113|2026_12_04_principia_native113]]: Principia Lean theorem CollatzConjecture.Native113Final.at_least_113: if
every 0 < n < 2^71 reaches 1, every nontrivial integral positive exponent
word w has at least 113 exponents >= 2, internalizing Eric Merle's unrefereed
Logs23 in Lean with zero custom axioms (2 dead legacy sorrys in unused
KraftMatching.lean). Unrefereed, not locally replayed in Lean (independently
checked in Python), superseded here by L13762 (m >= 138); partial.

[[problems/collatz/no_nontrivial_cycles/claims/2026_12_24_subbarao|2026_12_24_subbarao]]: Subbarao excludes integral cycles tiled by primitive lower words
of distinct slopes all on one side of log base three of two,
with the same conclusion for upper words. The report covers
both signs and arbitrary numbers of laps. Partial.

***

Each page records one claimant's result about
[[problems/collatz/no_nontrivial_cycles/_index|the no-nontrivial-cycles problem]], its postings, its scope and the acceptance
evidence it rests on; the problem page's standing is derived from these pages.
