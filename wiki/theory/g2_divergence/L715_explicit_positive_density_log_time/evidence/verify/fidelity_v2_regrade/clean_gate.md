---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/clean_gate
title: 'Clean Lean gate for L715''s re-grade'
desc: |
  The non-author clean gate of 2026-11-11 for L715's re-grade: the
  committed Lean gate in clean mode over a fresh archive of the default
  branch as committed at 2026-11-11T00:13:33Z, run from 01:00:38Z to
  01:15:30Z, exit 0, AUDIT PASS over 55 claims with 0 compiler axioms,
  and the self-test passed.
tags: []
sources: []
created: 2026-11-11T02:54:00Z
updated: 2026-11-11T03:54:09Z
---

# Clean Lean gate for L715's re-grade

A non-author run of the clean-checkout Lean gate on the default branch, for
the re-grade of L715. The runner wrote none of L715's statement,
proof or Lean development, and is not its reviewer or grader.

- **Date:** 2026-11-11. Started 01:00:38Z, ended 01:15:30Z (892 seconds).
- **Revision checked:** the default branch as committed at
  2026-11-11T00:13:33Z, its whole tree and its `lean/` subtree. Toolchain
  `leanprover/lean4:v4.34.1`; Mathlib at the revision that
  `lean/lake-manifest.json` pins, fetched with its binary cache.
- **Checkout:** a fresh detached worktree at that commit, with no tracked
  changes before or after the run. `gate.sh --clean` archives the revision
  into a new temporary directory and builds there, so no earlier build state
  is used.
- **Command:** `lean/scripts/gate.sh --clean <revision>` under
  `LEAN_NUM_THREADS=4` and `nice -n 19`, run by the runner's wrapper, which
  held the host's Lean build lock for the whole run.
- **Exit:** 0. `Build completed successfully (9555 jobs).` The run ends with
  `Lean clean gate passed.`
- **Axiom audit:** `audited 18101 constants in 624 modules, 55 claims, 0
  compiler axioms: AUDIT PASS`, checked against the committed
  `lean/Manifest.json`. L715's manifest row: claim `Collatz.L715.claim`,
  statement `Collatz.L715.coefficientPositive ∧ Collatz.L715.cutoffPositive ∧
  Collatz.L715.sharpCountingBound`, axioms `propext`, `Classical.choice`,
  `Quot.sound`, no compiler axioms.
- **Self-test:** all 19 refusal fixtures and the clean-corpus control passed;
  `SELFTEST PASS (stamp written)` in the clean directory.
- **Warnings:** 661 compiler and linter warnings, none fatal. 275 are in L715's
  modules: 172 deprecations, 43 `Try this` suggestions, 54 other linter notes,
  4 unevaluated large exponents in `Section8/ConstantsBridge.lean`, and 2
  notes that a `def` states a proposition.
- **Files:** the captured log, with the header and footer the figures above
  come from, and the runner's wrapper are kept outside the repository, since
  they name host paths and the launch command; the lines quoted above are
  copied from the log.
