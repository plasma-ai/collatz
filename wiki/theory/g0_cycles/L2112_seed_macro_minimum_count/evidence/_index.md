---
name: theory/g0_cycles/L2112_seed_macro_minimum_count/evidence
desc: "Exact logarithm enclosures, a Farey determinant, macro coefficient checks, and finite ordinary-lift valuation controls for L2112."
tags: []
sources: []
created: 2026-10-26T12:05:52Z
updated: 2026-10-26T12:05:52Z
---

# theory/g0_cycles/L2112_seed_macro_minimum_count/evidence

[[theory/g0_cycles/L2112_seed_macro_minimum_count/_index|..]]

[[theory/g0_cycles/L2112_seed_macro_minimum_count/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2112_seed_macro_minimum_count/evidence/main.py
```

The program uses the standard library and tools.Checker. It checks the
rational series bounds and the four-integer Farey certificate, the exact
macro coefficients and expansion threshold, and ordinary finite lifts
with different B-run lengths. A primitive rational control has the same
local valuations but fails ordinary integrality. These tests distinguish
the lattice premise from valuations alone. The universal minimum argument
is in the proof; no integer-cycle enumeration is claimed. The check takes
seconds and writes no retained output.
