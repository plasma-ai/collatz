---
name: theory/g2_divergence/L982_growth_exponent_odd_density/evidence
desc: |
  Exact finite checks of L982(i): both comparison inequalities for every
  start below 2^14 over 300 steps, their equality cases, and two mutations
  that must fail. Parts (ii)-(iv) rest on the proof.
tags: []
sources: []
created: 2026-11-03T19:56:24Z
updated: 2026-11-03T19:56:24Z
---

# theory/g2_divergence/L982_growth_exponent_odd_density/evidence

[[theory/g2_divergence/L982_growth_exponent_odd_density/_index|..]]

[[theory/g2_divergence/L982_growth_exponent_odd_density/evidence/main.py|main.py]]: ...

***

Run `main.py` using `uv run --no-sync python` from the repository root. The
default run takes a few seconds and writes no files; `--quick` lowers the
start bound to `2^10`. For every start `x_0 < 2^14` and every `t <= 300` it
checks `3^(O_t) (x_0 + 1) <= 2^t (x_t + 1)` and
`2^(O_t) (x_t + 1) <= 3^(O_t) (x_0 + 1)` with exact integers, and that each
is an equality exactly when `O_t = t`; the start `2^20 - 1` is the equality
witness through time 20. The two mutations, `2^(O_t)` in place of `2^t` in
the first inequality and `2^t` in place of `2^(O_t)` in the second, must
fail on every start, and do so at its first even step.
