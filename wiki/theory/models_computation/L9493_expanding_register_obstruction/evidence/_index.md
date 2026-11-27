---
name: theory/models_computation/L9493_expanding_register_obstruction/evidence
title: "Exact finite calibration"
desc: "Literal integer identities and matrix inequalities calibrate the analytic argument."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:31:36Z
---

# Exact finite calibration

[[theory/models_computation/L9493_expanding_register_obstruction/_index|..]]

[[theory/models_computation/L9493_expanding_register_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/models_computation/L9493_expanding_register_obstruction/evidence/main.py
```

The entry point uses exact integers and rational arithmetic and takes a few seconds. Quick mode has the same coverage. Checks remain active under Python optimization. The analytic proof supplies the infinite limits; this finite calibration is not an independent examination.
