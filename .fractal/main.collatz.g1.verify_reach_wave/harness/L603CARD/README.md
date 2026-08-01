# L603CARD independent audit harness

This directory preserves the runnable audit legs for frozen commit
`954d33f7f03e144c53c212891828b36ecd614985`. Every mathematical
accept/reject decision in verifier-written code uses Python integers or
`fractions.Fraction`; no floating-point number controls a result. The scripts
have no third-party dependency.

## Bootstrap and frozen input

From the worktree root:

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
PIN=954d33f7f03e144c53c212891828b36ecd614985
mkdir -p "$NODE_DIR/tmp/pin"
git archive "$PIN" \
  math/g1_tower/L603_collapse_no_cancellation/ \
  math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/ \
  math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/ \
  | tar -x -C "$NODE_DIR/tmp/pin"
python3 -m venv "$NODE_DIR/tmp/venv"
"$NODE_DIR/tmp/venv/bin/python" -m pip freeze
```

The final command must print nothing. Captured environment facts are under
`out/`.

## Author evidence and copy-fidelity reruns

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
CARD="$NODE_DIR/tmp/pin/math/g1_tower/L603_collapse_no_cancellation"
SOURCE="$NODE_DIR/tmp/pin/math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary"
cmp -s "$CARD/evidence/no_cancellation_proof.py" \
  "$SOURCE/evidence/no_cancellation_proof.py"
nice -n 15 "$NODE_DIR/tmp/venv/bin/python" "$CARD/evidence/main.py"
cat "$CARD/evidence/output/no_cancellation_proof.txt"
```

The observed outputs are `out/copy_fidelity.txt`,
`out/author_main_console.txt`, and `out/author_no_cancellation_proof.txt`.
The author aggregate leg's failing inputs are either a nonzero child return or
a child output whose computed last line is not its expected green line. Both
are exercised by `mutation_gate_test.py`.

## Structurally disjoint orbit oracle

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L603CARD/disjoint_orbit_oracle.py"
```

The author's algorithm enumerates materialized Cartesian products, assigns a
point by successive comparison with existing orbit representatives, and
normalizes prime exponents before an integer sum. The verifier instead
generates schedules by descending mixed-radix integer decoding, hashes each
point directly by the canonical lattice invariant
`(v_3 mod A, A v_2 + M v_3)`, and evaluates transported coefficients as actual
`Fraction` values. Thus enumeration direction, orbit-generation primitive,
and arithmetic aggregation have disjoint bug classes. The default exhaustive
box is `K <= 3`, slopes `0..2`, intercepts `1..2` (46,104 schedules), and the
same run gives the exact witness `lhs = rhs = 16` for the recorded
3-adic-half satisfiability.

The independent route was also run over the author's entire stated box:

```sh
nice -n 15 "$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L603CARD/disjoint_orbit_oracle.py" \
  --kmax 3 --slope 3 --intercept 3
```

It independently generated all 2,958,876 schedules and found zero span,
within-level, or aggregate violations. Its captured output is
`out/disjoint_full_author_box.txt`; the smaller default capture is
`out/disjoint_orbit_oracle.txt`.

Its explicit failing input drops positive gaps:

```sh
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L603CARD/disjoint_orbit_oracle.py" \
  --admit-zero-gap-control
```

For `K=1, a=(1), b=(1), c=(0), e=(0)`, the lower and upper points coincide
with opposite equal coefficients. The command detects one vanishing orbit and
exits 1. Captured output and exit status are in
`out/disjoint_zero_gap_control.txt` and
`out/disjoint_zero_gap_control.exit.txt`.

The standing integer-orbit saturation skeletons `2^N-1`, `2^N-3`, and
`2^N-5` are not inputs to this leg: L603's “orbits” are multiplicative
`q^Z`-orbits of rational monomial points, not forward or integer Collatz
orbits. Injecting those integers would test a different statement. The
zero-gap coefficient control is the subject-faithful boundary mutation.

## Step-2 valuation counterexample

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L603CARD/step2_valuation_counterexample.py"
```

This is the decisive mathematical attack on the filed proof. For the valid
period-one schedule `d_n=n+1`, `g_n=2`, the two faces coincide and have
combined coefficient

```text
X(1-2^e) = (2/3)(1-4) = -2.
```

The card's Step 2 assigns this level sum valuation `-W=-1`, but its exact
3-adic valuation is `0`; the proof omitted `v_3(1-2^e)=1`. Step 3 consumes the
false identity `v_3(Sigma)=-max W`, so this is load-bearing. The example does
not refute the theorem's bare nonvanishing conclusion: `-2` is nonzero.

The leg's concrete non-refuting/failing input is the odd-gap control:

```sh
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L603CARD/step2_valuation_counterexample.py" --e 1
```

There `v_3(1-2)=0`, the claimed valuation happens to be correct, and the
counterexample detector exits 1. Captures are
`out/step2_valuation_counterexample.txt`,
`out/step2_valuation_odd_gap_control.txt`, and the corresponding exit-status
file.

The frozen driver's blindness to exactly this input is reproduced by:

```sh
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L603CARD/author_step2_blindness.py" \
  --source "$NODE_DIR/tmp/pin/math/g1_tower/L603_collapse_no_cancellation/evidence"
```

Its `analyse((1,),(1,),(0,),(2,))` call returns all green, because the driver
compares the two raw `-W` valuations before combining the coincident pair; it
never evaluates the valuation of `X(1-2^e)`. The `--e 1` control makes the
identity true and this blindness detector exits 1. Captures are
`out/author_step2_blindness.txt` and
`out/author_step2_blindness_odd_gap_control.*`.

## Mutation and evidence-gating audit

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
nice -n 15 "$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L603CARD/mutation_gate_test.py" \
  --source "$NODE_DIR/tmp/pin/math/g1_tower/L603_collapse_no_cancellation/evidence" \
  --scratch "$NODE_DIR/tmp/mutate/L603CARD" \
  --out "$NODE_DIR/harness/L603CARD/out"
```

Every mutation is a failing input and must make the named process red:

- `driver_counter` adds one to the computed vanishing-orbit counter;
- `main_rejects_child_counter` passes that same false counter through
  `main.py`, testing the child-return gate;
- `main_computed_closing` perturbs the computed last line after a clean child
  run, testing the content gate independently of the return code.

Full transcripts and the summary are under `out/mutation_*.txt`.

## Printed-scope audit

```sh
NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave
"$NODE_DIR/tmp/venv/bin/python" \
  "$NODE_DIR/harness/L603CARD/scope_audit.py" \
  --source "$NODE_DIR/tmp/pin/math/g1_tower/L603_collapse_no_cancellation/evidence"
```

This leg recomputes the exact schedule census formula, checks that all three
driver counters feed both its closing line and return value, checks that
`main.py` gates child return and computed closing content, and rejects float
or literal-`or True` decision sites. Those narrow gates pass. It also calls the
frozen Step-2 checker on `(a,b,c,e)=(1,1,0,2)` and compares it with the exact
combined valuation: the driver returns all green while the filed valuation is
false, so the printed “two structural steps” scope does **not** match the
mathematics actually checked. Its generic static failing input is the embedded
synthetic source containing both `float(1)` and `assert x or True`; the audit
must identify it. Output: `out/scope_audit.txt`.
