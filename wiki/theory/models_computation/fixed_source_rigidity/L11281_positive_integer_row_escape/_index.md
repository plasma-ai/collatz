---
name: theory/models_computation/fixed_source_rigidity/L11281_positive_integer_row_escape
title: "L11281: uniform cheap-row exclusion of positive integer sources"
desc: "The open fixed-source word supplier separates source-value escape from polynomial nonvanishing."
tags: []
sources: []
id: L11281
statement: "For each triple (p,q,c0) in {(9,8,0),(243,128,106),(2187,2048,0)}, there exist theta and L_* with 3log(p/q)<theta<log q such that, for every L>=L_* and every word c in {c0,c0+1}^(4L) whose length-3L prefix has rational linear complexity >L, no positive integer s annihilates all rows A in the L by (3L+1) carry kernel with ||A||_(p/q)<=exp(theta L). The evaluation at s is along q u_(i+1)=p u_i+c_i, u0=s; the formal intermediate values need not be integers."
status: open
depends_on: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# L11281: uniform cheap-row exclusion of positive integer sources

[[theory/models_computation/fixed_source_rigidity/_index|..]]

***

This is WI, an open sufficient supplier, not an independently classified
keystone. Each instance must be proved at its own ratio and alphabet.
The uniform all-word statement is stronger than merely excluding a
hypothetical infinite native survivor.

[[theory/models_computation/fixed_source_rigidity/L11278_cheap_hankel_nonroot/_index|L11278 supplies a short polynomial nonroot]], but its ordinary source
value may vanish. [[theory/models_computation/fixed_source_rigidity/L11280_periodic_defect_rank_obstruction/_index|L11280 shows why requiring two source directions can be unnecessarily strong]].
The [[research/models_computation/source_arithmetic_tools/rigidity/hankel_rows|conditional reduction]] proves that WI excludes an
infinite positive integer native path. It does not prove WI.

**Standing.** Open; no tier. No counterexample to this eventual statement
is supplied by moving-source finite lifts or the negative defect family.

## How to verify

Inspect the quantifiers and the conditional reduction. The evidence checks
all 4L-bit words at L=4,5 with budget q^L/2, a finite budget different from
one fixed exponent theta at unbounded L.
From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|exact evidence describes its finite domains and controls]].
The argument is author-recorded; computation does not verify an asymptotic bound.

## Roadmap

Use the two allowed digits to exclude a positive ordinary common root at
the unchanged source. The separate [[theory/models_computation/fixed_source_rigidity/L11284_binary_primitive_remainder_height/_index|primitive module-height supplier]]
has already acquired nonzero values and cofinal balanced degrees, but its
height remains open and it does not establish this stronger all-word statement.
