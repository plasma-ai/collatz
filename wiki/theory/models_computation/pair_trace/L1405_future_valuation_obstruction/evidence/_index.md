---
name: theory/models_computation/pair_trace/L1405_future_valuation_obstruction/evidence
desc: "Exact finite anchor, valuation, predictor-enclosure and revelation checks for L1405."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T21:07:24Z
---

# theory/models_computation/pair_trace/L1405_future_valuation_obstruction/evidence

[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/_index|..]]

[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/pair_trace/L1405_future_valuation_obstruction/evidence/main.py`.

The full deterministic check uses integers and rational arithmetic. It checks
the 3-power reset anchors, incoming odd runs, rational tail enclosures at
fixed discounts, and both binary revelation configurations. No external
inputs or output files are used. It runs in a few seconds in the repository
environment. The asymptotic and all-coefficient conclusions require the
written proof; these finite checks are author evidence only.
