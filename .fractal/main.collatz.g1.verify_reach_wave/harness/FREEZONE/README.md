# FREEZONE independent verification harness

This harness audits the pinned `anchor_free_zone` lead. Verdict-bearing
comparisons use Python integers and `fractions.Fraction` only. There is no
floating-point arithmetic. The environment used for the captured outputs is
Python 3.13.12 with an empty `pip freeze`; only the standard library is needed.

Set these variables from the repository root:

```sh
NODE_DIR="$PWD/.fractal/main.collatz.g1.verify_reach_wave"
PY="$NODE_DIR/tmp/venv/bin/python"
[ -x "$PY" ] || python3 -m venv "$NODE_DIR/tmp/venv"
PIN=954d33f7f03e144c53c212891828b36ecd614985
PINROOT="$NODE_DIR/tmp/harness_pin/FREEZONE"
mkdir -p "$PINROOT"
git archive "$PIN" \
  math/spine_potential/L527_g1_tower_kill/leads/anchor_free_zone \
  | tar -x -C "$PINROOT"
SRC="$PINROOT/math/spine_potential/L527_g1_tower_kill/leads/anchor_free_zone/evidence/main.py"
```

## Frozen author rerun

```sh
mkdir -p "$NODE_DIR/tmp/author_replay/FREEZONE"
nice -n 15 "$PY" "$SRC" "$NODE_DIR/tmp/author_replay/FREEZONE"
cat "$NODE_DIR/tmp/author_replay/FREEZONE/free_zone_test.json"
```

The captured unmodified console and generated JSON are
`out/author_main_console.txt` and `out/author_free_zone_test.json`. Its named
failing input is the planted false integer certificate in the next section;
that full child run exits nonzero.

## Exact capped-window counterexample

```sh
"$PY" "$NODE_DIR/harness/FREEZONE/window_cap_counterexample.py" --source "$SRC"
```

The structurally disjoint oracle does not scan upward to a fixed cap and does
not use the author's `d_max`/bit-length primitive. For the natural
upward-closed demand `d >= O` and `M=2^2000-1`, it binary-searches the direct
combined inequality over a certified interval and compares the true finite
window to the author's capped answer. The non-refuting/failing input is
`--bits 1000`: its true window lies below 3000, the two answers agree, the
refutation boolean is false, and the script exits 1.

## Evidence-gating mutations

```sh
nice -n 15 "$PY" "$NODE_DIR/harness/FREEZONE/mutation_gate_test.py" \
  --source "$SRC" \
  --scratch "$NODE_DIR/tmp/mutate/FREEZONE" \
  --out "$NODE_DIR/harness/FREEZONE/out"
```

The five inputs mutate, respectively, a computed regression count, a computed
window, a reported exact bracket, a computed attainability count, and the
closing status. Each is an input that the advertised gate says must make the
run fail. The planted wrong integer certificate is the mutation mechanism's
red control; it must exit nonzero. A corrected source which rejects any one of
the five result mutations is the harness leg's failing input (the script then
exits 1 rather than falsely reporting the banned move).

## Structurally disjoint table, brackets, and saturation skeletons

```sh
"$PY" "$NODE_DIR/harness/FREEZONE/disjoint_reproduction.py"
"$PY" "$NODE_DIR/harness/FREEZONE/disjoint_reproduction.py" \
  --rhs-minus-one-control  # expected exit 1
```

The table route searches downward from exact algebraic no-hit bounds and
binary-searches the least demanded depth; it therefore shares neither the
author's enumeration direction nor its capped `d_max` primitive. It checks all
twenty table integers and both huge-integer power brackets. The orbit adjunct
checks 512 shortcut steps for each of `2^N-1`, `2^N-3`, `2^N-5` at
`N=96,128`, including first-anchor equality for `2^N-1`. Its failing input is
the displayed `--rhs-minus-one-control`, which replaces `M+1` by `M` and must
fail at that equality boundary.

## Independent census

```sh
nice -n 15 "$PY" "$NODE_DIR/harness/FREEZONE/independent_census.py"
nice -n 15 "$PY" "$NODE_DIR/harness/FREEZONE/independent_census.py" \
  --all-odd-control  # expected exit 1
```

This orbit walker identifies anchors from an even-to-odd transition rather
than the author's previous-depth variable, and stops only after an exact
combined-inequality bound excludes every later strip hit. It raises on the
explicit 5000-step cap instead of returning a cap artifact. It checks the
seeds `1..6000` and `200001..240000`. The failing input deliberately calls
every odd point an anchor; the page census no longer matches and the run exits
1.

Captured console output and exit-status files live in `out/`.

## Printed-scope audit

```sh
"$PY" "$NODE_DIR/harness/FREEZONE/scope_audit.py" --source "$SRC"
"$PY" "$NODE_DIR/harness/FREEZONE/scope_audit.py" --source "$SRC" \
  --require-advertised-gate  # expected exit 1
```

The default checks the exact-arithmetic representation, fixed loop scopes,
hidden window cap, absent filed-census ranges, hardcoded status, and
unconditional zero return. The failing input demands the gate the page claims;
the frozen source does not have it, so that control exits 1.

## Zero odd-clock boundary

```sh
"$PY" "$NODE_DIR/harness/FREEZONE/zero_odd_clock_boundary.py"
"$PY" "$NODE_DIR/harness/FREEZONE/zero_odd_clock_boundary.py" \
  --odd-count 1  # expected exit 1
```

The page itself uses `M=1` at its first anchor to certify equality. There
`(d,O)=(1,0)`, so the later sentence claiming its `d/O` inequality “at every
anchor” is undefined. The failing input uses positive odd count, where the
division is defined and this boundary refutation disappears.

## Advertised anchor-count scope

```sh
"$PY" "$NODE_DIR/harness/FREEZONE/anchor_count_scope.py"
"$PY" "$NODE_DIR/harness/FREEZONE/anchor_count_scope.py" \
  --all-odd-control  # expected exit 1
```

The author loop increments `lock_checks` at every odd orbit point. The
independent transition rule counts maximal-odd-run starts instead. On the same
1500-by-200 box, 149,941 is the number of odd points but only 134,021 are
anchors. The failing input deliberately reclassifies every odd point as an
anchor, making the page's number match and the refutation disappear.

## Driver-local usage path

```sh
"$PY" "$NODE_DIR/harness/FREEZONE/usage_path_audit.py" --source "$SRC"
"$PY" "$NODE_DIR/harness/FREEZONE/usage_path_audit.py" --source "$SRC" \
  --filename main.py  # expected exit 1
```

The frozen driver's docstring advertises `free_zone_test.py`, which is absent
from the three-file archive; the pages' separate `evidence/main.py` command is
correct. The `main.py` control exists but is not the docstring's advertised
name, so the local-usage refutation disappears and the control exits 1.
