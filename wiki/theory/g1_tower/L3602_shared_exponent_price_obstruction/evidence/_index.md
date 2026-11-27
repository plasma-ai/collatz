---
name: theory/g1_tower/L3602_shared_exponent_price_obstruction/evidence
desc: Exact multiplication periods check higher-bit uniformity and long-window counts for fixed banks one and seven.
tags: []
sources: []
created: 2026-10-26T22:35:29Z
updated: 2026-10-26T22:35:29Z
---

# theory/g1_tower/L3602_shared_exponent_price_obstruction/evidence

[[theory/g1_tower/L3602_shared_exponent_price_obstruction/_index|..]]

[[theory/g1_tower/L3602_shared_exponent_price_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3602_shared_exponent_price_obstruction/evidence/main.py
```

The deterministic check uses integer residues modulo 2^20 and counts
all-one windows of widths nine and thirteen above position two, for
the fixed banks 1 and 7. Smaller complete periods check the coset and
joint higher-bit assertion. Expected runtime is a few seconds. A
failure returns nonzero, including under Python optimization.

These are finite checks of the proof's arithmetic input. They neither
verify every fixed modulus by enumeration nor replace the proof's
arbitrarily large modulus and limit argument.
