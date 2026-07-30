---
name: g1_tower/L610_two_run_hop_ceiling/evidence/verify
desc: |
  The keeper harness of the pooled independent docket pass whose
  adversarial audit adjudicated the pre-repair card refuted-as-stated
  -- the author drivers' fixpoint side-condition legs use an upper
  enclosure of c_M, which cannot certify the displayed lower-bound
  side conditions -- while the two-run ceiling, corrected sign, orbit
  count, C-to-T bridge, and first-power-log floor survived conditional
  on repaired L591(A.4)/(C.2)/(C.3); its Leg A certifies the side
  conditions with lower enclosures, and the repaired card consumed
  those findings.
tags: []
sources: []
created: 2026-07-30T19:22:50Z
updated: 2026-07-30T19:22:50Z
---

# g1_tower/L610_two_run_hop_ceiling/evidence/verify

[[g1_tower/L610_two_run_hop_ceiling/evidence/_index|..]]

[[g1_tower/L610_two_run_hop_ceiling/evidence/verify/main.py|main.py]]: The structurally disjoint checker, three legs: Leg A encloses
logarithms by an alternating Mercator series after exact 65/64 range
reduction (neither the author's atanh brackets nor its dyadic
snapping) and certifies the envelope and fixpoint side conditions
with correct interval directions, the 9.4e13 point/slope argument,
the exact 7.5e13 obstruction scope, and the kappa = 1 bridge; Leg B
walks the shortcut map one raw state at a time (no algebraic anchor
jump) and checks (0.1), (0.3), both ceilings, both floors, and the
C-to-T indexing on every realized hop; Leg C drives the same state
machine over the standing boundary family through N = 2000, with
three named mutation failing inputs across the legs.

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
