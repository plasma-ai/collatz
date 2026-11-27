---
name: el_jaouhari_2026_applegate_lagarias_conjecture_a/formalization
title: 'Formalization: Conjecture A, the growth exponent and the 3x − 1 theorem in Lean'
desc: |
  The repository's statements of Theorems A, B and C, read with its audit
  file, the vendored Mazur packages, the Lean v4.30.0-rc2 pin, which lies in
  the range of the kernel defect disclosed on 2026-08-02, and the author's
  reported checks; the corpus has not built, replayed or adapted it.
tags: []
sources: []
created: 2026-11-25T05:12:37Z
updated: 2026-11-27T00:34:15Z
---

# Formalization: Conjecture A, the growth exponent and the 3x − 1 theorem in Lean

[[el_jaouhari_2026_applegate_lagarias_conjecture_a/_index|Source digest]]

***

## Public statements and interpretation

The repository https://github.com/neljaouh/ConjectureA, whose own files are
under the Apache License 2.0 (this card's term, CC BY 4.0, is the paper's),
was read on 2026-11-25 at its head of 2026-09-29, commit
`afe7f873d648e6f69e073526684279af4c93831f`; the GitHub API's comparison
shows that
the commits after the one of 2026-09-28 that the paper names change only
the README and the paper's files, so the Lean files read are those the
paper describes. Read: the README, `lean-toolchain`, `lakefile.toml`,
`lake-manifest.json`, `Verification/ConjectureAExact.lean`,
`ConjectureAZ.lean`, `ConjectureA.lean`, `CollatzPredecessorDensity.lean`
and the statement and map files of `ThreeXMinusOne/`, with the repository's
file list.

The audit file restates Conjecture A with the map, reachability and count
written inline and closes it with `ALConjectureAZ.conjectureA_AL`; the
block is the same in each of the repository's fourteen commits:

```lean
example :
    ∀ a : ℤ, ¬ (3 ∣ a) →
      ∃ c : ℝ, 0 < c ∧
        ∀ x : ℝ, |(a : ℝ)| ≤ x →
          c * x ≤
            ({ n : ℤ | |(n : ℝ)| ≤ x ∧
                ∃ k : ℕ,
                  (fun m : ℤ => if m % 2 = 0 then m / 2 else (3 * m + 1) / 2)^[k] n = a
             }.ncard : ℝ) :=
  ALConjectureAZ.conjectureA_AL
```

On ℤ, `m % 2 = 0` holds exactly for the even m of either sign, and both
divisions are exact (m is even in the first case, 3m + 1 in the second),
so the function is the shortcut map T of Applegate and Lagarias's (1.1) on
all of ℤ; the iterate allows k = 0, and the set is finite, so `ncard` is
the count π_a(x) of their (1.2), with x real and the threshold |a| ≤ x. The
statement matches
[[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_a|Theorem A]]
and the conjecture as printed. The same file restates the growth-exponent
conjecture, the lim inf and the lim sup of log π_a(x)/log x both equal to 1,
closed by `ALConjectureAZ.growthExponentConjecture`; the stronger
`ALConjectureAZ.tendsto_growthRatio` states convergence of the ratio
([[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_b|Theorem B]]).
It restates
[[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_c|Theorem C]]
as: for every natural a > 0 with 3 ∤ a there are c > 0 and X_0 with
c X ≤ the count of positive n < X whose orbit under
`fun t : ℕ => if t % 2 = 0 then t / 2 else 3 * t - 1` reaches a, for every
natural X ≥ X_0, closed by
`ThreeXMinusOne.predecessors_positive_lower_density`; truncated subtraction
is harmless there, since 3t − 1 ≥ 2 for odd t. A `run_cmd` in the file
fails the build if any of eight roots, these and the intermediate forms,
depends on an axiom other than `propext`, `Classical.choice` and
`Quot.sound` or has a free variable in its type, and another fails it if
either of two named declarations of the universal Collatz conjecture
(`CollatzConjecture.collatz_conjecture`, `Collatz.conjecture`) is present,
a check by name only.

## The vendored Mazur packages

Of the 464 Lean modules, 388 are vendored from the two ProofAtlas source
packages of Mazur, unmodified by the author's account and checked by the
repository's script against the published manifests (not run here): 377
from the positive-density package, version 2.1, behind
[[mazur_2026_positive_density_log_time/_index|the positive-density card]],
and 11 from the
predecessor-density supplement, version 1.1, behind
[[mazur_2026_positive_lower_density_predecessors/_index|the
predecessor-density card]]. The vendored
`CollatzPredecessorDensity.lean` states
`predecessors_positive_lower_density` exactly as
[[mazur_2026_positive_lower_density_predecessors/formalization|that card's
formalization page]] records it; `ALConjectureA.conjectureA` applies it at a
or at 2a to get the positive targets. The other 76 modules are the
author's: 71 under `ThreeXMinusOne/` for Theorem C, and the positive-target,
integer and growth-exponent assemblies with two audit modules.

## Reported checks and standing

**Read status: claims checked.** The restated statements above were read in
the repository and compared with pages 1–2 of the paper and with page 411 of
Applegate and Lagarias's part I. No Lean was built or run here, and this
page assigns no verification tier.

The author reports (Section 8, page 12, and the README) that every headline
theorem, the imported one included, depends only on `propext`,
`Classical.choice` and `Quot.sound`; that no file contains `sorry`, a new
axiom or `native_decide`; that a cold build of all 464 modules from a fresh
clone succeeded, on 2026-09-26 and again on 2026-09-29 at the Lean files
the paper names, printing the axiom reports and both audit messages; and
that `leanchecker --fresh` on the module holding Theorems A, B and C and the
imported theorem exited 0. The repository's `lean-toolchain` pins
`leanprover/lean4:v4.30.0-rc2`, with Mathlib at the commit the lake
manifest records, the versions of the vendored packages, and every one of
these checks ran on that version. That version, released on 2026-04-17,
lies in the range that the advisory of 2026-08-02 on a Lean 4 kernel
soundness defect (https://openwall.com/lists/oss-security/2026/08/02/1)
states as affected: all Lean 4 versions up to and including v4.31.0, with
nightlies through 2026-07-27, fixed in nightly-2026-07-29. The advisory
states that the defect lets a metaprogram run in the Lean process make the
kernel accept a proof of a false statement that reports no axioms and
passes a `leanchecker` replay, and it recommends re-checking with
`--trust=0` on a patched kernel. No such re-check is reported. A check on an
affected version does not rule the defect out; no sign of it was looked for
here.

The corpus has not built, replayed or audited the development, and no
corpus Lean module adapts or imports it. The kernel check, if sound, covers
the derivations; it does not review the human-readable proofs, which the
paper says are unrefereed (page 13).
