---
name: theory/models_computation/L5670_synchronized_carry_height_alternative/evidence
desc: "Exact reproducible checks for L5670."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-12-04T04:00:12Z
---

# theory/models_computation/L5670_synchronized_carry_height_alternative/evidence

[[theory/models_computation/L5670_synchronized_carry_height_alternative/_index|..]]

[[theory/models_computation/L5670_synchronized_carry_height_alternative/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5670_synchronized_carry_height_alternative/evidence/main.py
```

The entry point uses Python integers and `Fraction`, the standard library,
and `tools.Checker`. It reconstructs the 23-letter word, every rational
rotation and its first three carry rows, checks the exact extrema and sharpness,
and replays the four native cycles for `3x-1` and `5x+1`. It also checks the
formal-row boundary examples. Expected runtime is below one second. Default
and optimized Python have the same obligations. The general theorem is the
adjacent written proof, not an inference from finite testing.

`assets/README.md` describes the files in `assets/`.
