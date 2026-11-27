---
name: theory/g0_cycles/L8615_full_conductor_chart_admission/evidence
desc: "Exact author checks and complete replay inputs for L8615."
tags: []
sources: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# theory/g0_cycles/L8615_full_conductor_chart_admission/evidence

[[theory/g0_cycles/L8615_full_conductor_chart_admission/_index|..]]

[[theory/g0_cycles/L8615_full_conductor_chart_admission/evidence/main.py|main.py]]: ...

***

The entry point checks the clauses stated in the [proof](../_proof.md)
with exact integer and rational arithmetic. It uses the shared local
helpers under `wiki/research/g0_cycles/nonone_returns/evidence/util/` and any witnesses named
on the [nonone_returns evidence page](../../../../research/g0_cycles/nonone_returns/evidence/_index.md).
The helpers record obligations through `tools.Checker`; optimized Python
does not remove them. A failed obligation exits nonzero.

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8615_full_conductor_chart_admission/evidence/main.py
```

Runtime is normally under a minute. Finite ordinary cylinders test the
native domains; they are not closed ordinary cycles. Retained rational
cycles test only their complete stated inputs. These author checks confer
no independent tier and prove no universal ordinary-source coverage.
