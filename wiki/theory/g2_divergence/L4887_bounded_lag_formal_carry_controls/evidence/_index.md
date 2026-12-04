---
name: theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/evidence
title: "Exact controller and original-source evidence"
desc: "Exhaustive finite certification, whole-prefix ordinary replay, and bounded preparation searches."
tags: []
sources: []
created: 2026-10-28T05:50:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact controller and original-source evidence

[[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/_index|..]]

[[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/evidence/main.py`.
The driver needs no external inputs or discovery scripts. It fails on an
arithmetic mismatch or incomplete finite search. No generated output is
needed as evidence, and checks remain active under optimized Python.

The seven groups verify:

1. All 3072 rows in the controller, both input weights at every residue,
   intermediate bands, forcing, lifted carries and direct endpoint parities.
2. 4096 feedback blocks and 1024 growth blocks, then ordinary half-source
   realizations of four finite horizons in each mode with the full floor.
3. The finite potential comparison on all 21845 binary word pairs through
   length seven, plus the exact prefix-free loops and narrow-band exits.
4. Reconstructed ordinary near-cycle prefixes, exact numerator identities,
   distinct displayed states and finite potentials.
5. Complete futures of the valuation-record witness and both preparation
   sources, their actual odd-run windows, unequal prefix counts and residual.
6. The complete d=24 and d=32 preparation exclusions and a successful
   d=19 control. A state cap is an error, never a negative result.
7. The entry minima with and without the native ternary-unit guard, and
   the d=256 example whose height requires more than 392 preparation
   clocks from normalized carry 1000 by the elementary growth bound.

All logical arithmetic is exact. Floating potential values are display
summaries only. The finite certificate supports the all-lifts reduction
in the proof; the infinite feedback conclusions use its analytic bounds.
The finite ordinary sources vary with the horizon. Neither these checks
nor the formal shadows give an infinite ordinary realization.

`assets/README.md` and `util/README.md` describe the files in those
folders.
