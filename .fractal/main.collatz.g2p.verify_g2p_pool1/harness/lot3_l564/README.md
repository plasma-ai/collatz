# Lot 3 L564 verifier harness

This is an independent, exact-arithmetic attack harness for frozen L564 at
`f372071c8d662b6387106d16d5453362d52dcf81`.  The verifier scripts import only
the Python standard library and use integers exclusively: no floating point,
random sampling, author-module import, or unbounded search.

## Bootstrap

Run from the worktree root:

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
python3 -m venv "$NODE/tmp/venv_lot3"
ART="$NODE/tmp/artifact_l564_20.3_fresh"
mkdir -p "$ART"
git archive f372071c8d662b6387106d16d5453362d52dcf81 \
  math/wall/wallk/L564_backward_walk_duality_certificates \
  | tar -x -C "$ART"
```

No package is installed: `"$NODE/tmp/venv_lot3/bin/python" -m pip freeze`
prints nothing.

## Exact rerun commands

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
PY="$NODE/tmp/venv_lot3/bin/python"
H="$NODE/harness/lot3_l564"
CLAIM="$NODE/tmp/artifact_l564_20.3_fresh/math/wall/wallk/L564_backward_walk_duality_certificates"

"$PY" "$H/duality_attack.py" --depth 12

nice -n 5 "$PY" "$H/class_census.py" \
  --threshold 5000000000 --depth 56 --raw-cross-check-depth 14 \
  --author-table "$CLAIM/evidence/output/census_table_full.txt" \
  --json-output "$NODE/tmp/execute/lot3_class_census.json"

"$PY" "$H/closed_form_attack.py" --max-depth 300

"$PY" "$H/scope_attack.py" \
  --card "$CLAIM/_index.md" --proof "$CLAIM/_proof.md" \
  --table "$CLAIM/evidence/output/census_table_full.txt" \
  --node "$NODE/NODE.md"
```

The frozen author baseline, which is not an independent leg, is:

```sh
cp "$CLAIM/evidence/output/census_table_quick.txt" \
  "$NODE/tmp/execute/author_quick_committed.txt"
cp "$CLAIM/evidence/output/census_table_full.txt" \
  "$NODE/tmp/execute/author_full_committed.txt"
"$PY" "$CLAIM/evidence/main.py" --quick
"$PY" "$CLAIM/evidence/main.py"
cmp "$NODE/tmp/execute/author_quick_committed.txt" \
  "$CLAIM/evidence/output/census_table_quick.txt"
cmp "$NODE/tmp/execute/author_full_committed.txt" \
  "$CLAIM/evidence/output/census_table_full.txt"
```

The copies must precede the runs because the drivers overwrite their own
generated outputs.  Both comparisons print no diff and return success.

## Structural disjointness

The author census is a word-side depth-first search.  It prepends letters and
updates a full-precision end class with the carry recursion
`g_(as)=g_s+3^|s| 2^(-A_(as))`.  `class_census.py` instead performs a
class-side breadth-first lift: from a least representative modulo `3^tau`, it
forms the three integer lifts `r+k*3^tau`, transports the exact backward-walk
endpoint by `k*2^A`, kills the unique multiple-of-three endpoint, and retains
the two survivors.  A raw walk from the integer representative independently
rebuilds every state through depth 14.  Thus its enumeration direction,
generation object, and central update primitive all differ from the author
route; carry-recursion, DFS pruning-order, and author mask bugs are absent.

`duality_attack.py` is also residue-first: it scans every class through
`3^12`, applies the stated walk, and compares the resulting survivor set with
the independently rebuilt carry image.  `closed_form_attack.py` shares neither
enumerator; it evaluates the summand definition directly.

## What makes each leg fail

- `duality_attack.py` fails on a flipped `e(z)` convention, a carry shifted by
  one, a gamma collision, a wrong reverse order, a failed pin, or any lift
  family with other than one death.  It executes and prints the flipped-letter
  and carry-plus-one controls.
- `class_census.py` fails on any mismatch in all 56 retained counts or any of
  the three nontrivial minima columns.  Omitting the endpoint perturbation
  `k*2^A` makes all three lifts of class 1 look alive; dropping the `k=0` lift
  loses classes; replacing `c_0=2` by `c_0=1` changes a reported restricted
  minimum.  All three controls execute and print a failing depth or class.
- `closed_form_attack.py` fails if either carry, either stem class, either
  off-stem child form, or the depth-54 witness changes.  It executes a
  closed-form-plus-one mutation and flips the witness's first letter.
- `scope_attack.py` is the statement refutation leg.  It fails to find its
  boundary counterexample after the statement is repaired to
  `2 <= tau <= 53`; it fails to find the proof defect after `3^19` is repaired
  to `3^21`.  Those synthetic repairs are executed, so the leg is not a
  string-presence decoration.
