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
updated: 2026-10-07T02:27:27Z
---

# No nontrivial cycle of the 3x+1 map

[[problems/collatz/_index|..]]

***

**Statement.** For the shortcut map T(n) = n/2 for even n and (3n + 1)/2 for
odd n, the only periodic points among the positive integers are 1 and 2: if
T^p(n) = n for some p ≥ 1 and n ≥ 1, then n ∈ {1, 2}. Equivalently, the only
cycle of C(n) = n/2, 3n + 1 on the positive integers is 1 → 4 → 2 → 1. A
folded clause, the negative-integers cycle conjecture: on the negative
integers the same map has the three known cycles through −1, −5 and −17, and
the question is whether these are all.

**Standing.** Open. No claim page is recorded, so the frontmatter carries
the provisional values `status: open`, `claim: none`. Claim pages for the literature would record the exclusion ladder, each a `partial` claim: Steiner 1977 (no
nontrivial cycle with one descent block, not held), Simons 2005 (no two-block
cycle), Simons–de Weger 2010 (bounds for m-cycles) and Hercher 2023 (no
m-cycle with m ≤ 91), together with lower bounds on the length of a
hypothetical cycle derived from the exhaustive verification limit; the
rational cycles of Lagarias 1990 place the problem among the 3x + d maps. A
nontrivial cycle would refute the conjecture, so this problem is the first of
the two weak forms the project's reduction separates.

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
2010]], [[../library/hercher_2023_no_mcycles_91/_index|Hercher 2023]] and
[[../library/lagarias_1990_rational_cycles/_index|Lagarias 1990]] are held;
[[../library/collatz_cycles|the cycles shelf]] lists the rest of the cycle
literature the corpus holds, and
[[../library/eliahou_verger_gaugry_2025_cras/_index|Eliahou–Verger-Gaugry
2025]] reformulates the problem in base 3/2.
