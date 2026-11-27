---
name: theory/g0_cycles/L1135_simultaneous_modulus_descent/evidence
desc: >-
  Recompute both exact scale traps, their optimal barriers and complete source-qualified weighted-pair absence.
tags: []
sources: []
created: 2026-10-24T20:05:22Z
updated: 2026-10-24T20:09:18Z
---

# theory/g0_cycles/L1135_simultaneous_modulus_descent/evidence

[[theory/g0_cycles/L1135_simultaneous_modulus_descent/_index|..]]

[[theory/g0_cycles/L1135_simultaneous_modulus_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L1135_simultaneous_modulus_descent/evidence/main.py
```

The default full run recomputes the canonical input, complete finite minima,
CRT and lifted transfers, both barriers and positive upper-envelope escapes,
integer quotient controls, and every finite and infinite weight reduction.
It uses Python integers, fractions and L1057's certified rational logarithm
intervals. The reused transfer implementation lives in L1134. Expected
runtime is about two minutes on one core. Published source bounds remain
premises. `--quick` omits weighted-pair absence and is not the full claim
check. Logs under ignored `output/` are disposable and never read as inputs.
