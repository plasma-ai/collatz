---
name: mazur_2026_positive_density_log_time/formalization
title: "Formalization: explicit positive-density logarithmic-time convergence"
desc: |
  Public Lean statement, pinned source provenance, and the native L715
  correspondence, with external checking and corpus fidelity kept distinct.
tags: []
sources: []
created: 2026-09-06T00:00:00Z
updated: 2026-11-25T08:15:44Z
---

# Formalization: explicit positive-density logarithmic-time convergence

[[mazur_2026_positive_density_log_time/_index|Source digest]]

***

## Public statement and interpretation

The public entry module is `CollatzPositiveDensity.lean`. Its
`CollatzPositiveDensity.positive_density` declaration corresponds to
[[mazur_2026_positive_density_log_time/theorem_1_1|Theorem 1.1]].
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
`3 / (256 * M_bound * 2^m)` for explicitly defined natural numbers `M_bound` and `m`.
Here `M_bound` is the explicit upper bound on the seed root, rather than the
particular chosen convergent seed.
The facade does not accept a mixing, seed, or convergence hypothesis from its
caller. Its only argument hypothesis is that the natural counting endpoint `X`
is at least the fixed cutoff `X0`.

`positive_density_ten48` exports the weaker clock `262 / 25`, with exactly the
same density coefficient and cutoff; this is
[[mazur_2026_positive_density_log_time/corollary_1_2|Corollary 1.2]].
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
above, which identifies the distributed source.

