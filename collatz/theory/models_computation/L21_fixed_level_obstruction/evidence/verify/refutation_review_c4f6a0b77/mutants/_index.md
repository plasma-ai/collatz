---
name: theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants
desc: |
  The ten planted controls of the L21 review as unified diffs against the
  frozen evidence main.py at c4f6a0b77, each with its recorded full-mode
  output: two wrong anchors, a non-strict and an off-by-one survival test,
  the threshold shifted down and up, a wrong DFS rho recurrence, a shifted
  Beatty check, a parent-level DFS survival test and an append-1 survival
  override -- seven caught (exit 1), three uncaught (exit 0), the uncaught
  ones mathematical no-ops or below the straddle leg's resolution.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-09-18T14:16:56Z
---

# theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/_index|..]]

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m10_skip_survival_on_append1.log|m10_skip_survival_on_append1.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m10_skip_survival_on_append1.patch|m10_skip_survival_on_append1.patch]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m1_anchor_off_by_one.log|m1_anchor_off_by_one.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m1_anchor_off_by_one.patch|m1_anchor_off_by_one.patch]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m2_truncation_digits.log|m2_truncation_digits.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m2_truncation_digits.patch|m2_truncation_digits.patch]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m3_nonstrict_survival.log|m3_nonstrict_survival.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m3_nonstrict_survival.patch|m3_nonstrict_survival.patch]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m4_child_plus_one.log|m4_child_plus_one.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m4_child_plus_one.patch|m4_child_plus_one.patch]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m5_threshold_minus_one.log|m5_threshold_minus_one.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m5_threshold_minus_one.patch|m5_threshold_minus_one.patch]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m6_threshold_plus_one.log|m6_threshold_plus_one.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m6_threshold_plus_one.patch|m6_threshold_plus_one.patch]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m7_rho_recurrence.log|m7_rho_recurrence.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m7_rho_recurrence.patch|m7_rho_recurrence.patch]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m8_beatty_check.log|m8_beatty_check.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m8_beatty_check.patch|m8_beatty_check.patch]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m9_dfs_parent_level.log|m9_dfs_parent_level.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/m9_dfs_parent_level.patch|m9_dfs_parent_level.patch]]: ...

***

The ten planted controls of the report's attack 12, filed as unified diffs
against the frozen author evidence at `c4f6a0b77` rather than as the mutated
copies the reviewer ran. Each `<name>.patch` changes one line of `main.py`;
`<name>.log` is the full-mode output of the copy reconstructed from that
patch, recorded at this filing (the reviewer's and the grader's own runs were
not captured to files; the report's attack 12 and the grade's section 3 state
each outcome, and every recorded output matches them). To reconstruct a
control, in an empty folder inside a clone:

```sh
git show c4f6a0b77:collatz/theory/models_computation/L21_fixed_level_obstruction/evidence/main.py > main.py
patch -p1 < <record folder>/mutants/<name>.patch
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py
```

`main.py` imports `tools` from the repository root, which is what
`PYTHONPATH` supplies; the repository's `.venv` has what `tools` needs.
`planted_control.sh` in the record folder does the same for all ten controls
from its own mutation list, in a temporary folder, and prints one verdict line
per control.

| Control | Edit | Full mode |
|---|---|---|
| `m1_anchor_off_by_one` | `N3_ANCHORS`: N3(20) recorded as 27329 in place of 27328 | FAIL (2 of 17: the N3(20) anchor and its truncation), exit 1 |
| `m2_truncation_digits` | `N3_ANCHORS`: the N3(40) truncation numerator 582335 in place of 582334 | FAIL (1 of 17: the N3(40) truncation), exit 1 |
| `m3_nonstrict_survival` | DP survival test `>=` in place of `>` | uncaught, exit 0: a mathematical no-op, since 3^a = 2^j has no solution for j >= 1 |
| `m4_child_plus_one` | DP survival tested at level j + 1 in place of j | FAIL (9 of 17: both N3 anchors, nonemptiness, the append-1 dip law, the Beatty set, both N5 anchors, the census and the parent-level probe), exit 1 |
| `m5_threshold_minus_one` | threshold `rho // d` in place of `rho // d + 1` | FAIL (1 of 17: the straddle leg), exit 1 |
| `m6_threshold_plus_one` | threshold `rho // d + 2` in place of `rho // d + 1` | uncaught, exit 0: Finding 3, N_p is never itself a class member to j = 16, so the straddle leg resolves the threshold only to the class spacing 2^j |
| `m7_rho_recurrence` | DFS rho recurrence `3 rho + 2^(j+1)` in place of `3 rho + 2^j` | crash at the DFS divisibility assertion, exit 1, no FAIL line |
| `m8_beatty_check` | the Beatty set in the check shifted to `bit_length(3^a) + 1` | FAIL (1 of 17: realized levels against the Beatty set), exit 1 |
| `m9_dfs_parent_level` | DFS survival tested at the parent level j in place of j + 1 | FAIL (1 of 17: the first-dip census against the DP prediction), exit 1 |
| `m10_skip_survival_on_append1` | DP keeps every append-1 child whether or not it survives | uncaught, exit 0: a no-op, since append-1 never dips (Finding 4) |

Every catch is by a leg that reads the computation: the anchors by the count
and truncation checks, `m4` by nearly every leg, `m5` by the straddle leg,
`m7` by the DFS's own divisibility assertion, `m8` by the Beatty leg and `m9`
by the census leg; the two legs the report calls decorative (Finding 4) catch
nothing, as expected. At this filing all ten controls were reconstructed by
the lines above and run in full mode from the repository root with Python
3.13: exit codes and FAIL lines as tabled, and `planted_control.sh` printed
the same verdicts. Each patch was checked to apply to
`git show c4f6a0b77:<path>` and to change one line. In `m7_rho_recurrence.log`
the temporary folder named in the traceback is written `<work folder>`.
