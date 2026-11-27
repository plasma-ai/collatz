---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/clean_gate
desc: |
  The non-author clean gate of 2026-10-13 for L715: the committed Lean gate in
  clean mode over a fresh archive of the whole lean/ tree of the change that
  moved the project to Lean v4.34.1, as committed at 2026-10-13T20:18:11Z,
  exit 0, AUDIT PASS over 32 claims with 0 compiler axioms and the committed
  self-test stamp matched; the receipt, the captured log and the wrapper.
tags: []
sources: []
created: 2026-10-13T20:38:04Z
updated: 2026-10-31T20:50:13Z
---

# theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/clean_gate

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/_index|..]]

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/clean_gate/clean_gate.json|clean_gate.json]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/clean_gate/clean_gate_log.txt|clean_gate_log.txt]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/clean_gate/run_clean_gate_sh.txt|run_clean_gate_sh.txt]]: ...

***

This record is the non-author clean gate of L715 on the whole `lean/` tree of
the change that moved the Lean project to Lean v4.34.1, as committed at
2026-10-13T20:18:11Z: the declarations `Collatz.L715.statement` and
`Collatz.L715.claim`, the 556 modules that `lean/Manifest.json` lists with its
32 claim rows, and the toolchain files `lean/lean-toolchain`
(`leanprover/lean4:v4.34.1`), `lean/lakefile.toml` and
`lean/lake-manifest.json`, which pins Mathlib at its `v4.34.1` tag. The files
filed here: [clean_gate.json](clean_gate.json), the non-author runner's
clean-gate receipt; [clean_gate_log.txt](clean_gate_log.txt), the gate's
captured streams with the runner's header and trailer; and
[run_clean_gate_sh.txt](run_clean_gate_sh.txt), the runner's wrapper, filed
under a name the wiki tooling admits. The captured log keeps every stream line
verbatim; its header and trailer name the checked source by the time of its
commit and describe the revisions in brackets, and the wrapper describes its
revision, worktree and lock directory the same way.

## Native validation

The receipt and the log record `/bin/bash lean/scripts/gate.sh --clean`, run
under `LEAN_NUM_THREADS=4` and `nice -n 10` on a fresh `git archive` of the
checked source's `lean/` tree, from 2026-10-13T20:24:59Z to 20:34:43Z (584 s; no
memory sampler ran): whole-shell exit 0; the dependency fetch and the Mathlib
cache passed; "Build completed successfully (9487 jobs)." (log line 1922), every
one of the 556 modules built, the claim's statement module as job 9031
(line 385) and its proof module as job 9486 (line 1921); "audited 11314
constants in 556 modules, 32 claims, 0 compiler axioms: AUDIT PASS" (line 1923);
and "Lean gate passed." (line 1924), after the committed self-test stamp
matched. Per-leg exit codes are inferred from the gate's `set -euo pipefail`
source and the located markers.

The streams carry 404 warning diagnostics from 139 modules: 286 deprecations
(44 of deprecated Mathlib imports, the rest of deprecated lemma names), 114
linter notes and 4 notes that an exponent exceeds the evaluation threshold.
None is an error, and none fails the build, the audit or the gate.

The run was serialized by the host's Lean build lock, which full Lean builds on
the host take before they start: the wrapper took it before launch and held it
until exit. No preflight reading was retained and no process watch ran. The
runner's worktree was checked out at another revision, with no tracked change
before or after the run; the gate archives the checked source's `lean/` tree
from the repository's object store, so no file of that worktree entered the
archive. The runner authored none of this repository's Lean mathematics or
audit logic.

The proof is kernel-only on this tree: the L715 row of `lean/Manifest.json`
lists the axioms `propext`, `Classical.choice` and `Quot.sound` and an empty
`compiler` list, the manifest's top-level `compiler` array is empty, and the
audit line reports 0 compiler axioms.

## What the gate supports

This gate is the non-author clean gate of the Lean v4.34.1 tree for L715. The
card's tier-2 warrant rests on the graded fidelity account filed beside this
folder (`fidelity_v2_report.md` and `fidelity_v2_graded.md`) and its filing
gate over the tree of 2026-09-07T16:43:09Z. On this tree the L715 row of
`lean/Manifest.json` keeps its statement fingerprints, but its surface gained
the boundary entry `PProd`, which Lean v4.34.1 records from projection nodes in
three structural-recursion helpers. So coverage of this tree waits until a
fresh grade, or a filed decision applying that grade, re-binds the warrant; such
a re-binding cites this gate. The gate meets the remedy for the toolchain and
Mathlib pin change. A clean gate checks the committed environment
independently; it does not replace the fidelity review and awards no standing
by itself. The receipt asserts no tier.
