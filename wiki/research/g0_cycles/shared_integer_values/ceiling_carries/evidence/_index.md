---
name: research/g0_cycles/shared_integer_values/ceiling_carries/evidence
desc: Exact replay of ceiling criteria, critical carries, residue trees and physical controls.
tags: []
sources: []
created: 2026-10-28T02:14:50Z
updated: 2026-12-03T23:31:41Z
---

# research/g0_cycles/shared_integer_values/ceiling_carries/evidence

[[research/g0_cycles/shared_integer_values/ceiling_carries/_index|..]]

[[research/g0_cycles/shared_integer_values/ceiling_carries/evidence/main.py|main.py]]: ...

***

`main.py` rebuilds the tests of the ceiling carries in a temporary
folder. It copies the Python and C++ programs of `util/` there, compiles
`height_tree.cpp` and `legal_sweep.cpp` with `clang++`, and runs seven
checks: `uniform_depth`, `check_tree`, `closed_comparison`,
`literal_prefix`, `peak_cut`, `peak_failure` and `press_closure`. Without
`--quick` it also runs `actual_carry` and `run_tree`, the reconstruction
of the actual critical carries and the census of heights up to 3. From
the repository root run `uv run --no-sync python` with the path of this
folder's `main.py`; it needs `clang++`.
