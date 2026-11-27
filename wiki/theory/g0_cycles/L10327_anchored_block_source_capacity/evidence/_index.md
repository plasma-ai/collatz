---
name: theory/g0_cycles/L10327_anchored_block_source_capacity/evidence
desc: Exact finite constants and diagnostic witnesses for the anchored-block capacity argument.
tags: []
sources: []
created: 2026-10-29T15:25:00Z
updated: 2026-10-29T15:31:11Z
---

# theory/g0_cycles/L10327_anchored_block_source_capacity/evidence

[[theory/g0_cycles/L10327_anchored_block_source_capacity/_index|..]]

[[theory/g0_cycles/L10327_anchored_block_source_capacity/evidence/main.py|main.py]]: ...

***

Run the complete check with

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L10327_anchored_block_source_capacity/evidence/main.py
```

Runtime is a few seconds. Inputs and helper dependencies resolve relative
to the program, including the retained L10323 block asset and its compressed
certificate, and the literal-window exact model. No private inputs, cached
success files or network access are used. Failures exit nonzero under `-O`.

The checks cover prefix and inverse-suffix domination, the two affine
coefficient bounds, the common-prefix depth band, every potentially feasible
one-excursion length at depth 38, and the explicitly stated slack tests.
The 17-letter diagnostic uses depth one; it fails its prescribed depth nine
and is flat there. The 83-vertex diagnostic is a local segment of the actual
all-steep L10323 cycle, not a complete injective assignment to that cycle.
These limitations matter: neither diagnostic refutes the ordinary supplier.

The proof supplies the implication from these finite constants to every
block schedule. The checks alone are not independent mathematical review.
