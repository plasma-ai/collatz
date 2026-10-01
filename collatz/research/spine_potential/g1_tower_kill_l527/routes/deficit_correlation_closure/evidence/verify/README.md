---
name: research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/evidence/verify/README
title: PDHORIZON independent attack harness
desc: |
  Exact rerun commands and named failing inputs for the independent
  pd-horizon legs: the exact reproduction (with the constant bracketed
  by giant integer-power certificates) and the pinned-defect gating
  reproducer.
tags: []
sources: []
created: 2026-08-04T23:27:19Z
updated: 2026-09-05T00:54:50Z
---

# PDHORIZON independent attack harness

***

All decisions are Python integer operations; stdlib only. Exact reruns
from the repository root:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/evidence/verify/check_pdhorizon.py
python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/evidence/verify/check_pdhorizon.py --constant-only
```

The `--constant-only` leg reruns just the exact certificate bracket of
the horizon constant: `32^122392 < 27^122392 · 2^30000` and
`32^122393 > 27^122393 · 2^30000`, placing it in
`(12.2392, 12.2393)` and refuting the pinned `12.2394...` decimal.

The reproduction is structurally disjoint from the author's route: it
enumerates states directly rather than sites discovered along seed
orbits, and constructs the Z2 fence backwards from finite parity
cylinders. It includes the saturation families `2^N − 1`, `2^N − 3`,
`2^N − 5` at `N = 32, 64, 96`.

## Named failing input

The certificate control uses `(y,k) = (2,1)`, for which the correct
certificate is `64 <= 729`; it must exit nonzero:

```sh
! python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/evidence/verify/check_pdhorizon.py --negative-control
```

## The pinned-defect gating reproducer

`audit_author_gating.py` takes the path of the author's
`pd_horizon_check.py`, copies it to a temporary tree, doubles the
computed site increment, and runs the copy. It exits 0 exactly while
the ungated-count defect reproduces — i.e. against the pre-repair
script extracted from the pin
(`git archive aca633b3f2da7d2e677e98f97ccf10bf3372f157`). Against the
live, repaired script it goes red — that red is the repair's firing
control, not a harness failure.
