---
name: theory/g0_cycles/L2453_double_one_window_descent/evidence
desc: "Exact complete rows, reset and exit certificates, ordinary inserted paths and minimum controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:32:42Z
---

# theory/g0_cycles/L2453_double_one_window_descent/evidence

[[theory/g0_cycles/L2453_double_one_window_descent/_index|..]]

[[theory/g0_cycles/L2453_double_one_window_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2453_double_one_window_descent/evidence/main.py
```

The shared helper at
`wiki/research/g0_cycles/integral_return_folding/evidence/util/context_folds.py`
checks all nine rows, all target boundaries, the one-block reset law,
ordinary open realizations and exact minimum formulas. Positive rational
cycles check the complete composition but do not assert integer source
cycles. Default and quick have identical scope and take a few seconds.
