---
name: theory/models_computation/pair_trace/L6049_residual_run_price/evidence
desc: "integer run-height bounds and complete finite residual-head tests."
tags: []
sources: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:09:29Z
---

# theory/models_computation/pair_trace/L6049_residual_run_price/evidence

[[theory/models_computation/pair_trace/L6049_residual_run_price/_index|..]]

[[theory/models_computation/pair_trace/L6049_residual_run_price/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6049_residual_run_price/evidence/main.py
```

The integer envelopes are checked on 9489 actual prefixes. The complete one-run test for 27 uses all admissible odd canonical cuts at prices 1, 2 and 4 and all thirteen possible paying guards; the analytic clock bound excludes every larger price. Every source 1,...,1568 is followed to an endpoint hit or a verified repeated state for the fourteen-run certificate. An unresolved trajectory fails, rather than becoming a nonhit. Exact positive- and negative-offset payments, the lower-count 27 and 39-symbol witnesses, and the control cycles are replayed.

Default and quick modes run the same obligations, normally under ten
seconds and below 1 GiB. All comparisons are exact integer or rational
arithmetic. Checks remain active under optimized Python. No scratch
artifact or cached success is read. This is author evidence and adds
no independent verification tier.
