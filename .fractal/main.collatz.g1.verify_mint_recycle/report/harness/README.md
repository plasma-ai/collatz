# Verify-mint-recycle independent harness

All decisions in these checkers use Python integers or `fractions.Fraction`.
Floating point is not used.  Use a Python 3 interpreter; the harness has no
third-party dependencies:

```sh
PY=python3
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
$PY "$ROOT/report/harness/recurrence/check_recurrence.py"
$PY "$ROOT/report/harness/pdhorizon/check_pdhorizon.py"
$PY "$ROOT/report/harness/l604card/check_l604card.py"
$PY "$ROOT/report/harness/l605card/check_l605card.py"
$PY "$ROOT/report/harness/subkappa/check_quantifiers.py" --max-word-length 10
$PY "$ROOT/report/harness/mplusn/check_n_family.py"
$PY "$ROOT/report/harness/undercut/check.py"
$PY "$ROOT/report/harness/l614recheck/check.py"
```

The pinned nested-hit clause is deliberately exercised by a red-capable
companion.  Its default mode tests the clause over all merely-forced nested
windows and must exit nonzero; its first printed counterexample is seed 7 with
`(t,L)=(0,2)` and `(t',L')=(1,2)`.  The second command imposes the missing
co-terminality condition and must exit zero:

```sh
! $PY "$ROOT/report/harness/recurrence/check_nested_hit_as_stated.py"
$PY "$ROOT/report/harness/recurrence/check_nested_hit_as_stated.py" --coterminal
```

This leg enumerates positive seeds and all-odd windows directly rather than
using the author's pd-pair inventory.  It therefore does not share the
author's pd-filter bug class.  All quotients and comparisons are Python integer
operations.

The RECURRENCE reproduction is structurally disjoint from the author's route:
the author starts from positive seeds, advances whole orbits, finds pd pairs,
and then evaluates them.  `check_recurrence.py` enumerates words in reverse
lexicographic order, constructs their cylinders by the closed inverse residue,
and checks rational transfer identities before realizing selected cylinders.
Its integer-wall leg includes `2^N-1`, `2^N-3`, and `2^N-5` for
`N = 32, 64, 96`.

The PDHORIZON reproduction is also disjoint: it enumerates states directly
rather than sites discovered along seed orbits, certifies the disputed decimal
with giant integer-power comparisons, and constructs the Z2 fence backwards
from finite parity cylinders.  It includes the same three saturation families
at `N = 32, 64, 96`.

Each mathematical leg has a named failing input.  The RECURRENCE sign control
uses the one-letter word `(0)`, which refutes the false sign `delta = +K0`.
The PDHORIZON certificate control uses `(y,k)=(2,1)`, for which the correct
certificate is `64 <= 729`.  Both controls deliberately exit nonzero:

```sh
! $PY "$ROOT/report/harness/recurrence/check_recurrence.py" --negative-control
! $PY "$ROOT/report/harness/pdhorizon/check_pdhorizon.py" --negative-control
! $PY "$ROOT/report/harness/l604card/check_l604card.py" --negative-control
! $PY "$ROOT/report/harness/l605card/check_l605card.py" --negative-control
for CASE in dictionary tape saturation quantifier; do
  ! $PY "$ROOT/report/harness/subkappa/check_quantifiers.py" \
    --max-word-length 10 --negative-control "$CASE"
done
for CASE in identity n1 boundary; do
  ! $PY "$ROOT/report/harness/mplusn/check_n_family.py" \
    --negative-control "$CASE"
done
for CASE in anchor delta tight boundary; do
  ! $PY "$ROOT/report/harness/undercut/check.py" \
    --negative-control "$CASE"
done
for CASE in score clearance cylinder bank boundary; do
  ! $PY "$ROOT/report/harness/l614recheck/check.py" \
    --negative-control "$CASE"
done
```

The RECURRENCE scope counterexample alone is rerunnable with:

```sh
$PY "$ROOT/report/harness/recurrence/check_recurrence.py" --scope-probe
```

The exact PDHORIZON constant bracket alone is rerunnable with:

```sh
$PY "$ROOT/report/harness/pdhorizon/check_pdhorizon.py" --constant-only
```

The THETA2 exact core reproduction, repaired-surface mutation audit, complete
leaf mutation matrix, named failing inputs, and targeted frozen-extraction
command are documented in `theta2/README.md`.  Its core leg is disjoint from
the author's modular route and uses only integers and `fractions.Fraction`:

```sh
$PY "$ROOT/report/harness/theta2/check_core.py"
```

To re-extract the author's frozen evidence and reproduce both evidence-gating
defects:

```sh
PIN=aca633b3f2da7d2e677e98f97ccf10bf3372f157
FROZEN="$ROOT/tmp/frozen"
mkdir -p "$FROZEN"
git archive "$PIN" \
  math/spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census \
  math/spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure \
  math/g1_tower/L604_toll_transfer_seed_lift \
  math/g1_tower/L605_toll_selected_subcritical_family \
  | tar -x -C "$FROZEN"

$PY "$ROOT/report/harness/recurrence/audit_author_gating.py" \
  "$FROZEN/math/spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/evidence"
$PY "$ROOT/report/harness/pdhorizon/audit_author_gating.py" \
  "$FROZEN/math/spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure/evidence/pd_horizon_check.py"
$PY "$ROOT/report/harness/l604card/audit_author_gating.py" \
  "$FROZEN/math/g1_tower/L604_toll_transfer_seed_lift/evidence"
$PY "$ROOT/report/harness/l605card/audit_author_gating.py" \
  "$FROZEN/math/g1_tower/L605_toll_selected_subcritical_family/evidence"
```

The first mutation changes the computed boundary-pair increment from `+1` to
`+2`; the author's aggregator nevertheless prints its terminal all-checks-pass
line.  The second changes the computed site increment from `+1` to `+2`; the
author checker nevertheless prints `PASS`.  These defect reproducers exit zero
only while the pinned defect actually reproduces; if either author gate is
repaired, the corresponding reproducer goes red.

The L604 and L605 generation routes, exact-arithmetic scopes, defect mutations,
and named failing inputs are detailed in `l604card/README.md` and
`l605card/README.md`.

The SUBKAPPA/L601 quantifier reproduction, its residue-first disjointness, the
singleton-inventory negative control, and both author-gating mutations are
detailed in `subkappa/README.md`.

The MPLUSN bounded resolution probe, quotient-first N2 reproduction, false
N1(5) limit certificate, exact block-20 deficit comparison, four
green-after-scope-corruption exhibits, and named failing inputs are detailed in
`mplusn/README.md`.

The UNDERCUT direct pairwise-pd reproduction, inadmissible tight-case
certificate, author mutation matrix, standing saturation-family leg, and
named failing inputs are detailed in `undercut/README.md`.

The L614RECHECK finite-seam reproduction uses descending exhaustive cylinder
enumeration rather than the author's composed source-class primitive. Its
logical 2-adic gluing attack, standing saturation-family leg, five named
failing inputs, and three live-result mutations that remain author-green are
detailed in `l614recheck/README.md`.
