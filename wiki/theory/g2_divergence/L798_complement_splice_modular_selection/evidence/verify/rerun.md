---
name: theory/g2_divergence/L798_complement_splice_modular_selection/evidence/verify/rerun
desc: |
  Clone-relative finite reruns for L798's independent keepers and frozen author evidence; supplemental environment custody remains explicit.
tags: []
sources: []
created: 2026-10-20T17:07:55Z
updated: 2026-10-20T17:44:40Z
---

# theory/g2_divergence/L798_complement_splice_modular_selection/evidence/verify/rerun

Run from the repository root using its already prepared interpreter.
The first two independent keepers use the standard library; the linear
keeper uses python-flint, with one thread. The reviewed environment records
CPython 3.14.6 and python-flint 0.9.0. No installation is a check.

```sh
review_dir=wiki/theory/g2_divergence/L798_complement_splice_modular_selection/evidence/assets/verification_2026_10_20/review
.venv/bin/python -I "$review_dir/check_ac.py"
.venv/bin/python -I "$review_dir/check_seed.py"
.venv/bin/python -I "$review_dir/check_linear.py"
```

Each exits zero only after explicit predicates succeed. Repeating with
`-I -O` retains those predicates. The exact finite domains and failing
controls are in the [retained README](../assets/verification_2026_10_20/review/README.md).
The author adapter selects the retained runtime, rather than importing the
live mathematics. From the repository root:

```sh
.venv/bin/python -I "$review_dir/replay_subject.py" ac
.venv/bin/python -I "$review_dir/replay_subject.py" jump
.venv/bin/python -I "$review_dir/replay_subject.py" u
.venv/bin/python -I "$review_dir/replay_subject.py" confinement "$REPLAY_DIR/confinement.txt"
.venv/bin/python -I "$review_dir/replay_subject.py" steady "$REPLAY_DIR/steady.json"
```

`REPLAY_DIR` must already name a writable scratch directory. Do not run the
five author entries optimized; their checks may use assertions. The portable
adapter was inspected, not executed during the sealed review or grade; those
examinations ran the same mathematical entry points through their authorized
frozen launcher. A later public replay must record its own actual outcome.

AC and jump each have 27 checks; confinement has 16770; U is only the
supplied A–C extraction and succeeds silently. Independent controls regenerate
the exact 311-row table, not a cached result. None of these counts proves
an infinite statement.

For a complete environment snapshot, copy `review/` into the reader's own
scratch and copy the separately retained
`../assets/verification_2026_10_20/supplemental/l798_environment_uv_lock.txt`
to that scratch copy's `assets/subject/environment/uv.lock`.
The mathematical programs do not read this file. This restores the declared
environment location only; the original delivery's omission remains a
rejected historical presence claim.
