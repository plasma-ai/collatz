# WELDLOT independent audit harness

This harness audits the two frozen pages

- `math/spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/`, and
- `math/spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/`

at commit `954d33f7f03e144c53c212891828b36ecd614985`.

All verdict-bearing calculations in this harness use Python integers or
`fractions.Fraction`; no floating-point value decides a result.  The principal
reproduction is structurally disjoint from the author routes.  The author uses
backward `D3` propagation, run-sequence recursion, a native forward C sweep,
and register-guarded reverse enumeration.  `disjoint_forward.py` instead
iterates each shortcut orbit, stores the absolute anchor scores, and takes an
explicit suffix maximum of that list.  `reverse_absolute.py` retains explicit
sets but propagates no `D3` or guard register: every guard walks the stored path
forward to the fixed root and freshly maximizes its absolute score list.

## Bootstrap frozen bytes

Run from the repository root.  The fallback venv is standard-library-only and
therefore installs no network dependency.

```sh
set -eu
PIN=954d33f7f03e144c53c212891828b36ecd614985
H=.fractal/main.collatz.g1.verify_reach_wave/harness/WELDLOT
W="$H/work/pin"
mkdir -p "$W" "$H/out" "$H/work"
git archive "$PIN" \
  math/spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate \
  math/spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate \
  | tar -x -C "$W"
S="$W/math/spine_potential/L527_g1_tower_kill/leads"
if [ -x .fractal/main.collatz.g1.verify_reach_wave/tmp/venv/bin/python ]; then
  PY=.fractal/main.collatz.g1.verify_reach_wave/tmp/venv/bin/python
else
  python3 -m venv "$H/work/venv"
  PY="$H/work/venv/bin/python"
fi
```

## Author replays

The fast exact commands are:

```sh
(cd "$S/weld_deficit_certificate/evidence" && "$PY" main.py)
(cd "$S/weld_deficit_certificate/evidence/fpt" && "$PY" main.py)
(cd "$S/rooted_growth_certificate/evidence" && "$PY" main.py)
(cd "$S/rooted_growth_certificate/evidence" && "$PY" freeze.py)
(cd "$S/rooted_growth_certificate" && timeout 600 "$PY" evidence/util/run_calculus.py)
(cd "$S/rooted_growth_certificate" && timeout 600 "$PY" evidence/util/rs_verify.py \
  --cases small --output evidence/output/rs_verify_small.json)
(cd "$S/rooted_growth_certificate" && timeout 600 "$PY" evidence/util/reverse_root_probe.py \
  --root 873957452025164307455 --V 26 --max-depth 1900 --print-every 100 \
  --output evidence/output/reverse_v26_h1900.json)
(cd "$S/rooted_growth_certificate" && timeout 600 "$PY" evidence/util/exact_good_beam.py \
  --V 26 --design equal --max-depth 116 --beam 40000 \
  --good-small-pct 30 --good-hash-pct 30 --hash-seed 0 \
  --output evidence/output/beam_v26_default.json)
(cd "$S/rooted_growth_certificate" && timeout 600 "$PY" evidence/util/exact_good_beam.py \
  --V 26 --design equal --max-depth 110 --beam 40000 \
  --good-small-pct 50 --good-hash-pct 10 --hash-seed 0 \
  --output evidence/output/beam_v26_small.json)
```

The full frontier command is `bash evidence/full_frontier.sh`; on a shared
machine its sole concurrency edit must be `--shards 16` to `--shards 4`, with
the diff recorded.  The `rs_verify.py --cases m7` command has a filed
3600-second bound.  The audit report records which heavy legs completed and
which were explicitly trimmed.

## Independent exact legs

