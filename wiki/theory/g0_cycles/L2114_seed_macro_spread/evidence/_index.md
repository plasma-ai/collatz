---
name: theory/g0_cycles/L2114_seed_macro_spread/evidence
desc: "Exact spread constants, ordinary context divisibility, and a compressed balanced rational control for L2114."
tags: []
sources: []
created: 2026-10-26T14:55:50Z
updated: 2026-10-26T14:55:50Z
---

# theory/g0_cycles/L2114_seed_macro_spread/evidence

[[theory/g0_cycles/L2114_seed_macro_spread/_index|..]]

[[theory/g0_cycles/L2114_seed_macro_spread/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2114_seed_macro_spread/evidence/main.py
```

The standard-library computation uses tools.Checker and takes seconds.
It checks the branch residues, count and exponential constants, and all
297 equal sparse-context pairs in the 45-macro control with B-runs
(12,14,16). Clearing its denominator supplies ordinary cycles at a
different forcing; the unscaled rational values fail the ordinary spacing
inequality. This distinction tests the exact use of the integer lattice.

The compressed floor-word input in assets/balanced_control.json is checked
with rational logarithm enclosures. No enormous word is expanded. Its
primitive counts, positive drift, W_min>3^140 and full boundary spread
below ten are certified by the construction in the linked research page.
The universal counting argument and the induction are in the proof;
the evidence neither enumerates integer cycles nor verifies L328's
published source theorem. No cached output is read or written.
