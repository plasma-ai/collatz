---
name: theory/g1_tower/L3683_proportional_gap_second_minimum/_proof
desc: The odd-saturated independent-pair margin is equivalent to irrationality of
  the compatible bank; bounded dyadic excess alone cannot supply it. Proof and exact
  scope.
tags: []
sources: []
created: '2026-10-27T21:40:00Z'
updated: '2026-10-27T21:40:00Z'
---

# theory/g1_tower/L3683_proportional_gap_second_minimum/_proof

***

## Precision lattices and the two minima

Use actual polynomial coefficient pairs: $(u,v)$ represents $ux+v$.
L3678 proves

    K_h<=log2 det I_h^(2)<=K_h+23.                     (DI)

No odd-place source-ideal estimate is needed for (DI). Let

    L_K(rho)={(a,b) in Z^2:a rho+b=0 modulo 2^K}.

It has index 2^K, and I_h^(2) is contained in L_(K_h)(rho).
By (DI), its index in that lattice is at most 2^23. In particular
2^23 L_(K_h)(rho) is contained in I_h^(2). This is a consequence
after source construction, not a replacement of the seven-column
input by bank digits.

For a reduced rank-two lattice with determinant D and minima l_1,l_2,

    D<=l_1 l_2<=2D/sqrt(3).

Together with (DI), this gives

    K_h-log2 lambda2(I_h^(2))
       =log2 lambda1(I_h^(2))+O(1).                   (MIN)

The required unbounded independent-pair margin is therefore
equivalent to the assertion that the compatible bank rho is
IRRATIONAL, for this family:

* If rho is irrational, the shortest length in L_K(rho) tends to
  infinity. Otherwise a bounded subsequence repeats a nonzero integer
  pair and forces a rho+b=0 at unbounded dyadic precision. This gives
  lambda1(I_h^(2)) tending to infinity and hence (MIN).
* If rho is rational, fix a nonzero integer pair annihilating it.
  Its multiple by 2^23 belongs to every I_h^(2), so their first
  minima are uniformly bounded. Formula (MIN) then precludes an
  unbounded second-minimum margin, even on a subsequence.

Odd saturation is thus a valid repair of the all-prime index payment,
but it does NOT provide ordinary escape. Its remaining statement is
an irrationality problem, stronger than merely excluding positive
integer banks. No assertion about strict weakness relative to the tape exclusion is made.

For exact reduced minima in an odd-saturated lattice, each basis
vector has no nontrivial odd common content: dividing by such content
would give a shorter vector of the same independent direction still
in the lattice. Dyadic primitive division cancels equally from value
and height. Thus the full-content accounting does not circumvent
the equivalence (MIN); one-norm versus Euclidean norm costs at most
one half-bit.

The inference from (DI) alone to the needed minimum estimate is
false. For any fixed integer M, the lattice

    2 <(1,-M),(0,2^(K-1))>

is odd-saturated, has determinant 2^(K+1), common content two and
precision K at M. It has a uniformly short annihilating vector and
second minimum comparable to 2^K. Its paid pair margin is bounded.
This counterexample has exactly the bounded dyadic excess observed
in the finite tests. It refutes an index-only proof, not the actual
source's proposed irrationality.


## Dyadic transfer limitation

The local isometry of L3679 requires unit q and a finite residue
order. Here v2(q)=-13/10. At center one the Taylor Gauss valuation
of x-1 is zero, but that of T_q(x-1)=qx-1 is -13/10. A common
scalar normalization cannot fix this and the constant polynomial
at once. A compensating quadratic monomial weight is not
multiplicative: weight(x)=c and weight(x^2)=3c, not 2c. This
refutes the direct transfer of that argument, not every possible
dyadic source estimate.
