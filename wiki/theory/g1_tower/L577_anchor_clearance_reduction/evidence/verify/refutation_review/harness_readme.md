---
name: theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/refutation_review/harness_readme
title: Run sheet of the reviewer's batch harness of 2026-07-30T09:20:52Z
desc: |
  The reviewer's run sheet for the five structurally disjoint legs of the
  batch pinned on 2026-07-30T09:20:52Z, copied from git history and
  reduced on filing: the rerun of the filed L577 leg from this folder, the
  flags of the four other legs, why each route shares no primitive with
  the author's, the table of discriminating inputs, and the frozen author
  reruns. Only the L577 leg is filed beside it. Node name replaced by a
  role.
tags: []
sources: []
created: 2026-09-18T00:36:14Z
updated: 2026-09-18T00:36:14Z
---

# Run sheet of the reviewer's batch harness of 2026-07-30T09:20:52Z

***

**Provenance.** Copied from
`.fractal/<the reviewer's node>/harness/README.md` as it stood on
2026-07-30T11:32:19Z. What the file is: the reviewer's run sheet for the batch
harness as of 2026-07-30T09:20:52Z -- five legs, one per row. Only the
L577 leg, `l577_disjoint.py`, is filed in this folder; the four other legs and
the recorded run outputs the sheet cites are at the source commit.
`<the reviewer's node>` replaces the node name in the source path above (the
node whose committed surface is the `.fractal/` estate as of
2026-07-30T11:32:19Z). Reduced on filing per docs/verification.md: bookkeeping,
message identifiers, launch commands and run logs removed; the reviewed
subject, attacks, findings, verdict and independence facts are unchanged. The
launch commands, which named the reviewer's uncommitted interpreter and frozen
archive, are replaced by one command that runs the filed L577 leg from this
folder and by the recorded flags of the other legs.

***

# Frozen batch harness

This harness audits the tree as it stood on 2026-07-30T09:20:52Z. Every
loop has an explicit command-line bound. Claim-bearing decisions use
only Python integers and `fractions.Fraction`; no floating-point result
decides a check.

## Structurally disjoint legs

### L577

Run from this folder:

```sh
python3 l577_disjoint.py \
  --seed-limit 500 --hop-cap 20000 \
  --abstract-depth-cap 4 --abstract-gap-cap 3 --abstract-length 4 \
  --output /tmp/L577_disjoint_results.json
```

Green prints `work: seeds=512 times=31835 anchors=8760 abstract_ledgers=6912`
and ends `PASS L577 disjoint envelope, hop, boundary, and recurrence checks`
with exit code 0.

The author route advances \(T\) one step at a time and uses a reverse suffix
recurrence. This route exhausts abstract anchor depth/gap ledgers, evaluates
the all-later-anchor envelope, jumps actual anchors by the closed batch map,
and computes D3 by a direct quadratic scan. Thus it shares neither relevant
primitive.

### L578

The L578 leg (`l578_disjoint.py`, at the source commit) ran with
`--seed-limit 3000 --hop-cap 20000`.

The author route advances \(T\) stepwise, computes future maxima by a reverse
suffix recurrence, and evaluates the displayed product certificate directly.
This route jumps whole anchor blocks, scans all later anchor scores, and uses
the endpoint telescope
\[
x_{j^*}2^\tau\prod(3x)
=x_e3^O\prod(3x+1)
\]
to reduce the certificate to the endpoint LOCK. The orbit, maximum, and
certificate primitives are therefore structurally disjoint. Formula-direct
full-window reconstruction separately attacks the author's disabled
`eq21_pinch` predicate.

### L579

The L579 leg (`l579_disjoint.py`, at the source commit) ran with
`--seed-limit 3000 --hop-cap 20000 --a-max 64 --b-max 40 --odd-max 33
--gap-max 6 --threshold-search-cap 1000`.

The author advances \(T\) one step at a time, fixes the power-of-three
exponent and recognizes powers of two, and cross-multiplies the telescope.
This route jumps anchor blocks, fixes the power-of-two exponent and recognizes
powers of three, and evaluates the telescope with exact `Fraction`s. It also
checks the threshold by integer comparisons rather than the author's search
predicate.

### L580

The L580 leg (`l580_disjoint.py`, at the source commit) ran with
`--source-m-max 127 --d-max 3 --g-max 3 --bridge-w-max 3
--saturation-hops 8`.

The author harvests raw forward shortcut-\(T\) orbits, while the delivered
keeper chooses endpoints and solves backward. This third route exhausts
bounded exponent words first and then solves THEOREM U algebraically forward.
It checks every proper coordinate subsum directly and recovers the word from
exact projective `Fraction` ratios.

### L428

The L428 leg (`l428_disjoint.py`, at the source commit) ran with
`--blocks 500 --d-max 8 --g-max 8 --next-d-max 8 --m-max 511
--saturation-hops 8`.

