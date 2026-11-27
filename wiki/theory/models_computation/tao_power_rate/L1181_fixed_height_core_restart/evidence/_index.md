---
name: theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/evidence
title: "Fixed-height and all-twist coefficient evidence"
desc: "Exact composition identities, integer phase enclosures, 225 finite-height bounds, 59 all-twist bounds and seven paired-apex censuses."
tags: []
sources: []
created: "2026-10-25T02:00:00Z"
updated: 2026-10-25T02:14:24Z
---

# Fixed-height and all-twist coefficient evidence

[[theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/_index|..]]

[[theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/evidence/main.py
```

The default run takes about one minute and modest memory. `--quick` limits
the coefficient certificates to M=10,20, ten fixed-height and ten all-twist
pairs, while retaining every small exact identity test and all seven apex
bands. The full sets and their rational inequalities are specified in the
owning `finite_bounds.md`. No output or saved success record is read.

The checker uses Python integers, rational arithmetic, and a fixed-point
complex enclosure with a proved Taylor remainder and accumulated error.
Floating trigonometry occurs only in small implementation comparisons,
not in the certified inequalities. The actual core and each band endpoint
are constructed by integer arithmetic. Failures are explicit under
`python -O` too. The shared Checker reports the mathematical obligations;
local helper guards fail immediately when their required inequalities fail.

The finite statement is not a uniform rate. The exact crossing and
reverse-word identities are also tested against full residue histograms
and direct words. The paired-apex census is a finite diagnostic in the
square-root-width bands stated in the linked research page.
