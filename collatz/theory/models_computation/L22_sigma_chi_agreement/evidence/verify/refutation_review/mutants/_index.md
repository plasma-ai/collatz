---
name: theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants
desc: |
  The nine planted controls of the L22 review as unified diffs against the
  frozen evidence main.py as of 2026-09-18: the audit at the literal least
  member, a wrong rho recurrence, a non-strict survival test, an off-by-one
  total, a flipped parity bit, a scan from n = 1, an audit stopping at level
  29, level 29 dropped silently, and the audited member one period below
  n_min -- seven caught (exit 1), two uncaught (exit 0), the uncaught ones
  mathematical no-ops.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T22:10:39Z
---

# theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/_index|..]]

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants/M1_literal_least_member.patch|M1_literal_least_member.patch]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants/M2_rho_recurrence_off.patch|M2_rho_recurrence_off.patch]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants/M3_survival_ge.patch|M3_survival_ge.patch]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants/M4_total_off_by_one.patch|M4_total_off_by_one.patch]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants/M5_parity_flipped.patch|M5_parity_flipped.patch]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants/M6_scan_includes_1.patch|M6_scan_includes_1.patch]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants/M7_audit_only_to_29.patch|M7_audit_only_to_29.patch]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants/M8_drop_level_29_silently.patch|M8_drop_level_29_silently.patch]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants/M9_least_member_plus_one_class.patch|M9_least_member_plus_one_class.patch]]: ...

***

The nine planted controls of the report's attack 7, filed as unified diffs
against the frozen author evidence as of 2026-09-18 rather than as the
mutated copies the reviewer ran. Each `<name>.patch` changes one line of
`main.py`; the outcome of each control is recorded in `mutations.log` in the
record folder, the output of `mutations.py` at this filing (the reviewer's
and the grader's own runs were not captured to files; the report's attack 7
and the grade's section 3 state each outcome, and the recorded output
matches them). The committed `evidence/main.py` is byte-identical to the
frozen text of 2026-09-18 (checked on 2026-10-02), so a control is
reconstructed from the tree. In an empty folder inside a clone:

```sh
cp <repository root>/collatz/theory/models_computation/L22_sigma_chi_agreement/evidence/main.py main.py
patch -p1 < <record folder>/mutants/<name>.patch
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py --quick
```

with `--quick` dropped for the three full-mode controls (`M4`, `M7`, `M8`).
`main.py` imports `tools` from the repository root, which is what
`PYTHONPATH` supplies; the repository's `.venv` has what `tools` needs.
`mutations.py` in the record folder does the same for all nine controls from
its own mutation list, in a temporary folder, and prints one block per
control with the exit code and the failing check names.

| Control | Edit | Mode | Outcome |
|---|---|---|---|
| `M1_literal_least_member` | the audited member is the literal least member (`res2 >= 1` in place of `res2 > 1`) | quick | FAIL (2 of 10: every margin positive; the level-2 anchor), exit 1 |
| `M2_rho_recurrence_off` | rho recurrence `3 rho + 2^j + 2` in place of `3 rho + 2^j` | quick | FAIL (4 of 10: every margin positive; the level-2 and level-18 anchors; the tight point), exit 1 |
| `M3_survival_ge` | survival test `>=` in place of `>` | quick | uncaught, exit 0: a mathematical no-op, since 3^a = 2^j has no solution for j >= 1 |
| `M4_total_off_by_one` | `TOTAL_AT_30 = 1166058` in place of 1166059 | full | FAIL (1 of 12: the total at 30), exit 1 |
| `M5_parity_flipped` | the parity bit read off 3^a r + rho flipped | quick | FAIL (4 of 10: the level-1, level-2 and level-18 anchors; the tight point; the DP-count identity passes), exit 1 |
| `M6_scan_includes_1` | whole-number scan from n = 1 in place of n = 2 | quick | FAIL (1 of 10: the scan, sigma(1) undefined against chi(1) = 2), exit 1 |
| `M7_audit_only_to_29` | full-mode audit to level 29 in place of 30 | full | uncaught, exit 0 (11 checks): level 30 is dipless, so the class set is identical and the total-at-30 check is skipped for jmax < 30 |
| `M8_drop_level_29_silently` | level 29 dropped from the enumeration | full | FAIL (4 of 12: the DP identity; the realized level set; the total; the level-29 anchor), exit 1 |
| `M9_least_member_plus_one_class` | the audited member one period 2^j below n_min | quick | FAIL (4 of 10: every margin positive; the level-1, level-2 and level-18 anchors), exit 1 |

Every catch is by a leg that reads the computation: the margin and anchor
checks catch the threshold and rho mutations, the total and DP-identity
checks the dropped level and the wrong constant, the scan the excluded point
n = 1; `M5` shows that the anchors and the tight point, not the DP-count
identity, carry the teeth against wrong residues, as the report says. At this
filing all nine controls were run by `mutations.py` from the frozen `main.py`
with the repository's `.venv` (Python 3.12): exit codes and failing checks as
tabled, and `mutations.py` ended `MUTATION SUITE AS EXPECTED`. Each patch was
checked to apply to `<path>` as it stood on 2026-09-18, to change one line,
and to match the corresponding entry of the script's mutation list.