The claim author expands abstract schedules point by point and uses reverse
suffix maxima; the delivered keeper scans every later block triple. This
third route proves the infinite schedule envelopes from closed anchor-time
polynomials and exact first differences, without constructing a schedule or
scanning its tail. It separately solves THEOREM U over a bounded
exponent/mantissa box rather than harvesting orbits.

Every leg's seed battery includes all twelve standing saturation skeletons
\(2^N-1,2^N-3,2^N-5\) for \(N=32,64,128,256\).

## Discriminating inputs

| Leg or mutation | Input that makes it fail |
|---|---|
| L577 weak record changed to strict | seed 24, time 0 |
| L577 recursion depth coefficient \(3\to2\) | abstract depths `(1,1,1,1)`, gaps `(1,1,1)` |
| L577 reset/carry claimed exclusive | seed 27, anchor time 18 |
| L577 hop carry \(2^g-1\to2^g+1\) | seed \(2^{32}-1\) |
| L577 \(5a\ge Q\) changed to \(5a>Q\) | seed 27, time 15 |
| L577 pd-anchor recurrence restricted to depth \(\ge2\) | seed 1, time 0 |
| L578 pd charge \(5\to4\) | seed 27, anchor index 6 |
| L578 certificate \(5\tau\to6\tau\) | seed 1, anchor index 0 |
| L578 endpoint factor \(8\to4\) | seed 1; also fires on every saturation skeleton |
| L578 \(O/E\) swap | seed 1915, anchor index 0 |
| L578 even budget \(32^E\to64^E\) | seed 1, anchor index 0 |
| L578 claimed improvement \(>409\to>451\) | \(6912^{451}\ge32\cdot6859^{451}\) |
| L578 packing funding bound replaced by \(1\) | seed 27, anchor index 7 |
| L578 next pd anchor replaced by next anchor | seed 27, anchor index 7 |
| L578 \(O=0\) omitted | seed 1, anchor index 0 |
| Author `eq21_pinch` before `or True` | seed 145, window `[218,109,164,82,41,62]` |
| L579 LTE omits the \(+1\) | \(t=2\) |
| L579 positive carry changed to negative | seed 1 |
| L579 separation strengthened across carry signs | signed type `(1,1,-1)` |
| L579 \(2^g-1\) changed to \(2^g+1\) in the cofactor control | seed 23, first hop |
| L580 positive carry changed to negative | word `(1,1,1)`, mantissas `(1,1)` |
| L580 endpoint primes omitted from the place set | the first retained endpoint with an odd prime |
| L580 a ladder depth is dropped | the first retained width-2 bridge |
| L580 projective labels are permuted | the first retained nonconstant word |
| L580 \(v_2(x+1)\) changed to \(v_2(x-1)\) | seed \(2^{32}-1\) |
| L428 backward gap \(2i\to2i-1\) | abstract block 3 |
| L428 threshold \(5a\to4a\) | abstract block 3, run depth 2 |
| L428 pd anchors replaced by all anchors | abstract block 2 |
| L428 carry sign reversed | \((d,g,d',m,m')=(1,1,1,1,1)\) |
| L428 cofactor carry \(2^g-1\to2^g+1\) | the \(23\to5\) hop \((3,4,1,3,3)\) |
| L428 gap-one coprimality extended to \(g\le2\) | \((1,2,2,15,3)\) |
| L428 schedule declared to be a positive orbit | backward block 1, which has no seed/value/mantissa fields |

The saturation rows and exact witnesses are printed by each leg and written
to its `results.json`; the recorded outputs are at the source commit. A
proposed \(5\tau\to4\tau\) mutation is not a valid control because it only
decreases an upper-bound left side; the L578 script uses the falsifiable
\(5\tau\to6\tau\) replacement instead.

## Frozen author reruns

The reviewer reran each row's author evidence from the frozen archive of the
pin, recording the exact command, stdout, stderr, status, and any
fresh/committed comparison at the source commit. In particular, L578's
`evidence/main.py` and its keeper `evidence/verify/main.py` (with
`--seed-limit 3000 --hop-cap 20000`) were rerun.

The fresh keeper JSON is byte-identical to the committed snapshot. The author
main's matching “ALL INDEPENDENT CHECKS PASS” output does not rescue its
`eq21_pinch` leg: the source makes that Boolean tautological with `or True`,
and the local disjoint leg prints the exact unmasked counterexample.

L579's primary output prints its advertised finite counts but also prints
`N3_carry_plus_one: false`; its delivered keeper differs from the committed
JSON in the embedded output path. L580's root and pre-repair keeper reruns
byte-match their respective committed records. L428's root keeper,
record-margin, and saturation reruns byte-match; its cofactor and large-census
outputs reproduce the advertised counts. See the verdict report for the exact
mathematical scope of each finding.
