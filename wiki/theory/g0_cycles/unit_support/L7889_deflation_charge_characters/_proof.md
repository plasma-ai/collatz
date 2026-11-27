---
name: theory/g0_cycles/unit_support/L7889_deflation_charge_characters/_proof
desc: |
  Cyclic incidence, its two annihilating characters and exact integer reconstruction determine the charges.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7889_deflation_charge_characters/_proof

***

## Rational span and rank

Pairwise coprimality, n_i>1 and coprimality with 6 make the k state
coordinates and the 2,3 coordinates independent over Q. The ambient
whole-state space has dimension k+2. The source column at i has
(E,w,g)=(a_i,1,-e_i+e_(i+1)). With cyclic b_k=b_0=0,

    b_(i+1)-b_i=alpha-a_i.

Thus both L_0 and L_1 in the statement vanish on every column. The
characters are independent because only L_1 has a nonzero E-coordinate.
The state incidence kernel consists of constant coefficient vectors.
The 3-coordinate kills its remaining relation, so source rank is k.
Dimension now proves equality with the common kernel.

For a changed vector (0,0,2c), the two characters are
(2*sum c_i,2*b.c). The rank increase equals the rank of the images
in this two-dimensional quotient. Both charges must vanish for rational
membership. Degree alone is insufficient: a=(1,2,3), b=(0,1,1),
c=(1,-1,0) gives sum c=0 but 2*b.c=-2. This is a linear witness,
not a claimed literal deflation of a nontrivial cycle. Rational membership
does not assert membership in the integer generator lattice.

## Integer balance and mean defect

Summing the balance equations first forces sum c=0. Multiplying the
i-th equation by i and summing gives

    N-k*H_(k-1)=-2*sum_i i*c_i.

Hence the displayed congruence is necessary. Conversely, when sum c=0
and that congruence holds, start with

    H_(k-1)=(N+2*sum_i i*c_i)/k

and use H_i=H_(i-1)+2c_i in cyclic order. This produces integers,
closes because sum c=0, and has total N by the same identity. It is
the unique solution with this prescribed total. For k=3,c=0,N=1,
the rational solution is (1/3,1/3,1/3), exhibiting the integer obstruction.

Dotting incidence with b gives

    b.Delta(H)=sum_i (b_(i+1)-b_i)*H_i=alpha*N-a.H.

As Delta(H)=-2c, the mean defect is a.H-alpha*N=2*b.c.
Each k*b_i is the prefix sum of the integers A-k*a_h, and is
therefore divisible by g. This proves the defect lattice (2g/k)*Z.
For g=0 all b_i vanish and the defect is zero.

## Scope for literal deflations

Suppose an actual accepted parent has odd input u and output v, and
an odd deflation divides these by W^2 and Z^2. If W=prod n_i^w_i
and Z=prod n_i^z_i in whole-state coordinates, its ratio changes
by prod n_i^(2*(w_i-z_i)), preserving its dyadic and 3-coordinates.
The preceding formulas apply to c=w-z and to aggregate integer c.
Nonnegative whole-state exponents are a strong restriction on an actual
divisor; the linear theorem does not construct such a divisor or parent.

Partial-state factors have additional coordinates in the direct sum
over i of Q^(primes dividing n_i)/Q*N_i, whose dimension is
sum_i(omega(n_i)-1). Their rank is not included in a free whole-state
budget. Nor does a scalar-rank budget settle the signature-class cost
of a pair-counting theorem. All actual added columns must be counted.

Finally, integer aggregate coefficients can be negative. Their existence
does not give nonnegative occupation, literal endpoint matching, or an
ordinary integral normalization. Those remain separate obligations.
