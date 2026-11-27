---
name: nashida_2026_fixed_barrier_power_saving/formalization
title: 'Formalization: the fixed-barrier power saving in Lean'
desc: |
  The repository's statements of Theorem 1.1 and Corollary 1.2, read at tag
  r8, the two imported formalizations, the Lean v4.30.0-rc2 pin, which lies
  in the range of the kernel defect disclosed on 2026-08-02, and the author's
  reported checks; the corpus has not built, replayed or adapted it.
tags: []
sources: []
created: 2026-11-25T05:12:37Z
updated: 2026-11-27T00:36:53Z
---

# Formalization: the fixed-barrier power saving in Lean

[[nashida_2026_fixed_barrier_power_saving/_index|Source digest]]

***

## Public statements and interpretation

The repository https://github.com/harappa/collatz-fixed-barrier-power-saving
holds one commit, of September 27, 2026, tagged r8, the revision of the
paper; its README, `lean-toolchain`, `lakefile.toml`, `lake-manifest.json`,
`verify/Stmt.lean` and the logs `verify/stmt-2026-09-26.log`,
`verify/density-2026-09-27.log`, `verify/replay-2026-09-26.log` and the two
`leanchecker` logs were read on 2026-11-25. The main statements, as page 10
prints them and the statement log shows them fully elaborated:

```lean
theorem Collatz.nd_collatz_uniform_explicit :
    ∃ K : ℝ, 0 < K ∧ ∀ N0 : ℕ, 1 ≤ N0 → ∀ X : ℕ,
      (((Finset.Icc 1 X).filter (fun N => ∀ m, N0 < col^[m] N)).card : ℝ) ≤
        K * (N0 : ℝ) ^ (-tstarExponent) * X
```

`Collatz.nd_collatz_uniform` is the same with some exponent c' > 0 in
place of `tstarExponent` (and no sign condition on K). The step `Collatz.col`
is `if n % 2 = 0 then n / 2 else 3 * n + 1` on ℕ, the ordinary map;
`col^[m]` is the m-fold iterate with m = 0 allowed, so the orbit includes N;
`Finset.Icc 1 X` is {1, …, X}; the power is the real power. So the count is
E(X, N_0) of [[nashida_2026_fixed_barrier_power_saving/theorem_1_1|Theorem
1.1]], quantified as printed: K first, then every N_0 ≥ 1 and every natural
X.

The exponent is pinned by definitions, not by a decimal:
`tstarExponent` is `cB * min (1 / 80) ((1 / 40 : ℝ) / 2) / (2 * Real.log 2)`,
with
`tstarExponent_eq` stating it equal to `cB / (160 * Real.log 2)` and
`tstarExponent_pos` stating it positive, and `cB` is `min (fbRate / 2)
(Real.log 2 / 2)`. `FixedBarrier.fbRate` is `binaryBarrierRate
(adjustableBarrierDisplacement (1 / 2) fbEta)` and `fbEta` is `1 / 16`,
defined in the file `FixedBarrier.lean`
that the repository's patch adds to Shaik's formalization. In that
formalization, read at the commit the fetch script names,
`binaryBarrierRate t` is `Real.log 2 - Real.binEntropy (1 / 2 + t)` and
`adjustableBarrierDisplacement lambda t` is `lambda * t / logTwoThree`, where
`logTwoThree` is `Real.log 3 / Real.log 2`; Mathlib's `Real.binEntropy` is the
binary entropy in natural logarithms. So `fbRate` is ln 2 − H(1/2 + t) with
t = 1/(32 log_2 3), the paper's closed form. The decimals c' ≈ 3.506 · 10^{−6}
are computed outside Lean (page 12).

[[nashida_2026_fixed_barrier_power_saving/corollary_1_2|Corollary 1.2]] is
`Collatz.nd_collatz_corollaries` and `Collatz.nd_density_one`, whose
statements the corollary page compares with the print.

## Imported developments

Neither external development is redistributed; scripts fetch them and check
recorded hashes, and none of that was run here.

- Mazur's natural-density formalization, the ProofAtlas checked-source
  distribution at the source commit that
  [[mazur_2026_natural_density_log_time/formalization|that card's
  formalization page]] reads, used unchanged. Theorems B and C are stated in
  the author's files (`stepHyp_nd_explicit`, `top_general`) and derived from
  its lemmas, among them `taoSection3_fixedTargetGood_real_oneStep` and
  `ndRhinRate_sameD`, applied at the exponent 1/40.
- Shaik's `FirstPassageLinearTransport`
  (https://github.com/shaikidris/FirstPassageLinearTransport, Apache-2.0),
  a formalization of
  [[shaik_2026_polylogarithmic_descent_natural_density/_index|Shaik's
  polylogarithmic-descent paper]], which Nashida cites as version 4.0.0;
  at the commit the fetch script names, it is written for Lean v4.15.0. It is
  a different repository from the registered one that card reads. The patch
  `patches/shaik-v4.30.patch` ports its files to v4.30.0-rc2, stating that no
  theorem or definition statement changes, and adds `FixedBarrier.lean` with
  Theorem A (`fixedBarrier_failure_count_rate`) and the lemmas of Section 4.

## Reported checks and standing

**Read status: claims checked.** The statements above were read in the
repository at tag r8 and compared with pages 2 and 10 of the paper; the
definitions behind the exponent were traced into Shaik's source as stated.
No Lean was built or run here, and this page assigns no verification tier.

The author reports (pages 10–11 and the README) that `#print axioms` gives
only `propext`, `Classical.choice` and `Quot.sound` for the main statements,
Theorem A and both corollary theorems, that none of them carries a
hypothesis, and that there is no `sorry` and no project axiom; that
`leanchecker --fresh` re-checked the closure of the module holding the main
theorem (log of 2026-09-26) and of the module holding Corollary 1.2 (log of
2026-09-27, run in the author's source repository); and that a separate
program replayed the 8,114 constants of the main theorem's closure outside
Mathlib (7,539 from Mazur's formalization, 401 from Shaik's, 173 of the
project's and one other) into a Mathlib-only environment, with a tampered
proof of Theorem A rejected as a control. The repository's
`lean-toolchain` pins `leanprover/lean4:v4.30.0-rc2`, with Mathlib at the
tag of the same name, and every one of these checks ran on that version;
the paper notes that the build has not been repeated on a stable release
(page 11). That version, released on 2026-04-17, lies in the range that the
advisory of 2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states as affected:
all Lean 4 versions up to and including v4.31.0, with nightlies through
2026-07-27, fixed in nightly-2026-07-29. The advisory states that the
defect lets a metaprogram run in the Lean process make the kernel accept a
proof of a false statement that reports no axioms and passes a
`leanchecker` replay, and it recommends re-checking with `--trust=0` on a
patched kernel. No such re-check is reported. A check on an affected version
does not rule the defect out; no sign of it was looked for here.

The corpus has not built, replayed or audited the development, and no
corpus Lean module adapts or imports it. The paper itself separates the
kernel check from the fidelity of the imported formalizations to their
unrefereed manuscripts, which it leaves to reading (page 9).
