---
name: theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted
desc: |
  The seven planted controls of the L496 review as unified diffs against the
  frozen evidence util/first_dip.py at 4b32b39b7, each with its recorded
  full-mode output and liveness comparison: one-place edits to the ray
  threshold, the high-part lower bound, the piece bound, the merge-to-all
  test, the "v' must be 0" state and two level-18 ray thresholds -- three
  caught (exit 1), four uncaught (exit 0) and dead in range.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/_index|..]]

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M10_level18_one_class_shift.compare.log|M10_level18_one_class_shift.compare.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M10_level18_one_class_shift.log|M10_level18_one_class_shift.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M10_level18_one_class_shift.patch|M10_level18_one_class_shift.patch]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M10b_level18_fresh_ray_push.compare.log|M10b_level18_fresh_ray_push.compare.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M10b_level18_fresh_ray_push.log|M10b_level18_fresh_ray_push.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M10b_level18_fresh_ray_push.patch|M10b_level18_fresh_ray_push.patch]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M1_ray_threshold_no_plus_one.compare.log|M1_ray_threshold_no_plus_one.compare.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M1_ray_threshold_no_plus_one.log|M1_ray_threshold_no_plus_one.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M1_ray_threshold_no_plus_one.patch|M1_ray_threshold_no_plus_one.patch]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M2_floor_for_ceil_high_part.compare.log|M2_floor_for_ceil_high_part.compare.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M2_floor_for_ceil_high_part.log|M2_floor_for_ceil_high_part.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M2_floor_for_ceil_high_part.patch|M2_floor_for_ceil_high_part.patch]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M3_piece_bound_plus_one.compare.log|M3_piece_bound_plus_one.compare.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M3_piece_bound_plus_one.log|M3_piece_bound_plus_one.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M3_piece_bound_plus_one.patch|M3_piece_bound_plus_one.patch]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M5_merge_to_all_gap.compare.log|M5_merge_to_all_gap.compare.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M5_merge_to_all_gap.log|M5_merge_to_all_gap.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M5_merge_to_all_gap.patch|M5_merge_to_all_gap.patch]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M8_zero_state_as_all.compare.log|M8_zero_state_as_all.compare.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M8_zero_state_as_all.log|M8_zero_state_as_all.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/planted/M8_zero_state_as_all.patch|M8_zero_state_as_all.patch]]: ...

***

The seven planted controls of the report's attack 9, filed as unified diffs
against the frozen author evidence at `4b32b39b7` rather than as the mutated
copies the reviewer ran. Each `<name>.patch` changes one place in
`util/first_dip.py` (`util/dfa.py` and `main.py` are untouched by every
control); `<name>.log` is the full-mode output of the copy reconstructed from
that patch, and `<name>.compare.log` the output of `compare_mutant.py` on that
copy for the three rigs, both recorded at this filing (the reviewer's and the
grader's own runs were not captured to files; the report's attack 9 and the
grade's section 3 state each outcome, and every recorded output matches them).
To reconstruct a control, in an empty folder inside a clone:

```sh
E=collatz/theory/models_computation/L496_first_dip_automata/evidence
mkdir -p util
git show 4b32b39b7:$E/main.py > main.py
git show 4b32b39b7:$E/util/dfa.py > util/dfa.py
git show 4b32b39b7:$E/util/first_dip.py > util/first_dip.py
patch -p1 < <record folder>/planted/<name>.patch
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py
PYTHONDONTWRITEBYTECODE=1 python3 <record folder>/compare_mutant.py . 3 1 18
PYTHONDONTWRITEBYTECODE=1 python3 <record folder>/compare_mutant.py . 3 -1 18
PYTHONDONTWRITEBYTECODE=1 python3 <record folder>/compare_mutant.py . 5 1 12
```

`main.py` imports `tools` from the repository root, which is what `PYTHONPATH`
supplies; the repository's `.venv` has what `tools` needs. `compare_mutant.py`
loads the pristine modules from the card's `evidence/` folder and the mutated
ones from the folder named, and prints `DEAD in range` or the levels at which
the F_j languages differ with a witness integer and both minimal sizes; it
exits 0 either way. Its first line names the folder it was given: the filed
`<name>.compare.log` files were recorded on copies in folders named `M1` ...
`M10b` and so begin `mutant M1` ... `mutant M10b`, where the lines above, run
inside the reconstruction folder, begin `mutant .`; the comparison itself is
the lines that follow.

| Control | Edit in `util/first_dip.py` | Full mode | Liveness |
|---|---|---|---|
| `M1_ray_threshold_no_plus_one` | ray threshold `rho_n // d` in place of `rho_n // d + 1` | FAIL (5 of 26: (3,+1) C11 and C12; (5,+1) C11, C12 and sizes), exit 1 | live at (3,+1) level 2 (n = 1 accepted) and (5,+1) levels 5 and 7; dead at (3,-1) |
| `M2_floor_for_ceil_high_part` | high-part lower bound `(lo - t) // 2` in place of `(lo - t + 1) // 2` | uncaught, exit 0 | dead in range on all three rigs (`lo >= 2` never occurs within the horizons) |
| `M3_piece_bound_plus_one` | piece bound `-(rho_n // (-d))` in place of `-(rho_n // (-d)) - 1` | FAIL (5 of 26: (3,-1) C11, C12 and sizes; DC1 h all ones; DC1 size-difference levels), exit 1 | live at (3,-1) levels 1, 3 and 11; dead at b = +1, where no piece exists |
| `M5_merge_to_all_gap` | merge-to-all test `up >= lo - 2` in place of `up >= lo - 1` | uncaught, exit 0 | dead in range on all three rigs |
| `M8_zero_state_as_all` | the "v' must be 0" state returned as the accept-all state (`hb.A1`/`hb.A0`) in place of `Z1`/`Z0` | uncaught, exit 0 | dead in range on all three rigs |
| `M10_level18_one_class_shift` | the level-18 ray threshold of class `0x2ABCD` raised by 2^40 when that class is fresh | uncaught, exit 0 | dead in range on all three rigs |
| `M10b_level18_fresh_ray_push` | the first fresh level-18 ray threshold the sweep meets raised by 2^18 | FAIL (3 of 26: (3,+1) sizes; (3,+1) \|B_18\|min = 645; (3,-1) C12), exit 1 | live at (3,+1) level 18 (n = 131,311; size 567 -> 573) and (3,-1) level 18 (n = 65; size 568 unchanged); dead at (5,+1) |

M1 and M3 are caught by legs that read the automata (C11's emptiness
decisions, C12's oracle, the size tables, DC1). M10b is the control behind
finding 1: a live single-class error at the top level passes C9, C10, C11, C13
and the (3,+1) C12 oracle and is caught at (3,+1) only by the size table and
the `|B_18|min` line, which the same code produced; at (3,-1), where the same
mutation moves F_18 at n = 65, the C12 oracle catches it, as the grade's
section 3 records. The four uncaught controls are dead mutations, not harness
misses: `compare_mutant.py` shows each leaves every F_j language identical to
the pristine one within the horizons.