The public source and dependency-lock digests printed by the
[ProofAtlas artifact record](https://www.proofatlas.ai/proofs/artifact.collatz.positive_density_log_time.lean-package.v002.html)
agree with the distribution; the
[[mazur_2026_positive_density_log_time/_index|source card]] records the
public source identity. All 1,482 Lean files shared by the complete package
and its checked-source distribution are byte-identical. The complete package
additionally supplies three `Verification/` modules.

The publisher's
[formalization page](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/)
and
[source page](https://www.proofatlas.ai/sources/positive-density-log-time-collatz/),
read on 2026-11-25, name a later source in place of this release: manuscript
v2.1 of September 6, 2026, with a source at commit
`830b9d3f38f2a8da8cd921bf6a9310dd69336fd0` on the same toolchain. The
formalization page says that source is reduced to the dependency closure of
the public root. The two pages count 386 Lean files and a 23-line
`CollatzPositiveDensity.lean`, where the artifact record counts 1,482 files
and a 38-line main file; 386 is also the number of source modules that the
dependency check below found in the public theorem-root closure of the pinned
release. The formalization page calls the version 2 snapshot and its evidence
historical, and says the reduced repository has no parent, so that earlier
pins record provenance and not ancestry. The artifact record still names
`0aef8b0cfaaf6959500063472f2e328c60df8d54`, the release this page and L715
rest on. The reduced source was not compared with the pinned release here,
and its main file was not read.
[[mazur_2026_positive_lower_density_predecessors/formalization|The predecessors companion]]
builds on the reduced source.

The publisher's artifact record reports a successful owning-target build and
the axiom set `propext`, `Classical.choice`, and `Quot.sound` for the four public
roots. It reports no `sorryAx` or unexpected axioms. This is external evidence,
distinct from an independently executed corpus audit. The complete package also
contains older cached-validation reports; those historical reports do not
certify the corrected release. The pinned source includes the missing private
base-monotonicity helper described in its release notes.

The pinned `leanprover/lean4:v4.30.0-rc2` lies in the range that the
advisory of 2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states as affected:
all Lean 4 versions up to and including v4.31.0, with nightlies through
2026-07-27, fixed in nightly-2026-07-29. The publisher's build and axiom
report ran on that version, and so did the local baseline below, which
built the source at its own pin. A check on an affected version does not
rule the defect out; no sign of it was looked for here.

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

The [artifact record](https://www.proofatlas.ai/proofs/artifact.collatz.positive_density_log_time.lean-package.v002.html)
provides the external implementation at the pinned release and its published
verification evidence. The
[public formalization](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/)
and
[source distribution](https://www.proofatlas.ai/sources/positive-density-log-time-collatz/)
pages serve the later reduced source described above.
The author-owned code and scripts are Apache-2.0, with the original Formal
Conjectures notices retained. That code license expressly does not grant a
license to the paper or infographic.

The external source remains independently reproducible with its pinned
toolchain and dependency lock. Its documented target is
`lake --rehash build +CollatzPositiveDensity:olean`, followed by the statement,
axiom, and dependency checks in `Verification/`. These source checks inspect
formal statements and dependencies; they do not independently derive the
mathematics or audit the whole paper's exposition. `collatz gate --lean` checks
the native corpus project, not an external source checkout.

## Native counterpart and checking boundary

[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]]
records the adapted theorem in
`lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/`, using the
repository's pinned toolchain and dependencies. It exposes the ordinary
`Collatz.collatzC` map; neither the shortcut map nor a stopping-time definition
that assigns a finite fallback value to a nonconvergent orbit is substituted.
The author-side map, bounded-witness and strict-count correspondences preserve
the public endpoint above.

| Corrected public source | Native counterpart |
| --- | --- |
| `CollatzPositiveDensity.step` | `Collatz.collatzC` |
| `CollatzPositiveDensity.fastConvergent` | `Collatz.L715.fastConvergent` |
| `CollatzPositiveDensity.countBelow` | `Collatz.L715.countBelow` |
| `CollatzPositiveDensity.densityConstant` | `Collatz.L715.densityConstant` |
| `CollatzPositiveDensity.cutoff` | `Collatz.L715.cutoff` |
| `CollatzPositiveDensity.densityConstant_pos` | `Collatz.L715.densityConstant_pos` |
| `CollatzPositiveDensity.cutoff_pos` | `Collatz.L715.cutoff_pos` |
| `CollatzPositiveDensity.positive_density` | `Collatz.L715.positive_density` |
| `CollatzPositiveDensity.positive_density_ten48` | `Collatz.L715.positive_density_ten48` |

The native `Collatz.L715.claim` combines positivity of the rational coefficient,
positivity of the natural cutoff and the sharp `523/50` counting bound. The
`262/25` bound follows by clock monotonicity with the same constants. Both
constants are finite arithmetic definitions in `Constants.lean`, with exact
equalities to the adapted native copies of the corrected release's definitions
proved in `Section8/ConstantsBridge.lean`. The source map below ties those
copies to the upstream files at the release commit. A chosen seed or an
assumed mixing theorem is not an input to the public claim.

The source and corpus use different mathlib revisions. The interpretation of
their arithmetic functions rests on the specifications at those pins:
`Nat.clog 2 u` is the least natural `k` with `u <= 2^k`, and `Nat.nthRoot 6 a`
is the natural `r` with `r^6 <= a < (r+1)^6`. The relevant mathlib lemmas are
`Nat.clog_le_iff_le_pow`, `Nat.pow_nthRoot_le` and
`Nat.lt_pow_nthRoot_add_one`. They specify the ceiling logarithm and floor
sixth root in the [[mazur_2026_positive_density_log_time/section_8|Section 8 recipe]];
no identity of the two library implementations is assumed. The native bridge
proves equalities within the corpus pin. Checking the complete correspondence
to the paper and corrected source remains part of whole-statement fidelity.

The adaptation retains the necessary source mathematics under one claim and
organizes it into Basic, Syracuse, Fourier, Renewal, Mixing, Transfer,
Selection, Counting, Time and Section8 families. The
[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_proof|native proof explanation]]
records the mathematical roles.

The 383 mapped support modules retain a selected subset of the upstream
declarations. Their statement text is preserved under the documented namespace
relocation. Proof scripts were adjusted in 66 source files for the pinned
toolchain, followed by five proof-expression changes in four files. Seventeen
source comments or docstrings were rewritten or removed to describe the
retained excerpt. The [adaptation record](../../lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Attribution/CHANGES.md)
lists the exact selection and changes. This textual preservation is distinct
from independent whole-statement fidelity.

The new native public interface, arithmetic recipes and correspondence lemmas
are separate from that retained-support rule. The thin endpoint assembles
positivity and sharp counting directly, without the source comparisons to
superseded coefficient/cutoff choices. These changes preserve the published
constants; they do not claim an improved theorem.

The portable
[attribution record](../../lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Attribution/README.md)
retains the original notices and source-module mapping to corrected release
`0aef8b0cfaaf6959500063472f2e328c60df8d54`. The native source files and pinned
dependencies support reproduction without a private archive or source tarball.

Run `lake build` and `lake exe audit --check` from `lean/` to check the native
proof and universal axiom audit; the complete repository battery is
`collatz gate --lean` from the root. The L715 card records its verification
tier (tier 2 in the ledger) and the graded whole-statement fidelity evidence
behind it. External package checks and author-side correspondence lemmas do
not by themselves supply the independent whole-statement fidelity needed for
tier 2; such an assessment must identify recoverable, exact source inputs and
cover the full native statement, including its constants and ordinary-map
convention.

The corpus's acceptance of
[[../wiki/problems/collatz/collatz_conjecture/claims/2026_09_05_mazur|the
positive-density claim page]] as formalized rests on that native build, not
on the publisher's or the local baseline's: L715's tier-2 warrant cites the
non-author clean gate of 2026-11-11 over the repository's own Lean project,
pinned to `leanprover/lean4:v4.34.1`, which is outside the affected range
above.
