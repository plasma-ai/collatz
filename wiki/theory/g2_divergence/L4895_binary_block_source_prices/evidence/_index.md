---
name: theory/g2_divergence/L4895_binary_block_source_prices/evidence
title: "Exact binary-block cylinder evidence"
desc: "Enumerate every address through fourteen blocks and replay each least minimizing positive source."
tags: []
sources: []
created: 2026-10-28T14:20:00Z
updated: 2026-10-28T14:34:30Z
---

# Exact binary-block cylinder evidence

[[theory/g2_divergence/L4895_binary_block_source_prices/_index|..]]

[[theory/g2_divergence/L4895_binary_block_source_prices/evidence/main.py|main.py]]: ...

***

Run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4895_binary_block_source_prices/evidence/main.py

The entry point uses tools.Checker and exact integer arithmetic. It
recomputes both affine constants, every source cylinder through 14 blocks,
distinctness at each level, monotonicity of the finite minima, and the
actual parity history of each minimizing source. Its output is compared
with assets/ge_bin.json. Paths resolve from the entry point, no files are
written, and all failures remain active under -O.

There are 16384 cylinders at the last level and 32766 cumulatively.
This is finite evidence for the block-price interface. The proof supplies
the all-depth equivalence and periodic exclusion; neither the proof nor
this finite enumeration settles the aperiodic GE_bin target.
