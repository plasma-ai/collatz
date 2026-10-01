---
name: theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/README
title: L574 independent verification harness
desc: Rerun instructions and leg inventory for the batch subject-3 harness preserved for L574.
tags: []
sources: []
created: 2026-07-30T15:47:11Z
updated: 2026-09-05T00:54:50Z
---

# L574 independent verification harness

***

Run every command from the repository root.  Every claim byte is extracted
from commit `42d65f4366d45736499f7c469a453643ab532b87` with `git archive`;
no author working-tree byte is read.  `PYTHONDONTWRITEBYTECODE=1` keeps the
preserved harness free of generated caches.

## Independent mathematical battery and author reproduction

```sh
env PYTHONDONTWRITEBYTECODE=1 python3 \
  collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/verify.py \
  --repo-root . \
  --out-dir tmp/corner_rescope/l574/independent

env PYTHONDONTWRITEBYTECODE=1 python3 \
  collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/verify.py \
  --repo-root . \
  --out-dir tmp/corner_rescope/l574/controls \
  --controls
```

The independent legs use exact `Fraction` arithmetic, coefficient dynamic
programming, direct recursive carry evaluation, integer-cleared reverse
enumeration, and a separately implemented directed Decimal/log-series
enclosure.  They check the repaired displayed-rational floor, the
`2,015,538 = 2,014,585 + 953` word inventory, all 2,014,585 positive-Delta
words, the exact 139 threshold and 150/302 staircase, the 9,654/741/0
depth-two partition, all 10,395 off-integer bases, the unique least-distance
pair `(5,119)`, and the 163/313 89-term staircase.

This route imports no author function.  In particular, the depth-two census
uses direct integer-cleared inequalities rather than the author's 1,200-bit
logarithm sandwich, while the independent analytic leg brackets logarithms
with a different finite Fraction series and widens every Decimal operation by
explicit ulps.  The frozen author entry point is then run only as an object
under test.  Its 44 printed PASS rows, terminal marker, and regenerated census
snapshots are checked.

The control command plants twelve adverse inputs: a wrong displayed floor; a
doubled \(q^{28}\); an off-by-one word inventory; a broadened falsehood guard;
a false threshold 140; mutations across both exact threshold boundaries; a
\(2^{57}\) census edge; a false \(10^{-3}\) distance floor; starved log
precision; a wrong author PASS count; and a wrong frozen depth-two expected
count.  Each must print `CONTROL FLIPPED`; acceptance exits nonzero.

## Surviving reproducibility-note attack

```sh
env PYTHONDONTWRITEBYTECODE=1 python3 \
  collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/surface_attack.py \
  --repo-root .

env PYTHONDONTWRITEBYTECODE=1 python3 \
  collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/surface_attack.py \
  --repo-root . --controls
```

The real command exhibits the exact skipped negative-Delta word `(1,)` behind
the false “both signs” utility note and independently counts 44 actually
printed PASS rows against the batch report's advertised 34.  The control
repairs both phrases in memory and must print `CONTROL FLIPPED`.

## Depth-two sequence-inventory attack

```sh
env PYTHONDONTWRITEBYTECODE=1 python3 \
  collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/staircase_attack.py \
  --repo-root .

env PYTHONDONTWRITEBYTECODE=1 python3 \
  collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/staircase_attack.py \
  --repo-root . --controls
```

The proof budgets 89 post-base terms without imposing \(J=91\).  The real
command constructs \(J=1,335,003\), \(s_1=5\), \(s_2=119\), and
\(s_m=P_m\) for all later levels.  Exact inequalities show that this
positive-letter weight-\(A\) word meets the displayed staircase while its
scaled tail is greater than \(1/2\), so the staircase does not imply the
corollary's exact tail hypothesis.  The control adds the missing \(J=91\)
inventory fence in memory; it must exclude the witness and print
`CONTROL FLIPPED`.

## Strict dependency attack

```sh
env PYTHONDONTWRITEBYTECODE=1 python3 \
  collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/dependency_attack.py \
  --repo-root . --parent-branch 88a7966938475d1a5adb3c57bcbbafb88436a75a \
  --report collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope_report.md

env PYTHONDONTWRITEBYTECODE=1 python3 \
  collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/dependency_attack.py \
  --repo-root . --parent-branch 88a7966938475d1a5adb3c57bcbbafb88436a75a \
  --report collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope_report.md \
  --controls
```

The commands replay the dependency assessment against the recorded ledger at
`88a7966938475d1a5adb3c57bcbbafb88436a75a:math/lemmas.md`; no private
branch is required. The original audit read the then-current author ledger.
The real attack exhibits both part-(e) failures: L575 is tier 0 in that ledger
and subject 1 did not pass this batch. The control substitutes an unstaled
tier-1, `refutation-failed` L575; it must clear the same predicates and print
`CONTROL FLIPPED`. The checker's expected report headings follow the retained
report's batch vocabulary (`## Subject 1 — L575`, `## Subject 2 — L573`),
edited in step with the report under convention 9; the current text is the
reviewed text, and the subject revision, paths and verdicts are unchanged.
