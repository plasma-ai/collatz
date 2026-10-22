---
name: theory/g0_cycles/L934_inverse_rate_basin_stopping_time/evidence
desc: |
  The child relation behind rate monotonicity, the exact factorization of
  depth weights at the root one along actual trajectories, and the
  parameter intervals of the converse.
tags: []
sources: []
created: 2026-10-21T11:41:48Z
updated: 2026-10-21T11:41:48Z
---

# theory/g0_cycles/L934_inverse_rate_basin_stopping_time/evidence

[[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_index|..]]

[[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py` path
from the repository root. Default and `--quick` have identical coverage;
expected runtime is a few seconds. No input is fetched and no output file
is written.

For every odd `n` at most `100001` the program checks that
`a=v_2(3n+1)` is admissible at `U(n)` with inverse branch `n`, the
relation used in part (a). For every odd start at most `100001` it
follows the path to one, failing on a repeated value or its step cap,
and checks in exact rational arithmetic that the depth-`m` weight equals
the first-arrival weight times `(3/4)^(m-tau)` for six depths. The
parameter intervals of parts (c) and (d) are checked for sample
constants. The unbounded statements rest on the proof.
