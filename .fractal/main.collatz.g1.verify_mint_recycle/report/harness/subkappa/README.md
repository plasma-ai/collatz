# SUBKAPPA terminating-tape quantifier harness

The named `sub_kappa` object does not occur in the pinned ledger or pinned
L601 tree.  This harness therefore audits the L601 terminating-tape clauses as
the plan-designated plausible referent; it does not identify L601 with a
missing symbol.

All mathematical decisions use Python integers.  No floating-point value or
uncertified numeric enclosure enters a decision, and there are no third-party
dependencies.  From the worktree root:

```sh
PY=python3
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
$PY "$ROOT/report/harness/subkappa/check_quantifiers.py" --max-word-length 10
for CASE in dictionary tape saturation quantifier; do
  ! $PY "$ROOT/report/harness/subkappa/check_quantifiers.py" \
    --max-word-length 10 --negative-control "$CASE"
done
```

The residue-dictionary failing input is the one-letter word `(1,)`, whose
residue is 1 rather than the injected 0.  The finite-tape failing input is seed
6, whose 12-letter prefix reconstructs 6 rather than the injected 7.  The
saturation failing input is `2^16-3`, which does not reconstruct with an
injected `+1`.  The quantifier failing input is the singleton pd inventory
`{3}` at threshold `K=4`: existence is true somewhere but recurrence
`forall K, exists k>=K` is false.  Each negative control exits nonzero.

## Structural disjointness

The pinned author's `tape_infinitude.py` starts with a word and lifts its
realizing residue one affine bit toggle at a time.  The independent leg starts
with every residue modulo `2^N`, iterates `T`, and groups the resulting words
into a brute-force truth table; a closed carry is computed only afterward as a
cross-check.  Thus the verifier's enumeration direction and primary primitive
differ from the author's, so an affine-lift error is not shared.  The leg also
checks the standing boundary seeds `2^N-1`, `2^N-3`, and `2^N-5` for
`N=16,32,64`, finite-tape roundtrips for seeds `0..255`, and exact model
instances distinguishing eventually-always H1, unbounded-but-not-H1, and the
pd-free vacuity convention.  These are bounded checks and are not presented as
a proof of TIF*.

## Author-gating reproducer

Extract only the pinned L601 bytes and run:

```sh
PIN=aca633b3f2da7d2e677e98f97ccf10bf3372f157
FROZEN="$ROOT/tmp/subkappa_frozen"
mkdir -p "$FROZEN"
git archive "$PIN" math/g1_tower/L601_tape_infinitude_form \
  | tar -x -C "$FROZEN"
$PY "$ROOT/report/harness/subkappa/audit_author_gating.py" \
  "$FROZEN/math/g1_tower/L601_tape_infinitude_form/evidence"
```

Fresh author baselines, each bounded either by its finite constants in source
or by the displayed command-line cap, are:

```sh
EVIDENCE="$FROZEN/math/g1_tower/L601_tape_infinitude_form/evidence"
(cd "$EVIDENCE" && $PY main.py)
(cd "$EVIDENCE" && $PY tape_infinitude.py)
(cd "$EVIDENCE" && $PY divergence_is_positional.py)
(cd "$EVIDENCE" && $PY h1_implies_div_check.py)
(cd "$EVIDENCE/verify" && $PY l601_reproduction.py \
  --boundary-max-n 64 --linear-length 512)
(cd "$EVIDENCE/verify" && $PY l601_h1_weakening.py --max-peak 256)
```

The first mutation truncates every computed pd inventory to its single final
point.  That named input must make a genuine recurrence gate fail, but the
pinned script still prints `pd times recur`, its terminal PASS, and rc 0.  The
second flips the computed residue's low bit after the existing assertions,
changing every exact printed one-bit tally while the aggregate stays green.
The control replaces the exact orbit identity's right side by `x_N+1`; it is
rejected with 120 mismatches per seed.  The reproducer exits zero only when
both ungated-result defects and the red control occur exactly as described.
