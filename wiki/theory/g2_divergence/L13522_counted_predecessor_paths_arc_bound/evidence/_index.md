---
name: theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence
desc: |
  Record of the Lean check of the counted paths and their arc bound: the
  outside development and its revision, the build without network, the
  two Lean files compiled against it and their outputs, the statement
  as Lean prints it, and an exact replay of the arithmetic. The check
  is outside the corpus's Lean tree and confers no tier.
tags: []
sources: []
created: 2026-12-01T07:38:08Z
updated: 2026-12-01T09:38:07Z
---

# theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence

[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|..]]

[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/main.py|main.py]]: ...

***

This page records a Lean check made on 2026-12-01 for
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]].
It is a locally reproduced verification of an outside formal
development, with one file of the corpus's own compiled on top of it.
It is an author check outside the accepted Lean import closure: it is
not an independent whole-statement fidelity audit, not an accepted
kernel landing and not tier 2.

## What is kept here

- [`assets/LinkDeduction.lean`](assets/LinkDeduction.lean): the file
  that proves the claim, thirteen theorems in the namespace
  `LinkDeduction`. Its head names the three files of the development
  from which lines are adapted, under their Apache 2.0 license.
- [`assets/AxiomCheck.lean`](assets/AxiomCheck.lean): a file that
  prints the type and the axioms of the development's four main
  theorems and of nine inner declarations.
- [`assets/check_outputs.txt`](assets/check_outputs.txt): the head, the
  warnings and the last lines of the build's log, and the whole output
  of the two files. The path of the build folder is replaced by
  `<build>`.
- [`assets/sandbox_profile.sb`](assets/sandbox_profile.sb): the profile
  under which the build and both files ran, with the build folder
  written as `BUILD_DIRECTORY`.
- [`main.py`](main.py): the exact replay of the arithmetic, which needs
  no Lean.

The development itself is not kept. It has 1,050 Lean files.

## Source attribution

`assets/LinkDeduction.lean` adapts lines of three files of the outside
development, which is Copyright (c) 2026 Axiom Math and released under
the Apache License, Version 2.0. The folder `assets/Attribution/` holds
the terms:

- [`LICENSE`](assets/Attribution/LICENSE): the outside repository's
  `LICENSE` file at the revision named below, unchanged. That
  repository has no `NOTICE` file.
- [`UPSTREAM_LICENSES/Apache-2.0.txt`](assets/Attribution/UPSTREAM_LICENSES/Apache-2.0.txt):
  the text of the license as the corpus holds it for its other adapted
  sources.
- [`license.json`](assets/Attribution/license.json): the license, the
  holder, the repository, the revision and the scope.

Each adapted declaration has a new name in the namespace
`LinkDeduction`; the head of the file states the same list.

| Declaration in `LinkDeduction.lean` | File of the outside development | Its declaration | Change |
|---|---|---|---|
| `le_two_pow_mul_inverseOrbit` | `CollatzPosDens/OrdinaryTime/OrbitLarge.lean` | `orbitLarge_le_two_pow_mul_inverseOrbit` (private) | Renamed; statement and proof kept |
| `two_pow_le_inverseOrbit_append` | the same file | `orbitLarge_append` (private) | The constant lower bound is replaced by `2^(3 (i + 1)) ≤ R_i^202`, with the lengths of the blocks as new hypotheses |
| `two_pow_le_inverseOrbit_fullWord` | the same file | `four_thousand_ninety_six_le_inverseOrbit_fullWord` | The induction on the blocks is kept; the conclusion `4096 ≤ R_i` is replaced by `2^(3 (i + 1)) ≤ R_i^202`, and the induction carries the length of the prefix |
| `exists_path_of_isSelectedPair`, and the end of the proof of `exists_odd_starts_arc_bound` | `CollatzPosDens/OrdinaryTime/CkAccelTime.lean` | `collatzAccelOneWithin_of_mem_sources` | Lines on the admissibility of the full word, on its source and on the step from the seed to the odd part of the target are reused |
| `two_pow_le_tower`, `two_pow_le_three_pow`, `tower_bounds`, `exists_seedFactor` | `CollatzPosDens/Main/MnInternal.lean` | `mnInternal_two_pow_le_tower`, `mnInternal_two_pow_le_three_pow`, `mnInternal_tower_bounds`, `mnInternal_exists_seedFactor` (all private) | Renamed; statements and proofs kept |
| `exists_goodSeed_sources` | the same file | `div_rpow_mul_towerConstant_le_ncard_reach` | The first part of its proof is kept; the conclusion keeps the set of sources and its window |

