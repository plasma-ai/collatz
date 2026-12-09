---
name: theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/evidence
desc: |
  Verification suite for L13690 checking sharp H1 constants at a_0 = 2/5 and
  541/1250, non-consecutive coarse-skip telescoping and prefix sums on real
  orbits, Case-A/Case-B stopping-time algebra, convex Lyapunov potential Phi(y),
  dual pd-anchor inversion, delta = eps/(3*lambda_*) closure, and seed=47 control.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/evidence

[[theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/_index|..]]

[[theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/evidence/main.py|main.py]]: Executable verification suite for `L13690`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Sharp constants (`a_0 = 2/5` and `a_0 = 541/1250`):** Verifies `lambda_* = 20.398796...`, `Lambda_* = 12.932531... < 13`, `3 ln Lambda_* = 7.679237... < 7.68`, dual density `0.130221... > 1/8`, all-windows rate `3 lambda_* = 61.196389... < 61.2`, and the `a_0 = 541/1250` tightened endpoints (`2.000400...`, `5.746872...`, `6.791176...`).
2. **Clause (a) coarse-skip telescoping:** Verifies non-consecutive anchor subsequences on real Collatz orbits (`27..871`): exact hop identity `2^(K'_q) m'_{q+1} = 3^(D'_q) m'_q + A'_q`, prefix sums `P'_i = 2^(S'_i) 3^(D'_{>=i}) m'_i`, `v_2(P'_i) = S'_i`, and summation-by-parts `v_2` collapse.
3. **Clause (b) stopping-time & potential algebra:** Verifies Case-A bank/depth split and stretch closure, asymptotic `ln ln B(k+1, k+2, 1, n_win)` vs `ln ln H`, convexity `Phi''(y) > 0` for `y >= e^(e^2)`, Case-B adversarial recurrence propagation, dual `P(T)` inversion, and exact `delta = eps / (3 lambda_*(a_0))` closure.
4. **Clause (c) & controls:** Verifies Clause (c)'s inter-anchor height envelope `h_t <= h_{c_s} + (alpha - 1)(d_s + G_s) < ((5 alpha - 3)/2) max_{s <= r} h_{c_s}` and sign guard `0 < eps < beta^(-1)` on `seed = 47`, the `5x + 1` negative control (`1 - 3 log_2 5 / 5 < 0`), and the `log_depth_case` honest boundary inside the two-sided sandwich.

**What the run cannot show.** The provisional statements-only import `L13653` has an unreleased proof and is assumed as a premise.
