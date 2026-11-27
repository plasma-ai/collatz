---
name: theory/models_computation/growing_burst_arithmetic/L8178_cofinal_rectangular_image_rank
title: "L8178: Cofinal rectangular affine image rank two"
desc: "Cofinal rectangular affine image rank two."
tags: []
sources: []
id: "L8178"
statement: "Let q_j be rational, u_j=q_{j+1}-q_j, n>=2 and 1<=t<n. On the rational kernel sum_{j=0}^n w_j u_{h+j}=0, 1<=h<=t, consider the affine coefficient map w -> (sum w_j, sum w_j q_{t+1+j}). If det(u_{1+i+j})_{0<=i,j<n} is nonzero, this map has rank two, simultaneously for every such t. If, for a rational V, W_j=V+q_j tends to zero in Q_2 and to a finite nonzero real limit, these good n are cofinal. In particular this applies to the even normalized full-burst sequence of a hypothetical divergent positive Collatz original, conditional on author-standing L6000 through L8177. All conductors are allowed; no height, waiting-time or occurrence rate is asserted."
status: "proved"
tier: 0
depends_on: ["L8176", "L8177", "L6000"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T22:34:01Z
---

# L8178: Cofinal rectangular affine image rank two

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8178_cofinal_rectangular_image_rank/_proof|_proof]]: Complete author argument with native source and height qualifications.

***

Let q_j be rational, u_j=q_{j+1}-q_j, n>=2 and 1<=t<n. On the rational kernel sum_{j=0}^n w_j u_{h+j}=0, 1<=h<=t, consider the affine coefficient map w -> (sum w_j, sum w_j q_{t+1+j}). If det(u_{1+i+j})_{0<=i,j<n} is nonzero, this map has rank two, simultaneously for every such t. If, for a rational V, W_j=V+q_j tends to zero in Q_2 and to a finite nonzero real limit, these good n are cofinal. In particular this applies to the even normalized full-burst sequence of a hypothetical divergent positive Collatz original, conditional on author-standing L6000 through L8177. All conductors are allowed; no height, waiting-time or occurrence rate is asserted.

## Standing and verification

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
review or formal verification is claimed. L8176 supplies the exact orbit coordinates. L8177 supplies the recurrence
and leading-minor implications. Its general-orbit limit uses L6000 at author
standing; the finite rank assertion itself has no orbit premise.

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
