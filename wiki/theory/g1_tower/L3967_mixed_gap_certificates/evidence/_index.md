---
name: theory/g1_tower/L3967_mixed_gap_certificates/evidence
desc: "Exact mixed-gap forms, full costs, original-source values, signed controls and the bounded-defect repair."
tags: []
sources: []
created: 2026-10-28T07:31:25Z
updated: 2026-10-28T07:31:25Z
---

# theory/g1_tower/L3967_mixed_gap_certificates/evidence

[[theory/g1_tower/L3967_mixed_gap_certificates/_index|..]]

[[theory/g1_tower/L3967_mixed_gap_certificates/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3967_mixed_gap_certificates/evidence/main.py`.
The default and `--quick` ranges are stated in the module docstring.
The deterministic checks use python-flint and the retained L3966/L3965
exact quotient and minimum helpers. They need no external inputs, take
seconds on a typical workstation and use small exact rational matrices.

Every deposit grouping, simultaneous contact, denominator bound, complete
coefficient gcd, image gcd, original charge and actual source valuation is
recomputed. The source is independently reconstructed from the complete
parity word, and the fixed prefix is pulled back before checking its value.
Signed controls, multiplier-five loss of the useful margin, the failed
bounded-defect formula and its complete-kernel first repair are included.

All guards survive `python -O`. Witness products go to ignored `output/`
and are never read as evidence. The written proof gives the infinite
calibration theorem; finite repaired gains give no asymptotic assertion.
