---
name: theory/models_computation/L8431_overlapping_phase_cycle_surgery/evidence
desc: "Public exact checks of actual-source carry means, all stated peak coefficients, complete cyclic witnesses, and finite counterexamples."
tags: []
sources: []
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# theory/models_computation/L8431_overlapping_phase_cycle_surgery/evidence

[[theory/models_computation/L8431_overlapping_phase_cycle_surgery/_index|..]]

[[theory/models_computation/L8431_overlapping_phase_cycle_surgery/evidence/main.py|main.py]]: ...

***

The entry point calls the public checker at
`wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/evidence/main.py`.
Its [scope](../../../../research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/evidence/_index.md)
lists every finite domain and required input. All exact inputs are explicit
word, offset and weight constants there; no scratch or cached output is read.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L8431_overlapping_phase_cycle_surgery/evidence/main.py
```

Default and `--quick` coincide; runtime is under ten seconds. Integer and
Fraction arithmetic and the shared `tools.Checker` are the only dependencies.
The same obligations remain active under `python -O`. These author checks
confer no independent tier and do not prove a universal source supplier.
