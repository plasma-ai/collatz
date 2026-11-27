---
name: theory/g0_cycles/L12164_ordinary_resonant_block_floor/evidence
desc: "Exact CRT floors for 64 labels, the unbounded tail comparison, and the full certified Farey calculation."
tags: []
sources: []
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:12:34Z
---

# theory/g0_cycles/L12164_ordinary_resonant_block_floor/evidence

[[theory/g0_cycles/L12164_ordinary_resonant_block_floor/_index|..]]

[[theory/g0_cycles/L12164_ordinary_resonant_block_floor/evidence/main.py|main.py]]: ...

***

The driver reconstructs every floor from the two ordinary congruences,
checks the exact maximizing row, and verifies the geometric comparison
covering every larger label. It uses exact rational atanh enclosures
for the two logarithms, retains Farey adjacency at every accelerated
step, and checks both the outer interval and the mediant in the smaller
inner interval. No floating-point value carries an inequality.

From the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12164_ordinary_resonant_block_floor/evidence/main.py

The standard-library calculation normally takes a few seconds and
under 0.1 GiB. Its only inputs are the displayed exact constants in
the driver. `--quick` has the same scope. Reports go only to ignored
`output/` or `--outdir`; they are not evidence inputs. The proof supplies
the cyclic product and the general Farey minimal-denominator argument.
