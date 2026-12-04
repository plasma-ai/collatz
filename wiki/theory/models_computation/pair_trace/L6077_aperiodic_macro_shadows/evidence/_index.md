---
name: theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/evidence
desc: "Exact arithmetic checks of the retained words, guards, constants and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:46:53Z
---

# theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/evidence

[[theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/_index|..]]

[[theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/evidence/main.py
```

The standard library and the shared `tools.Checker` are the only dependencies.
Full and quick modes coincide; the check normally takes under one minute and
less than 1 GiB. Inputs resolve relative to this entry point. Disposable
results go to ignored `output/`.

The program checks all macro words through eight macros with the necessary final lookahead,
the complete four-map classification, every length-nine extension carry,
and the actual minus and five source guards. It uses exact integers and rational
arithmetic, and fails with a nonzero exit under optimization as well.
The proof supplies the all-order implications. These tests establish neither
convergence nor coverage for every original integer.
