---
name: harness/README
title: Independent three-lot verification harness
desc: |
  Exact, structurally disjoint verification legs and negative controls for
  LOSSLAW, BARRIER, and STEPCL.
tags: []
sources: []
created: 2026-07-30T15:45:00Z
updated: 2026-07-30T14:33:44Z
---

# Independent three-lot verification harness

All three legs are self-contained Python programs. They import no corpus code
and use the standard library only. Every verdict-bearing value is an integer,
apart from Lot A's exact `fractions.Fraction` equalities; no floating-point
arithmetic enters a verdict.

From the repository root:

```sh
NODE=.fractal/main.collatz.research.verify_transport_bundles
PY=$NODE/tmp/venv/bin/python

PYTHONDONTWRITEBYTECODE=1 timeout 300 "$PY" \
  "$NODE/memory/harness/lot_a/verify_losslaw.py"
PYTHONDONTWRITEBYTECODE=1 timeout 300 "$PY" \
  "$NODE/memory/harness/lot_b/verify_barrier.py"
PYTHONDONTWRITEBYTECODE=1 timeout 300 "$PY" \
  "$NODE/memory/harness/lot_c/verify_stepcl.py"
PYTHONDONTWRITEBYTECODE=1 timeout 300 "$PY" \
  "$NODE/memory/harness/frozen_surface_audit.py" \
  --archive-root "$NODE/tmp/pin"
```

Each command exits 0 only when its named checks pass. Appending
`--inject-fault` to any command is the required negative control: it prints a
named failure and exits nonzero.  The surface audit reads only the extracted
bytes created by `git archive` at the frozen pin.
