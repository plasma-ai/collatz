---
name: theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/evidence
title: Loop insertion and symbolic ordinary completion certificates
desc: Recompute the rational shadows, exact threshold 86, five actual positive lifts and their full-depth convergent completions.
tags: []
sources: []
created: 2026-10-27T11:20:00Z
updated: 2026-10-27T11:29:12Z
---

# Loop insertion and symbolic ordinary completion certificates

[[theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/_index|..]]

[[theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/evidence/main.py
```

Full and quick modes run identical checks, normally within seconds. All
words, rationals and input bounds are constants in the program. The check
recomputes the H identity, exit and cycle words, and minimum insertion
count 86 from exact Fraction products. It replays the same ordinary
positive input and its paid original output for q=1,2,10,100,500, including
the forward source floor through every displayed input step.

For each q, an incremental ternary digit lift constructs the terminal-zero
exponent K modulo 2*3^(S-1). A modular equality and strict bit-length bound
certify the symbolic source (2^(L+K)-C(w))/3^S as a positive ordinary
convergent completion. Huge powers are never expanded. The full eventually
periodic tape gives the complete input envelope; its value is not a
truncated-future estimate. At q=500 the floor lasts through 3988 and the
output envelope lower bound is 7119. The all-q conclusion comes from the
proof. No single infinite ordinary witness is asserted.

All inputs are in `main.py`. The entry point uses Python integers,
Fraction and the repository Checker with explicit failures active under
optimization. It reads no external assets, private artifacts, caches or
previous success logs and writes no result file. This is author evidence,
not independent verification.
