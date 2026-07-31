---
name: g2_divergence/L568_coset_minimum_reduction/routes/yah_termination_certificates/evidence/stage_b/verify_lots/README
title: YAH stage-(b) hostile-audit harness
desc: |
  Two disjoint keeper harnesses from the stage-(b) three-lot
  verification cycle, adopted into this route's evidence with fresh
  runs from this location; exact arithmetic only, no float enters a
  verdict.
tags: []
sources: []
created: 2026-07-31T22:32:12Z
updated: 2026-07-31T22:45:00Z
---

# YAH stage-(b) hostile-audit harness

Two disjoint keeper harnesses from the stage-(b) three-lot verification
cycle (a blind steward's independent fresh-context pass), adopted into
this route's evidence with fresh runs from this location. Standard
library only; all mathematical decisions use arbitrary-precision
integers and exact token rewrites (the lots-2–3 leg restricts its power
comparison to manually normalized base-10,000 limbs); no floating-point
value enters a verdict.

## Lot 1 (encoding lemma) — independent static/macro/counter attack

```sh
python3 independent_lot1.py --output lot1_independent.json \
  --max-exhaustive-d 7 --max-orbit-d 192 --counter-max 8191
```

Fresh run from this directory: exit 0 (`lot1_independent.log`,
`lot1_independent.json`). The `false` leaves under
`reproducibility_findings` are the PIN-STATE artifact defects the cycle
refuted (absent rule JSONs, unresolvable source path, wrapper path) —
preserved as the refutation record; the in-place repairs to those
artifacts are recorded on the route page's stage-(b) verification
record. The mathematical legs (223-rule boundary arithmetic, counter
semantics) pass.

## Lots 2–3 (quota-gap certificate, door bridge) — independent arithmetic/quota/scope attack

```sh
python3 independent_lots23.py --output lots23_independent.json \
  --max-prefix-depth 18
```

Fresh run from this directory: exit 0, zero false leaves
(`lots23_independent.log`, `lots23_independent.json`) —
refutation-failed reproduced from the filed location.

## Author-side rerun

The cycle's author-rerun leg is the route's own wrapper,
`../run_fresh_stage_a.py` (repaired at adoption; runs the stage-(a)
producer + disjoint audit whole):

```sh
python3 ../run_fresh_stage_a.py --timeout-seconds 240
```
