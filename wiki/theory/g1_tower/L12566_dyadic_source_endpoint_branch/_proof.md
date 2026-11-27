---
name: theory/g1_tower/L12566_dyadic_source_endpoint_branch/_proof
desc: |
  Explicit dyadic source endpoint branch, including all quantifiers, costs and scope limitations.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:08:21Z
---

# theory/g1_tower/L12566_dyadic_source_endpoint_branch/_proof

***

Let rho=2/3, d=m-1>=1, N=2d, D=2^N and sigma=-(-1)^d.
All congruences with odd rational denominators are in Z/2^N Z. Write
f_(j,k)=[z^k]F^j, j=0,1,2. The complete contact matrix has columns
(j,a) with 0<=a<=d for j=0 and 0<=a<=d-1 otherwise, and rows
ell=0,...,N-1 with entries f_(j,ell-a), zero at negative indices.
Its integral kernel is the native normal lattice. Put h_(j,a)=-1 at
(0,d) and zero otherwise. On this kernel h(A) is the coefficient of
z^d in P1 F+P2 F^2.

Define tau_ell modulo D by

    tau_ell = sigma*2^ell*3^(d-ell-1) modulo D.

Negative powers use the inverse of three. Choose the representative
sigma*2^ell*3^(d-ell-1) for ell<d, choose

    tau_d = (D+sigma*2^d)/3,

and for ell>d choose the representative in (-D/2,D/2]. The numerator
at d is divisible by three, since 2^d+sigma=0 modulo three. Set
t_ell=tau_ell/D and t_N=t_(N+1)=0. Directly,

    3t_(ell+1)-2t_ell is integral for 0<=ell<N,
    t_d=1/3+sigma/(3*2^d),
    t_(N-1)=1/2,
    v2(tau_ell)=ell.

The case d=1 also gives tau_d=D/2. The tail depends on m alone, but
its representative is not an invariant under the full tail-period lattice.

## Every integer lift is retained

Assume F_<N(rho)=-C modulo D, C an integer. Define

    u_(j,a) = rho^a*sigma*3^(d-1)*(-C)^j/D
                 -h_(j,a)/3-sum_(ell=a..N-1) f_(j,ell-a)t_ell.

This is an integer. Away from (0,d), multiply by D: all terms are
integers because a<=d-1 whenever j>0. Modulo D the convolution equals
sigma*2^a*3^(d-a-1) F_<N(rho)^j. Every truncated higher coefficient
has its required power 2^ell with ell>=N, so it vanishes modulo D.
The source congruence gives the claimed numerator, proving divisibility
by D. At (0,d), the numerator is (D+sigma*2^d)/3-tau_d=0.
Thus there is no missing division by three at the exceptional head.

In weighted coordinates, the vector

    v_(j,a)=sigma*3^(d-1)*(-C)^j/D

represents h/3 modulo the dual integral lattice. For any integral normal
A, the contact pairing vanishes and the u pairing is integral. Its norm is
exactly

    ||v||_2^2 = 3^(2d-2)/2^(4d) * ((d+1)+d*C^2+d*C^4).

For fixed C it is O_C(sqrt(m))*2^(-gamma*d). If h is identically zero
modulo three on the lattice, this is the trivial character and supplies
no escape. The F^2 congruence follows by multiplication on this branch;
it is not redundant for arbitrary endpoint coordinates.

A coefficient f_(j,k)t_(a+k) is integral whenever
 a+k+v2(f_(j,k))>=N. For a literal complete deposit c_k,
v2(c_k) is the cumulative even clock before that block. These are exact
modulo-one simplifications with the integer lift retained, not permission
to omit blocks or endpoint rows.

## Complete difference identities and the rounding counterexample

Put s_k=1+sum_(i<=k)c_i and S(z)=sum s_k z^k. Then
F=(1-z)S-1, hence F^2=(1-z)^2 S^2-2(1-z)S+1.
With the zero high endpoints t_N=t_(N+1)=0 this gives, for every legal a,

    sum c_k t_(a+k)
      = sum s_k(t_(a+k)-t_(a+k+1))-t_a,
    sum [z^k]F^2 t_(a+k)
      = sum [z^k]S^2(t_(a+k)-2t_(a+k+1)+t_(a+k+2))
          -2 sum c_k t_(a+k)-t_a.

All sums include k=0,...,N-a-1. Constant blocks of s telescope with
both endpoints retained. These identities alone do not exclude the branch.

For a concrete all-order control start y_0=-3, take c_k=1 for odd y_k
and 2 otherwise, and set y_(k+1)=3(y_k-c_k)/2. Every y_k is integral
and y_0=F_<n(rho)+rho^n y_n, so the source congruence holds with C=3
at every order. The displayed dual norm tends exponentially to zero,
whereas dist(t_(N-1),(1/3)Z)=1/6. No polynomial in m times that norm
bounds this distance. The word is nonliteral; it is a scope counterexample
to an unrestricted rounding rule, not an actual integer H1 orbit.

For the quinary control replace three by five and choose the balanced
integer sigma congruent to -2^d modulo five. The same exceptional-head
calculation works, and the ambient magnitude has rate (5/4)^d rather
than (3/4)^d. Its growing norm agrees with the negative quinary closing
margin. The exact signed, native and quinary finite roots are checked in
[[theory/g1_tower/L12568_paid_endpoint_certificates/_index|the complete endpoint replay]].
