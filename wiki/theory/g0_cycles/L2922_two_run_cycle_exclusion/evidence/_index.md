---
name: theory/g0_cycles/L2922_two_run_cycle_exclusion/evidence
desc: "Exact complete finite remainder and tail constants for the ordinary two-run exclusion."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:16:03Z
---

# theory/g0_cycles/L2922_two_run_cycle_exclusion/evidence

[[theory/g0_cycles/L2922_two_run_cycle_exclusion/_index|..]]

[[theory/g0_cycles/L2922_two_run_cycle_exclusion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2922_two_run_cycle_exclusion/evidence/main.py
```

The entry point imports the retained
[[research/g0_cycles/dyadic_hole_lifting/reset_height/evidence/_index|reset-height
evidence]] and runs its exclusion checks and comparison cycles. It
uses exact integers, normally takes seconds, writes no files and
is immune to optimization. All r=1,...,8191 and their least
positive-defect t are recomputed; the exact minimum ratio is five.
The analytic tail and monotonicity reduction remain the written
proof, with L2921 as its stated premise. No finite sampling is
claimed to establish that premise.
