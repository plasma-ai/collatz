---
name: problems/collatz/no_nontrivial_cycles/claims/2026_12_04_principia_native113
title: Principia project, no positive cycle word with at most 112 heavy runs
desc: |
  Principia Lean theorem CollatzConjecture.Native113Final.at_least_113: if
  every 0 < n < 2^71 reaches 1, every nontrivial integral positive exponent
  word w has at least 113 exponents >= 2, internalizing Eric Merle's unrefereed
  Logs23 in Lean with zero custom axioms (2 dead legacy sorrys in unused
  KraftMatching.lean). Unrefereed, not locally replayed in Lean (independently
  checked in Python), superseded here by L13762 (m >= 138); partial.
authors: []
status: claimed
claim: proved
scope: partial
published: 2026-12-04
submitted: null
links:
- url: https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5
  kind: formalization
  date: 2026-12-04
created: 2026-12-10T07:24:00Z
updated: 2026-12-10T07:24:00Z
---

***

**Claim.** For the ordinary Collatz step $C(n) = n/2$ (even) and $3n + 1$ (odd)
(`collatzStep`) and its reachability predicate `ReachesOne`, the Principia Lean
4.36.0 theorem `CollatzConjecture.Native113Final.at_least_113`
(`Collatz/Community/Ledger/Native113Count.lean`) states: assuming every integer
$0 < n < 2^{71}$ satisfies `ReachesOne n` (explicit parameter `verified`, not
an axiom), for every positive exponent word `w : List Nat` (`∀ a ∈ w, 0 < a`)
with positive `cycleDenominator w`, integral rational cycle root
`(cycleRoot w).den = 1`, and `cycleRoot w ≠ 1`, the count
`w.countP (fun a => decide (2 ≤ a))` of exponents at least $2$ (heavy runs,
corresponding to local minima of the shortcut map $T$) is at least $113$. The
theorem stops at the exponent-word interface `cycleRoot w` rather than wrapping
ordinary periodic orbits of `collatzStep`. Its proof combines six natural rise
rows — `(2, 76, 84)`, `(2, 85, 91)`, `(2, 220, 226)`, `(2, 354, 362)`,
`(2, 570, 577)`, and `(3, 134, 144)` — with a two-run consecutive-determinant
32-state uncapped pair-potential transport at rate $73/50 = 1.46$ (constant
restart floor $1{,}585{,}000 / 73$), a root-clock cascade $345 \to 81 \to 75$
over the four dyadic cells $71, 72, 73, 74$, and a marked-80 population
convolution. To eliminate external linear-form axioms, the development
internalizes and proves in Lean (across five bundled modules) Eric Merle's
unrefereed `Logs23` bound (Laurent-type real-analytic interpolation
determinant), requiring no Rhin, Baker, Matveev, or prime-counting axioms.

**Covers.** Rungs $1$ through $112$ of the local-minimum ladder of
[[problems/collatz/no_nontrivial_cycles/_index|the no-nontrivial-cycles problem]]
in the exponent-word formulation under Barina's verified range below $2^{71}$:
one rung above
[[problems/collatz/no_nontrivial_cycles/claims/2026_10_24_marshall|Marshall's pending Lean claim through m = 111]]
and twenty-one rungs above
[[problems/collatz/no_nontrivial_cycles/claims/2022_01_02_hercher|Hercher's accepted exclusion through m = 91]],
while remaining below the unformalized forum claims of
[[problems/collatz/no_nontrivial_cycles/claims/2026_11_22_freelan_lab|paper 206 (m ≤ 166)]]
and
[[problems/collatz/no_nontrivial_cycles/claims/2026_11_29_fourier_wren|paper 247 (m ≤ 168)]].
In this corpus, the $m \ge 113$ circuit floor is superseded by
[[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|L13762]],
which certifies $m \ge 138$ on ordinary positive integer cycles using only
Barina's $F_{71}$ and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] together with
the elementary four-circuit $57/40$ transport of
[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760]]
and the forty rise rows of
[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761]].
Left open: every $m \ge 113$, divergent trajectories, and negative integers.

**Depends on.**
[[../library/barina_2025_improved_verification_limit/section_6|Barina's published verification that every positive integer below 2^71 reaches 1]],
which is the explicit hypothesis `verified`; the Lean theorem assumes it and
does not prove it. It consumes no wiki page and introduces no other external
axiom (Eric Merle's unrefereed `Logs23` linear-form bound is proved inside the
bundled Lean source tree rather than postulated).

**Claimant.** The Principia project archive prints no human author name and
credits the final integration to an AI system operating on the platform
alongside earlier project contributors and Alick/Marshall arithmetic; per the
schema rules, `authors` is the empty list `[]`.

**Dating.** Dated `2026-12-04` by the Principia project's publication and
readback timestamps of 4 December 2026 (archive read 2026-12-10).

**Standing.** Unrefereed and stands as `claimed`. Source inspection of all 121
Lean 4.36.0 files in the archive and all 25 native platform verification
receipts found zero custom `axiom` declarations, zero `admit`, zero `unsafe`,
and zero code uses of `native_decide`, with `Native113Final.at_least_113`
reported as depending only on Lean's standard axioms (`propext`,
`Classical.choice`, `Quot.sound`). Two `sorry` placeholders appear in one
unused legacy module (`Collatz/Community/Routes/KraftMatching.lean`), which is
imported only by `KraftCardinality.lean` with no symbol referenced and is
absent from the axiom closure of `at_least_113`. The Lean development itself
was not built or kernel-replayed locally here, so the `formalization` link
records the development without locally replayed formal evidence. Independently
of Lean, the underlying mathematical components — all six natural rise rows,
the five unimodular continued-fraction brackets (`p35` through `p49`), all
seven height profiles, all 14,365 marked-80 convolution inequalities, the
32-state $73/50$ pair-potential transport (11,250 nonzero cuts and 32,768
weight inequalities), and all four dyadic cell exclusions — were independently
verified here in exact Python arithmetic. Nothing in this corpus rests on this
external claim.

**Read depth.** Read on 2026-12-10 from the Principia project archive: the
README, proof outline, manifest, module list, native verification receipts,
the statement of `at_least_113` (`Native113Count.lean`), `Basic.lean`,
`CycleFormula.lean`, `KraftMatching.lean`, `KraftCardinality.lean`, the five
internalized Merle `Logs23` modules, and a full text scan across all 121
`.lean` files for `axiom`, `sorry`, `admit`, `unsafe`, and `native_decide`. No
local Lean build or kernel replay was executed here.
