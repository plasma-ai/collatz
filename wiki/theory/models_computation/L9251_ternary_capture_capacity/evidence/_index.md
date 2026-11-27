---
name: theory/models_computation/L9251_ternary_capture_capacity/evidence
title: "Evidence: ternary capture capacity"
desc: "Exact four-digit transfer weights and exhaustive first-hit shadows through v=6650."
tags: []
sources: []
created: 2026-10-28T13:12:00Z
updated: 2026-10-28T13:27:10Z
---

# Evidence: ternary capture capacity

[[theory/models_computation/L9251_ternary_capture_capacity/_index|..]]

[[theory/models_computation/L9251_ternary_capture_capacity/evidence/main.py|main.py]]: ...

***

The entry point `main.py` recomputes the three finite rational inequalities
used by [[theory/models_computation/L9251_ternary_capture_capacity/_proof|the
infinite-tail reduction]]. Its entire input is the displayed domain
\(j=1,2,3,4\), \(2\le v\le6650\), \(d\le20\). No cached search output
or external data is an input. Arithmetic uses Python integers and `Fraction`,
with the repository's `Checker` and argument parser.

```sh
uv run --no-sync python wiki/theory/models_computation/L9251_ternary_capture_capacity/evidence/main.py
```

Runtime is normally below one second. Every first-hit search must reach
\(-3\) or repeat an explicitly visited integer; exceeding its resource limits
fails the check. Checks remain active under `python -O`. This verifies the
finite certificate and the research page's small payer and native control
examples, not the complete mathematical reduction, independent standing,
or convergence of all positive orbits.
