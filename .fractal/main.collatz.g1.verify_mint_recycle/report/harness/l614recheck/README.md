# L614RECHECK independent and evidence-gating harness

The mathematical checker uses Python integers only; no floating-point value
enters a result. It imports no author module. Run it from the worktree root:

```sh
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
PYTHONDONTWRITEBYTECODE=1 python3 \
  "$ROOT/report/harness/l614recheck/check.py"
for CASE in score clearance cylinder bank boundary; do
  ! PYTHONDONTWRITEBYTECODE=1 python3 \
    "$ROOT/report/harness/l614recheck/check.py" --negative-control "$CASE"
done
```

The named failing inputs are:

- `score`: depth schedule `[4,9]`, whose second anchor score rises;
- `clearance`: the linear hop `(d,d')=(4,5)` with an injected `+1` in
  `Q=3d'-2`;
- `cylinder`: the unique exhaustively found mantissa residue for
  `[4,5,6]`, shifted by `2` modulo its cylinder modulus;
- `bank`: the shallow hop `(d,d')=(3,4)`, where `3^3 < 2^5`;
- `boundary`: seed `2^32-3` at step zero, with `+1` injected into the
  shortcut image.

The orbit-facing primitive also checks bounded forward runs from every member
of the standing saturation family `2^N-1`, `2^N-3`, `2^N-5` for
`N=32,64,96`, including each hop identity it encounters. The `boundary`
mutation is the input that makes this leg fail, so it is not a pass-only
decoration.

## Structural disjointness

The author first composes a closed hop-level congruence for `m_0`, lifts that
residue above a floor, and replays the resulting orbit. This checker instead
fixes the small schedule `[4,5,6]` and exhaustively enumerates **every odd
mantissa residue in descending order** modulo the finite parity cylinder. It
discovers uniqueness without the author's `source_class`, `A/D/C` recurrence,
or modular inverse, then independently lifts the discovered class and replays
it. Its word-level leg computes each clearance by an all-later-anchor maximum,
not by the author's orbit-generated anchor list. These are different
generation and enumeration primitives, so they do not share a source-class
composition or forward-candidate-selection bug.

The checker certifies the finite seams of clauses (a)--(e); it deliberately
does **not** certify either corollary. The corollary proof combines global
`DIV*`/`H1` truth of the infinite 2-adic word with bank avoidance supplied by
a changing family of positive integer *finite-prefix* realizers. No one such
integer is shown to have that infinite tail. Thus the gap is logical, not a
finite arithmetic claim that this checker could turn green.

## Frozen author evidence and live-result mutations

Extract the pinned card, then run the author gate audit into a new output
directory:

```sh
PIN=aca633b3f2da7d2e677e98f97ccf10bf3372f157
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
FROZEN="$ROOT/tmp/l614_recheck_frozen"
mkdir -p "$FROZEN"
git archive "$PIN" \
  math/g1_tower/L614_supply_side_positional_saturation \
  | tar -x -C "$FROZEN"
EVIDENCE="$FROZEN/math/g1_tower/L614_supply_side_positional_saturation/evidence"
PYTHONDONTWRITEBYTECODE=1 python3 \
  "$ROOT/report/harness/l614recheck/audit_author_gating.py" "$EVIDENCE" \
  --output-dir "$ROOT/tmp/l614_recheck_gate_run"
```

The runner first reproduces the unmodified baseline. It then makes three
separate **late mutations of computed result objects**, immediately before the
author's final gate:

1. `results[0]["raw_parity_word_is_exact"] = False`;
2. `d["variant_base_cert"] = False`;
3. `c["wrong_residue_breaks_word"] = False`.

Each is a concrete failing input for one of the case, certificate, and control
families. In the pinned driver each mutation leaves the cached family aggregate
true, the process at return code zero, the terminal `RESULT PASS` line present,
and the JSON's overall result equal to `PASS` even though that same JSON records
the mutated leaf as false. `audit_author_gating.py` exits zero only if all three
defects reproduce; repairing the final gate to recompute its leaves makes the
auditor go red.
