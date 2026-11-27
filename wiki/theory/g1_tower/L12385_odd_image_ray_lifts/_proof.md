---
name: theory/g1_tower/L12385_odd_image_ray_lifts/_proof
desc: Odd image-ray cosets preserve primitive price and can have much cheaper coefficient lifts than their minimal image scale.
tags: []
sources: []
created: '2026-10-29T17:26:18Z'
updated: '2026-10-29T17:26:18Z'
---

# theory/g1_tower/L12385_odd_image_ray_lifts/_proof

***

A rational multiple of a primitive integer vector v is integral exactly
when the scalar is integral. The possible image scales form the ideal hZ.
Subtracting the corresponding multiple of U0 from any ray lift leaves K.
This proves the first lattice identity; restricting the scalar to odd
integers proves the affine-coset identity. HNF of the full image matrix
computes both h and the entire integer kernel, without odd or binary
saturation assumptions.

For scale qh, the complete image content is |qh| because v is primitive.
Both the original value and image scale by qh, so the actual primitive
margin is always

    v2(v_1 C+v_0)-bit_length(|v_1|+|v_0|).

For a common raw valuation floor G the guaranteed margin is
G-v2(h)-v2(q)-bit_length(|v_1|+|v_0|), which is independent of odd q.
The added odd content need not divide the polynomial coefficients. A
fixed primitive direction therefore cannot yield increasing actual price
on a fixed C merely by taking later cuts or larger scalar multiples.

## Exact finite witnesses and the scope of the minima

The three families and their origins are retained in
`wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/assets/selected_geometry.json`. Local source
coefficients and complete original positive seeds are rebuilt from that
asset and `assets/selected_boundaries.json`. The wide family uses
[[theory/g1_tower/L12381_prefix_ternary_strata/_index|L12381's full prefix
transport]], including every head coefficient. Integer-kernel HNF equality
checks the full local contact family; full coefficient HNF membership
checks each retained original pair.

The minimal image scales h are 6,3,129140163. The retained odd multipliers
are -17691450475,-1134306173,-235712799. Their outputs have coefficient
gcd one and the stated original-image contents, prices and norms. Thus
the lower-norm examples are not obtained by scalar division of an integral
polynomial pair. All contact rows and original values are checked directly.

Here is the exact finite certification of the universal bounds within
each ray. Write the family coefficient rows as a matrix A and its image
rows as I, and put G=A A^t. The continuous minimum squared coefficient
norm of an image s is

    s (I^t G^(-1) I)^(-1) s^t.

This follows by constrained quadratic minimization: the minimizing basis
coefficient row is s (I^t G^(-1) I)^(-1) I^t G^(-1). Its coefficient
vector is orthogonal to the full zero-image kernel. The squared norm of
an integer lift is this minimum plus its squared distance in the kernel
coset. All these matrices are rational and the inverses exist because
the coefficient rows are independent and the image has rank two.

The kernel is rank two in these fixtures. A unimodular LLL change gives
a convenient full basis. Exact nearest-plane rounding supplies a finite
incumbent norm. To certify its minimum, enumerate integer coordinates in
reverse Gram--Schmidt order. Once higher coordinates are fixed, a remaining
squared budget B restricts the next coordinate z, with rational center p/q,
to (qz-p)^2<=q^2 B/||b_i*||^2. Integer square roots give the full interval.
The recursion therefore visits every possible improving vector; at the
last coordinate its squared norm is checked exactly. A declared search
limit aborts with an error and cannot yield a certificate.

For each fixed minimal image, this rank-two computation gives squared
minima greater than 2^146,2^142,2^184. Consequently EVERY integer lift of
that image has the stated Euclidean lower bound. In the affine odd-ray
coset, the difference lattice is K+2 Z U0 of rank three. The same exact
enumeration computes its Euclidean minimum. In the entire rank-three ray
lattice K+Z U0, enumerate with the original-image functional nonzero,
starting from a retained nonzero odd-ray witness. Zero-image vectors are
excluded at the leaf; every shorter nonzero-image vector remains in the
enumerated sphere. The resulting squared minima are at least
2^110,2^114,2^158. Since l1 norm dominates Euclidean norm, this proves
the three asserted global lower bounds within their respective rays.

The checker reconstructs the lattices and minima; stored success or a
stored minimum is not its premise. Retained vectors also attain the
recomputed odd-coset and whole-ray Euclidean minima. Forty-eight exhaustive
small-lattice comparison tests exercise the enumeration independently.
These optima are Euclidean, not l1 optima, and are restricted to the
specified rays and families.

The wide 83-bit pair also reconstructs in
[[theory/g1_tower/L12383_complete_cross_section/_index|the complete cross
section]] with deg P=6, deg K=5: its grade-59 summands cancel to local
grade50. This is a direct cancellation check, additional to the independent
contact equations. The exact statement needs no claim that every contact
on an arbitrary source admits this particular boundary chart.
