---
name: theory/g1_tower/L3749_dilation_weight_limits/evidence
desc: "Direct and grouped exact Fourier counts verify the finite overlap formula and the retained ternary and periodic witnesses."
tags: []
sources: []
created: 2026-10-28T15:12:13Z
updated: 2026-10-28T15:21:04Z
---

# theory/g1_tower/L3749_dilation_weight_limits/evidence

[[theory/g1_tower/L3749_dilation_weight_limits/_index|..]]

[[theory/g1_tower/L3749_dilation_weight_limits/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3749_dilation_weight_limits/evidence/main.py`.
The full and quick modes agree, use exact integer/rational arithmetic and
finish in under one second. The two implementations compare the grouped
overlap formula with direct Fourier expansion. Periodic repeated-state
weights are checked for ternary, signed and quinary cycles.

The asymptotic estimates are the [mathematical proof](../_proof.md), not a
numerical extrapolation. The program writes nothing and remains effective
under Python optimization.
