---
name: theory/wall/format/L160_windowed_format_recomputation/evidence
desc: |
  Machine evidence for L160: tables from scratch with the mod-27
  intertwining; fresh feasibility vectors and infeasibility
  selections at the windowed pins 100477/100488 over 10^5 and the
  C1 = 0 pins 100662/100663 over 10^5, both gauges, exact; grid
  soundness 3^64 > 2^101; the digit-bound bigints (0.4393/0.4495,
  0.6092, 0.1597, 0.1707/0.1708); the delta table brackets; the
  window-violation family. Quick ~2 s; full ~9 s.
tags: []
sources: []
created: 2026-07-23T22:42:08Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/format/L160_windowed_format_recomputation/evidence

[[theory/wall/format/L160_windowed_format_recomputation/_index|..]]

[[theory/wall/format/L160_windowed_format_recomputation/evidence/main.py|main.py]]: ...

***

The machine evidence; entry point main.py (exact arithmetic in every
certificate; floats only in the searches producing candidate
vectors). Quick mode (~2 s, 30 checks) covers the tables, all four
pin certificates in both gauges, grid soundness, the delta table,
and the witness family; default mode (~9 s, 38 checks) adds the
640000- and 128000-exponent bigint digit certificates (0.4393,
0.4495, 0.6092 with sharpness, 0.1597 with sharpness, and the
0.1707/0.1708 upper-endpoint pair).
