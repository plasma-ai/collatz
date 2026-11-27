---
name: theory/models_computation/fixed_source_rigidity/L11303_proper_short_span_obstruction
title: "L11303: a proper short span with no monotone row and native repairs"
desc: "A primitive quotient certificate refutes a word-only spanning-or-monotonicity alternative; a five-term row still works at all three native ratios."
tags: []
sources: []
id: "L11303"
statement: "There exists an explicitly retained binary word e of length1293 with k=431,R=862 such that S=span_Q{lambda in ker_Z(e_(r+j))^t:||lambda||_1<=4^431} has dimension431 while the full kernel has dimension432, and S contains no nonzero row whose evaluation is positive on every positive strictly increasing state vector. In fact S consists of polynomial multiples of F=X^432+X^288-X^192-X^48-1 of degree<=862. Nevertheless rho^431|F(rho)|>5 for rho in{9/8,243/128,2187/2048}; hence the row F is nonzero on every realization of the word by q y_(i+1)=p y_i+(p-q)e_i with y0>=1. This is a finite word obstruction, not a fixed-source eventual counterexample."
status: "proved"
tier: 0
depends_on: ["L11295", "L11296"]
created: "2026-10-29T16:00:00Z"
updated: 2026-10-29T16:12:35Z
---

# L11303: a proper short span with no monotone row and native repairs

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11303_proper_short_span_obstruction/_proof|_proof]]: A primitive quotient certificate refutes a word-only spanning-or-monotonicity alternative; a five-term row still works at all three native ratios.

***

**Standing.** Author-recorded proof, tier 0. The uniform fixed-source
rigidity theorem remains open; no independent examination is claimed.

[[theory/models_computation/fixed_source_rigidity/L11296_integral_window_usefulness/_index|The exact terminal identity]]
turns the checked native ratio inequality into source nonvanishing.
[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|The full window pullback]]
retains ordinary sources, all endpoints and the complete affine content.
The primitive quotient calculation is included as an exact finite
computational ingredient; the structural deduction is proved below.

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
