# Repair-wave verification harness

This directory is the node-local, exact-arithmetic attack harness for the
frozen docket at commit
`751891a6a4575e086cbe9e7ea2bed24015b5cf2f`.

From the repository root, after extracting the frozen paths under
`.fractal/main.collatz.g1.verify_repair_wave/tmp/pin`, run:

```sh
PY=.fractal/main.collatz.g1.verify_repair_wave/tmp/venv/bin/python
H=.fractal/main.collatz.g1.verify_repair_wave/harness
P=.fractal/main.collatz.g1.verify_repair_wave/tmp/pin

$PY $H/disjoint_docket.py \
  --claim L600 --word-bits 7 --boundary-hops 32 --witness-depth 24 \
  --output $H/runs/L600_disjoint.json
$PY $H/disjoint_docket.py \
  --claim L601 --boundary-hops 32 --linear-length 384 \
  --output $H/runs/L601_disjoint.json
$PY $H/disjoint_docket.py \
  --claim L599 --seed-max 400 --step-cap 2000000 --tail-steps 96 \
  --boundary-hops 12 --output $H/runs/L599_disjoint.json
$PY $H/disjoint_docket.py \
  --claim L428 --schedule-blocks 120 --hop-depth-max 7 \
  --hop-mantissa-max 511 --boundary-hops 8 \
  --output $H/runs/L428_disjoint.json
$PY $H/surface_attacks.py \
  --pin-root $P --subprocess-timeout 120 \
  --output $H/runs/surface_attacks.json
$PY $H/spare_surface_recheck.py \
  --pin-root $P --subprocess-timeout 120 \
  --output $H/runs/s1_surface_recheck.json
```

All search and iteration bounds are command-line arguments. Claim-bearing
arithmetic uses Python integers and `fractions.Fraction`; no floating-point
comparison is used. Each program exits nonzero if an assertion or required
negative control fails.

## Structural disjointness

- **L600.** The frozen author programs scan candidate residues and print
  forward tables. The disjoint leg constructs the affine cylinder
  \(2^N x_N=3^{O_N}x_0+C_N\), solves its residue congruence, and Hensel-lifts
  \(q\) one binary digit at a time. The forward orbit is only a final
  cross-check.
- **L601.** The author lift toggles one cylinder bit at a time. This leg uses
  the closed affine carry and exact `Fraction` sandwich directly, including a
  critical-word construction by comparing \(3^o\) and \(2^N\).
- **L599.** The author computes suffix maxima by reverse dynamic programming.
  This leg compares every retained time and every later time directly. A
  certified `1,2` periodic tail bounds the omitted infinite suffix.
- **L428.** The author record-margin program expands artificial schedules
  time-by-time. This leg proves their envelopes from block-start polynomials
  and first differences, and separately generates hop words by solving
  THEOREM U algebraically rather than harvesting raw orbits.

Thus none of the four reproduction legs shares the relevant algorithmic
primitive with its author route.

## Standing boundary family and failing inputs

Every claim leg includes \(2^N-1,2^N-3,2^N-5\) for
\(N\in\{32,64,128,256\}\).

- L600 fails if the highest Hensel bit of the compatible \(q\) is flipped;
  its clearance-fence witness also fails if the future run length is reduced
  by one while the old \(3r-4\) lower bound is retained.
- L601 fails on the shifted carry injection \(2^{k+1}\) in place of \(2^k\).
- L599 fails on seed 3 if the \(Q>0\) fence is dropped, on seed 27 if the
  previous-pd anchor replaces the immediately previous all-anchor, and on the
  twin cycle \(5\to7\to10\to5\) if the plus sign is used.
- L428 fails at block 3 if \(g_i=2i\) is changed to \(2i-1\), at block 2 if
  all anchors are relabelled pd in the alternating schedule, on
  \(2^{32}-1\) if \(v_2(x-1)\) replaces \(v_2(x+1)\), and on the
  \(m=m'=1,d=d'=g=1\) hop if the carry sign is reversed.

`surface_attacks.py` supplies the two decisive repaired-surface controls. It
mutates a scratch copy of the frozen evidence only:

- L600's aggregate still exits zero and prints `ALL CHECKS PASS` after four
  predicted 3-adic residues and both access-zero values are made false.
- L601's aggregate still exits zero and prints `ALL CHECKS PASS` after its
  four sample positions are reversed, making both displayed magnitude lists
  strictly decreasing while the prose still says “rising without bound”.

It also checks that L599 carries the exact repaired twin counterexample and
that L428's repaired pooled-docket rosters agree and its L579 read is
explicitly provisional.

The final command is the ordered s1 spare lot. It reruns the repaired L578,
L579, and L580 author evidence, exercises an exit-determining mutation of
L578's `eq21_pinch` and L579's N3 control, reruns the structurally disjoint
L578/L579 keepers (including all twelve standing skeletons), verifies L579's
documented byte-for-byte results path, compares L580's fresh author JSON
byte-for-byte, and checks the two repaired L580 card notes.
