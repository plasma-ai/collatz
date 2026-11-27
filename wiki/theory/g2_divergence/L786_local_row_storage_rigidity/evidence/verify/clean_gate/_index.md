---
name: theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/clean_gate
desc: |
  The non-author clean gate of 2026-11-04 for L786, L12 and L760: the
  committed Lean gate in clean mode over a fresh archive of the whole lean/
  tree of the change that replaced the three claims' Lean proofs with
  shorter ones, as committed at 2026-11-04T22:23:03Z, exit 0, AUDIT PASS
  over 139 claims with 0 compiler axioms and the committed self-test stamp
  matched; the receipt, the captured log and the wrapper.
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-11T19:42:53Z
---

# theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/clean_gate

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/_index|..]]

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/clean_gate/clean_gate.json|clean_gate.json]]: ...

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/clean_gate/clean_gate_log.txt|clean_gate_log.txt]]: ...

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/clean_gate/run_clean_gate_sh.txt|run_clean_gate_sh.txt]]: ...

***

This record is the non-author clean gate of L786, L12 and L760 on the whole
`lean/` tree of the change that replaced the three claims' Lean proofs with
shorter ones, as committed at 2026-11-04T22:23:03Z: the declarations
`Collatz.L786.statement` and `Collatz.L786.claim`, `Collatz.L12.statement` and
`Collatz.L12.claim`, and `Collatz.L760.statement` and `Collatz.L760.claim`;
the 770 modules that `lean/Manifest.json` lists with its 139 claim rows; and the
toolchain files `lean/lean-toolchain` (`leanprover/lean4:v4.34.1`),
`lean/lakefile.toml` and `lean/lake-manifest.json`, which pins Mathlib's
revision. It is filed once, here, and the L12 and L760 fidelity filing pages
and verify indexes cite it by path. The files filed here:
[clean_gate.json](clean_gate.json), the non-author runner's clean-gate receipt;
[clean_gate_log.txt](clean_gate_log.txt), the gate's captured streams with the
runner's header and trailer; and [run_clean_gate_sh.txt](run_clean_gate_sh.txt),
the runner's wrapper, filed under a name the wiki tooling admits. The captured
log keeps every stream line verbatim; its header and trailer name the checked
source by the time of its commit and describe the revisions in brackets, and
the wrapper describes its revision and worktree the same way.

## Native validation

The receipt and the log record `/bin/bash lean/scripts/gate.sh --clean`, run
under `LEAN_NUM_THREADS=4` and `nice -n 10` on a fresh `git archive` of the
checked source's `lean/` tree, from 2026-11-04T22:30:17Z to 22:58:21Z (1684 s):
whole-shell exit 0; the dependency fetch and the Mathlib cache passed; "Build
completed successfully (9701 jobs)." (log line 3525), every one of the 770
modules built, the statement and proof modules of L786 at lines 176 and 475,
of L12 at lines 174 and 471 and of L760 at lines 332 and 1406; "audited 32286
constants in 770 modules, 139 claims, 0 compiler axioms: AUDIT PASS" (line
3526); "Lean gate passed." (line 3527), after the committed self-test stamp
matched; the refusal suite's 20 cases and "SELFTEST PASS (stamp written)"
(line 3548), the stamp written inside the temporary archive; and "Lean clean
gate passed." (line 3549). Per-leg exit codes are inferred from the gate's
`set -euo pipefail` source and the located markers.

The streams carry 977 warning diagnostics from 166 modules: 713 deprecations
(44 of deprecated Mathlib imports, the rest of deprecated lemma names), 260
linter notes and 4 notes that an exponent exceeds the evaluation threshold. Of
the three claims' modules only L786's `Proof.lean` carries warnings (25
deprecations and 13 linter notes). None is an error, and none fails the build,
the audit or the gate.

No Lean build lock was taken: before launch no other gate, `lake build` or cache
fetch was running, and editor language servers ran beside it. No process watch
ran; a free-space sampler ran and is not filed. The runner's worktree was
checked out at the checked source itself, with no tracked change before or
after the run; the gate archives the checked source's `lean/` tree from the
repository's object store, so no file of that worktree entered the archive.
The runner authored none of this repository's Lean mathematics or audit logic
and not the checked change.

An earlier run of the same wrapper, from 2026-11-04T22:24:52Z to 22:28:38Z,
exited 1 when the host volume ran out of space during the build, with no
diagnostic from the Lean sources; the receipt records it and rests on the
second run only. Its log, which the receipt names, is not filed: it prints a
private temporary path and the worktree's revision, and the receipt states
its facts. The receipt was written before filing: its `log_bytes` counts the
log as captured, before the header and trailer's three revision values were
replaced by the bracketed descriptions the receipt prescribes; no stream line
changed.

The proofs are kernel-only on this tree: the L786, L12 and L760 rows of
`lean/Manifest.json` list the axioms `propext`, `Classical.choice` and
`Quot.sound` and an empty `compiler` list, the manifest's top-level `compiler`
array is empty, and the audit line reports 0 compiler axioms.

## What the gate supports

Each of the three cards' grades, filed with its whole-statement fidelity audit
in the folder `evidence/verify/statement_fidelity/` of its card, asserted tier 2
on the tree this gate ran on: the `lean/` tree of the commit of
2026-11-04T22:23:03Z, the frozen subject of all three reviews. The cards do not
take that assertion and stay at their recorded tiers, L786 and L760 at tier 0
and L12 at tier 1: this gate checked that tree before it landed, and promotion
waits for a non-author clean gate (`lean/scripts/gate.sh --clean`) of the tree
as landed. A clean gate checks the committed environment independently; it does
not replace the statement-fidelity review and awards no standing by itself. The
receipt asserts no tier. Its `role` field, which names the gate as validation
evidence for the tier-2 standing of the three claims, stands as filed.
