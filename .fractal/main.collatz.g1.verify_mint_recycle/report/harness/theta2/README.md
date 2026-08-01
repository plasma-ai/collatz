# THETA2 independent and mutation harness

All claim-bearing decisions in `check_core.py` use Python integers or
`fractions.Fraction`; no floating-point value is computed.  The route is
structurally disjoint from the author's: the author compares modular
per-`1` sums, a canonical inverse-cylinder residue, and modular theta partial
sums.  This checker instead groups each finite run as an exact rational,
retains the finite telescope's terminal boundary term, and compares exact
`Fraction` coefficients.  Its threshold bracket comes from million-scale
integer-power inequalities, not the author's `41/65`, `19/12`, `65/41`, and
three-decimal square brackets.  Its cell check works directly with the
arithmetic schedules and exact powers.

From the repository root:

```sh
PY=/Users/aturner/.pyenv/versions/plasma/bin/python3
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
$PY "$ROOT/report/harness/theta2/check_core.py"
```

The following named inputs make the corresponding legs go red, proving that
they are not decorative:

```sh
! $PY "$ROOT/report/harness/theta2/check_core.py" --negative-control identity
! $PY "$ROOT/report/harness/theta2/check_core.py" --negative-control threshold
! $PY "$ROOT/report/harness/theta2/check_core.py" --negative-control membership
! $PY "$ROOT/report/harness/theta2/check_core.py" --negative-control r2
```

- identity: `(d0,g0,c,h,blocks)=(1,1,2,1,7)` with the second coefficient
  changed from `2^-g0` to `2^-(g0+1)`;
- threshold: `(c,h)=(5,1)`, which lies below the certified `theta*` bracket;
- membership: `(d0,g0,c,h)=(1,1,1,1)`, for which `3^c < 2^(c+h)` and DIV*
  fails;
- R2: `(c,h,k)=(2,1,2)` with `h` scaled by `k` instead of `k^2`.

The pure q-series/schedule leg realizes no positive-integer orbit, so the
standing saturation seeds are not inputs to it.  The L600 repaired-surface
leg does touch actual orbits: the author's structurally disjoint reproduction,
rerun in this audit, includes `2^N-1`, `2^N-3`, and `2^N-5` at
`N=16,32,64`; its flipped-first-parity input makes that leg fail.

To reproduce the repaired-surface gating audit, first extract only the frozen
subject trees, then run:

```sh
PIN=aca633b3f2da7d2e677e98f97ccf10bf3372f157
FROZEN="$ROOT/tmp/theta2_frozen"
mkdir -p "$FROZEN"
git archive "$PIN" \
  math/g1_tower/L600_post_tape_universality \
  math/spine_potential/L527_g1_tower_kill/leads/lift_bit_law_of_record \
  math/spine_potential/L527_g1_tower_kill/leads/surplus_demand_law \
  math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality \
  | tar -x -C "$FROZEN"
$PY "$ROOT/report/harness/theta2/run_author_evidence.py" \
  --frozen-root "$FROZEN" \
  --output-dir "$ROOT/tmp/theta2_author_runs"
$PY "$ROOT/report/harness/theta2/audit_surfaces.py" --frozen-root "$FROZEN"
$PY "$ROOT/report/harness/theta2/mutation_matrix.py" --frozen-root "$FROZEN"
```

`run_author_evidence.py` executes all 23 named author scripts, with each
process niced and bounded to 600 seconds.  It preserves every printed stream
and the exact command/return-code manifest under the requested output
directory; success requires all 23 return codes to be zero.  The verifier must
still read those streams rather than treating the summary or exit status as
the mathematical result.

The mutation harness names all changed computed results in its output.  It
goes green only when the three filed ungated-result defects reproduce and the
repaired THETA pairs/D2/E2 controls go red.  If any expected gate behavior
changes, the harness itself exits nonzero.  `mutation_matrix.py` supplies one
additional external computed-result mutation for every remaining named leaf;
the four author aggregators are exercised by `audit_surfaces.py`.
