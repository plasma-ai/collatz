---
name: theory/wall/wallb/value_law/L264_spine_growth_skeleton/evidence
desc: |
  Machine evidence for L264: rung censuses with cutoff
  arithmetic, spot values and argmin replays, two-path B
  agreement, the frontier law at all 14 (sign, r) pairs with
  achiever/slack pins and strict undercuts, the entry tie
  (383 < 869), the monotone floor with prefix replays,
  box-minimality with shift-reduce round trips, window stability,
  the increment tables, the parity-void cell, fresh-q legs with
  the widened (5, -1) window, and the negative control. Quick
  ~0.1 s, full ~0.2 s.
tags: []
sources: []
created: 2026-07-24T00:19:19Z
updated: 2026-12-04T02:12:50Z
---

# theory/wall/wallb/value_law/L264_spine_growth_skeleton/evidence

[[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_index|..]]

[[theory/wall/wallb/value_law/L264_spine_growth_skeleton/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/wall/wallb/value_law/L264_spine_growth_skeleton/evidence/main.py` (add `--quick` for the reduced fence
r <= 5, E_WIN = 28, E_HI = 26 -- the whole battery runs in both
modes; full mode adds the r = 6, 7 law cells and pins and the
widened (5, -1) window leg). Exit 0 = green; exact integer
arithmetic only. Quick ~0.1 s, full ~0.2 s.
