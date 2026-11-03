---
name: research/g2_divergence/occupation_exponent_l980/evidence
desc: |
  The multi-window probe: exact counts of the starts in [2^(N-1), 2^N)
  whose iterate after k windows of N steps is at least 2^N/3, for
  k <= 4 and N <= 24, with a plain-integer recount, an overflow guard and
  pinned witness rows. Calibration for the open link, not a proof.
tags: []
sources: []
created: 2026-11-03T17:53:12Z
updated: 2026-11-03T17:53:12Z
---

# research/g2_divergence/occupation_exponent_l980/evidence

[[research/g2_divergence/occupation_exponent_l980/_index|..]]

[[research/g2_divergence/occupation_exponent_l980/evidence/main.py|main.py]]: ...

***

Run `main.py` using `uv run --no-sync python` from the repository root. The
default run takes about ten seconds and writes no files; `--quick` stops at
`N = 18`. It prints `log_2 F_k(N)/N` for `k = 1, ..., 4` and `8 <= N <= 24`,
where `F_k(N)` counts the starts `x` in `[2^(N-1), 2^N)` with
`T^(kN)(x) >= 2^N/3`. It recounts `N <= 12` with Python integers, checks that
no value reaches `2^62` (so the vectorized `3x + 1` never overflows), and
checks the exact rows pinned at `N = 12, 16, 20, 24`. The printed exponents are
calibration for the page's link `(K_k)`; no finite count proves it.
