---
name: g0_cycles/L183_hercher_thm21_repair/evidence
desc: |
  Machine evidence for L183: certified constants from independent
  routes, Lemma C on the working grid, the part-A
  counter-configuration checked against every cited ingredient, the
  seven-round m = 91 calibration ladder re-derived from scratch in
  both width modes (exact integer match), per-round strict
  tightening, the m2 = 2 reversal, and (full) the 185-ladder
  Corollary 24 coverage sweep plus the m = 92 stall.
tags: []
sources: []
created: 2026-07-23T17:37:37Z
updated: 2026-07-23T17:37:37Z
---

# g0_cycles/L183_hercher_thm21_repair/evidence

[[g0_cycles/L183_hercher_thm21_repair/_index|..]]

[[g0_cycles/L183_hercher_thm21_repair/evidence/main.py|main.py]]: Deterministic
exact-arithmetic verifier (exit 0 = green; < 1 s quick, ~3 s full): certified
delta and ln 2 enclosures from independent routes, Lemma C's v_l monotonicity
on the working grid, the part-A counter-configuration at (m, K) = (91, 7e11)
satisfying every cited ingredient while the printed conclusion fails, the
seven-round m = 91 calibration ladder re-derived in both width modes with
exact integer match, strict per-round tightening W_rep < W_printed, and the
m2 = 2 reversal. Full mode adds the 185-ladder Corollary 24 coverage sweep
and the m = 92 stall and transition floors.

***

Run `python main.py` (--quick skips the coverage sweep and the
m = 92 stall). Exact arithmetic only; exit 0 means every check
passed.
