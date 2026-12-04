---
name: theory/wall/wallb/d1/L307_schedule_cycle_bridge/evidence
desc: |
  Machine evidence for L307: lift and affine soundness with
  controls, the cylinder floor 2^(N+1) - 28 at every odd O in
  3..29 with brute uniqueness scans, the exact (17, 27) kill
  (quotient 599450, margins pinned), the per-word pinch over the
  12 + 117 census words, the integrality ladder to M = 200, the
  criticality census with exact prices, and the in-vivo prefix
  price. Exact arithmetic everywhere. Quick ~0.2 s, full ~0.4 s,
  exit 0 = green.
tags: []
sources: []
created: 2026-07-24T02:12:21Z
updated: 2026-12-04T02:12:50Z
---

# theory/wall/wallb/d1/L307_schedule_cycle_bridge/evidence

[[theory/wall/wallb/d1/L307_schedule_cycle_bridge/_index|..]]

[[theory/wall/wallb/d1/L307_schedule_cycle_bridge/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/wall/wallb/d1/L307_schedule_cycle_bridge/evidence/main.py` (full) or
`uv run --no-sync python wiki/theory/wall/wallb/d1/L307_schedule_cycle_bridge/evidence/main.py --quick`; exit 0 with
34 checks in either mode is green. Quick ~0.2 s; full ~0.4 s, adding
the O = 7 brute uniqueness scan (2^13 points), the denominator-floor
induction to M = 200, and the 200001-point in-vivo scan (quick fences
these at O <= 5, M <= 60, 20001). Every check is cheap to re-run
and transcript bytes carry no evidentiary weight. The census enumerator is
this file's own re-derivation (no cross-claim imports); its counts
12/117 and 13/14/15 are checked against L298's committed census as
data.
