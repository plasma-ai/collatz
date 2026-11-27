---
name: theory/g1_tower/L3293_mixed_grid_padded_supply/_proof
desc: |
  The largest local invariant equals the padding precision; cube counting
  gives short vectors and integer Taylor lattices show the escape gap.
tags: []
sources: []
created: 2026-10-27T00:04:00Z
updated: 2026-10-27T00:04:00Z
---

# theory/g1_tower/L3293_mixed_grid_padded_supply/_proof

***

This is an author-recorded proof. Take the definitions and local Smith
orders from [[theory/g1_tower/L3291_mixed_grid_taylor_smith/_index|L3291]].
An invariant factor of the full integer quotient has the form
2^s u with u odd and s<=V. Adding 2^V times the ambient module
replaces it by gcd(2^s u,2^V)=2^s. This kills exactly the odd part
of the quotient, proving the saturation assertion and its exact index.
Every padded vector has all Taylor coefficients at rho divisible by
2^V, because rho belongs to Z_2. Thus the jet bounds survive.

## The index saving and two vectors

The exact formulas for R and p give, uniformly for a/n=sigma and k/n=t,

    R(n,a)=(R_h+sigma/(2h))n^3+O(n^2),
    -J(a,k)=(f_h(sigma,t)-psi_h(sigma,t))n^3+O(n^2),
    R_h=(h+2)/(6h),
    f_h(sigma,t)=[(h+1+sigma)^3
      -(h+1+sigma-(h+1)t)^3]/[6h(h+1)],
    psi_h(sigma,t)=R_h(1-t)^3+sigma(1-t)^2/(2h).

These are elementary sums of quadratics with bounded periodic errors;
no real coefficient estimate is needed. Since
s_k=V-R(n,k)+J(k,k), integration along sigma=t yields

    sum s_k=(n+1)V-alpha_h n^4+O(n^3),
    alpha_h=1/6+7/(12h)+(3h^2+10h+8)/(24h)
           =(3h^2+14h+22)/(24h).

The exact cube argument of
[[theory/g1_tower/L3164_two_vector_squarefree_selection/_index|L3164]]
gives two independent vectors of sup norm at most B if
(B+1)^n>[Z^(n+1):G_n]. Choose such a B within one of the nth root
of the index. Conversion to the 1-norm costs O(log n), and V/n=O(n^2).
This proves the claimed height bound. Neither local index nor this
counting argument depends on the odd multiplier or the sign.

## A lattice with matched invariants and no short escape

For any ordinary integer M, translation from monomials to (X-M)^k
is integral unimodular. Therefore

    H_M=sum_(k=0)^n 2^s_k Z(X-M)^k

has precisely the same invariant factors and index as G_n. The
uniform loss in L3291 was the maximum over a of R(n,a)-J(a,k).
Taking a=k instead of that maximum shows

    s_k>=max(0,V-Gamma_k).

Hence H_M obeys all the same uniform Taylor divisibilities, now at M.
It has the basis

    2^V, and 2^V+2^s_k(X-M)^k for 1<=k<=n.

This is an integral basis change from the diagonal Taylor basis. Every
nonconstant member is squarefree over Q: its derivative has no zero
except possibly M, where the polynomial has nonzero value. The constant
member is a unit in Q[X], also squarefree.

Let Q in H_M satisfy the displayed strict norm inequality in the
statement and write A=max(1,|M|). Then

    |Q(M)|<=||Q||_1 A^n,
    |Q'(M)|<=n||Q||_1 A^n.

Both are ordinary integers. The value is divisible by 2^V and the
derivative by at least 2^(V-Gamma_1). Their strict size bounds force
both to vanish, so (X-M)^2 divides Q. When n=1 the same argument
merely forces Q=0, consistent with divisibility. For large n the
two-vector supply has cubic saving while Gamma_1 is quadratic, so
nonzero independent short vectors do exist within this trapped space.

At h=5,d=1 one can also display why degree-restricted counting using
only these profiles cannot remove the obstruction. The leading loss
V-s_k divided by n^3 is

    G(t)=43t/10-29t^2/10+5t^3/6,

while the uniform Gamma_k/n^3 is

    F(t)=29t/5-5t^2+43t^3/30.

Their difference is 3t(1-t)(5-2t)/10>=0, and F increases on [0,1].
Thus integral_0^u G(t)dt<=u F(u). The concrete H_M already refutes
an escape inference based only on such local counts. It places no
upper bound on the actual largest successive minimum and no condition
on the actual short common gcd of the mixed grid.
