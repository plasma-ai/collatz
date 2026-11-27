---
name: theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_proof
desc: "An arbitrary-depth parity rotation supplies a paid height and repeated-word exclusion criterion."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_proof

***

Write alpha=p/A. Represent each residue in J by its half-open unit
cell on the circle of circumference A. The d/2 component intervals
have total normalized length K/A. Their rotation code is exactly
b_i=1_J(-p i mod A); every actual phase and both cyclic seams remain.

For a proper continued-fraction convergent u/q of alpha, the standard
convergent recurrence gives q^2|alpha-u/q|<1. In any q consecutive
rows, corresponding points of the alpha rotation and the u/q rotation
have circular distance at most (q-1)|alpha-u/q|<1/q. The latter
points are a translate of a q-point equally spaced grid, since
(u,q)=1. Counting in any circular interval differs from length times
q by less than one on that grid. Expanding and contracting the
interval by this pointwise error at both ends bounds the actual
count discrepancy by less than three. Summing over d/2 disjoint
components bounds a q-row block discrepancy by less than 3d/2.
The estimate is uniform in the starting point.

Every N<A is a concatenation of at most C convergent-length blocks.
Indeed greedy division by descending denominators uses at most the
next partial quotient at each level, because
q_(j+1)=a_(j+1)q_j+q_(j-1); denominators one finish the remainder.
The sum of these digit bounds is C. Hence, from any starting phase,

    |k_i-K*i/A| < 3dC/2,  0<=i<A.

Let Lambda=log(2^A/mu^K)>0. At a minimum-rooted phase,

    log_2(mu^k_i/2^i)
      =(A/K)(k_i-K*i/A)-k_i*Lambda/(K log 2) < E.

The [[theory/g0_cycles/L2976_closed_product_depth_mass_height/_index|closed product bound and affine pin]]
give x_i<=exp(Lambda)*(mu^k_i/2^i)*m<2^E exp(Lambda)H0<2^L.
This uses the complete positive source; no separate points are
chosen to satisfy different local estimates.

A length-L parity factor changes only at the union of L translates
of the d boundaries. There are at most dL such factors. If A>dL,
two distinct phases share their next L parities. For fixed odd mu
and c, induction on the actual affine rows shows their ordinary
integer labels are congruent modulo 2^L. Primitivity makes their
difference nonzero. Both lie in (0,2^L), so this nonzero difference
cannot be divisible by 2^L. This proves the criterion.

The source need not have coprime totals: the chosen p is a unit modulo
A, so the complete A phases traverse all residues without a lost
fiber. If totals are coprime, p=K is a permitted choice. The theorem
makes no claim that some choice always satisfies A>dL.

A repeated actual-label difference is a degree-one minor. Literal
q-clearing changes c to qc, raises the height threshold by the full
q factor, and multiplies that difference by q. The evidence retains
these charges on positive offset sources, native multiplier-five
sources (primes 2,5), and the signed controls outside the positive
height premise. Finite interval/block checks validate the implementation;
they do not replace the discrepancy proof above.
