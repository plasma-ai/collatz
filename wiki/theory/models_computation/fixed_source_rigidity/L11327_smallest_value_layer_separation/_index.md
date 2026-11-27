---
name: theory/models_computation/fixed_source_rigidity/L11327_smallest_value_layer_separation
title: "L11327: smallest-value-layer separation"
desc: "An odd-normal positive native window has useful coefficient minimum one but minimum 38376654547 at its smallest positive value image; its source-zero alpha image is prime to three."
tags: []
sources: []
id: L11327
statement: "For the positive ordinary path 128*y_(i+1)=243*y_i+115*e_i with scalar source 2385225571711, physical original n=746679309403 under 36*y0=115*n+251, and five digits 10100, the order-three Hankel determinant is -1. At N=3,k=1, L=ker_Z(1,0,1) and Phi(lambda)=sum_(r=0)^2 lambda_r*y_r have gcd Phi(L)=128. The minimum l1 norm over Phi-useful integral rows is 1; the minimum over rows with Phi=128 is 38376654547. For alpha(lambda)=128^2*lambda_0+243*128*lambda_1+243^2*lambda_2 and A=L intersect ker Phi, alpha(A)=115 Z."
status: proved
tier: 0
depends_on: []
created: 2026-10-30T07:06:38Z
updated: 2026-10-30T07:06:38Z
---

# L11327: smallest-value-layer separation

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11327_smallest_value_layer_separation/_proof|_proof]]: The complete integral contact family reduces the smallest-value minimum to an exact two-breakpoint calculation.

[[theory/models_computation/fixed_source_rigidity/L11327_smallest_value_layer_separation/evidence/_index|evidence/]]: Replay entry point for the complete positive native source and exact one-parameter minimization in L11327.

***

**Standing.** Author-recorded, tier 0. The explicit proof and complete
one-parameter minimization are in [_proof.md](_proof.md). No independent
review or eventual native estimate is claimed.

Fixing the smallest positive value image can be much more expensive than
selecting an arbitrary useful row at the same ordinary original. This
refutes their identification; it does not refute a valid upper bound
obtained by rounding within that fixed image. The same window shows that
finite native integrality and odd normality force no positive power of
three in the source-zero alpha image.

The [[research/models_computation/source_arithmetic_tools/rigidity/contact_flags/_index|contact-flag analysis]] keeps coefficient norms distinct from normalized primitive affine prices and states the remaining cofinal selected-image problem. Neither an eventual original-dependent bound nor a two-place argument with additional hypotheses is refuted here.

## Verification

From the repository root, run:

```sh
uv run --no-sync python -O wiki/theory/models_computation/fixed_source_rigidity/L11327_smallest_value_layer_separation/evidence/main.py
```

The entry point invokes the shared finite contact-flag checks, including
every state, the original chart, the primitive kernel and all candidates
needed for the exact minimum. Allow several seconds.

## Roadmap

The finite claim has no remaining mathematical obligation. The linked
research still needs a fully paid useful selector at cofinal windows of
one unchanged original; this finite example supplies no such estimate.
