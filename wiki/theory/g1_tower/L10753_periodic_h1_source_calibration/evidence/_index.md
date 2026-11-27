---
name: theory/g1_tower/L10753_periodic_h1_source_calibration/evidence
desc: Exact full-prefix completion, reduced-height, defective-word repair and actual-root checks for two fixed H1 calibrations.
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:14:38Z
---

# theory/g1_tower/L10753_periodic_h1_source_calibration/evidence

[[theory/g1_tower/L10753_periodic_h1_source_calibration/_index|..]]

[[theory/g1_tower/L10753_periodic_h1_source_calibration/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L10753_periodic_h1_source_calibration/evidence/main.py
```

All obligations remain active under `python -O`. The driver uses exact
integer and rational arithmetic; logarithms only describe output.
Expected runtime is seconds. Dependencies are the repository tools and
SymPy, with the shared affine implementation under
`wiki/theory/g1_tower/L10752_complete_complement_content/evidence/util/periodic.py`.
Disposable JSONL output goes to ignored `output/`; cached success is
not evidence. The all-order statements rest on the written proof, not
the bounded tests. No actual infinite H1 orbit or universal supplier
is tested or assumed.

The default run passes 460 obligations. It tests paired completions
through stage k=9 under both offset signs and multiplier five, clean
and modified complement stages through k=4, and all nine prescribed
clean-period repairs at k=2,3,4. Every completed origin is fully reduced
and checked against an independently computed whole-prefix source for
its exact error valuation. Additional checks cover the complete paired
gcds, explicit paid endpoint bounds, elementary H1 score inequalities,
three actual cycle roots and the actual seed-seven bank. Small positive
excesses for some controlled failures do not prove a positive asymptotic
margin; the claimed limits rest on the full proofs.
