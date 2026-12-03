---
name: theory/g2_divergence/L13553_linear_floor_above_critical_density/evidence
desc: |
  Exact checks of the steps in the proof of what a linear floor gives
  above the constant 1 - log_3 2: the step identity on orbits, the
  enclosure of the constant, the value of the cycle bound at 1/2, the
  periodic rationals of clause (b), pairs whose density of even steps
  is just above the constant, and the cycle 4, 6, 9 of the remark on
  the sign. The hypothesis of clause (a) is open, so no instance of
  (a) is tested.
tags: []
sources: []
created: 2026-12-03T06:29:02Z
updated: 2026-12-03T06:29:43Z
---

# theory/g2_divergence/L13553_linear_floor_above_critical_density/evidence

[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|..]]

[[theory/g2_divergence/L13553_linear_floor_above_critical_density/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13553_linear_floor_above_critical_density/evidence/main.py

The run takes about a second; `--quick` uses shorter ranges. Exit
status 0 means every check passed. All arithmetic is exact, in
integers and fractions.

**What is checked.**

1. The step identity (1) of the proof page in product form, on the
   orbits of the starts up to 2000 (500 with `--quick`) for 80 steps:
   `y_t = y_0 (3/2)^O (1/2)^E` times the product of `1 + 1/y_j` over
   the even steps before t.
2. The constant: `0.36907 < 1 - log_3 2 < 0.36908`, in the form
   `3^63092 < 2^100000 < 3^63093`.
3. The bound of (a2) at `c = 1/2`: `2^(2 - alpha) = 4/3`, so the bound
   is 1; and on the cycle `{1, 2}`, `2^2 = 3 + 1/1` and
   `2 >= 1/(1 - c)` exactly when `c <= 1/2`.
4. Clause (b), for every K from 1 to 14 (8 with `--quick`) and every N
   with `2^N > 3^K` and `N <= 3K + 3`, 197 pairs: the rational
   `(3^K - 2^K)/(2^N - 3^K)` is positive with odd denominator, its
   first K steps are odd, the next `N - K` are even, and it returns to
   itself after N steps.
5. Pairs just above the constant: the least K with `2^N > 3^K` and
   `(N - K)/N` below 0.37908, 0.37008 and 0.36918 are 5, 29 and 94,
   with N = 8, 46 and 149.
6. The remark on the sign: T has the cycle `-5, -7, -10`, with one
   even step in three; its mirror image in `y = x + 1` is `4, 6, 9`,
   with `3 * 4/2 = 6`, `3 * 6/2 = 9` and `(9 - 1)/2 = 4`; and
   `1/3 < 1 - log_3 2`, which is `2^3 < 3^2`.

**What is not checked.** Clause (a) is an implication from an open
hypothesis; nothing tests it. The checks cover the identities its
proof uses.
