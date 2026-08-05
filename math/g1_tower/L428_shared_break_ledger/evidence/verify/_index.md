---
name: g1_tower/L428_shared_break_ledger/evidence/verify
desc: |
  The keeper harness of the independent verification wave whose
  adversarial pass adjudicated the pre-repair repaired-statement
  surface refuted-as-stated -- the record-margin countermodels are
  abstract run/gap schedules, not T-orbits, so the actual-orbit
  strictness sentence overreached -- while the H1 <-> Q_r -> infinity
  along-pd-anchors equivalence survived; the repaired card consumed
  those findings.
tags: []
sources: []
created: 2026-07-29T23:30:00Z
updated: 2026-08-05T02:50:54Z
---

# g1_tower/L428_shared_break_ledger/evidence/verify

[[g1_tower/L428_shared_break_ledger/evidence/_index|..]]

[[g1_tower/L428_shared_break_ledger/evidence/verify/README|README]]: Run sheet for the independent L428-repair attack harness: the exact
rerun command, the harness's structural disjointness from the frozen
author program (block-level triples, direct clearance comparison),
the per-leg failing-input mutations, and the saturation battery.

[[g1_tower/L428_shared_break_ledger/evidence/verify/main.py|main.py]]: The structurally disjoint checker: works at block level from
(anchor, depth, gap) triples, computes every clearance by direct
all-later-anchor comparison, checks both countermodel families
against closed-form score differences, keeps the abstract-schedule
and positive-orbit scopes separate, and guards the run law on the
saturation battery, with a named mutation failing input per leg.

[[g1_tower/L428_shared_break_ledger/evidence/verify/results.json|results.json]]: The recorded output of the wave's keeper run (zero evidentiary
weight; re-run main.py and compare).

***

Exact rerun from the repository root:

```sh
python3 math/g1_tower/L428_shared_break_ledger/evidence/verify/main.py \
  --blocks 160 \
  --saturation-hops 8 \
  --output /tmp/L428_verify_results.json
```

GREEN prints `backward: blocks=160 failures=0 Q_i=max(0,3-i)` and
`forward: blocks=160 failures=0 Q_deep=3i Q_shallow=3i+1`, the twelve
saturation skeletons 2^N-1, 2^N-3, 2^N-5 for N in {32, 64, 128, 256},
every mutation failing input, the scope sentence that no integer seed
or THEOREM-U mantissa stream is supplied, and ends

```text
PASS L428 repaired equivalence algebra; FAIL old-depth witness scope
```

with exit code 0; the fresh scratch output must match the committed
`results.json`.
