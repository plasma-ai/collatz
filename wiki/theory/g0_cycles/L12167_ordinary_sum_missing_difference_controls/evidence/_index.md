---
name: theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/evidence
desc: "Twelve retained exponent words, exact normalized coordinates and complete shorter-period and half-word checks."
tags: []
sources: []
created: 2026-10-29T11:35:00Z
updated: 2026-10-29T11:37:48Z
---

# theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/evidence

[[theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/_index|..]]

[[theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/evidence/main.py|main.py]]: ...

***

Run [main.py](main.py) from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/evidence/main.py

The only input is [assets/words.json](assets/words.json). Standard-library
integer and rational arithmetic checks the physical cycles, both folded
coordinates, all half compositions and all shorter cycles using the
minimum bound in the proof. The twelve controls include the five fixed
half admissions and the row outside the strict band. Checks fail explicitly
under Python optimization, take less than a second and write no files.
This is author evidence, not independent verification.
