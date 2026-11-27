---
name: research/g2_native_remainder/reduced_shadow_renewal/evidence/util
desc: Exact native arithmetic, coupled clocks, finite window witnesses and bounded-history strategy games used by the evidence entry point.
tags: []
sources: []
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:20:00Z
---

# Evidence helpers

***

The evidence entry point calls every helper group. `core.py` provides
ordinary and odd-denominator native steps; `coupling.py` checks the
actual reduced pair; `windows.py` reconstructs the finite witness and
local prices; `recodings.py` solves only the declared finite games.
