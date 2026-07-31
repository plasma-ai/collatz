---
name: spine_potential/L528_g2_prime_top_density_kill/routes/corner_complexity_slope_kill/evidence
desc: |
  Exact-arithmetic verification suite for the corner complexity-slope
  kill: the shift display, the in-block peak bound (9X_k+5)/4, the
  envelope law along a realized T-orbit chain, the effective
  exclusion-index table (budgets 2^16/2^32/2^64/2^128 give
  K = 21/39/74/145), Fibonacci-reset complexity p_w(K) = K+1, and the
  periodic sign-contradiction. main.py re-runs the suite and asserts
  the decisive markers; exit 0 is the pass.
tags: []
sources: []
created: 2026-07-31T23:45:00Z
updated: 2026-07-31T23:46:17Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/corner_complexity_slope_kill/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/corner_complexity_slope_kill/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/corner_complexity_slope_kill/evidence/main.py|main.py]]: The driver: runs util/verify.py and asserts the decisive markers
(all identity checks PASS, the exclusion-index table, no FAIL
lines); exit 0 is the pass.

***

- `main.py` — the driver: runs `util/verify.py`, asserts the decisive
  markers (all identity checks PASS, the exclusion-index table, no
  FAIL lines), exit 0.
- `util/verify.py` — the exact suite: integer/Fraction arithmetic
  only; checks the shift display (2-adic tail sums), the in-block
  peak bound on all blocks, the envelope law along a realized chain,
  computes the certified exclusion indices per seed budget, digit
  windows of V(w) for three word families, and the eventually
  periodic sign-contradiction instance.
