---
name: theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/evidence
desc: "Recompute literal edges, prime factors, quadratic moments, residue-tagged balances and actual boundaries for two exact positive certificates."
tags: []
sources: []
created: 2026-10-26T09:00:00Z
updated: 2026-10-26T09:02:55Z
---

# theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/evidence

[[theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/_index|..]]

[[theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/evidence/main.py`.
The default invocation checks both retained certificates in full, with
integer arithmetic and the shared Checker harness. It takes seconds and
less than 2 GiB, needs no optimizer and creates no output files.

`assets/simple22.json` records the unit-weight certificate with distinct
inputs and outputs. `assets/tagged51.json` records the positive integer
weighted certificate with residue-tagged prime valuations modulo 12. The
driver recomputes each 3x+1 edge and its valuation, factors all endpoints,
checks the claimed projections exactly, and verifies nonzero full boundary.
Eight accepted control cycles are also replayed.

No infeasibility or optimization status is retained or used. No claim of
minimum support, search completeness or actual positive integer cycle follows.
The [[theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/_proof|written proof]]
explains why these finite equalities preclude the stated uniform strict drift.
