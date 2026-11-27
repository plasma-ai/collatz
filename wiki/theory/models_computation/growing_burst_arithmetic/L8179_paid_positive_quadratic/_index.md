---
name: theory/models_computation/growing_burst_arithmetic/L8179_paid_positive_quadratic
title: "L8179: A fully paid positive quadratic from two affine images"
desc: "A fully paid positive quadratic from two affine images."
tags: []
sources: []
id: "L8179"
statement: "Let V be a positive integer and r_i(X)=a_i X+c_i be two nonzero integer affine rows with a_1 c_2-a_2 c_1 nonzero. Suppose integer b_i certify v_2(r_i(V))>=b_i, allowing a zero value with infinite valuation. Put H_i=|a_i|+|c_i|, G_i=b_i-log2 H_i, C=max(0,b_1,b_2), and Q(X)=sum_{i=1}^2(2^{C-b_i}r_i(X))^2. Then Q is positive on R, v_2(Q(V))>=2C, and 2 min_i G_i-1 <= 2C-log2(||Q||_1) <= 2 log2 V. Primitive coefficient reduction changes this gain by the logarithm of the odd part of the content. The construction pays degree two and does not amplify the worse row gain."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T22:34:01Z
---

# L8179: A fully paid positive quadratic from two affine images

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8179_paid_positive_quadratic/_proof|_proof]]: Complete author argument with native source and height qualifications.

***

Let V be a positive integer and r_i(X)=a_i X+c_i be two nonzero integer affine rows with a_1 c_2-a_2 c_1 nonzero. Suppose integer b_i certify v_2(r_i(V))>=b_i, allowing a zero value with infinite valuation. Put H_i=|a_i|+|c_i|, G_i=b_i-log2 H_i, C=max(0,b_1,b_2), and Q(X)=sum_{i=1}^2(2^{C-b_i}r_i(X))^2. Then Q is positive on R, v_2(Q(V))>=2C, and 2 min_i G_i-1 <= 2C-log2(||Q||_1) <= 2 log2 V. Primitive coefficient reduction changes this gain by the logarithm of the odd part of the content. The construction pays degree two and does not amplify the worse row gain.

## Standing and verification

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
review or formal verification is claimed. The proposition is elementary and has no claim dependency. The rectangular
application is context only; its height premise remains open.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/evidence/_index|shared exact evidence]] checks finite algebra,
all native guards of the retained witnesses, and the actual affine controls.
It supplies no infinite-orbit conclusion by enumeration. From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/evidence/main.py
```

## Roadmap

The stated proposition is proved at author standing. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/_index|rectangular-image sketch]] records its operation and the
remaining paid-height input. This result does not prove L529.
