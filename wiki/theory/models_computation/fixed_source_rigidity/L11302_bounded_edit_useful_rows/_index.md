---
name: theory/models_computation/fixed_source_rigidity/L11302_bounded_edit_useful_rows
title: "L11302: useful rows from bounded edits of a periodic word"
desc: "Two clean windows of the same phase give a useful norm-two row at an explicit horizon, excluding a precisely stated structured infinite family."
tags: []
sources: []
id: "L11302"
statement: "Suppose a binary word of length R+k differs in at most h positions from a word of period d, with R>=hk+d. Then two length-k windows at starts0<=i<j<=R agree and j=i mod d. On any positive ordinary path q y_(r+1)=p y_r+(p-q)e_r with coprime p>q>=2 realizing all required endpoints, lambda=delta_j-delta_i has norm2, nonzero value and q^k<=y_j-y_i<(y0+1)(p/q)^R. Consequently no single positive ordinary infinite path has, cofinally in k at one fixed shift s, such prefixes with fixed edit bound h, periods d_k<=delta*k+D and q>(p/q)^(h+delta)."
status: "proved"
tier: 0
depends_on: ["L11295"]
created: "2026-10-29T16:00:00Z"
updated: 2026-10-29T16:12:35Z
---

# L11302: useful rows from bounded edits of a periodic word

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11302_bounded_edit_useful_rows/_proof|_proof]]: Two clean windows of the same phase give a useful norm-two row at an explicit horizon, excluding a precisely stated structured infinite family.

***

**Standing.** Author-recorded proof, tier 0. The uniform fixed-source
rigidity theorem remains open; no independent examination is claimed.

[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|The integral window identity]]
provides the divisor. The counting argument below supplies a useful row,
but supplies no inverse theorem forcing periodic approximation on an
arbitrary native word.

## Roadmap

The [_proof.md](_proof.md) gives the complete argument and exact scope.
The [[research/models_computation/source_arithmetic_tools/rigidity/useful_rows/_index|useful-row sketch]] explains its role and the
remaining source-conditioned estimate.

## How to verify

Read the proof and, from the repository root, run:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence/_index|evidence page]] specifies the finite
input domains, exact witnesses, arithmetic and reduced-check option.
The computation does not establish an unbounded height estimate.
