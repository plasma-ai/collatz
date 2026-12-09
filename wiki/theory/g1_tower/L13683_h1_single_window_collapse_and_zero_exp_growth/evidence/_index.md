---
name: theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/evidence
desc: |
  Verification suite for L13683 checking sharp constants lambda_* = 20.398796...
  and height ratio 13.517493..., real-orbit L13493 prefix sums, summation by
  parts, and K_{i*} <= v_2(y_{i*} - y_{i*+1}), lambda = 21 margin > 1/750,
  3x - 1 cycle negative control, and k = 10 double-exponential dimension barrier.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/evidence

[[theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/_index|..]]

[[theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/evidence/main.py|main.py]]: Executable verification suite for `L13683`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Sharp constants (256-bit `flint.arb`):** Certifies `lambda_* = 1/(1 - 3*alpha/5) in (20.398796, 20.398797)` and `alpha + (alpha - 1)*lambda_* in (13.517493, 13.517494) < 14`.
2. **Real-orbit summation by parts and 2-adic collapse:** Verifies exact `L13493` prefix sums `P_i = 2^(S_i) 3^(D_{>=i}) m_i`, `v_2(P_i) = S_i`, summation by parts, and `K_{i*} <= v_2(y_{i*} - y_{i*+1})` across multi-hop windows (`k = 2, 3, 4`) for both `i* = 0` and `i* = 1` (`y_0 = y_1`) orthogonal controls.
3. **`lambda = 21` margin (256-bit `flint.arb`) and `3x - 1` control:** Certifies `eta(21) > 1/1500` (`ceil(1/eta(21)) == 1426`), `eta(100) > 1/100`, and `3x - 1` cycle `{5, 7, 10}` bounded depth.
4. **Dimension barrier:** Verifies `log_2 log_2 B(11, 12, 1, 99) > 950` at `k = 10`.

**What the run cannot show.** The provisional statements-only import `L13653` has an unreleased proof and is assumed as a premise.
