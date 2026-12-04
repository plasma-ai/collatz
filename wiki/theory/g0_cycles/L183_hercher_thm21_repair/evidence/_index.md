---
name: theory/g0_cycles/L183_hercher_thm21_repair/evidence
desc: |
  Machine evidence for L183: certified constants from independent
  routes, Lemma C on the working grid, the part-A whole-cycle witness
  checked against every cited ingredient (and the front-loaded
  configuration's missing completion), the seven-round m = 91
  calibration ladder re-derived from scratch in all three width
  modes (exact integer match), per-round strict ordering of the
  widths, the m2 = 2 reversal, and (full) the 185-ladder Corollary 24
  coverage sweep plus the m = 92 stall.
tags: []
sources: []
created: 2026-07-23T17:37:37Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L183_hercher_thm21_repair/evidence

[[theory/g0_cycles/L183_hercher_thm21_repair/_index|..]]

[[theory/g0_cycles/L183_hercher_thm21_repair/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L183_hercher_thm21_repair/evidence/main.py` (--quick skips the coverage sweep and the
m = 92 stall). Exact arithmetic only; exit 0 means every check
passed.
