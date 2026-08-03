# L605CARD harness

All PASS decisions use Python integers or `fractions.Fraction`; no floating
point enters any decision.  The reproduction selects residues by an explicit
precision-doubling Hensel inverse (rather than Python's built-in inverse),
computes each clearance from the suffix maximum rather than assigning the
claimed formula, and searches compatible prefix realizers one binary lift at a
time.  This is structurally disjoint from the author's modular-inverse,
closed-cylinder construction.

From the worktree root:

```sh
PY=python3
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
$PY "$ROOT/report/harness/l605card/check_l605card.py"
! $PY "$ROOT/report/harness/l605card/check_l605card.py" --negative-control
```

The named failing input is ATS0 with `d0=24` at pair 19: its exact
sub-critical margin is still negative; pair 20 is the first nonnegative one.

After extracting the pinned author bytes, reproduce all three evidence defects:

```sh
$PY "$ROOT/report/harness/l605card/audit_author_gating.py" \
  "$FROZEN/math/g1_tower/L605_toll_selected_subcritical_family/evidence"
```

The mutations falsify the exact sub-critical decision at ATS0/19 and ATS2/22,
replace the claimed clearance by 1 at pair 10, and change the recorded selector
fallback count from 0 to 1.  The reproducer goes red if the author gate rejects
any corruption.
