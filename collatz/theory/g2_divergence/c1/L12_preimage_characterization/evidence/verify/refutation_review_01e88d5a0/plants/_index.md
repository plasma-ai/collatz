---
name: theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/plants
desc: |
  The six planted controls of the L12 review: copies of the frozen
  evidence/main.py at 01e88d5a0, each with one line changed (a wrong
  branch residue, a swapped mod-18 table, a wrong map, a short scan, a
  shifted odd element, odd n dropped from the scan), each exiting 1 in
  quick mode; five are caught by the set-equality leg alone and one by the
  table leg alone.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/plants

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/_index|..]]

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/plants/plant_A_branch_residue.py|plant_A_branch_residue.py]]: ...

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/plants/plant_B_table.py|plant_B_table.py]]: ...

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/plants/plant_C_wrong_map.py|plant_C_wrong_map.py]]: ...

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/plants/plant_D_short_scan.py|plant_D_short_scan.py]]: ...

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/plants/plant_E_shifted_odd.py|plant_E_shifted_odd.py]]: ...

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/plants/plant_F_drop_odd_scan.py|plant_F_drop_odd_scan.py]]: ...

***

The six planted controls of the report's attack 8 (section (d)), filed as
the mutated copies the reviewer ran: each `plant_<X>_<name>.py` is the
frozen `evidence/main.py` at `01e88d5a0` with one line changed, and
`diff` against the committed `evidence/main.py` three folders up
(unchanged since `01e88d5a0`) shows exactly that line. Each plant imports
`tools` from the repository root, as the evidence does. From this folder:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 plant_<X>_<name>.py --quick
```

| Control | Edit | Quick mode |
|---|---|---|
| `plant_A_branch_residue` | closed-form branch residue `(3 + b) % 6` changed to `b % 6` (1 mod 6 for C) | FAIL on both set-equality checks (C and cousin), exit 1 |
| `plant_B_table` | the mod-18 table's second and third entries swapped (for C, 10 -> 5 and 16 -> 3) | FAIL on both mod-18 table checks, exit 1 |
| `plant_C_wrong_map` | scanned map `c_step(n, b=b)` changed to `c_step(n, b=3 * b)` (3n+3 for C) | FAIL on both set-equality checks, exit 1 |
| `plant_D_short_scan` | forward scan shortened from `n <= 2 * bound` to `n <= bound` | FAIL on both set-equality checks, exit 1 |
| `plant_E_shifted_odd` | closed-form odd element `(m - b) // 3` shifted to `(m - b) // 3 + 2` | FAIL on both set-equality checks, exit 1 |
| `plant_F_drop_odd_scan` | odd n dropped from the scan (`and n % 2 == 0` added to the image filter) | FAIL on both set-equality checks, exit 1 |

Plants A, C, D, E and F are caught by the set-equality leg alone while the
other three legs print `[ok]`; plant B is caught by the table leg alone.
This is the report's Finding 1: legs 2 to 4 are computed from the closed
form and the constants, so a corrupted relation reaches only leg 1, which
binds the closed form to the recomputed relation for every m first. The
grader diffed every plant against the author program and reran each, and
at this filing all six ran from the repository root with the repository's
`.venv` (Python 3.12) and exited 1 with exactly this pattern
(`FAILURES (2 of 8 checks)` each).
