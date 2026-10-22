---
name: theory/g0_cycles/L935_off_f_green_branch_obstruction/evidence
desc: |
  Exact first-arrival classification through 150000000, 86 retained
  off-branch paths, 33 dominant paths, and rational bounds paying
  the complete infinite source tail at the positive transient 425645.
tags: []
sources: []
created: 2026-10-21T12:58:24Z
updated: 2026-10-21T12:58:24Z
---

# theory/g0_cycles/L935_off_f_green_branch_obstruction/evidence

[[theory/g0_cycles/L935_off_f_green_branch_obstruction/_index|..]]

[[theory/g0_cycles/L935_off_f_green_branch_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L935_off_f_green_branch_obstruction/evidence/main.py
```

The default run classifies every odd source through `150000000`
using literal integer trajectories and memoization, compares the
entire off-branch list with `assets/transient.json`, and checks all
listed paths and rational bounds. It uses about 80 MB of working
memory and takes about a minute on an ordinary workstation. No
floating-point arithmetic or cached output carries a check.

The asset was selected by a finite source search. Its 33 dominant
sources are a sufficient subset, not an exhaustive dominant list.
The 86 off-branch sources are exhaustive in the stated finite range,
which the default run re-establishes. The proof pays every larger
source by an analytic Dirichlet tail, without a time cutoff.

With `--quick`, the checker replays all retained paths and bounds,
but classifies only starts through `1000000`. It explicitly leaves
the full finite exhaustiveness obligation unexecuted. A full claim
check uses the default command.
