---
name: theory/g2_divergence/L4886_nonzero_carry_potential_return/evidence
title: "Exact periodic zero-carry potential control"
desc: "Exact periodic zero-carry potential control."
tags: []
sources: []
created: 2026-10-28T03:35:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact periodic zero-carry potential control

[[theory/g2_divergence/L4886_nonzero_carry_potential_return/_index|..]]

[[theory/g2_divergence/L4886_nonzero_carry_potential_return/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g2_divergence/L4886_nonzero_carry_potential_return/evidence/main.py`.
Full and quick modes have the same exact domain. The checker computes the
literal A return and B^10 A return from (a,c)=(1,0), then evaluates the
infinite expanding periodic tail by its rational geometric-series formula.
It verifies both exact potential fractions, zero defect and the violations
of the unguarded bound at common odd lengths 10,20,40. The infinite tail is
an exact formal word; no ordinary source, divergent H1 companion or
infinite ordinary occurrence is asserted. Explicit exceptions remain
active under `python -O`, and tools.Checker records every result.

`util/README.md` describes the files in `util/`.
