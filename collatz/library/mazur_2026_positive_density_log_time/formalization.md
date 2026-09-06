---
name: library/mazur_2026_positive_density_log_time/formalization
title: "Formalization: explicit positive-density logarithmic-time convergence"
desc: |
  Exact public Lean statement, pinned source provenance, reproducibility, and limits of the external verification record.
tags: []
sources: []
created: 2026-09-06T00:00:00Z
updated: 2026-09-06T00:00:00Z
---

# Formalization: explicit positive-density logarithmic-time convergence

[[library/mazur_2026_positive_density_log_time/_index|Source digest]]

## Public statement and interpretation

The public entry module is `CollatzPositiveDensity.lean`. Its
`CollatzPositiveDensity.positive_density` declaration corresponds to
[[library/mazur_2026_positive_density_log_time/theorem_1_1|Theorem 1.1]].
The relevant definitions are direct:

```lean
def step (n : ℕ) : ℕ := if Even n then n / 2 else 3 * n + 1

def fastConvergent (C : ℝ) (n : ℕ) : Prop :=
  0 < n ∧ ∃ k : ℕ, (k : ℝ) ≤ C * Real.log (n : ℝ) ∧ step^[k] n = 1
```

`countBelow C X` is `Nat.count (fastConvergent C) X`. Thus it counts
positive natural numbers **strictly below** `X`; the iteration is ordinary
Collatz iteration, and the clock uses the natural logarithm. The time bound is
inclusive. The witness `k` can be zero, so the starting value 1 qualifies.

```lean
theorem positive_density (X : ℕ) (hX : cutoff ≤ X) :
    (densityConstant : ℝ) * X ≤ (countBelow (523 / 50) X : ℝ)
```

The public constants are fixed definitions, with separately exported proofs
`densityConstant_pos` and `cutoff_pos`. Their arithmetic recipes are implemented
under `Erdos1135.ND.PositiveDensity`; in particular the density is
`3 / (256 * Mbar * 2^m)` for explicitly defined natural numbers `Mbar` and `m`.
Here `Mbar` is the explicit upper bound on the seed root, rather than the
particular chosen convergent seed.
The facade does not accept a mixing, seed, or convergence hypothesis from its
caller. Its only argument hypothesis is that the natural cutoff is at least the
fixed threshold.

`positive_density_ten48` exports the weaker clock `262 / 25`, with exactly the
same density coefficient and cutoff; this is
[[library/mazur_2026_positive_density_log_time/corollary_1_2|Corollary 1.2]].
The result is a lower counting bound for every sufficiently large natural
cutoff. It does not assert a density limit, density one, or convergence of every
positive starting value. Supporting modules are not additional advertised
results merely because they are imported.

## Source identity and verification standing

**Read status: claims checked.** The public definitions and quantified statement
were read against the paper's endpoint. This page does not assign a corpus
verification tier or claim a complete independent audit of the paper's proof.

The source package is pinned to commit
`0aef8b0cfaaf6959500063472f2e328c60df8d54`, using Lean
`leanprover/lean4:v4.30.0-rc2` and mathlib commit
`5450b53e5ddc75d46418fabb605edbf36bd0beb6`. All nine external dependency revisions
are recorded in `lake-manifest.json`.

The `formal_source_pin` value
`3a4127987027d8fea1aff2327f8d050efa2d39cb` in `source-manifest.json` records an
upstream development origin. It is distinct from the corrected release commit
above; per-file source hashes identify the distributed bytes.

The public source SHA-256 is
`ea704cf36629f1d11dac79060bf7f73fc03195e9944d9a0c129508b391783a48`;
the dependency-lock SHA-256 is
`0c78651fa8272a3c9bca3310539d856dd8e347077c9b3b56ede9a71384522bb5`.
These agree with the
[ProofAtlas artifact record](https://www.proofatlas.ai/proofs/artifact.collatz.positive_density_log_time.lean-package.v002.html).
All 1,482 Lean files shared by the complete package and its checked-source
distribution are byte-identical. The complete package additionally supplies
three `Verification/` modules.

The publisher's artifact record reports a successful owning-target build and
the axiom set `propext`, `Classical.choice`, and `Quot.sound` for the four public
roots. It reports no `sorryAx` or unexpected axioms. This is external evidence,
distinct from an independently executed corpus audit. The complete package also
contains older cached-validation reports; those historical reports do not
certify the corrected release. The pinned source includes the missing private
base-monotonicity helper described in its release notes.

Locally, every file hash in both supplied manifests matched. The supplied
`scripts/verify-sources.py` check passed on all 1,485 Lean sources, checking source
hashes, import completeness, and absence of lexical proof holes, project axiom
declarations, native-evaluation proof commands, and machine-local source paths.
Lexical checks alone do not establish kernel correctness.

A separate local baseline rebuilt the public target from the pinned source,
compiling all 1,482 project modules without reusing existing project objects.
It used the published mathlib dependency cache, and all nine dependency
checkouts matched the lock. `lake --rehash build +CollatzPositiveDensity:olean`
passed, followed by `Verification/Statements.lean`, `Verification/Axioms.lean`,
and `Verification/Dependencies.lean`. Each of the four public roots had exactly
the axioms `propext`, `Classical.choice`, and `Quot.sound`; there was no
`sorryAx` or unexpected axiom in those closures. Source hashes and the
source-integrity check remained clean after compilation.

The executed dependency check found 4,876 project declarations from 386 source
modules in the public theorem-root closure. That closure is smaller than the
complete imported-source closure, since importing a module also compiles its
other declarations. This baseline establishes the external Lean endpoint under
the stated axiom profile. It is not an independent `leanchecker` run, a rebuild
of mathlib itself, or independent verification of every argument in the paper.

## External source and corpus adaptation

The [public formalization](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/),
[source distribution](https://www.proofatlas.ai/sources/positive-density-log-time-collatz/),
and [artifact record](https://www.proofatlas.ai/proofs/artifact.collatz.positive_density_log_time.lean-package.v002.html)
provide the external implementation and its published verification evidence.
The author-owned code and scripts are Apache-2.0, with the original Formal
Conjectures notices retained. That code license expressly does not grant a
license to the paper or infographic.

This library record does not import the external package into the corpus's
`lean/` project; `tools gate --lean` does not build the external sources.
Independent reproduction uses the source distribution's pinned toolchain and
dependency lock in scratch storage. Its documented target is
`lake --rehash build +CollatzPositiveDensity:olean`, followed by the statement,
axiom, and dependency checks in `Verification/`. Old compiled objects and success
logs do not substitute for rebuilding the target. The verification modules
inspect statements and dependencies; they do not independently derive the
mathematics or audit the whole paper's exposition.

Adapting the result into the corpus requires mapping the ordinary step, counted
set, natural logarithm, strict endpoint, and fixed constants into the corpus's
definitions. Preserve Mazur's attribution and applicable source notices, make
the mathematical dependency chain explicit, and use the corpus's statement and
claim surfaces under its own toolchain. An adapted proof needs the corpus build
and axiom audit, followed by independent whole-statement fidelity scrutiny before
it can warrant tier 2. A successful build of the external source does not supply
those adaptation checks.
