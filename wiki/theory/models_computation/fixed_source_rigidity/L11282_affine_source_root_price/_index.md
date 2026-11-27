---
name: theory/models_computation/fixed_source_rigidity/L11282_affine_source_root_price
title: "L11282: primitive affine roots retain the entire lift price"
desc: "Clearing content at an integer affine root gives plus or minus X-s; a symbolic lift bounds, rather than preserves, derivative precision."
tags: []
sources: []
id: L11282
statement: "Let P in Q[X] be nonconstant affine with P(s)=0 for s in Z. Let D>0 clear its coefficients, let g>0 be the gcd of the coefficients of DP, and set F=DP/g. Then F=plus or minus (X-s). If a nonzero integer h satisfies v2(P(s+h))>=k, then K=k+v2(D)-v2(g)<=v2(h), while v2(F prime)=0. In particular, for a symbolic full-word family with q=2^a and the same valuation k at an allowed displacement h=(p-q)q^N, p odd, necessarily K<=aN."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# L11282: primitive affine roots retain the entire lift price

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11282_affine_source_root_price/_proof|_proof]]: Author proof of primitive affine roots retain the entire lift price.

***

The lift premise requires the same polynomial and all its defining
constraints at the lifted source. Keeping the carry word alone is
insufficient for constraints specialized to one source.

**Standing.** Author-recorded tier 0. The result is a necessary price at
a vanishing affine root, not a nonzero-value supplier.

## How to verify

Read [_proof.md](_proof.md) and the [[research/models_computation/source_arithmetic_tools/rigidity/source_jets|specialized and symbolic counterexample tests]].
From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|exact evidence describes its finite domains and controls]].
The argument is author-recorded; computation does not verify an asymptotic bound.

## Roadmap

The assertion is proved. A source-jet method still needs a nonzero value at
the unchanged original with a fully priced conductor.
