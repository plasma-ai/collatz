---
name: research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/verify/seed_irrationality/rerun
desc: "Portable automatic-word independent keeper and 24 rejecting controls."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/verify/seed_irrationality/rerun

With Python 3.11 or later, from the repository root:

```sh
python3 -I -S wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/verify/seed_irrationality/independent_check.py
python3 -I -S -O wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/verify/seed_irrationality/independent_check.py
python3 -I -S wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/verify/seed_irrationality/check_controls.py
```

All must exit zero. These unchanged standard-library keepers read the
adjacent exact `inputs.json`. The sequential control runner executes two
positive baselines and 24 negative controls, checking each specific reason
and exit 1. For one explicit negative:

```sh
python3 -I -S wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/verify/seed_irrationality/independent_check.py --control completion
```

This must exit 1 with the `J=3` error valuation 17 instead of 107. Every
other named control is retained in the report and control driver.

The exact domains are word indices below 131072, pd indices below 16384
with later complete anchor 32768, seven approximants at precision 32768,
and four series at precision 16384. They are finite checks, not proofs of
irrationality or infinite membership.

To replay the original author sources, use the portable snippet in the
[original rerun page](../../assets/seed_irrationality_verification_2026_10_20/assets/review/RERUN.md)
with its `review_bundle` set to
`wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/assets/seed_irrationality_verification_2026_10_20/assets/review`.
It uses the unchanged retained runtime and existing repository packages.
The native Checker controls can also run directly:

```sh
uv run --no-sync python -I wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/verify/seed_irrationality/checker_failure_control.py --runtime wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/assets/seed_irrationality_verification_2026_10_20/assets/review/assets/runtime
uv run --no-sync python -I wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/verify/seed_irrationality/checker_failure_control.py --runtime wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/assets/seed_irrationality_verification_2026_10_20/assets/review/assets/runtime --reject
```

The positive must exit zero and `--reject` must exit 1 at its named false
obligation; repeat both under `-O`. The historical reviewer and grader
used the mandated launcher, and did not count the portable shell spelling
as an extra executed mathematical leg. No installation or private helper
execution is part of these reruns.
