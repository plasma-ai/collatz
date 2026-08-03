# MPLUSN plausible N-family audit harness

The commissioned phrase `M-plus/N promotion lot` does not identify an
`M-plus` object on any permitted pinned surface.  The tracking route does cite
the N1/N2 family on `digit_forcing_alignment_bridge`; this harness audits that
family only as the plan-designated plausible referent and does not identify it
with the unresolved `M-plus` component.

Every mathematical decision uses Python integers.  Floating-point values are
absent from `check_n_family.py`; no displayed decimal or capped numerical
enclosure enters a verdict.  There are no third-party dependencies.  From the
worktree root:

```sh
PY=python3
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
$PY "$ROOT/report/harness/mplusn/check_n_family.py"
nice -n 15 $PY "$ROOT/report/harness/mplusn/exact_deficit_probe.py" --block 20
for CASE in identity n1 boundary; do
  ! $PY "$ROOT/report/harness/mplusn/check_n_family.py" \
    --negative-control "$CASE"
done
```

The identity control's named input is
`(d,g,d_next,k) = (1,1,1,0)`: the correct zero-gap carry is
`K_0(0)=1`, and replacing it by `2` breaks the N2/positive-hit equality.
The N1 control is the cylinder `0^1 1^2`, whose least representative is
exactly `6`; increasing the unconditional lower-bound numerator by one makes
the sharp equality false.  The orbit control is the first visible run triple
of the standing boundary seed `2^16-3`, where an injected `+1` breaks the
affine recursion.  Each control reaches the live equality and exits nonzero.

## Structural disjointness

The author's N2 leg starts from positive integer orbits and discovers 10,397
run triples forward; its other engine starts from words and closed carry
representatives.  The independent core instead chooses `(d,g,d_next)` first,
solves the unique odd toll residue modulo `2^(g+d_next)`, enumerates its
quotient lifts, and only then derives `a_next`.  Thus its enumeration direction
and primary primitive are quotient/residue-first rather than orbit- or
word-first; an orbit segmentation or prefix-carry bug is not shared.  It checks
that

```text
2^(g+d_next) a_next = 3^d a + (2^g-1)
```

is simultaneously N2's affine recursion and the positive-term hit identity,
and that the toll lift has the asserted rent floor.  A separate exact N1
cylinder battery checks the unconditional cross-multiplied bound, forcing
constant, vacuity implication, equality family, and maximal-window gap
identity.  The orbit-facing supplement includes all saturation seeds
`2^N-1`, `2^N-3`, and `2^N-5` for `N=16,32,64`.

The same checker also certifies the mathematical N1(5) refutation.  From the
stated tower recurrence it verifies the exact identities
`2(s_i-1)=3L_i-u_i` and
`2t_i=8L_i-160+2i-sum_{j<=i}u_j`; the terminal heads and zero inventory are
lower-order than `L_i`.  Consequently `t_i/L_i` and `O_{t_i}/L_i` both tend
to `4`, so the displayed deficit ratio tends to `4 log2(3)-5`, not `4/3`.
The exact certificate `3^12 > 2^19` separates the two constants.
It also reproduces the author's independent fixed-point defect at the named
input `k=53`: the constant in `deficit_trend.py` returns `83`, whereas
`2^84 < 3^53 < 2^85` gives the exact floor `84`.  Because the author uses the
same `flog` routine on both sides of its displayed `MATCH`, that agreement can
share the error.
The bounded exact big-integer probe independently recomputes block 20 and gets
`22477159`, while the author routine prints `22465548`, a difference of
`11611`.

These finite computations test the elementary identities.  They cannot prove
COROLLARY N1-prime's universal assertion about every possible archimedean
argument; that sentence requires a mathematical entailment, audited in the
report.

The bounded name-resolution transcript is reproducible after extracting the
exact permitted roots listed in the report:

```sh
$PY "$ROOT/report/harness/mplusn/resolution_probe.py" "$RESOLUTION_FROZEN"
! $PY "$ROOT/report/harness/mplusn/resolution_probe.py" \
  "$RESOLUTION_FROZEN" --negative-control
```

The positive run distinguishes exact `M-plus` spellings (none) from the
unrelated `M_+`/`M_-` map notation on ledger row L333 and arithmetic strings
such as `M+1` or `M+S`; it also inventories the three bridge N-family
headings.  The virtual input `THEOREM M-plus` is the detector's named failing
input.

## Frozen author evidence and gating reproducer

Extract only the pinned plausible-referent and run the four author scripts:

```sh
PIN=aca633b3f2da7d2e677e98f97ccf10bf3372f157
FROZEN="$ROOT/tmp/mplusn_frozen"
mkdir -p "$FROZEN"
git archive "$PIN" \
  math/spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge \
  | tar -x -C "$FROZEN"
EVIDENCE="$FROZEN/math/spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence"
$PY "$EVIDENCE/bridge_driver.py" /tmp/bridge_report.json
$PY "$EVIDENCE/dictionary_deficit_driver.py" /tmp/independent_report.json
$PY "$EVIDENCE/deficit_trend.py" 20
$PY "$EVIDENCE/r2_wedge_driver.py" /tmp/r2_wedge_report.json
$PY "$ROOT/report/harness/mplusn/audit_author_gating.py" "$EVIDENCE"
```

The mutation runner copies the input to temporary directories and changes one
live scope/result path per driver.  It reduces the bridge abstract-word sample
from 24 to 23 while the JSON still says 24; reduces the dictionary exhaustive
ceiling from 14 to 13 (16,382 rather than 32,766 words); changes the first
deficit from `-19` to `-18`; and reduces the R2 endpoint audit from 12 blocks
to 11.  All four author programs still return success.  The reproducer exits
zero only while each defect occurs; a repaired gate makes it fail loudly.
