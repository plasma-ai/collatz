# Frozen docket harness

This harness audits pinned commit
`3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`. Run commands from the
worktree root. Every loop has an explicit command-line bound. Claim-bearing
decisions use only Python integers and `fractions.Fraction`; no floating-point
result decides a check.

The local interpreter is
`.fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python`. The frozen
archive must already exist at
`.fractal/main.collatz.g1.verify_spine_pass/tmp/frozen-3b0c8dd0/`.

## Structurally disjoint legs

### L577

```sh
/opt/homebrew/bin/timeout 600s \
  .fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
  .fractal/main.collatz.g1.verify_spine_pass/harness/l577_disjoint.py \
  --seed-limit 500 --hop-cap 20000 \
  --abstract-depth-cap 4 --abstract-gap-cap 3 --abstract-length 4 \
  --output \
  .fractal/main.collatz.g1.verify_spine_pass/harness/runs/disjoint/L577/results.json
```

The author route advances \(T\) one step at a time and uses a reverse suffix
recurrence. This route exhausts abstract anchor depth/gap ledgers, evaluates
the all-later-anchor envelope, jumps actual anchors by the closed batch map,
and computes D3 by a direct quadratic scan. Thus it shares neither relevant
primitive.

### L578

```sh
/opt/homebrew/bin/timeout 600s \
  .fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
  .fractal/main.collatz.g1.verify_spine_pass/harness/l578_disjoint.py \
  --seed-limit 3000 --hop-cap 20000 \
  --output \
  .fractal/main.collatz.g1.verify_spine_pass/harness/runs/disjoint/L578/results.json
```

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

The saturation rows and exact witnesses are printed in
`harness/runs/disjoint/*/{stdout.txt,results.json}`. A proposed
\(5\tau\to4\tau\) mutation is not a valid control because it only decreases an
upper-bound left side; the L578 script uses the falsifiable
\(5\tau\to6\tau\) replacement instead.

## Frozen author reruns

Commands and output are preserved under
`harness/runs/author_evidence/L577/` and
`harness/runs/author_evidence/L578/`. In particular:

```sh
/opt/homebrew/bin/timeout 600s \
  .fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
  .fractal/main.collatz.g1.verify_spine_pass/tmp/frozen-3b0c8dd0/math/g1_tower/L578_clearance_financing_cap/evidence/main.py

/opt/homebrew/bin/timeout 600s \
  .fractal/main.collatz.g1.verify_spine_pass/tmp/venv/bin/python \
  .fractal/main.collatz.g1.verify_spine_pass/tmp/frozen-3b0c8dd0/math/g1_tower/L578_clearance_financing_cap/evidence/verify/main.py \
  --seed-limit 3000 --hop-cap 20000 \
  --output \
  .fractal/main.collatz.g1.verify_spine_pass/harness/runs/author_evidence/L578/verify_fresh_results.json
```

The fresh keeper JSON is byte-identical to the committed snapshot. The author
main's matching “ALL INDEPENDENT CHECKS PASS” output does not rescue its
`eq21_pinch` leg: the source makes that Boolean tautological with `or True`,
and the local disjoint leg prints the exact unmasked counterexample.
