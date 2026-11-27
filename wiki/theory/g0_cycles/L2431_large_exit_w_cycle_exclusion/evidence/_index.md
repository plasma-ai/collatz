---
name: theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/evidence
desc: "Exact run-language constants, a certified short continued fraction, every small period, and literal path and comparison-map controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:01:49Z
---

# theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/evidence

[[theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/_index|..]]

[[theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/evidence/main.py
```

The default run is the full new computation, normally taking a few seconds.
It uses integer and rational arithmetic, the shared Checker, and no external
data. It verifies the weighted binary-word recurrence against its direct
binomial sum, the three infinite-range base and propagation inequalities,
all continued-fraction digits through the first denominator above 2^23,
and every physical period 1<=K<32768. It reconstructs the five surviving
minimum caps and excludes each using the complete-context count.

Seven ordinary unclosed deep returns check the literal valuation and hole
guards, the run-label interval and the integer height inequality. The
3x-1 and 5x+1 cycles, H19 nesting and the normalized-alias path are separate
controls. They do not supply closed-source coverage.

The [written proof](../_proof.md) supplies the infinite reductions and
ordinary spacing argument. The all-cycle minimum theorem and the much
larger continued-fraction certificate consumed from L2921 and L2920 remain
premises at their retained standing; this entry point does not rerun their
evidence. Passing this computation is author evidence, not independent
verification.
