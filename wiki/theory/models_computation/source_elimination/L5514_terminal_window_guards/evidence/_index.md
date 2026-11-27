---
name: theory/models_computation/source_elimination/L5514_terminal_window_guards/evidence
desc: "Exact native words, original modular guards, short-window constants and four complete control cycles."
tags: []
sources: []
created: 2026-10-28T00:05:00Z
updated: 2026-10-28T00:13:15Z
---

# theory/models_computation/source_elimination/L5514_terminal_window_guards/evidence

[[theory/models_computation/source_elimination/L5514_terminal_window_guards/_index|..]]

[[theory/models_computation/source_elimination/L5514_terminal_window_guards/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5514_terminal_window_guards/evidence/main.py

The entry point executes the shared retained helper
`wiki/research/models_computation/recursive_source_guards/evidence/util/window.py`
with `assets/window_inputs.json` and `assets/control_cycles.json` beside
that research evidence driver. It recomputes the full native words,
coefficients, all possible earlier exponent offsets, original guard
lifts, strengthened odd checkpoints and exact rational constants.
It checks the four complete positive control cycles and the literal
plus-three entry discriminator. All arithmetic is exact and no enormous
power3^A is expanded. Checks remain active under optimized Python.

The proofs establish the universal short-window bounds and the infinite
guards. These finite checks supplement those proofs and award no
independent verification. They supply no global original-source coverage.
The research driver's `--window-only` mode additionally replays every
periodic survivor and return calculation retained in the research page.
Dependencies are the standard library and the repository tools package.
