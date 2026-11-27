---
name: theory/models_computation/L11874_small_integer_kernel_triples/_proof
desc: "Every bounded-entry m by (2m+2) matrix has three independent integer kernel vectors of height at most 4m+3. Argument."
tags: []
sources: []
created: 2026-10-29T16:59:40Z
updated: 2026-10-29T16:59:40Z
---

# theory/models_computation/L11874_small_integer_kernel_triples/_proof

***

Put H=2n-1. Map the integer cube{0,...,H}^n by Q. There are(H+1)^n inputs
and at most(2nH+1)^m outputs. Since(H+1)^2>2nH+1 and n=2m+2, some fiber
has more than(H+1)^2 points.

An affine subspace of dimension at most2 meets this cube in at most(H+1)^2
points: projection onto some two coordinate axes is injective on its
direction space. One or zero axes suffice in lower dimension. Thus the
fiber contains four affinely independent points. Subtract one from the
other three. The resulting independent integer vectors lie in ker Q and
have height at most H=4m+3.

For Q_(i,j)=e_(i+j+1)-e_(i+j), the vectors give constant-output native
filters. This supplies small independent filters, NOT the shifted-row rank
premise of L11873. If that premise also holds, its uniform bound is

    B_m=(8^m-2(2m+2)(4m+3)) /
        ((4m+3)*((9/8)^(2m+2)-1))-1,

which grows on the scale(512/81)^m/m. Selecting such rank certificates on
unbounded original prefix scales remains open. Independence alone does not
remove a common affine root; the full eight-digit control has many small
independent relations and one unpaid direction.


## Verification record

Author-recorded argument only. The retained executable evidence checks the stated finite fixtures; no independent or formal verification is claimed.
