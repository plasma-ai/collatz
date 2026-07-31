# CARRYSTRIP independent audit harness

This harness audits the frozen row
`math/spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction/`
at commit `954d33f7f03e144c53c212891828b36ecd614985`.

All verdict-bearing comparisons use Python integers or `fractions.Fraction`.
There are no floating-point decisions.  The orbit reproduction jumps directly
from one maximal odd-run start to the next by exact block arithmetic; it does
not build the author's inverse-cylinder/carry arrays and does not iterate the
author's one-step `T` primitive.  Thus it is structurally disjoint from both
author checkers (different state representation and algorithmic primitive).

## Bootstrap and author replay

Run from the repository root:

```sh
set -eu
PIN=954d33f7f03e144c53c212891828b36ecd614985
H=.fractal/main.collatz.g1.verify_reach_wave/harness/CARRYSTRIP
W="$H/work/pin"
rm -rf "$H/work"
mkdir -p "$W" "$H/out/author"
git archive "$PIN" \
  math/spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction \
  | tar -x -C "$W"
S="$W/math/spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction"
PY=.fractal/main.collatz.g1.verify_reach_wave/tmp/venv/bin/python
nice -n 15 "$PY" "$S/evidence/main.py" "$H/out/author" \
  > "$H/out/author_replay_console.txt" 2>&1
printf 'AUTHOR_EXIT=%s\n' "$?" >> "$H/out/author_replay_console.txt"
cat "$H/out/author_replay_console.txt"
cat "$H/out/author/compatibility_transport_check.py.log"
cat "$H/out/author/independent_transport_audit.py.log"
cat "$H/out/author/compatibility_transport_results.json"
cat "$H/out/author/independent_transport_audit.json"
```

The author replay is expected to exit 0.  This is required reproducibility,
not the disjoint leg.

## Independent exact legs

With `S` and `PY` set as above:

```sh
nice -n 15 "$PY" "$H/disjoint_block_oracle.py" \
  > "$H/out/disjoint_block_oracle.txt"
cat "$H/out/disjoint_block_oracle.txt"

set +e
nice -n 15 "$PY" "$H/disjoint_block_oracle.py" --accept-dropped-term \
  > "$H/out/disjoint_block_oracle_control.txt" 2>&1
printf 'EXIT=%s\n' "$?" >> "$H/out/disjoint_block_oracle_control.txt"
set -e
cat "$H/out/disjoint_block_oracle_control.txt"

"$PY" "$H/proof_surface_audit.py" "$S" \
  > "$H/out/proof_surface_audit.txt"
cat "$H/out/proof_surface_audit.txt"

"$PY" "$H/scope_audit.py" "$S/evidence" \
  > "$H/out/scope_audit.txt"
cat "$H/out/scope_audit.txt"

set +e
"$PY" "$H/proof_surface_audit.py" "$S" --require-complete-proof-surface \
  > "$H/out/proof_surface_control.txt" 2>&1
printf 'EXIT=%s\n' "$?" >> "$H/out/proof_surface_control.txt"
set -e
cat "$H/out/proof_surface_control.txt"

set +e
"$PY" "$H/scope_audit.py" "$S/evidence" --require-json-status-gate \
  > "$H/out/scope_audit_control.txt" 2>&1
printf 'EXIT=%s\n' "$?" >> "$H/out/scope_audit_control.txt"
set -e
cat "$H/out/scope_audit_control.txt"

set +e
"$PY" "$H/scope_audit.py" "$S/evidence" --require-l328-lower-bracket \
  > "$H/out/scope_audit_l328_control.txt" 2>&1
printf 'EXIT=%s\n' "$?" >> "$H/out/scope_audit_l328_control.txt"
set -e
cat "$H/out/scope_audit_l328_control.txt"
```

`disjoint_block_oracle.py` covers seeds 1 through 6000 on the author's
220-clock finite box and also the saturation family
`2^N-1, 2^N-3, 2^N-5` for `N=96,128` over 512 clocks.  Its named failing
input is `--accept-dropped-term`: accepting the identity with the
`2^g-1` term deleted must exit nonzero.  `proof_surface_audit.py` checks the
exact witness `(seed,time,O,d)=(49,6,2,3)`, the exact power certificates,
and the filed proof's symbol/artifact inventory.  Its failing input is
`--require-complete-proof-surface`, which must exit nonzero while the
load-bearing `S` is undefined and the checker-named proof artifact is absent.
`scope_audit.py` inventories the arithmetic and aggregation sites.  It confirms
that every verdict-bearing numeric decision is integer/Fraction-only, while
the checker statuses are hardcoded and the aggregator performs a stdout
substring search rather than a JSON/top-level-status check.  Its failing input
is `--require-json-status-gate`, which exits nonzero on that frozen design.
It also detects that neither author checker certifies the lower logarithm
bracket `2^79<3^50`: one prints the conclusion as a string and the other simply
substitutes `79/50`.  `--require-l328-lower-bracket` is the corresponding
failing input.

## Evidence-gating mutations

```sh
nice -n 15 "$PY" "$H/mutation_gate_test.py" "$S/evidence" \
  "$H/work/mutations" > "$H/out/mutation_gate_test.txt"
cat "$H/out/mutation_gate_test.txt"

set +e
nice -n 15 "$PY" "$H/mutation_gate_test.py" "$S/evidence" \
  "$H/work/mutations_control" --require-advertised-gating \
  > "$H/out/mutation_gate_control.txt" 2>&1
printf 'EXIT=%s\n' "$?" >> "$H/out/mutation_gate_control.txt"
set -e
cat "$H/out/mutation_gate_control.txt"
```

The battery corrupts primary and independent computed counts, a printed exact
certificate, and a named mutation-control result.  Those false results are
expected to stay green, exposing hardcoded PASS/return-0 decoration.  It also
checks discriminating controls: a broken transport decision, a silenced
mutation control, plain top-level FAIL, and nonzero PASS must go red.  Finally,
top-level FAIL plus a nested `status: PASS` decoy must stay green, exposing the
aggregator's substring test.  The leg's failing input is
`--require-advertised-gating`: it demands that the first corrupted computed
result go red, and therefore exits nonzero on the frozen driver.
