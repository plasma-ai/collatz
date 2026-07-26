---
name: wall/wallb/value_law/L264_spine_growth_skeleton/evidence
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
updated: 2026-07-24T00:19:19Z
---

# wall/wallb/value_law/L264_spine_growth_skeleton/evidence

[[wall/wallb/value_law/L264_spine_growth_skeleton/_index|..]]

[[wall/wallb/value_law/L264_spine_growth_skeleton/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.1 s, full ~0.2 s): the rung censuses with
cutoff soundness, the B spot values and argmin replays, two-path B agreement,
the frontier law at all 14 (sign, r) cells with achiever and slack pins, the
strict undercuts, the entry tie (383 < 869), the monotone floor with prefix
replays, box-minimality with up-shifted round trips, window stability, the
increment tables, the parity-void cell, the fresh-q legs at (5, +1) and (5, -1)
with the widened window, and a corrupted-frontier negative control.

***

Run `python3 main.py` (add `--quick` for the reduced fence
r <= 5, E_WIN = 28, E_HI = 26 -- the whole battery runs in both
modes; full mode adds the r = 6, 7 law cells and pins and the
widened (5, -1) window leg). Exit 0 = green; exact integer
arithmetic only. Quick ~0.1 s, full ~0.2 s.
