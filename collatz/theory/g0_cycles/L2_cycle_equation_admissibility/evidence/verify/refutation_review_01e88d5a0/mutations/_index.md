---
name: theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations
desc: |
  The seven planted controls of the L2 review (report attack 11): one-line
  edits of the frozen evidence/main.py at 01e88d5a0, each filed as a
  unified diff with its rerun transcript at filing -- rho 1-indexed, the
  (c) upper bound loosened, rotation to the maximum, reversed word in the
  realizer scan, fixture check k >= 1 weakened to k >= 0, off-by-one in the
  formal orbit formula, lower-sharpness set swapped; six fail the check the
  report names and exit 1, the weakening stays green (Finding 3).
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/_index|..]]

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m1_rho_one_indexed.out|m1_rho_one_indexed.out]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m1_rho_one_indexed.patch|m1_rho_one_indexed.patch]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m2_upper_loosened.out|m2_upper_loosened.out]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m2_upper_loosened.patch|m2_upper_loosened.patch]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m3_rotate_to_max.out|m3_rotate_to_max.out]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m3_rotate_to_max.patch|m3_rotate_to_max.patch]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m4_reversed_word.out|m4_reversed_word.out]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m4_reversed_word.patch|m4_reversed_word.patch]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m5_weaken_a.out|m5_weaken_a.out]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m5_weaken_a.patch|m5_weaken_a.patch]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m6_formal_off_by_one.out|m6_formal_off_by_one.out]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m6_formal_off_by_one.patch|m6_formal_off_by_one.patch]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m7_lower_sharpness_swap.out|m7_lower_sharpness_swap.out]]: ...

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m7_lower_sharpness_swap.patch|m7_lower_sharpness_swap.patch]]: ...

***

The seven planted controls are the reviewer's (report attack 11; grade
section 3): one-line edits of the author evidence `evidence/main.py` as
frozen at `01e88d5a0`, each run in full mode with the repository root on
`PYTHONPATH`. Each `.patch` is the unified diff of the reviewer's copy
against the frozen file, so that the control is reconstructed rather than
stored as a second copy of the harness; at this filing each diff was applied
to the frozen file and the result compared byte for byte with the reviewer's
copy. Each `.out` is the transcript of the reconstructed control's rerun at
this filing in full mode (the reviewer's transcripts were not supplied with
the record; the report and the grade record the same exit codes and failing
checks). The frozen `evidence/main.py` is unchanged at this filing
(`git diff 01e88d5a0 -- <path>` empty), so a patch applies to the current
file as well. To reconstruct and run one control, from a scratch directory
with the repository root as `$ROOT` (the harness imports the shared
`tools` package, which the repository's environment supplies):

```sh
git -C "$ROOT" show 01e88d5a0:collatz/theory/g0_cycles/L2_cycle_equation_admissibility/evidence/main.py > main.py
patch main.py < "$ROOT"/collatz/theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/mutations/m1_rho_one_indexed.patch
uv run --no-sync --project "$ROOT" python main.py
```

Expected: exit 1 with the `FAILURES (... of 17 checks)` line of the
matching transcript, except `m5_weaken_a`, which exits 0. The edit and the
check each control makes fail:

- `m1_rho_one_indexed`: `rho_positions` reads 2^(q_i + 1) in place of
  2^(q_i); the four cycle-equation checks fail (4 of 17).
- `m2_upper_loosened`: the (c) upper bound doubled; `rho upper sharpness`
  fails at n = 1, k = 1 (1 of 17).
- `m3_rotate_to_max`: the positive fixture rotated to its maximum in place
  of its minimum; `minimum normalization on {1, 2}` fails (1 of 17).
- `m4_reversed_word`: the realizer scan compares the reversed true word;
  `integrality forces parity match` fails with 18 of 51 realizers faithful
  (1 of 17).
- `m5_weaken_a`: the fixture check `k >= 1` weakened to `k >= 0`; exit 0,
  `ALL CHECKS PASS (17 checks)`, the demonstration of Finding 3 (the fixture
  part of the (a)+(b) leg cannot fail).
- `m6_formal_off_by_one`: the formal orbit formula's numerator shifted by 1;
  `orbit formula (formal, random words)` fails on the first seeded word
  (1 of 17).
- `m7_lower_sharpness_swap`: the lower-sharpness test compares the position
  set with the all-last set in place of the all-first set;
  `rho lower sharpness` fails at n = 2, k = 1 (1 of 17).

The evidence program's own mutation leg (`rho + 1` breaks the cycle
equation on every fixture) passes under every control, as the transcripts
show.
