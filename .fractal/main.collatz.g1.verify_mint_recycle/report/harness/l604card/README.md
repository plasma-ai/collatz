# L604CARD harness

All PASS decisions use Python integers only.  The main leg generates positive
hits quotient-first from `H'`, solves the residue one bit at a time, and uses an
exhaustive truth table for short arbitrary prefixes.  This is structurally
disjoint from the author's modular-inverse schedule construction and orbit-first
enumeration.

From the worktree root:

```sh
PY=python3
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
$PY "$ROOT/report/harness/l604card/check_l604card.py"
! $PY "$ROOT/report/harness/l604card/check_l604card.py" --negative-control
```

The named failing input is `(d,g,d',H)=(1,1,3,5)`: it realizes `10111`,
but the deliberately false inverse-direction residue is `13 mod 16` rather
than `5 mod 16`.

After extracting the pinned author bytes, reproduce the evidence-gating defect:

```sh
$PY "$ROOT/report/harness/l604card/audit_author_gating.py" \
  "$FROZEN/math/g1_tower/L604_toll_transfer_seed_lift/evidence"
```

The three named firing mutations double the raw-pair increment, double the
two-hop increment, and reverse the schedule activity classification.  The
defect reproducer itself goes red if the author gate is repaired.
