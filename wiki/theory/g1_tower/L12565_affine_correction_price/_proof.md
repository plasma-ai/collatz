---
name: theory/g1_tower/L12565_affine_correction_price/_proof
desc: |
  Full affine correction and surplus price, including all quantifiers, costs and scope limitations.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:14:40Z
---

# theory/g1_tower/L12565_affine_correction_price/_proof

***

Put rho=2/3, d=m-1, N=2d. Write Lambda(m,s) for all integral
A=P0+P1 X+P2 X^2 with deg P0<=d, deg P1,P2<=d-1 and
A(z,F)=O(z^(N+s)). The weighted norm is the sum of |P_(j,a)|rho^a
of EVERY coefficient. Let J_s be the coefficient map at N,...,N+s-1
on Lambda(m,0), and let chi be an additive character map on that lattice.
For R in Lambda(m,0), put

    S_b = {A in Lambda(m,s): chi(A)=b},
    Q_b = {Q in Lambda(m,0): J_s Q=-J_s R, chi(Q)=b-chi(R)}.

Addition by R is a bijection Q_b to S_b. Its inverse is subtraction by R;
linearity proves every jet and congruence, with all native coefficients
retained. If these sets are nonempty, discreteness of the lattice gives
attained minimum norms mu_Q and mu_seed. Applying the triangle inequality
to each minimizing element in both directions proves

    |mu_Q-mu_seed| <= ||R||_w.

The correction -R has zero final output, so it cannot establish a nonzero
selected target. The assertion remains valid after changing the character,
provided the changed affine right hand side is included.

## A dual bound includes the inhomogeneous jets

Use weighted ambient coordinates x_(j,a)=rho^a P_(j,a). Suppose p is prime,
chi:Lambda(m,s)->(Z/p)^q and a nonzero ambient vector v has

    <v,x(A)> = lambda dot chi(A)/p modulo Z

for the ENTIRE lattice Lambda(m,s). This is a hypothesis about the full
integral lattice, not a rational spanning family. Then

    ||A||_w >= dist(lambda dot b/p,Z)/||v||_infinity,
    ||Q||_w >= dist(lambda dot b/p-<v,x(R)>,Z)/||v||_infinity.

Indeed A=R+Q has the prescribed phase, so the second pairing has the
translated phase; l1/linfinity duality proves both inequalities. R need
not have surplus contact. A correction with zero point character can
therefore still have a nonzero phase forced by its fresh contact equations.
No optimality of v or of any searched vector is assumed.

## Surplus and the full normal comparison

[[theory/g1_tower/L12561_contact_surplus_transport/_index|L12561 supplies exact native surplus transport]].
For A in Lambda(m,s) and 0<=t<=s, z^t A is normal at n=m+t,
its norm is rho^t||A||_w, and its cleared point image is multiplied by 2^t.
For beta=log2(3)-1 and gamma=2-log2(3), beta+gamma=1 gives

    gamma*(n-1)-log2||z^t A||_w
        = gamma*(m-1)+t-log2||A||_w.

At t=s this is the claimed endpoint margin. Equivalently, the exact ratio
is (4/3)^(m-1)*2^s/||A||_w. This equals the extra-contact integer-consumer
margin before transport; it does not supply additional free precision.
One unchanged source C still contributes max(1,C^2). The statement is
algebraic and applies to control maps too; its use for L527 requires an
unproved actual-H1 cofinal bound.