```sh
nice -n 15 "$PY" "$H/disjoint_forward.py" --census-limit 3000000 \
  > "$H/out/disjoint_forward.txt"
cat "$H/out/disjoint_forward.txt"

set +e
nice -n 15 "$PY" "$H/disjoint_forward.py" --census-limit 3000000 \
  --require-page-census > "$H/out/disjoint_forward_control.txt" 2>&1
printf 'EXIT=%s\n' "$?" >> "$H/out/disjoint_forward_control.txt"
set -e
cat "$H/out/disjoint_forward_control.txt"

nice -n 15 "$PY" "$H/reverse_absolute.py" --max-depth 80 \
  > "$H/out/reverse_absolute.txt"
cat "$H/out/reverse_absolute.txt"

set +e
nice -n 15 "$PY" "$H/reverse_absolute.py" --max-depth 80 \
  --accept-wrong-depth > "$H/out/reverse_absolute_control.txt" 2>&1
printf 'EXIT=%s\n' "$?" >> "$H/out/reverse_absolute_control.txt"
set -e
cat "$H/out/reverse_absolute_control.txt"
```

The forward leg exhausts every odd seed in `[1,3000000)`, checks the three
rooted witnesses and blockers, FACT A, the FACT B/DL-U inequalities, exact
K-path carries, the seed-cost fit as a `Fraction`, and the saturation seeds
`2^N-1,2^N-3,2^N-5` for `N=96,128`.  It also carries the exact counterexample
`n=737` to the asserted unconditional designed-chain law.  Its actual-prefix
check finds the record-post-tape counterexamples 775835, 1551659, and 2068893
at thresholds 1--3.  It separately shows that the filed census is the index of
the second post-tape anchor at threshold zero with its `2:7` bin omitted, not
the actual compliant-prefix length it names.  Its named failing input is
`--require-page-census`: the filed table matches no actual-prefix inventory
and the command exits nonzero.  The reverse leg's
named failing input is `--accept-wrong-depth`; it demands depth 67 instead of
the recomputed depth 68 and exits nonzero.

## Evidence gating and scope

```sh
nice -n 15 "$PY" "$H/mutation_gate_test.py" "$S" "$H/work/mutations" \
  > "$H/out/mutation_gate_test.txt"
cat "$H/out/mutation_gate_test.txt"

set +e
nice -n 15 "$PY" "$H/mutation_gate_test.py" "$S" "$H/work/mutations_control" \
  --accept-green-mutation > "$H/out/mutation_gate_control.txt" 2>&1
printf 'EXIT=%s\n' "$?" >> "$H/out/mutation_gate_control.txt"
set -e
cat "$H/out/mutation_gate_control.txt"

"$PY" "$H/scope_audit.py" "$S" > "$H/out/scope_audit.txt"
cat "$H/out/scope_audit.txt"

set +e
"$PY" "$H/scope_audit.py" "$S" --require-clean-scope \
  > "$H/out/scope_audit_control.txt" 2>&1
printf 'EXIT=%s\n' "$?" >> "$H/out/scope_audit_control.txt"
set -e
cat "$H/out/scope_audit_control.txt"
```

The mutation leg corrupts a witness digit, a declared depth, a crossing zero,
the FPT census threshold, a least witness, FACT A, FACT B, rooted anchor clock,
clearance and tape fields, the width identity, a freeze hypothesis, and a
named control.  Each mutation must exit nonzero; any green mutation makes the
leg fail.  It separately diagnoses the FPT prefix-length test as tautological
and counts 55 printed checks against the evidence index's advertised 53.  Its
named failing input `--accept-green-mutation` exits nonzero because accepting a
false declaration is forbidden.  `scope_audit.py` diagnoses the false
exact-integer sentence, frontier and density coverage gaps, certificate
inventory mismatch, and finite-width/all-depth proof surface.  Its named
failing input `--require-clean-scope` exits nonzero on those frozen findings.

The mutation leg also widens the author's own FPT census ceiling from 300000
to 800000.  That admits the exact false input 775835, which is printed in the
author's census, yet the “every FPT witness ... exactly 2” check remains PASS.
This is the preserved evidence-cannot-fail exhibit; it is distinct from the
ordinary false declarations, all of which go red.
