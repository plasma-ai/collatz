---
name: problems/collatz/no_nontrivial_cycles/claims/2026_11_15_sadeghi_firsching_zuzic
title: Sadeghi, Firsching and Žužić, no m-cycle with m at most 91 by another route
desc: |
  Sadeghi, Firsching and Žužić's Lean theorem
  CollatzMCycles.not_isMCycle_of_le_91_of_barina, registered on Palomar: if
  every 1 ≤ k ≤ 2^71 reaches 1, no cycle of the shortcut map through an
  n > 2 has m ≤ 91 local minima. Hercher's rung by another route.
  Unrefereed, unbuilt here; partial.
authors:
- Hamed Sadeghi
- Moritz Firsching
- Goran Žužić
status: claimed
claim: proved
scope: partial
published: 2026-11-15
submitted: null
links:
- url: https://github.com/hamsade-google/collatz-mcycles-lean
  kind: formalization
  date: 2026-11-15
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-11-15-000008&version=2
  kind: record
  date: 2026-11-16
created: 2026-11-25T06:50:12Z
updated: 2026-11-25T08:37:20Z
---

***

**Claim.** For the shortcut map T, T(n) = n/2 for even n and (3n + 1)/2 for
odd n (the development's `collatzShortcut`), and the ordinary map C,
C(n) = n/2 for even n and 3n + 1 for odd n (`collatzStep`), `IsMCycle m n`
says that n > 0 lies on a cycle of T of some period p > 0 whose p members
are distinct and which has exactly m local minima, counted as the i < p with
T^(i+1)(n) below both T^i(n) and T^(i+2)(n). The statement file says these
definitions are taken verbatim from Moritz Firsching's specification of
m-cycles for the formal-conjectures project. The Lean theorem
`CollatzMCycles.not_isMCycle_of_le_91_of_barina` (`Challenge.lean`, proved
in `CollatzMCycles/Le91.lean`) states: if every k with 1 ≤ k ≤ 2^71 reaches
1 under C (hypothesis `hB`), then no `IsMCycle m n` holds with m ≤ 91 and
n > 2. Its only hypothesis is `hB`, a parameter and not an axiom. Since
{1, 2} is the only cycle through 1 or 2, in the problem's terms every cycle
of T on the positive integers other than {1, 2} has at least 92 local
minima: no m-cycle with m ≤ 91 exists. Beside it,
`CollatzMCycles.Diophantine.terminal` states that for
K ≥ 2438425051595107335801557824 and every L the form
(K + L) log 2 − K log 3 never lies strictly between 0 and
100 · 2^(1 − K/2^68), and `CollatzMCycles.two_pow_71_lt_iterate` that under
`hB` every member of a cycle of T through an n > 2 exceeds 2^71. By the
development's metadata (`formalization.yaml`), the route is not Hercher's:
a Raney-type rotation of the cycle, a lower bound on every local minimum, a
2-adic unimodular reduction and a chain of continued-fraction steps checked
by the kernel, with `terminal`, proved from Mathlib by multipoint Padé
approximants, in place of Rhin's measure and of Hercher's finite search.
The metadata also says that a range m ≤ 100 in an accompanying write-up
rests on `native_decide` certificates and is not part of the development;
that write-up was not found in a search on 2026-11-25.

**Covers.** Rungs 1 through 91 of the local-minimum ladder of
[[problems/collatz/no_nontrivial_cycles/_index|the cycle problem]]: no
cycle of T on the positive integers other than {1, 2} has at most 91 local
minima. These are the rungs of
[[problems/collatz/no_nontrivial_cycles/claims/2022_01_02_hercher|Hercher's
accepted exclusion through m = 91]], reached from the verified range below
2^71, larger than Hercher's X_0, without Rhin's measure or Hercher's finite
search; the claim adds no rung. Left open: every m ≥ 92, divergent
trajectories, the negative integers.

**Depends on.**
[[../library/barina_2025_improved_verification_limit/section_6|Barina's
published verification that every positive start below 2^71 reaches 1,
which is `hB`]], since 2^71 itself is a power of 2; the Lean theorem
assumes it and does not prove it. The rest, the linear-form bound
`terminal` included, is the development's own Lean proof and consumes no
wiki page.

**Dating.** The page is dated by the repository's creation and its first
commit, both on November 15, 2026 (GitHub API, read 2026-11-25); the date
the repository became public is not recorded there. Palomar registered the
development as PALOMAR-2026-11-15-000008: version 1, with Sadeghi as its
only author, on November 15, 2026, at the commit of 07:29 UTC that day, and
version 2, with all three authors, on November 16, 2026, at the commit of
22:40 UTC on November 15 that adds Firsching and Žužić to the metadata's
authors (registry records read 2026-11-25).

**Acceptance.** None recorded, so the claim stands as claimed. The work is
unrefereed. Its metadata says that an AI coding agent, Gemini in a Google
internal framework, wrote most of the Lean proofs under the first author's
direction; it gives the review status "author-verified", Firsching having
rebuilt the development in its m ≤ 100 form and checked the statements
against the specification, and credits Žužić with a review of the Padé
write-up. The Palomar record of version 2 reports a comparator check of six
statements (the three above, `CollatzMCycles.IsMCycle.ne_zero` and two
checks of the trivial cycle) against a statement file that imports only
Mathlib, with the nanoda and con-ron checkers, the permitted axioms
`propext`, `Quot.sound` and `Classical.choice`, the trust level "high" and
an automated review "neutral". Its provenance entry calls the development
an independent proof of Hercher's theorem, with the 2026 corrigendum, and
lists
[[problems/collatz/no_nontrivial_cycles/claims/2026_06_18_wang|Wang's
preprint]] as background. The `lean-toolchain` file pins
`leanprover/lean4:v4.35.0`, outside the range that the advisory of
2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states as affected:
all Lean 4 versions up to and including v4.31.0, with nightlies through
2026-07-27, fixed in nightly-2026-07-29. These are the authors' and the
registry's checks, reported here and not counted: the corpus has not
built, replayed or audited the development, and no corpus Lean module
adapts it, so the `formalization` link records the development without
formalized evidence.
[[../library/hercher_2023_no_mcycles_91/_index|Hercher's card records the
development beside the paper whose theorem it restates]].

**Read depth.** Read on 2026-11-25 at the repository's main line, the
commit that version 2 registers: the README, `lean-toolchain`,
`comparator.json`, `formalization.yaml` and the statement file
`Challenge.lean`, in full; the Palomar records of both versions and the
registry's version list; the GitHub API's repository record and commit
list. The proofs, `Solution.lean` and the modules under `CollatzMCycles/`
were not read, and no Lean was executed here. This page claims the theorem
as stated and nothing about its proof.
