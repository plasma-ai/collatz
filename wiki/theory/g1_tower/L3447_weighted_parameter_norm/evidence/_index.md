---
name: theory/g1_tower/L3447_weighted_parameter_norm/evidence
desc: Exact primitive kernels, projected dual certificates, weighted sublattices and complete prefix costs.
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:18:18Z
---

# theory/g1_tower/L3447_weighted_parameter_norm/evidence

[[theory/g1_tower/L3447_weighted_parameter_norm/_index|..]]

[[theory/g1_tower/L3447_weighted_parameter_norm/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3447_weighted_parameter_norm/evidence/main.py
```

The default run reconstructs the full finite table in
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/short_spanning|the
short-spanning argument]]. It compares primitive HNF kernels with rationally
cleared spanning sublattices at D=24,48,96, checks the projected dual
certificates and shifted-kernel recursion at D=48,96 on both the actual
alternating series and the rational-value control, and reconstructs four
normalized weighted kernels through D=239. The six unweighted paid windows
are (s,D,L)=(14,64,122),(30,128,231),(30,160,289),(30,192,346),
(30,224,404),(30,239,455).

All inputs are reconstructed from formulas. Exact integer and rational
arithmetic uses python-flint in the declared repository environment. HNF
restriction retains the integral kernel; LLL finds a basis whose reported
height is an upper bound, not a lower-bound obstruction. Tail precision is
certified through a stopping index after which integral coefficients cannot
lower it. The exact prefix offset and initial-depth factor are included. Every
paid-margin sign check compares integers; floating logarithms are display only.
The weighted output field precision_exact is the exact minimum of coefficient
valuation bounds, not an assertion of equality with an evaluated error.

Checks use the shared Checker and remain active under python -O. Default
runtime is roughly a quarter hour, dominated by the last two unweighted
windows. The explicit --quick option omits the five s=30 unweighted windows
and the weighted D=239 case, and prints that reduced coverage. No output is
an input, and no private path is read. The cofinal size estimate and arbitrary
H1 window selection are not proved by either run.
