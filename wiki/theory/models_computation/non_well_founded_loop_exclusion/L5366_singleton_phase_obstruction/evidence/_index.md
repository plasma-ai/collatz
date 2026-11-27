---
name: theory/models_computation/non_well_founded_loop_exclusion/L5366_singleton_phase_obstruction/evidence
desc: "Exact products and periodic factor tests for the singleton phase family."
tags: []
sources: []
created: 2026-10-27T01:45:00Z
updated: 2026-10-27T01:46:44Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5366_singleton_phase_obstruction/evidence

[[theory/models_computation/non_well_founded_loop_exclusion/L5366_singleton_phase_obstruction/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5366_singleton_phase_obstruction/evidence/main.py|main.py]]: ...

***

`main.py` verifies the alternating-pair formulas on all nonempty words
through length eight in four rational examples, including zero-column
letters and unequal growth factors. It checks the three specific
periodic comparisons and equal-factor product formulas at three scales.
Only standard-library rational arithmetic and the repository's Checker
are used. These are finite calibration checks, not a proof for every
matrix or of the integer limiting argument.

Run from the repository root with
`uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5366_singleton_phase_obstruction/evidence/main.py`.
Expected runtime is a few seconds. No data asset or solver is needed.
