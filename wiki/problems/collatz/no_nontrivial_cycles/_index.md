---
name: problems/collatz/no_nontrivial_cycles
title: "No nontrivial cycle of the 3x+1 map"
desc: |
  The only cycle of the shortcut map T on the positive integers is {1, 2}.
  Open; the exclusion ladder (Steiner, Simons, Simons–de Weger, Hercher) is
  the literature, L526 the project's kill shell; the negative cycles a clause.
tags:
- collatz
- collatz_cycles
status: open
claim: none
created: 2026-10-07T04:31:28Z
updated: 2026-10-19T01:45:17Z
---

# No nontrivial cycle of the 3x+1 map

[[problems/collatz/_index|..]]

[[problems/collatz/no_nontrivial_cycles/claims/_index|claims/]]: The 3 claim pages of the no-nontrivial-cycles problem, one per claimant's
result from outside the project: the exclusion ladder of Simons, Simons and
de Weger, and Hercher, every one a partial claim on an open problem.

***

**Statement.** For the shortcut map T(n) = n/2 for even n and (3n + 1)/2 for
odd n, the only periodic points among the positive integers are 1 and 2: if
T^p(n) = n for some p ≥ 1 and n ≥ 1, then n ∈ {1, 2}. Equivalently, the only
cycle of C(n) = n/2, 3n + 1 on the positive integers is 1 → 4 → 2 → 1. A
folded clause, the negative-integers cycle conjecture: on the negative
integers the same map has the three known cycles through −1, −5 and −17, and
the question is whether these are all.

**Standing.** Open: `status: open`, `claim: none`, derived from three
accepted partial claims and no full claim. The claim pages record the
exclusion ladder by the number m of local minima, the descent blocks of a
cycle: [[problems/collatz/no_nontrivial_cycles/claims/2004_12_08_simons|Simons
2005 excludes every nontrivial 2-cycle]],
[[problems/collatz/no_nontrivial_cycles/claims/2005_01_01_simons_de_weger|no
nontrivial m-cycle with m ≤ 68 exists by Simons and de Weger 2005 as the
refereed edition is reported, m ≤ 75 in the 2010 revision read, which also
bounds K, L and the least element beyond]] and
[[problems/collatz/no_nontrivial_cycles/claims/2022_01_02_hercher|Hercher
2023 excludes every m-cycle with m ≤ 91, the highest rung the corpus
holds]]. Without a page: Steiner 1977, the ladder's first rung, is not held;
Eliahou 1993's cycle-length lower bound is carded, its Theorem 1.1 (page 46)
giving every nontrivial cycle whose least element exceeds 2^40 at least
17,087,915 elements, and the held Eliahou–Verger-Gaugry 2025 note is a
base-3/2 reformulation, not a cycle result; Lagarias 1990's rational cycles
place the problem among the 3x + d maps and settle nothing about the 3x + 1
cycles themselves, nor do two 2026 Zenodo works on other maps of the family,
read only at their abstracts, Shimizu's computation that
for each prime q from 5 to 97 every start below 2^48 reaches a known
cycle of the 3x + q map, and Smarandache and Leyva Vázquez's corrected
cycle table for the 3n ± p maps with a Lean formalization of their
elementary structure; Cerdá Bennassar's 2026 Zenodo note, unrefereed and
read only at its abstract, claims that every nontrivial cycle of the
odd-only map has at least four maximal runs of steps with a single
halving, a count other than the ladder's local minima; the
negative-integer clause has no held source claiming a result on it; L526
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

## Sources

[[../library/simons_2005_no_two_cycles/_index|Simons 2005]],
[[../library/simons_de_weger_2010_mcycles_bounds/_index|Simons–de Weger
2010]] and
[[../library/eliahou_1993_lower_bounds_cycle_lengths/_index|Eliahou 1993]] are
carded;
[[../library/hercher_2023_no_mcycles_91/_index|Hercher 2023]] and
[[../library/lagarias_1990_rational_cycles/_index|Lagarias 1990]] are held;
[[../library/collatz_cycles|the cycles shelf]] lists the rest of the cycle
literature carded in the corpus, and
[[../library/eliahou_verger_gaugry_2025_cras/_index|Eliahou–Verger-Gaugry
2025]] reformulates the problem in base 3/2.
