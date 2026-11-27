---
name: theory/g2_divergence/L4366_primitive_direction_quotient_cost/_proof
title: "Proof: Exact cost in a primitive image direction"
desc: "A rank-two integral image contains multiples of every primitive pair; with a rank-one full image kernel, weighted l1 cost over all nonzero scalars has an exact finite minimization."
tags: []
sources: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-26T19:00:00Z
---

# Proof: Exact cost in a primitive image direction

***

## Image direction and integral fibres

For independent image vectors (A,B),(C,D), write Delta=AD-BC.
Then for any (a,b),

```text
(Da-Cb)(A,B)+(Ab-Ba)(C,D)=Delta(a,b).
```

Thus some nonzero integral multiple of each primitive direction is
in the image. More exactly, its coordinates in a row basis H are
v H^(-1). Their least common denominator is the least positive
scalar k_0 giving integral coordinates. Any multiple admitted by
the image must be a multiple of k_0. Subtracting k c_0 then
identifies the complete fibre as k c_0+J. These facts concern
the entire pair image, not its first coefficient alone.

## Exhaustive optimization when J has rank one

If J=Z z, the preimage of the target line is Z c_0+Z z.
It has rank two because c_0 has nonzero image. Clear denominators
in the metric and embed c as the integer vector with coordinates
`(w_1 c_1,...,w_n c_n,r(c))`. This is injective because all
weights are positive; its ordinary l1 norm is the scaled cost.
Choose any basis v_1,v_2, for instance by LLL. Basis reduction
does not certify an optimum.

Let G be the positive definite Gram matrix of that embedded basis.
Orthogonal projection away from v_1 gives

```text
||x v_1+y v_2||_2 >= |y| sqrt(det G/G_11).
```

Since l2 is at most l1, every vector with cost at most an attained
nonzero-image upper bound H_0 lies in the stated finite y range.
For a fixed y its cost is a coercive convex piecewise-linear
function of x, a sum of weighted absolute affine terms. An integer
minimum lies at a floor or ceiling of a breakpoint, or in a flat
interval whose endpoints are breakpoints. If the unique forbidden
zero-image integer is one such minimizer, a neighboring integer
minimizes on the allowed side. If the entire line has zero image,
discard it. Thus the finite search is exhaustive over all scalars.
For higher rank J this particular two-dimensional certificate does
not apply; coordinate descent gives only an attained upper bound.

## The least-scalar shortcut is false

The return-image evidence constructs a concrete counterexample from
ordinary Collatz seed 27. Take m=8 and the first 22 globally pd
cuts of depth at most three in [0,350]. Impose sum c_i=0,
sum c_i z_(t_i)=0, original aligned zeros through shift eight,
and the residue corrections through shift nine. For the primitive
target (1,4) the full image kernel has rank one. In the metric
`sum_i 3^a_(t_i)|c_i|+|sum_i c_i r_(t_i)|`, the exact minimum
over all nonzero scalars is 8829321044323095, reached at scalar
magnitude 1735283 times the least scalar. The cost at the least
scalar exceeds this. The checker rebuilds the lattice and proves
both minima by the finite procedure, retaining full image content.

The finite data do not lower-bound other cut sets, target directions,
or divergent H2 orbits. Coefficient cost and full-source weight
are also different from the primitive pair's own height. No uniform
height estimate follows from the optimization algorithm.
