---
name: theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/evidence
desc: "Constant-memory exact replay of the height-31 return, its exponent totals and switch threshold, with symbolic reconstruction bounds."
tags: []
sources: []
created: 2026-10-25T02:30:00Z
updated: 2026-10-25T02:43:02Z
---

# theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/evidence

[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|..]]

[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/evidence/main.py
```

The required witness is the deterministic recurrence in the refutation,
with start 1, forcing $2147483647$, and exactly $11545611$ steps.
The entry point replays all of them using ordinary integers and exact repeated
division by two. It checks the endpoint, the first permitted reversal, the
sum and maximum of the exponents, and the maximum absolute state. It also
checks the small exponent bounds and modular gcd calculation used in the
symbolic reconstruction. The routine uses constant memory and normally
finishes in several seconds. No optional abbreviated check is provided.

The refutation derives the actual positive word, its primitive period and
plus-conductor divisibility from these checked endpoints. It separately proves
why the word fails full positive integer closure. No discovery search, large
data asset, cached output, private path or external package is needed. Checks
remain active under optimized Python; the only project dependencies are
`tools.Checker` and `tools.evidence_parser`.
