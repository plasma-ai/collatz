---
name: theory/spine_potential/L8982_calendar_band_drift
desc: "Uniform signed drift of the actual calendar-truncated size-window law remains open."
tags: []
sources: []
id: L8982
statement: |
  For the actual complete-source A_L of L8973 there exist H0>=1 and
  0<=rho<1 such that for every integer L>=0 and every H>=H0,
  sum_(x in B_H)A_L(x)r(x)<=rho A_L(B_H).
  All original sources and the complete calendar boundary are retained.
status: open
depends_on: [L8973]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:30:36Z
---

# theory/spine_potential/L8982_calendar_band_drift

[[theory/spine_potential/_index|..]]

***

**Standing.** Open. No proof of the uniform estimate is recorded.

**Dependency roles.** [[theory/spine_potential/L8973_calendar_window_green_consumer/_index|L8973 defines the complete finite laws and proves the sufficient consumer]].

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The uniform estimate remains open; the linked research sketch states its two unpaid terms and completed first tests.
