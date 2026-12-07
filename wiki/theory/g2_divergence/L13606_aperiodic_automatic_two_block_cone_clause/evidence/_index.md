---
name: theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/evidence
desc: |
  Exact rational certification of all Case 1 and Case 2 bounds (both
  v >= 1 and v < 1) for L13606 across r in [r_min, 2000] plus monotone
  r >= 2001 tail bounds, Lambda(r) check, and synthetic critical-density
  Thue-Morse two-block cone-clause verification.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/evidence

[[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_index|..]]

[[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/evidence/main.py --quick
```

## What is checked

Using exact `int`/`Fraction` arithmetic, [main.py](main.py) verifies:

- **Universal certification of the Theorem table (Clause (a)):**
  verifies the rational brackets `2^1054 < 3^665` and `3^306 < 2^485`,
  checks `gamma_2^+ < 1`, `mu_j^+ > 0`, `gamma_(2,<)^+ < 1`, and
  `mu_j > 0` across every integer `r in [r_min, 2000]` (`[r_min, 400]`
  under `--quick`) plus the monotone analytic tail at `r = 2001`
  (`r = 401` under `--quick`), and verifies every certified table bound
  (`c_0`, `c_1`, `Std z/P >` for general and `A = 0`) for Thue–Morse,
  Period-Doubling, and Regular Paperfolding.
- **Error-term and `Lambda(r)` inequalities:** checks
  `(B' + log_2(M + 2))/P <= 129/125000` and
  `Lambda(r) = log_2(r/4 + 6) < log_2(M + 2)` across test sizes
  `M in {100, 126, 127, 159, 255, 511, 1000, 10000}`.
- **Synthetic critical-density two-block cone check:** constructs a
  concrete 26-block critical-density Thue–Morse candidate
  (`v = 256/243 > 1`, `A = 4`, `s = 2`) and verifies
  `2^(min(P', A + s + O_j(k + t))) | I_j` and nonvanishing of `I_(k_0)`
  or `I_(k_0 + 1)` for both `P' > W` and `P' < W`.

## What is not checked

The finite range `[r_min, 2000]` plus monotone `r >= 2001` tail
certifies all `r >= r_min` for Clause (a) (and `--quick` checks the
smaller threshold `r <= 400` plus `r = 401` tail); Clause (b)'s general
rank-1 `b`-Mahler statement follows from the written proof.
