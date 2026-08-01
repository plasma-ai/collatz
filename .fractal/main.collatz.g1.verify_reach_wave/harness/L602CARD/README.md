# L602CARD independent audit harness

This directory preserves the runnable audit legs for frozen commit
`954d33f7f03e144c53c212891828b36ecd614985`.  All mathematical accept/reject
decisions in the verifier-written scripts use Python integers or
`fractions.Fraction`; no floating-point value controls a verdict.  Python
3.13.12 was used.  There are no third-party dependencies (`out/pip_freeze.txt`
is empty).

## Bootstrap the frozen input

From the worktree root:

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
PIN=954d33f7f03e144c53c212891828b36ecd614985
mkdir -p "$NODE_DIR/tmp/pin"
git archive "$PIN" \
  math/g1_tower/L602_quasi_affine_reach_package/ \
  math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/ \
  | tar -x -C "$NODE_DIR/tmp/pin"
python3 -m venv "$NODE_DIR/tmp/venv"
"$NODE_DIR/tmp/venv/bin/python" -m pip freeze
```

The last command must print nothing; the evidence and verifier harness need
only the standard library.

## Author evidence rerun

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
nice -n 15 "$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/tmp/pin/math/g1_tower/L602_quasi_affine_reach_package/evidence/main.py"
```

The observed console is `out/author_main_console.txt`; the four full driver
outputs are the correspondingly named files in `out/`.  A failing input for
this aggregate leg is a driver whose return code is nonzero or whose last line
differs from the expected closing string; the `main_computed_closing` mutation
in `mutation_gate_test.py` demonstrates that case and makes `main.py` red.

## Structurally disjoint Lemma-C attack

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L602CARD/disjoint_clearance_counterexample.py"
```

This route is structurally disjoint from the author's route.  The author
computes the symbolic quadratic envelope and tests its corrected
`max(0, ...)` implementation on generated schedules.  The verifier constructs
one tape directly from cumulative sums, proves its raw score sequence strictly
decreases, and maximizes L577(B)'s clearance over future anchors.  The default
input is `K=1`, `(a,c,b,e)=(1,2,1,1)`.  It prints the exact law
`Q_i=max(0,4-i)` and `REFUTATION_REPRODUCED=True`, contradicting the card's
eventual affine law with its displayed `sigma*(0)=-1`.  The same run also
checks `K=2`, `a=(0,1)`, `c=(2,0)`, all intercepts one, at residue zero.  That
case has a nonempty same-period later-residue set and gives
`Q_(2n)=max(0,1-n)` against the displayed `sigma*(0)=-1`.

The leg has a concrete non-refuting/failing input:

```sh
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L602CARD/disjoint_clearance_counterexample.py" \
  --a 1 --c 0 --b 1 --e 1 --skip-k2
```

It prints `REFUTATION_REPRODUCED=False` and exits 1 because direct clearances
then have consecutive difference `3`, exactly the claimed `sigma*(0)=3`.
Captured outputs: `out/disjoint_clearance_counterexample.txt` and
`out/disjoint_nonrefuting_control.txt`.

An independently written raw-word version of the same attack, also checking
finite per-one/per-run telescope identities on all three saturation families
for `N=64,96,128`, is rerun by:

```sh
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L602CARD/raw_counterexample.py"
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L602CARD/raw_counterexample.py" --expect-card
```

The first command certifies the counterexample and rejects a `Y-X` to `Y+X`
mutation on every saturation input.  The second treats the card clause as the
expected invariant and therefore is the leg's explicit red input: it prints
the falsifying schedule and exits 1.  Captured outputs are
`out/raw_counterexample.txt` and `out/raw_counterexample_expect_card.txt`;
the latter's exit status is recorded beside it.

## Mutation and evidence-gating audit

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
nice -n 15 "$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L602CARD/mutation_gate_test.py" \
  --source "$NODE_DIR/tmp/pin/math/g1_tower/L602_quasi_affine_reach_package/evidence" \
  --scratch "$NODE_DIR/tmp/mutate/L602CARD" \
  --out "$NODE_DIR/harness/L602CARD/out"
```

Failing inputs are explicit single-site mutations of every entry point:

- `main.py`: perturb its computed closing line;
- `reach_cell.py`: add one to the computed clearance;
- `threshold_chart.py`: reverse a computed integer certificate;
- `resolve_reach_verify.py`: add one to each computed clearance;
- `resolve_reach_verify.py`: put a displayed theta value strictly outside its
  certified bracket;
- `audit_k4_reach.py`: add one to the computed closed score.

The five entry-point integrity mutations other than the deliberately
out-of-bracket value produce red runs.  The additional census mutation changes the
computed accumulator from `n_div += cdiv` to `n_div += cdiv + 1`.  It is the
banned-move exhibit: the driver prints 3249 rather than cited 3246 and
`match_converge=False`, yet exits 0 with `CHECKS=all stated checks passed`;
the unmodified aggregator also exits 0 and prints `all four drivers green`.
Thus the cited census has no failing input in the frozen evidence.  Summary:
`out/mutation_summary.txt`; every case has a full `out/mutation_*.txt`
transcript.

The theta mutation is a second green-but-invalid exhibit.  The driver claims
all checks use exact integer/rational arithmetic, but its containment decision
uses binary floats and an added `2e-6` tolerance.  Consequently the mutated
value `-0.020440500000`, below the driver's own displayed lower endpoint
`-0.020439613`, is printed as `contained=True` and the process exits 0.  Its
transcript is `out/mutation_resolve_float_bracket_decoration.txt`.

## Printed-scope inventory

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L602CARD/scope_inventory.py" \
  --source "$NODE_DIR/tmp/pin/math/g1_tower/L602_quasi_affine_reach_package/evidence"
```

This coverage audit reconstructs the frozen drivers' deterministic schedules
and counts the query loops actually executed.  It prints
`EVERY_ANCHOR_SCOPE_MATCHES_LITERAL=False`: the A/B/C inventories are not the
raw-anchor totals advertised by the card's literal "at every anchor" note, and
the raw H1/DIV checks cover six schedules rather than 407.  The leg's failing
input is a source tree that really queries A, B, and C at every raw anchor: on
such a tree the final boolean is true and this mismatch detector exits 1.
Captured output: `out/scope_inventory.txt`.

## Required saturation skeletons

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L602CARD/saturation_skeleton_probe.py"
```

This exact finite-algebra probe uses the large boundary inputs `2^64-1`,
`2^64-3`, and `2^64-5`.  It checks every cylinder prefix through 512 shortcut
steps and each complete-block local telescope.  Its failing inputs replace
`3^{-O_{k+1}}` by `3^{-O_k}`; the controls fail on every checked block.  This
leg is deliberately scoped to finite identities and supplies no evidence for
an eventual theorem.  Output: `out/saturation_skeleton_probe.txt`.
