---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/verify/README
title: YAH stage-(b) hostile-audit harness
desc: |
  Two disjoint keeper harnesses from the stage-(b) independent
  verification (three legs), runnable from this route's evidence;
  exact arithmetic only, no float enters a verdict.
tags: []
sources: []
created: 2026-07-31T22:32:12Z
updated: 2026-07-31T22:45:00Z
---

# YAH stage-(b) hostile-audit harness

Two disjoint keeper harnesses from the stage-(b) independent verification
cycle (a blind independent verifier's fresh-context pass), retained in
this route's evidence and runnable from this location. Standard
library only; all mathematical decisions use arbitrary-precision
integers and exact token rewrites (the quota-gap and door-bridge leg
restricts its power comparison to manually normalized base-10,000
limbs); no floating-point value enters a verdict.

## Encoding-lemma leg — independent static/macro/counter attack

```sh
python3 independent_encoding_lemma.py --output encoding_lemma_independent.json \
  --max-exhaustive-d 7 --max-orbit-d 192 --counter-max 8191
```

The independent check completed with exit 0. In its generated JSON,
the `false` leaves under
`reproducibility_findings` are the PIN-STATE artifact defects the cycle
refuted (absent rule JSONs, unresolvable source path, wrapper path) —
preserved as the refutation record; the in-place repairs to those
artifacts are recorded on the route page's stage-(b) verification
record. The mathematical legs (223-rule boundary arithmetic, counter
semantics) pass.

## Quota-gap certificate and door-bridge legs — independent arithmetic/quota/scope attack

```sh
python3 independent_quota_bridge.py --output quota_bridge_independent.json \
  --max-prefix-depth 18
```

The independent check completed with exit 0 and zero false leaves:
the refutation-failed verdict reproduced from this location. Its JSON
records the positive difference `2^5419 - 3^3419` in decimal together
with `difference_sha256`, the SHA-256 of that decimal string — a digest
of the computed integer, not of any file.

## Author-side rerun

The cycle's author-rerun leg is the route's own wrapper,
`../run_fresh_stage_a.py` (repaired when retained here; runs the stage-(a)
producer + disjoint audit whole):

```sh
python3 ../run_fresh_stage_a.py
```

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check:
`verify_lots/` as `verify/`, `independent_lot1.py` as
`independent_encoding_lemma.py`, `independent_lots23.py` as
`independent_quota_bridge.py`, `lot1_independent.json` as
`encoding_lemma_independent.json`, `lots23_independent.json` as
`quota_bridge_independent.json`. This is path maintenance only, recorded in Git;
no check, datum or verdict was edited.

Preserved labels. `independent_quota_bridge.py` keeps the verifier's batch
labels ('Lot 2', 'Lot 3') in its section comments; under the preserved-labels
rule of `wiki/math_authoring.md`, labels inside frozen legs are kept and noted
here rather than rewritten.
