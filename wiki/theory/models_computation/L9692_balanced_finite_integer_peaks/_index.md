---
name: theory/models_computation/L9692_balanced_finite_integer_peaks
title: "L9692: balanced finite integer paths can have an interior peak"
desc: "Every finite radius admits a positive native integer path with a balanced mechanical exponent factor and a unique central maximum."
tags: []
sources: []
id: L9692
statement: "For every integer L>=1 there are a rational theta in (log_2(3),2), positive odd integers x_(-L),...,x_L, and positive exponents e_j=ceil((j+1)theta)-ceil(j theta) for -L<=j<L, such that v2(3x_j+1)=e_j, x_(j+1)=(3x_j+1)/2^e_j, and x_0>x_j for every j!=0. Thus the exponent word is a balanced mechanical factor and the complete production maximum over the path is the strict interior value 3x_0+1. This is a finite path statement, not a statement about ordinary cycles."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:45:22Z
---

# L9692: balanced finite integer paths can have an interior peak

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9692_balanced_finite_integer_peaks/_proof|_proof]]: Strict homogeneous peak inequalities survive along arbitrarily large representatives of one exact native cylinder.

***

The [_proof.md](_proof.md) construction uses an entire native cylinder,
not a relaxed real path. It refutes exclusion of a peak from a fixed
balanced neighborhood, even if positivity and ordinary integrality are
imposed on that neighborhood. Global cycle closure is absent.

**Standing.** Author-recorded tier 0, without independent or formal
verification.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/inverse_covers/evidence/main.py

The [[research/models_computation/native_offset_descent/inverse_covers/evidence/_index|evidence constructs exact native paths at five radii]]
and retains the small path through the peak 3233.

## Roadmap

The finite-path assertion has no remaining author-proof obligation.
A [[research/models_computation/native_offset_descent/inverse_covers/limits|closed integer-source exclusion]]
requires additional information beyond a fixed mechanical window.
