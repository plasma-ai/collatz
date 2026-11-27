---
name: theory/g0_cycles/L2433_reset_avoiding_cut/evidence
desc: "Exact cut construction, normalized integral rows, full clock equations and rational height controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:15:43Z
---

# theory/g0_cycles/L2433_reset_avoiding_cut/evidence

[[theory/g0_cycles/L2433_reset_avoiding_cut/_index|..]]

[[theory/g0_cycles/L2433_reset_avoiding_cut/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2433_reset_avoiding_cut/evidence/main.py
```

The program reconstructs each rational cycle from its exact exponent
word and checks every literal valuation. It forms the union of all
reset arcs using rational interval arithmetic, chooses a cut in its
complement, and checks every reset, homogeneous row, endpoint, clock
equation and reset product. The controls and all expected table rows
are retained in the entry point. No discovery output is needed.

The ordinary fixed cycle and the open path test integrality directly.
Rational cycles test the formulae without asserting ordinary realization.
The parameterized height inequality is checked when t_i>=1.
Comparison-map cycles, H19 nesting and the normalized alias are retained.
Every check uses the shared Checker and remains active under optimized
Python. This finite evidence supports the author argument; it supplies
neither independent verification nor the missing full-language bound.