The other declarations of the file are not adapted from the outside
development. These are notes on the source of the text, not an audit of
the statements.

## The outside development

- Repository: `https://github.com/AxiomMath/CollatzPositiveDensity`,
  the development named in Appendix C of
  [[../library/lau_2026_explicit_positive_lower_density/_index|Lau's preprint]].
  License Apache 2.0.
- Revision: commit `c2e1f71e5ac8f54292d633cda70d23853c4e2c42`.
- Lean: `leanprover/lean4:v4.35.0-rc2`, the version its
  `lean-toolchain` names.
- Mathlib: commit `065356127b1dc0016f66b7283ce0ce2c4055aa55`, the
  revision its `lake-manifest.json` pins, with eight further packages
  at the revisions of the same manifest. Each fetched package was
  compared with the manifest before the build.

The corpus's own Lean tree is on another Lean version, so the file
cannot be compiled there.

## Before the build

A Lean build runs what its files tell the elaborator to run. Before
anything was built, every Lean file and the build file were searched
for code that acts at build time. The build file declares one
dependency and three libraries, with no script and no external target.
The Lean files hold no `#eval`, `run_cmd`, `run_elab` or `elab`, and no
use of `IO`. They hold one attribute whose handler does nothing, with
its syntax, and three copies of one local macro that abbreviates
`Bool.rec`.

## The build

Mathlib and the other packages came from the network, Mathlib's
compiled files from its binary cache; nothing of Mathlib was built from
source. Then, with network access denied and file writes confined to
the build folder by the sandbox profile:

    lake build CollatzPosDens Challenge Solution

It ended with `Build completed successfully (4419 jobs)` and exit
status 0, in 443 seconds on an Apple M5 Max (18 cores, macOS 27.0.1)
with six Lean threads. The log has no error. Its four warnings are
`declaration uses sorry` at the four statements of
`Challenge/Basic.lean`, the file that states the theorems to be proved
and is meant to carry them; the proofs are in the library `Solution`.

## The two files

Each was compiled in the cloned repository's folder, under the same
profile, with

    lake env lean <path to the file>

**`AxiomCheck.lean`** imports the development and its solution, not
the challenge file. Its output shows the three axioms `propext`,
`Classical.choice` and `Quot.sound` for the four main theorems, and
for the inner declarations the same three or fewer. The fourth main
theorem is the formal statement of Theorem 1.3 of the preprint:

    positive_density_collatz_and_collatzAccel_reaches_of_not_three_dvd :
      ∀ {t : ℕ}, ¬3 ∣ t → ∀ (N : ℕ),
        ⌊collatzDensityDep t * ↑N⌋₊ ≤
          {n ∈ Finset.range N |
              Odd n ∧
                ReachWithin collatz t n ⌊10.46 * Real.log (↑n / ↑t)⌋₊ ∧
                  ReachWithin collatzAccel (t / 2 ^ padicValNat 2 t) n
                    ⌊3.4881 * Real.log (↑n / ↑t)⌋₊}.card

with `collatzDensityDep t = 1 / (t ^ (25/11) * 2 ^ 2 ^ 2 ^ 163)`,
`collatz` the ordinary map, and `ReachWithin f t n k` meaning that
`f^[r] n = t` for some `r <= k`.

**`LinkDeduction.lean`** was compiled at 07:13 UTC. It has no `sorry`
and no axiom of its own, and Lean reports no warning. Its last lines
print:

    @LinkDeduction.exists_odd_starts_arc_bound : ∀ {t : ℕ},
      ¬3 ∣ t →
        ∀ {X : ℝ},
          2 ^ 2 ^ 2 ^ 163 * ↑t ≤ X →
            ∃ S,
              X / (↑t ^ (25 / 11) * 2 ^ 2 ^ 2 ^ 163) ≤ ↑S.card ∧
                ∀ x ∈ S,
                  Odd x ∧
                    X / 32 ≤ ↑x ∧
                      ↑x < X ∧
                        ∃ p,
                          collatzAccel^[p] x = t / 2 ^ padicValNat 2 t ∧
                            ∀ s ≤ p, 2 ^ (3 * (p - s)) ≤ collatzAccel^[s] x ^ 202
    'LinkDeduction.exists_odd_starts_arc_bound' depends on axioms:
      [propext, Classical.choice, Quot.sound]

Here `S` is a `Finset ℕ`, and the development defines

    collatzAccel n = (3 * n + 1) / 2 ^ padicValNat 2 (3 * n + 1).

## The statement against the card

| Card | Lean |
|---|---|
| t a positive integer not divisible by 3 | `t : ℕ` with `¬3 ∣ t`, which excludes 0 |
| `X >= D t`, `D = 2^(2^(2^163))` | `2 ^ 2 ^ 2 ^ 163 * ↑t ≤ X`, the power associating to the right |
| a finite set of at least `X / (t^(25/11) D)` integers | `S : Finset ℕ` with `X / (↑t ^ (25 / 11) * 2 ^ 2 ^ 2 ^ 163) ≤ ↑S.card`, a real power |
| x odd, `X/32 <= x < X` | `Odd x ∧ X / 32 ≤ ↑x ∧ ↑x < X` |
| `S^p(x)` is the odd part of t | `collatzAccel^[p] x = t / 2 ^ padicValNat 2 t`, an exact division in ℕ |
| `2^(3 (p - s)) <= (S^s(x))^202` for `0 <= s <= p` | `∀ s ≤ p, 2 ^ (3 * (p - s)) ≤ collatzAccel^[s] x ^ 202`, in ℕ |

The members of a `Finset` are distinct. The subtraction `p - s` is
truncated in ℕ and is exact for `s ≤ p`.

## Replay

1. Clone the repository and check out the revision above.
2. In the clone, run `lake exe cache get`. It fetches the packages of
   the manifest and Mathlib's compiled files.
3. Run `lake build CollatzPosDens Challenge Solution`.
4. Run `lake env lean` on each of the two files kept under `assets/`.

The outputs should agree with `assets/check_outputs.txt` apart from
times.

## The arithmetic, without Lean

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/main.py

Exit status 0 means every check passed. All arithmetic is exact, in
integers. With `--quick` fewer blocks and fewer paths are used.

The run checks, for 6,000 blocks of the development's sizes, the facts
on the sizes and the inequality `15 (i + 1) <= 2424 b_j` that gives the
bound; one inverse step on 39,996 cases; and the whole deduction on 300
paths built backwards block by block at a small scale, followed forward
by the accelerated map. A control shows that the bound fails on a path
that is not of the construction: the start 1 returns to 1 at every
step.

**What the run cannot show.** That the counted paths exist in the
stated number. That is the theorem of the development, and only the
Lean check bears on it.

## What the record does not give

- A second kernel. The development ships a comparison tool with a
  second kernel, and the Lean version ships independent checkers; none
  was run.
- A comparison of the development's inner definitions with the text of
  the preprint.
- A check inside the corpus's Lean tree, by the corpus's gate.
