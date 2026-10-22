---
name: theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/rerun
desc: Portable commands and exact finite coverage of the L823 and L821 independent examination.
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/rerun

From the repository root, use the existing project environment:

```sh
REVIEW_DIR=wiki/theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify
.venv/bin/python -I -S "$REVIEW_DIR/independent.py"
.venv/bin/python -I -S -O "$REVIEW_DIR/independent.py"
.venv/bin/python -I -S "$REVIEW_DIR/replay.py" --preflight
.venv/bin/python -I -S "$REVIEW_DIR/replay.py" perron
.venv/bin/python -I -S "$REVIEW_DIR/replay.py" cascade
```

The independent entry uses only the standard library and embedded exact
inputs. Both modes report 5,515 checks and 33 rejected controls. It checks
all nonempty binary words through length 9, backward seed identities,
matrix and scalar recurrence descriptions, literal suffix maxima, cascade
offsets and the scope-boundary examples. The maintained Perron and cascade
entries report 60 and 15 checks respectively. Their original source and
25-module runtime closure are retained under
`../assets/verification_2026_10_20/review/inputs/`.

These commands deliberately exit 1 at the named false predicate:

```sh
.venv/bin/python -I -S "$REVIEW_DIR/independent.py" --bad-seed
.venv/bin/python -I -S -O "$REVIEW_DIR/independent.py" --bad-seed
.venv/bin/python -I -S "$REVIEW_DIR/checker_failure.py" "$REVIEW_DIR/../assets/verification_2026_10_20/review/inputs/runtime"
.venv/bin/python -I -S -O "$REVIEW_DIR/checker_failure.py" "$REVIEW_DIR/../assets/verification_2026_10_20/review/inputs/runtime"
```

The independent false input is seed zero with parity word `[1,0]`.
The cold-import Checker control falsely says residue zero begins with
parity one. A zero exit for either is a failure.

The optional exploratory probe runs only without optimization:

```sh
.venv/bin/python -I -S "$REVIEW_DIR/replay.py" probe
```

It writes a disposable TSV under `evidence/output/verification/probe/`,
uses 2,048 bits and 27 blocks, and is supplementary finite evidence for
its original vectors. It is not the 7B/11B membership proof.

The [review's original rerun account](../assets/verification_2026_10_20/review/RERUN.md)
and [grade reproduction account](reproduction.md) retain the exact historical
coverage and distinguish inspected commands from executed commands.
The portable adapter disables site initialization, imports only the
retained runtime and installed dependencies, and checks module locations.
No source PDF, network access, cache receipt, new installation or Lean
build is needed for these checks. Passing them does not prove an infinite
seed-value theorem.
