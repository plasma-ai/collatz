---
name: theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls
desc: |
  The ten planted controls of the L68 review at 5d7790ed9 as unified diffs
  against the frozen evidence, each changing one line of util/ndk.py
  (eight) or main.py (two), beside the reviewer's recorded outcome of each
  cut from planted_controls_run.txt: six caught with exit 1 (recorded
  N3(19) off by one, the dead sink dropped, U off by one, lo with floor,
  the rho recurrence sign, the diff constant 2047) and four passing with
  exit 0 as mathematically equivalent rewrites.
tags: []
sources: []
created: 2026-09-19T03:00:00Z
updated: 2026-09-19T03:00:00Z
---

# theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/_index|..]]

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/classify_residue_zero_rep_as_zero.out|classify_residue_zero_rep_as_zero.out]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/classify_residue_zero_rep_as_zero.patch|classify_residue_zero_rep_as_zero.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/dp_alive_rule_ge.out|dp_alive_rule_ge.out]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/dp_alive_rule_ge.patch|dp_alive_rule_ge.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/drift_ge_instead_of_gt_expand.out|drift_ge_instead_of_gt_expand.out]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/drift_ge_instead_of_gt_expand.patch|drift_ge_instead_of_gt_expand.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/firstdip_lo_floor_instead_of_ceil.out|firstdip_lo_floor_instead_of_ceil.out]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/firstdip_lo_floor_instead_of_ceil.patch|firstdip_lo_floor_instead_of_ceil.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/minimal_sizes_drop_dead_sink.out|minimal_sizes_drop_dead_sink.out]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/minimal_sizes_drop_dead_sink.patch|minimal_sizes_drop_dead_sink.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/partition_diff_2047.out|partition_diff_2047.out]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/partition_diff_2047.patch|partition_diff_2047.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/piece_U_off_by_one.out|piece_U_off_by_one.out]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/piece_U_off_by_one.patch|piece_U_off_by_one.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/piece_members_rep_positive_only_least.out|piece_members_rep_positive_only_least.out]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/piece_members_rep_positive_only_least.patch|piece_members_rep_positive_only_least.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/recorded_N3_19_off_by_one.out|recorded_N3_19_off_by_one.out]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/recorded_N3_19_off_by_one.patch|recorded_N3_19_off_by_one.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/rho_recurrence_sign_flip.out|rho_recurrence_sign_flip.out]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/controls/rho_recurrence_sign_flip.patch|rho_recurrence_sign_flip.patch]]: ...

***

**What these are.** Each `<name>.patch` is the unified diff of one planted
control of the report's attack 12 against the frozen author evidence at
`5d7790ed9` (byte-identical to the committed evidence at this filing), with
the headers `--- a/<file>` and `+++ b/<file>`: eight change one line of
`evidence/util/ndk.py`, two (`recorded_N3_19_off_by_one`,
`partition_diff_2047`) one line of `evidence/main.py`. `<name>.out` beside
it is the reviewer's recorded outcome of that control, cut verbatim from
`planted_controls_run.txt` in the parent folder: the runner's header line
with the mode and the exit code, the summary line `main.py` printed, and one
`FAIL:` line per failing check; the ten sections together are the whole
transcript (38 lines). The reviewer made the controls as one-substitution
copies of the evidence with `planted_controls.py` in the parent folder
(whose `CONTROLS` list is the same ten edits) and ran each in full mode, or
`--quick` for the four marked quick below. The diffs were made at
preparation by `diff -u` of the frozen file against the reviewer's copy, and
each reconstruction was checked byte-identical to that copy at preparation
and again at this filing.

**Reconstruction.** In an empty folder inside a clone:

```sh
E=collatz/theory/models_computation/L68_congruence_covering_partition/evidence
mkdir util
git show 5d7790ed9:$E/main.py > main.py
git show 5d7790ed9:$E/util/dfa.py > util/dfa.py
git show 5d7790ed9:$E/util/ndk.py > util/ndk.py
patch -p1 < <record folder>/controls/<name>.patch
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py
```

