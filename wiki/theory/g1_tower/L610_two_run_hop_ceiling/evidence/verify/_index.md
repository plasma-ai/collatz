---
name: theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify
desc: |
  Verification records for L610: the keeper harness of the batch review
  that adjudicated the pre-repair card refuted-as-stated (an upper
  enclosure of c_M used for lower-bound side conditions), whose Leg A
  certifies them with lower enclosures; and refutation_review/, the
  record of the statement frozen on 2026-10-07 (refutation-failed; PASS,
  tier 1, conditional on L591 (A.4) and (C.2)).
tags: []
sources: []
created: 2026-07-30T19:22:50Z
updated: 2026-10-07T23:42:19Z
---

# theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/_index|..]]

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/main.py|main.py]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/_index|refutation_review/]]: Refutation-charge review of L610 as frozen on 2026-10-07: the reviewer's
report (refutation-failed, read as conditional on L591 (A.4) and (C.2);
five non-refuting findings) with its interval leg, and the grade (PASS,
tier 1 asserted with conditions) with the grader's own leg; reviewer and
grader are fresh-context sessions of Claude Opus 5.5.

***

Exact rerun from this directory (the default runs all three legs):

```sh
python3 main.py --leg all --small-seed-max 750 --saturation-max-n 2000 \
  --max-raw-steps 50000 --max-anchor-hops 300
```

GREEN prints `RESULT PASS` with exit code 0, covering the boundary
family 2^N-1, 2^N-3, 2^N-5 for N in {64, 257, 1024, 2000}. The named
failing inputs — `--leg A --mutation gamma75` (the refuted 7.5e13
calibration), `--leg B --mutation carry-sign` (reverse the positive
Mersenne carry in (0.1)), `--leg C --mutation transfer-index` (advance
one rather than two charter indices at an odd T value) — each print
`RESULT FAIL` and exit nonzero. Every decision is an exact `int` or
`fractions.Fraction` comparison; no floating-point value enters a
decision.

`refutation_review/` is the record of the refutation-charge review of the
statement as frozen on 2026-10-07: verdict refutation-failed, read as an
explicit conditional on L591 (A.4) and (C.2); grade PASS, tier 1 asserted
for the outright displays and for the rest as implications from those
clauses as they read on 2026-10-07. Its filing page states the filing
facts, the exposures with the grade's ruling, and the rerun lines of the
reviewer's and the grader's legs. The keeper harness above belongs to the
pass over the pre-repair card and warrants nothing for the repaired
statement.
