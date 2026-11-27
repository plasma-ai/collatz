---
name: theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/evidence
desc: Exact integer checks of the periodic-height and constant-excess triangle families; no finite check certifies the asymptotic budget.
tags: []
sources: []
created: 2026-10-24T10:51:25Z
updated: 2026-10-24T10:51:25Z
---

# theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/evidence

[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_index|..]]

[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/evidence/main.py
```

The default run checks both counterexample families at depths 32, 64, and
128. `--quick` uses depth 32 while retaining both families. Every check uses
integers; optimization with `python -O` does not remove the checks. Mutating
one corner numerator must fail maximal-corner validation, and reversing the
strict excess comparison must be rejected.

The witnesses are defined directly in the program; no external assets or
cached output are required. The
[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/budget_limits|mathematical constructions]]
explain their all-depth scope. These checks delimit stronger variants of
L1151. They do not certify its Subspace-Theorem proof or establish exponential
mixing from a finite sample.
