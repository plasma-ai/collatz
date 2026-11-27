---
name: theory/g0_cycles/L2620_shear_residual_dependence/_proof
desc: A finite growing family of positive unimodular shears has dependent binary and ternary residuals exactly at full divisibility.
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2620_shear_residual_dependence/_proof

***

## Full residuals and a finite witness bound

Each shear is a nonnegative integer unimodular matrix. The displayed
forcing identity follows by multiplying T*a=rho_(pd)(T*a)+pd*L_(pd)(T*a)
by B*T^(-1). Invertibility of B and T implies that dependence of the
two stacked vectors requires one common dependence ratio for all scalar
quotient pairs, including those at a_i+n*a_j.

Suppose a_j is not divisible by 6d; it is then positive. Choose i!=j,
g=gcd(a_j,6d), P=6d/g<=6d. Let x_n=a_i+n*a_j. Its residues modulo
6d repeat after P. Both quotient coordinates grow positively over P:

    floor(x_(n+P)/(2d))-floor(x_n/(2d))=3*a_j/g,
    floor(x_(n+P)/(3d))-floor(x_n/(3d))=2*a_j/g.

Thus neither whole stacked vector can be zero, and any common dependence
ratio must be 3/2. For a nonnegative integer x, this ratio in its scalar
pair is equivalent to x mod6d lying in [0,2d): check the six intervals
of length d. But the coset a_i+n*a_j modulo 6d, 0<=n<P,
has maximum at least 6d-g>=3d, a contradiction. The pairs n,n+P
used here lie within 0<=n<=2P<=12d. This proves necessity with the
stated finite budget. If every a_j is divisible by 6d then every T*a
is also, and its two quotient vectors have ratio 3/2 (possibly both
zero), proving sufficiency.

## Why this repair supplies no whole-cycle contradiction

For a fixed budget R, all transformed coordinates are at most
(R+1)*S, where S=sum(a); hence the ternary blocks vanish at the
stated threshold. Absorption remains. With the growing sufficient
budget 12d, every vector with a_0 nonzero modulo three is strict at
every scale. For multiplier-three integer cycles with offset prime to
three, their odd minimum is a nonmultiple of three, so
a_0=(minimum-3)/2 is nonzero modulo three. Thus this version removes
the required eventual loss from the intended contradiction.

The exact first test covers 2430 small vector/scale cases and the
3x-1 cycles through 5 and 17, 5x+1 cycles through 13 and 17, four
offset-five cycles and the offset-59 cycle through 217 at their old
terminal scales and twice those scales. All nine controls are strict
for this shear family. Algebraic strictness supplies no literal-unit
separation. This is a precise limitation of this family, not a
classification of arbitrary nonlinear source-conditioned threshold cuts.
