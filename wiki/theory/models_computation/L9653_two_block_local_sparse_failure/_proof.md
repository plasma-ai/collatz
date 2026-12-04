---
name: theory/models_computation/L9653_two_block_local_sparse_failure/_proof
desc: "Exact argument, source conventions, coefficient costs and limits."
tags: []
sources: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9653_two_block_local_sparse_failure/_proof

***

Use the original source, maximal-block list and sigma of
[[theory/models_computation/L9652_s_adic_residual_compilation/_index|the exact norm and compilation conventions]]. PS means a nonzero
pair difference of norm below one. PS_3 means an odd-sum vector with
support at most three, nonzero coefficients in {-2,-1,1,2}, and norm below
one. A two-block window contains all rotations in two consecutive maximal
blocks, the rotation at their final endpoint, and the two block quotients.
The quotient q_s here is indexed by its starting rotation s.

The following complete primitive word has K=41, A=65 and
D=420491770248316829:

    (1,1,1,1,1,1,2,1,1,1,1,2,3,1,1,2,1,1,3,1,2,
     2,1,1,1,2,2,1,1,1,1,1,3,2,2,2,1,3,5,2,2).

Its source has gcd(D,rho)=19, all rotations greater than five, and 17
maximal blocks. Exact exhaustive minima on its full coordinate list are:

    nonzero pair 6-free numerator:                 472105548546000443 > D;
    odd-sum support <=2, coefficients bounded 2:   420491770248316829 = D;
    odd-sum support <=3 in any two-block window:   420491770248316829 = D.

The local minimum is attained by x_12-2 q_12=-1; it is not a zero treated
as a failed certificate. In contrast the nonlocal odd-sum vector

    c.a = x_13+x_18-x_34

has original numerator

    N = -63502049861157919689
      = -3^9 * 3226238371242083,

so sigma(c.a)=3226238371242083/D<1. That is also the minimum over the
full PS_3 family. There are 192 certifying vectors up to overall sign in that family.

The literal compiler produces the even-sum vector

    68922130324844619126 x_0 -45948086883229746084 x_1
    -152127312703259876 x_13 -152127312703259876 x_18
    +152127312703259876 x_34

with original numerator 417265531877074746, strictly between zero and D,
support five, mass 115326599146184144838 and height 68922130324844619126.
Thus the local failure is not a failure of the literal nonlocal residual.

The retained word in the shared evidence is the sole input to the
closed-form reconstruction. The checker enumerates 500366 full allowed
vectors up to overall sign, including all 19054 local vectors, and checks
each stated minimum. This refutes PS universality, the support-two
supplier, and two-block localization, but not the combined PS-or-PS_3
supplier. It is a nonintegral rational source, not an integer cycle.
