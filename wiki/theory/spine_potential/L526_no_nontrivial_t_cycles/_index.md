---
name: theory/spine_potential/L526_no_nontrivial_t_cycles
desc: |
  L526 (G0 kill, no nontrivial T-cycles): the only T-cycle in
  Z_{>=1} is {1, 2} -- every positive T-periodic point is 1 or 2.
  One of the three fronts of the L315 decomposition. Open; map: T.
tags: []
sources: []
id: L526
statement: |
  Every positive T-periodic point is trivial: for every n >= 1, if
  T^p(n) = n for some p >= 1, then n = 1 or n = 2 -- the only
  T-cycle in Z_{>=1} is {1, 2}. [map: T]
status: open
lean: Collatz.L526.statement
depends_on: []
created: 2026-07-23T20:35:00Z
updated: 2026-09-05T01:00:21Z
---

# theory/spine_potential/L526_no_nontrivial_t_cycles

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/_index|evidence/]]: Shared evidence for the no-nontrivial-cycle claim and its related
reductions: carry-spectrum calculations, exact witnesses, and independent
verification dossiers consumed by linked theory claims.

***

**Significance.** The G0 front of the program: the charter conjecture
fails if a positive orbit enters a cycle other than the trivial one, and
this claim says no such cycle exists. Through
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] it is one of
the three conjuncts jointly equivalent to the conjecture. The T-side
formulation is the standard one (the trivial T-cycle is `1 → 2 → 1`);
cycle statements do NOT transfer across maps step-for-step -- only
reaching-1 transfers (see
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]]) -- but a
T-cycle and its C-image determine each other, so the T-form is the
sanctioned representative. The problem itself is tracked at
[[problems/collatz/no_nontrivial_cycles/_index|the no-nontrivial-cycles
problem page, with the literature's exclusion ladder as its claims to come]].

**Non-vacuity.** The statement's `{1, 2}` is genuinely a cycle: the
sanity theorem `Collatz.L526.collatzT_trivial_cycle`
(kernel-checked next to the statement shell) exhibits `T^[2] 1 = 1` and
`T^[2] 2 = 2`, so the claim excludes exactly the nontrivial cycles and
nothing else.

**Standing.** Open. The Lean statement shell is the declaration named in
the `lean:` field; it passes the axiom audit, and no tier rides a
statement shell. The mathematics of this front lives in the
[[theory/g0_cycles/_index|g0_cycles area chapter]] -- the cycle-exclusion
corpus this shell names as its target.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the decomposition's cycle front (G0): a kill
shell open by design, whose mathematics lives in the cycle-exclusion
corpus it names]].

## Roadmap

- [x] Statement shell kernel-held: `Collatz.L526.statement` passes the
  axiom audit, with non-vacuity kernel-checked
  (`Collatz.L526.collatzT_trivial_cycle`); no tier rides a statement
  shell.
- [x] Wired as the G0 conjunct of the
  [[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] equivalence; the
  front's mathematics lives in the [[theory/g0_cycles/_index|g0_cycles]] chapter.
  Walled:
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/recorded_ideation_kills_corner/_index|recorded_ideation_kills_corner]].
- [ ]
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|corner_window]]
  (rank 1): the corner cell at m = 92 -- where the cycle equation and the
  Hercher ladder pin the band frontier's cycles -- is excluded either by its
  one-bit-slack integrality residue or by raising the verification floor,
  both finite certified computations; beyond the cell lie the band-scale gaps
  above m = 92.
- [ ]
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/new_arithmetic/_index|new_arithmetic]]
  (rank 2): a uniform-in-m instrument consuming Delta = 2^A - 3^K > 0 past the
  proved barrier theorems, which show that whole method families can never
  exclude a nontrivial cycle.
- [ ]
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/wild_primes/_index|wild_primes]]
  (rank 3, no handle): the p >= 5 isometry wall -- the word map is a p-adic
  isometry at those primes and no instrument in the corpus reads it --
  recorded so silence is not mistaken for coverage.
- [ ] Dormant:
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_cycles/_index|unexplored_leads_cycles]]
  -- cycle-side mechanisms recorded with their wall answer and a stated first
  test, none yet pushed past that test.

**Next:**

1. Work the corner window in order: exclude the one-bit-slack integrality
   residue, then raise the verification floor, then close the band-scale gaps
   above m = 92; each step removes the corner cell, or the band it names,
   from the candidate set.
2. Open the next stratum of new arithmetic: the two-defect corner/straddle
   four-term S-unit word family above the closed area-1 shell, whose
   exclusion would be a further uniform-in-m result on a primitive word
   family after
   [[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717's one-defect
   circuit-word exclusion]] (author-recorded, tier 0).
3. Run one dormant lead's stated first test; a mechanism that survives its
   wall answer becomes a route.

## Research

Approaches and exploratory work concerning L526 are collected in
[[research/spine_potential/no_nontrivial_t_cycles_l526/_index|its research collection]].
