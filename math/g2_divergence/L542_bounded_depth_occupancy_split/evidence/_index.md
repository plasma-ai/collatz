---
name: g2_divergence/L542_bounded_depth_occupancy_split/evidence
desc: |
  Exact checks for L542's (B+1)-bonacci convention,
  generating-function mass identity and geometric tail,
  small bounded-depth orbit prefixes, and the depth-one descent.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-26T00:00:00Z
---

# g2_divergence/L542_bounded_depth_occupancy_split/evidence

[[g2_divergence/L542_bounded_depth_occupancy_split/_index|..]]

[[g2_divergence/L542_bounded_depth_occupancy_split/evidence/main.py|main.py]]:
Exact recurrence, rational generating-function, tail, and small-orbit checks.

***

Run `python3 main.py --quick` from this folder; the default run and `--quick`
execute the same checks.  Expected runtime is a few seconds.  The finite orbit
scans are corroboration, not a proof of registry row L398's universal
occupancy theorem.
