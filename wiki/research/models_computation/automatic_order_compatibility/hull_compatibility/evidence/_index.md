---
name: research/models_computation/automatic_order_compatibility/hull_compatibility/evidence
title: "Exact evidence for uniform hull compatibility"
desc: "Portable integer and rational checks replay the hull parser, finite compositions, exact counterexamples and control cycles."
tags: []
sources: []
created: "2026-10-28T09:30:00Z"
updated: 2026-10-28T09:43:14Z
---

# Exact evidence for uniform hull compatibility

[[research/models_computation/automatic_order_compatibility/hull_compatibility/_index|..]]

[[research/models_computation/automatic_order_compatibility/hull_compatibility/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/hull_compatibility/evidence/main.py
```

The default run checks every retained leg with exact integer and rational
arithmetic. It normally takes less than a few minutes. The same checks run
under `python -O`; no theorem check uses a removable assertion. Required
code and inputs resolve from this tree, with the repository Python environment.
No optional reduced domain is used by `--quick`.

The `util/` implementations depend on the explicitly imported pure helpers
in the sibling `pattern_budgets/evidence/util/`, including `core.py` and
`ap_grammar.py`. Those author-recorded parser arguments retain their standing.
The new hull irrationality proof is elementary and independent of the older
fixed-cursor product argument.

## Checked clauses and retained inputs

- `diagnostics.json` retains literal signed/quinary cycle rotations, canonical
  rectangles, corrected mixed-depth counts, scalar witnesses, the exact
  110-context repair and the finite cycle bound. Its checker rebuilds 8,190
  words for each of three systems and all specified source lifts, and the
  32,768 enabled sources below 2^21 used by the cycle argument.
- `quotient_lift.json` retains the positive canonical sources, full words,
  bad endpoint and longer zero tails. Every native step and endpoint is replayed.
- `thue_morse_hull.json` retains six literal factor families, rational-error
  parameters and the irregular omitted word. Checks include 16,408 square
  windows, 257,984 overlap candidates, 25 approximants, 16,382 short macro
  words, internal phases and incoming multiples.
- `hull_layers.json` retains stitched sources, the 47-phase table and the
  fixed-depth witness family. Checks include 12,499 actual edges, 10,752
  incoming-multiple checks, fifteen strict second-layer enlargements, and
  depths 0,1,2,6,20 of the all-depth obstruction family.

These files are mathematical witness fixtures and finite tables, not stored
success banners. The entry point recomputes their data, replays the words,
compares the complete retained fixtures and exits nonzero on any failure.
Disposable products go only to ignored `output/`.

The general statements are proved on the linked claim pages. The phase
table reaches every fixed layer count only through the separately written
finite-period reduction. Other finite tests do not prove unbounded coverage,
general irrationality, automaticity, a comb certificate or Collatz.
