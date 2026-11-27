---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/mutations
desc: |
  The six mutation legs of the grader's Lean probe for L715, each changing
  one clause and each required to fail: the clock 262/25, the inclusive
  upper end n <= X, the shortcut map, E* and L* swapped, the seed
  generation index inside q, and natural division in c; all six fail at
  the step that clause controls, as the probe's captured output shows.
tags: []
sources: []
created: 2026-11-11T02:54:00Z
updated: 2026-11-11T03:04:35Z
---

# theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/mutations

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/_index|..]]

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/mutations/MutClock262.lean|MutClock262.lean]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/mutations/MutNaturalDivisionC.lean|MutNaturalDivisionC.lean]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/mutations/MutSeedGenerationIndex.lean|MutSeedGenerationIndex.lean]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/mutations/MutShortcutMap.lean|MutShortcutMap.lean]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/mutations/MutSwapEL.lean|MutSwapEL.lean]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/mutations/MutUpperEndInclusive.lean|MutUpperEndInclusive.lean]]: ...

***

Each file restates one clause of the statement with a single change and
must fail to elaborate; the grade's Section 6 lists the six changes, and
`../run_probe_output.txt` shows each failing at the step that clause
controls.