with `--quick` appended for `minimal_sizes_drop_dead_sink`,
`partition_diff_2047`, `dp_alive_rule_ge` and
`classify_residue_zero_rep_as_zero`. `main.py` imports `tools` from the
repository root, which `PYTHONPATH` supplies; the repository's `.venv` has
what `tools` needs. `planted_controls.py` does the same for all ten: it
copies the card's `evidence/` folder (without `verify/`) into a temporary
folder once per control, applies each substitution from its own list, runs
`main.py` with the repository root on `PYTHONPATH`, and prints one section
per control in the form of the `.out` files:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 <record folder>/planted_controls.py
```

The control in each, by the line of the frozen file it changes:

- `recorded_N3_19_off_by_one.patch`, `main.py` line 86: `N3_RECORDED` reads
  `14991` at k = 19; full mode; caught, exit 1, 1 failure (the (3, +1)
  survivor-count leg).
- `minimal_sizes_drop_dead_sink.patch`, `util/ndk.py` line 181: the minimal
  size reads `sizes.append(total)`, dropping the dead sink; quick mode;
  caught, exit 1, 5 failures (the |ND_k|min sequences of (3, +1) and (3, -1)
  and the Moore cross-check of every rig).
- `piece_U_off_by_one.patch`, `util/ndk.py` line 292: the piece bound reads
  `U = -(rn // (-d))`; full; caught, exit 1, 4 failures (the (3, -1)
  inventory, comparison counts, never-dipped and member-side legs).
- `drift_ge_instead_of_gt_expand.patch`, `util/ndk.py` line 56: the drift
  test in `expand` reads `>=`; full; passes, exit 0, 43 checks -- a
  mathematically equivalent rewrite, 2^j = m^a being impossible for j >= 1.
- `firstdip_lo_floor_instead_of_ceil.patch`, `util/ndk.py` line 103: `lo`
  reads `max(0, (nthr - cc) // two_j1)`, a floor in place of the ceiling;
  full; caught, exit 1, 2 failures (both first-dip lo attainer legs).
- `rho_recurrence_sign_flip.patch`, `util/ndk.py` line 265: the rho
  recurrence reads `rn = m * rc - b * size`; full; caught, exit 1, 5
  failures (the two b = +1 layer-2 legs and the (3, -1) inventory,
  comparison-count and member-side legs).
- `partition_diff_2047.patch`, `main.py` line 108: `PARTITION_DIFF` reads
  `2047` at k = 12; quick; caught, exit 1, 1 failure (DC2).
- `dp_alive_rule_ge.patch`, `util/ndk.py` line 202: the DP drift test reads
  `>=`; quick; passes, exit 0, 42 checks -- equivalent, as above.
- `piece_members_rep_positive_only_least.patch`, `util/ndk.py` line 295:
  `least = cc` without the c = 0 substitution; full; passes, exit 0, 43
  checks -- equivalent, since the class of 0 never has d < 0.
- `classify_residue_zero_rep_as_zero.patch`, `util/ndk.py` line 119:
  `classify_residue` simulates the representative 0 in place of 2^k for
  c = 0; quick; passes, exit 0, 42 checks -- equivalent, since T(0) = 0
  gives a = 0 and a dip at level 1 either way.

At this filing every patch applied cleanly to `git show 5d7790ed9:<path>` of
the three frozen files in an empty folder, every reconstructed copy was
byte-identical to the copy the reviewer ran, and the ten copies ran by the
lines above under the repository `.venv` (Python 3.12.13) with `PYTHONPATH`
at the repository root, each with the exit code and the failing check lines
its `.out` file records, under a second each. `planted_controls.py` reran
from the repository root under the same interpreter: exit 0, its output
identical to `planted_controls_run.txt` apart from the added first line
naming the temporary folder, and the tree unchanged afterwards.
