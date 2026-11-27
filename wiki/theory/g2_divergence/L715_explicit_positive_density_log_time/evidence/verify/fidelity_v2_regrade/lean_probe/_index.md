---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe
desc: |
  The grader's Lean probe for L715's fidelity grade: GradeProbe.lean,
  which compiles the subject's Core, Constants and Statement files and
  proves the statement equivalent to a transcription of the statement
  field and the constants equal to a transcription of Section 8; the six
  mutation legs under mutations/, each required to fail; the runner
  script; and the captured output, the probe passing and every mutation
  failing.
tags: []
sources: []
created: 2026-11-11T02:54:00Z
updated: 2026-11-11T03:04:35Z
---

# theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/_index|..]]

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/GradeProbe.lean|GradeProbe.lean]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/mutations/_index|mutations/]]: The six mutation legs of the grader's Lean probe for L715, each changing
one clause and each required to fail: the clock 262/25, the inclusive
upper end n <= X, the shortcut map, E* and L* swapped, the seed
generation index inside q, and natural division in c; all six fail at
the step that clause controls, as the probe's captured output shows.

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/run_probe.sh|run_probe.sh]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/run_probe_output.txt|run_probe_output.txt]]: ...

***

`run_probe.sh` compiles the subject's statement-side modules with the
pinned toolchain against a prebuilt Mathlib at the pinned revisions,
elaborates `GradeProbe.lean`, which must succeed, and each file under
`mutations/`, each of which must fail; `run_probe_output.txt` is its
captured output. The grade's Section 6 states what each part proves.
