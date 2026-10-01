---
name: theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/README
title: Independent windowed-table harness
desc: 'Rerun recipe and conventions for the independent windowed-table harness: the frozen-pin extraction, the exact aggregate invocation and its byte-identity gate, the bounded non-gating consistency rider, the exact-arithmetic and structural-disjointness discipline, the forced (3,2) spine-start convention finding, and the three failing mutation inputs.'
tags: []
sources: []
created: 2026-07-30T04:42:27Z
updated: 2026-07-30T04:42:27Z
---

# Independent windowed-table harness

***

This directory independently reconstructs the 18 anchored rung/sign rows
commissioned from frozen commit
`f372071c8d662b6387106d16d5453362d52dcf81`.  It does not edit or import the
frozen author's Python.  Every search bound appears on the command line.

## Frozen input and interpreter

Run from the worktree root, with `SCRATCH` any writable scratch directory
outside the repository:

```sh
SCRATCH="$(mktemp -d)"
PIN=f372071c8d662b6387106d16d5453362d52dcf81
ART="$(mktemp -d "$SCRATCH/frozen_artifact.XXXXXX")"
git archive "$PIN" \
  math/g2_divergence/L568_coset_minimum_reduction \
  math/g2_divergence/L419_coset_minimum_reduction \
  math/g0_cycles/L337_necklace_gcd_package/_index.md \
  math/g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index.md \
  math/g2_divergence/_index.md \
  | tar -x -C "$ART"
VENV="$(mktemp -d "$SCRATCH/venv_subject5.XXXXXX")"
python3 -m venv "$VENV"
PY="$VENV/bin/python"
```

Both temporary directories are created below the scratch tree.

## Exact rerun

```sh
H=collatz/theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent
OUT="$(mktemp -d "$SCRATCH/subject5_rerun.XXXXXX")"
nice -n 5 "$PY" "$H/main.py" \
  --artifact "$ART" \
  --window-offset 0 --window-length 200000 \
  --anchor-three-exponent 0 \
  --expected "$H/windowed_table.csv" \
  --expected-b1 "$H/indexed_b1_alternative.csv" \
  --expected-alternative "$H/alternative_halving.csv" \
  --expected-convention "$H/convention_ledger.json" \
  --expected-mutations "$H/mutation_results.json" \
  --output-dir "$OUT"
```

The aggregate prints `SUBJECT5_AGGREGATE PASS` only after both generated CSV
files are byte-identical to each other and to `windowed_table.csv`, the
frozen convention pins pass, the halving-oriented and `b=1` dual readings
reproduce their committed artifacts, and all three mutation controls fire.
The aggregate's printed pass label and the scratch-directory names in this
recipe are written in the corpus's terms under convention 9; no check
changed.

The bounded, non-gating consistency rider is:

```sh
"$PY" "$H/consistency_riders.py" \
  --table "$H/windowed_table.csv" \
  --max-modulus 6000000 --max-steps 6000000 --deep-rung-min 5 \
  --output "$H/consistency_riders.json"
```

It exhausts the power-of-two subgroups through \(D=5077565\), tests the
full-period divisor sieve against the finite window, and records every deep
row's exact rational ratio `minimum * W / D`.  It deliberately finds the
scope boundary \(39/3=13\): \(39\) occurs in the plus window at offset 143853,
\(3\in\langle2\rangle\), but the quotient \(13\) occurs in the target coset
only at offset 202742, outside the window.  Thus the full-period sieve cannot
be transplanted to a fixed window without tracking the offset shift.

## Exact-arithmetic discipline

Every reported value uses Python integers, modular inverses, exact
congruences, and byte comparison.  No float, tolerance, random sample, NumPy,
SymPy, factorization package, or external data enters a reported value.
CPython's standard library is the complete dependency set.

## Structural disjointness

- `leg_a_doubling_scan.py` starts at the offset-zero anchor and walks forward
  with `x -> 2x mod D`, stopping on a detected period.  It discovers least
  chain heads in chronological order.
- `leg_b_reverse_halving.py` jumps directly to exponent 199999 by modular
  exponentiation, then enumerates offsets in the opposite order via the unique
  predecessor `x/2` (x even) or `(x+D)/2` (x odd).  It scans the full bounded
  interval and resolves earliest witnesses while walking backward.

The legs share the frozen rung data and CSV contract, but not an enumeration
direction, transition primitive, scan routine, or stopping rule.  This is also
structurally disjoint from the retained author routes, whose table-like
`transport_window_induction` leg scans only `T(D) <= 128` carry quotients and
whose planted route tests a bounded planted-value census rather than
enumerating chain heads.

## Convention finding

The frozen bytes force the nine-rung transport spine to begin at `(3,2)`, not
`(2,1)`: only `(3,2)` produces the frozen first step error `+1`.  The two
`D=1` rows are therefore explicit empty rows at `(3,2)`.

The primary table is the only 18-row reading supported by the frozen finite
identity leg: `b=0`, signs `+/-`, direct doubling offsets `[0,200000)`, and one
odd representative below `D/2` per chain.  The frozen text still leaves two
larger objects unpinned: consumer-window anchors are unidentified, and at
`(149,94)` the `3^b` index has two classes per sign.  Thus this table is an
exact anchored `b=0` product, not an exhaustive index-carrying family table.
`convention_ledger.json` and `alternative_halving.csv` preserve the dual
readings; `indexed_b1_alternative.csv` makes the omitted index coordinate
concrete.

## Failing inputs

- Anchor mutation: at rung 9, sign `+1`, replace the offset-zero anchor `a0`
  by `a0+1`.  The generated minimum changes and its witness fails the
  canonical anchor congruence.
- Boundary mutation: at `(27,17)`, sign `-1`, the five-offset window has
  `33363@4`; shortening it to four offsets removes the last witness and yields
  `319433@0`.
- Sign mutation: at `(19,12)`, replacing the plus anchor by the minus anchor
  changes the full-period chain-head minimum.  This rung is deliberately on the
  split side of the frozen sign fence.

`mutation_results.json` records the actual exact values observed.
