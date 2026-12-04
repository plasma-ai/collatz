---
name: theory/models_computation/L9487_odd_normalized_cost_census/evidence
title: "Exact evidence for the binary-cost census"
desc: |
  Rebuild invariant languages, weighted carry products and all small
  normalized readout tables; replay exact rational contradictions.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for the binary-cost census

[[theory/models_computation/L9487_odd_normalized_cost_census/_index|..]]

[[theory/models_computation/L9487_odd_normalized_cost_census/evidence/main.py|main.py]]: ...

[[theory/models_computation/L9487_odd_normalized_cost_census/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L9487_odd_normalized_cost_census/evidence/main.py
```

The default check covers all reachable normalized tables through five
states on all sources and through four states on unit sources. Runtime
is about five minutes; `--quick` restricts both censuses to three states
and explicitly reports reduced coverage. All fixed-table and invariant
checks remain enabled. The full check also passes under `python -O`;
no mathematical obligation relies on a bare assertion.

The retained inputs in `assets/control_automata.json` are the seven-state
regular family and the 58-state finite odd-orbit hull, with their complete
transition and acceptance tables. Their defining languages and every
closure obligation are reconstructed, rather than trusting stored success
fields. `assets/fixed_certificates.json` contains exact rational primal
or dual witnesses for the five stated fixed tables and the expanding-only
control; the checker regenerates their matrices and replays the witnesses.
These are mathematical inputs, not cached verdicts.

For the complete small-table census, `util/census.py` generates every table
and its literal-word inequalities afresh. `util/linear.py` uses NumPy and
SciPy HiGHS with one worker to propose primal or Farkas witnesses, then
checks them with exact rational arithmetic. These dependencies are in the
repository evidence environment. An unknown solver outcome, failed exact
replay, or unexcluded table raises an error and produces nonzero exit.
No network access, source PDF, local archive, or generated cache is needed.

The optional discovery entry point `produce.py` simultaneously synthesizes
a normalized table and all-input weighted-product potentials. For example:

```sh
uv run --no-sync python wiki/theory/models_computation/L9487_odd_normalized_cost_census/evidence/produce.py 2 --expanding-only --timeout 30 --out wiki/theory/models_computation/L9487_odd_normalized_cost_census/evidence/output/control.json
```

This example is a restricted positive control, not the all-edge problem.
Omit `--expanding-only` for the full obligation; add `--units` for the
unit-source repair. A proposed machine is rebuilt in the concrete product
and its potential inequalities are replayed exactly. Timeouts remain
UNKNOWN. Discovery output is disposable and receives no standing merely
because the command returns. Z3 timeouts are internal search limits; an
external wall timeout can additionally bound a discovery invocation.

The mathematical bridge from finite products and costs to convergence is
the [conditional research argument](../../../../research/models_computation/odd_normalized_binary_costs/argument.md).
No all-input paying machine is retained, and the computation is not an
independent review of that argument or of L9486.

`assets/README.md` and `util/README.md` describe the files in those
folders.
