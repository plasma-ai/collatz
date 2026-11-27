---
name: theory/models_computation/fixed_source_rigidity/L11289_index_one_lift_overhead
title: "L11289: index-one images can have unbounded prescribed lift overhead"
desc: "A single-impulse positive native family has index one and full primitive conductor, but its prescribed balanced polynomial lift costs an unbounded factor more."
tags: []
sources: []
id: L11289
statement: "Let p=9,q=8, d>=1, m=2d, and let the length-m binary word have its only 1 at index d. Let t be the least positive residue with p^(d+1)*t=-1 mod q^d and y0=q^d*t. This positive ordinary source realizes the whole word. Its degree-d precision-2d contact lattice has basis (1,X^d),(X^d,0) and image index one. The primitive affine row (p,q^(2d)-p*y0) has value q^(2d) and exact valuation 6d. Its unique rational contact lift is the primitive integer pair (x+z*X^d,x*X^d), where x=q^d-p*t!=0 and z=(1-p^d*x)/q^d is integral. The full weighted polynomial price divided by its affine price is at least p^(d+1)/(q^d+2p), which tends to infinity. The source changes with d; no fixed-source eventual estimate or best-direction estimate is refuted."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:24:30Z
---

# L11289: index-one images can have unbounded prescribed lift overhead

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11289_index_one_lift_overhead/_proof|_proof]]: A single-impulse positive native family has index one and full primitive conductor, but its prescribed balanced polynomial lift costs an unbounded factor more.

***

**Standing.** Author-recorded tier 0. The argument is not independently verified.

## How to verify

Read the self-contained [_proof.md](_proof.md), including its scope and content calculations.
The finite checks run from the repository root:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --quotient-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|evidence page specifies the checked finite domains]]. Finite checks supply no eventual source bound.

## Roadmap

The prescribed-direction inference is disproved by the stated family. [[theory/models_computation/fixed_source_rigidity/L11288_paid_odd_quotient_norm/_index|Optimizing the entire paid odd coset is a tested repair]], whose fixed-source asymptotic price remains open.
