---
name: theory/g0_cycles/L2923_bounded_clock_rational_height/evidence
desc: "Exact closed rational phases, bounded clocks, reset products and ordinary-run controls for the height family."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:16:03Z
---

# theory/g0_cycles/L2923_bounded_clock_rational_height/evidence

[[theory/g0_cycles/L2923_bounded_clock_rational_height/_index|..]]

[[theory/g0_cycles/L2923_bounded_clock_rational_height/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2923_bounded_clock_rational_height/evidence/main.py
```

The entry point imports the retained
[[research/g0_cycles/dyadic_hole_lifting/reset_height/evidence/_index|reset-height
evidence]] and runs every phase, valuation, reset and height check
for the six exact rational words specified there. It also checks
ordinary P-run divisibility and seven comparison-map cycles. The
code uses exact integers and fractions, normally takes seconds,
writes no files and keeps every check under optimization. The
infinite quantifiers follow from the written proof; no finite
census or ordinary countercycle is asserted.
