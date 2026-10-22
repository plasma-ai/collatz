---
name: theory/g1_tower/L826_rational_reset_budget_obstruction/evidence
desc: |
  Exact rational replay of two reset stages, direct positional-score
  checks, binary-normalization failure, and genuine integer-orbit
  controls for the block and valuation laws.
tags: []
sources: []
created: 2026-10-20T13:12:00Z
updated: 2026-10-20T13:22:03Z
---

# theory/g1_tower/L826_rational_reset_budget_obstruction/evidence

[[theory/g1_tower/L826_rational_reset_budget_obstruction/_index|..]]

[[theory/g1_tower/L826_rational_reset_budget_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L826_rational_reset_budget_obstruction/evidence/main.py
```

Default and `--quick` have the same coverage, taking a few seconds.
The driver uses the standard library's exact integers and `Fraction`
and the shared `tools.Checker`. It writes no output files and resolves
its retained witness relative to the driver.

It reconstructs the first two stages from the stopping rule, checks
the recorded ordinary-block counts `47` and `323`, and checks every
one of their `372` block transitions. These include reset gaps `6`
and `486`, next depths `6` and `332`, and outgoing ternary valuations
`3` and `7`. It compares the claimed pd inventory with direct suffix
scores through the next run start. The written proof justifies why
no later score changes that comparison; the finite replay does not
prove H1 by itself.

The binary-normalization check deliberately identifies a failure:
the first new core is `5/4`, and the prescribed odd run would start
at the even state `4`. The script also follows actual shortcut
branches for every odd seed from `1` through `2047`, checking the
block recurrence, valuation cases and reset divisibility condition.
The seed `1507` pins a genuine cancellation case with incoming
depth `2`, gap `6`, and outgoing ternary valuation `3`.

The
[[theory/g1_tower/L826_rational_reset_budget_obstruction/_proof|universal construction proves stage termination, the entire pd inventory and infinitely many resets]].
The retained JSON holds compact construction parameters and finite
witness values, not a cached success report. The driver accepts
`--asset` for checking a different copy; a wrong witness makes the
exit status nonzero, including under `python -O`.
