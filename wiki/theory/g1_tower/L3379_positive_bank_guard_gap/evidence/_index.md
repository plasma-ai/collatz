---
name: theory/g1_tower/L3379_positive_bank_guard_gap/evidence
desc: "Exact author checks of the exponential guard gap and actual-bank nonroot selection, with signed and five-map controls."
tags: []
sources: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:37:10Z
---

# theory/g1_tower/L3379_positive_bank_guard_gap/evidence

[[theory/g1_tower/L3379_positive_bank_guard_gap/_index|..]]

[[theory/g1_tower/L3379_positive_bank_guard_gap/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3379_positive_bank_guard_gap/evidence/main.py`.
The default runs the `packets` and `directions` suites of the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/evidence/_index|shared exact source evidence]].
They check 118 rows, including complete Gauss reductions, all stated
finite guard-gap inequalities, full-prefix congruences, actual-bank
root tests, and signed and five-map controls. The shared page states
the precise parameters and dependencies. Expected runtime is under a
minute; `python -O` retains the checks, and failures exit nonzero.

The written proof establishes the all-order gap. The computations
do not prove a cofinal estimate or exclude any actual tested bank.
They are author evidence and have not been independently reviewed.
