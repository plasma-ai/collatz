---
name: theory/g0_cycles/L2821_size_conductor_supplier/evidence
desc: "Exact literal source replay, full conductor checks and all 3110 possible target minima for the forcing-125 counterexample."
tags: []
sources: []
created: 2026-10-28T23:10:00Z
updated: 2026-10-28T23:10:10Z
---

# theory/g0_cycles/L2821_size_conductor_supplier/evidence

[[theory/g0_cycles/L2821_size_conductor_supplier/_index|..]]

[[theory/g0_cycles/L2821_size_conductor_supplier/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2821_size_conductor_supplier/evidence/main.py
```

The default and `--quick` perform the same complete check. The standard
library and the shared `tools.Checker` harness suffice; all arithmetic
is exact integer arithmetic. Runtime is normally a few seconds.
There are no external inputs or cached-success dependencies. The
source seed 899, forcing 125 and both complete half words are in the
entry point, and the words are displayed in the
[[theory/g0_cycles/L2821_size_conductor_supplier/_refutation|mathematical refutation]].

The checks reconstruct all 74 source phases and their exact
valuations, verify the full conductor by both formulas, locate the
equal-count half cut, and test its normalized minimum. They then prove
the integer minimum bound and follow every one of the 3110 odd starts
below 6221 for all 37 steps. A separate period-three cycle at the same
forcing is a positive control for changing the target counts.

Success is `ALL CHECKS PASS (3 checks)`. Failures remain active under
`python -O` and return nonzero. The checker does not repeat the search
that suggested the source, classify every cycle at forcing 125, prove
anything about ordinary countercycles, or confer independent standing.
