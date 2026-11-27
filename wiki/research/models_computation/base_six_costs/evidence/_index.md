---
name: research/models_computation/base_six_costs/evidence
title: "Exact register-search inputs and witnesses"
desc: "Complete geometric-product duals and rational matrix sample fits retain the distinction between universal failure, sampled failure and unresolved search."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:59:15Z
---

# Exact register-search inputs and witnesses

[[research/models_computation/base_six_costs/_index|..]]

[[research/models_computation/base_six_costs/evidence/comparison_checks.py|comparison_checks.py]]: ...

[[research/models_computation/base_six_costs/evidence/discover_matrix.py|discover_matrix.py]]: ...

[[research/models_computation/base_six_costs/evidence/geometric.py|geometric.py]]: ...

[[research/models_computation/base_six_costs/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/base_six_costs/evidence/main.py
```

This takes a few seconds and has identical quick-mode coverage. It rebuilds
89 complete canonical products and verifies their rational Farkas vectors.
Sixteen additional product queries remain solver UNKNOWN reports. The
separate analytic L9493 obstruction covers the geometric class; it does not
turn an unresolved solver execution into a certified execution.

The matrix basis consists of 96 explicit triangular families. In each family
x'=a_d*x+b_d*y+c_d and y'=e_d*y, initialized at x=0,y=1. The six b and six c
coefficients give twelve fixed nonnegative integer feature readouts. A
nonnegative rational sum of those features is a larger integer matrix
readout after clearing its output denominator. Three retained sums fit
61, 73 and 85 literal sources, respectively, and each has twelve retained
literal counterexamples. The next 97-source support-repair query is UNKNOWN.
The replay checks all 219 payments and 36 cost differences exactly.

`assets/solver_reports.json` records bounded symbolic query scopes separately.
It is not consumed as proof by the entry point. `discover_matrix.py` rebuilds
the two-affine-register filter, using bit vectors with a proved no-overflow
width and one solver worker. For example:

```sh
uv run --no-sync python wiki/research/models_computation/base_six_costs/evidence/discover_matrix.py --bound 6 --timeout 120 --output tmp/matrix-query.json
```

Allow about 1.5 GiB for that optional query; it is not part of the short
evidence replay. Its 61 sources are the retained sixty-source set from L9490
and 110. Bounds 1, 2, 3 and 6 returned solver UNSAT; these are solver reports,
not independently replayed UNSAT certificates. A timeout remains UNKNOWN.
No sampled fit is a universal payment certificate.

The [comparison repairs](../comparison_repairs.md) retain separate literal
reset tests for clipped binary valuation counters. `comparison_checks.py`
reconstructs 36 one-centre examples and 24 two-centre examples, checking
the congruences, every intermediate parity and unit guard, and each exact
negative cost difference. The entry point runs those checks as well. No
scratch inputs or cached success reports are needed.
