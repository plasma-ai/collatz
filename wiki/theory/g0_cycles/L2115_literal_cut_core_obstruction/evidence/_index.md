---
name: theory/g0_cycles/L2115_literal_cut_core_obstruction/evidence
desc: "Exact cut identities, complete finite reverse-concatenation trees, and a power-extraction scope control for L2115."
tags: []
sources: []
created: 2026-10-26T14:55:50Z
updated: 2026-10-26T14:55:50Z
---

# theory/g0_cycles/L2115_literal_cut_core_obstruction/evidence

[[theory/g0_cycles/L2115_literal_cut_core_obstruction/_index|..]]

[[theory/g0_cycles/L2115_literal_cut_core_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2115_literal_cut_core_obstruction/evidence/main.py
```

The program checks every nonzero literal cut and its complete reverse
concatenation tree on the words AB^14, AB^12 AB^14 AB^16, and
(AB^13)^3(AB^14)^4. Each rational unit-forcing closure is also scaled
by its reduced denominator, giving a genuine ordinary cycle at a different
forcing. All boundary integrality, cut identities and retained conductor
factors are checked, with both numerical criteria tested in their stated
domains. A separate power-extraction control checks the geometric factors
and a passing unscaled seed criterion, preventing extension of the
obstruction to operations that change the core.

The standard-library computation uses tools.Checker, takes seconds, and
writes no output files. The universal result is the algebra and monotonicity
argument in the proof; this finite replay does not verify the external
logarithm theorem or supply an ordinary unit-forcing source.
