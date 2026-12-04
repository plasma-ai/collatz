---
name: theory/g1_tower/L3877_native_cubic_transport/_proof
desc: A shared cubic realizes every pair of rational source forms on complete prefixes, with endpoints, residuals and primitive prices retained.
tags: []
sources: []
created: 2026-10-28T21:07:58Z
updated: 2026-10-28T21:12:46Z
---

# theory/g1_tower/L3877_native_cubic_transport/_proof

***
## Complete original-prefix series

Let P_0=K_0=C_0=0 and define

    P_(i+1)=P_i+D_i, K_(i+1)=K_i+k_i,
    C_(i+1)=q^D_i C_i+sigma A_i 2^K_i,
    S_i=C_i/q^P_i.

Expansion of every row gives

    q^P_i u_0+C_i=2^K_i u_i,
    S_(i+1)-S_i=sigma A_i 2^K_i/q^P_(i+1).

Consequently v2(S_j-S_i)=K_i for j>i: the first summand has
uniquely least valuation. This uses the complete clocks and odd tolls.

For an integer h>=0 put t=2/q, z_h=2t^h and

    c_(h,i)=A_i 2^[K_i-i(h+1)] q^[(i+1)h-P_(i+1)],
    F_(h,N)(X)=sum_(0<=i<N) c_(h,i) X^i.

For a rational cubic Q=sum_(j=0..3) Q_j X^j, let P_h be the part of
Q F_(h,N) below degree N. No middle cancellation is imposed. Set

    a_h=q^h Q(z_h),
    b_h=sigma P_h(z_h)
       =sum_(j=0..3) q^h Q_j z_h^j S_(N-j),
    E_h=a_h 2^K_N u_N/q^P_N,
    R_h=sigma[Q(z_h)F_(h,N)(z_h)-P_h(z_h)]
       =a_h S_N-b_h.

Then, exactly,

    a_h u_0+b_h=E_h-R_h.

The shared coefficients Q depend on the finite original word. They do
not create a new bank. At either phase, the monomial with original
toll index i and cubic index j has value

    sigma A_i Q_j 2^[K_i+(h+1)j] q^[h(1-j)-P_(i+1)].

It belongs to b_h when i+j<N and to R_h otherwise. This retains its
support indices, sign, binary exponent, multiplier phase and rational
coefficient. There are at most six residual monomials per phase.
These are algebraic tags; no disjoint-interval or injective-rank assignment
is asserted. Negative toll keeps sigma. For the q=5, sigma=+1
control, the source chart 2^d_i u_i=1 modulo 3 must also be retained
when these rows describe shortcut paths.

## The native determinant

Write s_j=S_(N-j), j=0,1,2,3. The map from Q_j to
(a_h,b_h,a_(h+1),b_(h+1)) has row j

    (q^h z_h^j, q^h z_h^j s_j,
     q^(h+1)(t z_h)^j, q^(h+1)(t z_h)^j s_j).

After removing the displayed row and column factors, its determinant is

    det[(1,s_j,t^j,t^j s_j)]_(j=0..3)
      =t(t-1)^2 [A(t+1)^2-Bt],
    A=(s_0-s_1)(s_2-s_3),
    B=(s_0-s_2)(s_1-s_3).

This identity follows by expanding the four by four determinant and
collecting products of the differences. Here

    v2(A(t+1)^2)=K_(N-1)+K_(N-3),
    v2(Bt)=K_(N-2)+K_(N-3)+1.

The two valuations differ because k_(N-2)>=2. Their difference cannot
cancel. Since v2(t)=1 and t-1,t+1 are binary units, the stripped
determinant has valuation K_(N-2)+K_(N-3)+2. The full determinant is

    q^(4h+2) z_h^6 t(t-1)^2[A(t+1)^2-Bt],

with valuation 6(h+1)+K_(N-2)+K_(N-3)+2. It is nonzero, so any two
rational coefficient pairs have a unique rational cubic lift.

This conclusion uses arbitrary rational coefficients and no staircase
grammar. It does not prove that a prescribed positive-cancellation-order
sublattice has full image, nor bound the cubic's coefficient height.

## Maximal binary price and all primitive refunds

Put K=K_N, P=P_N. Since u_0 is odd, the canonical residue

    rho=-C_N(q^P)^(-1) mod 2^K

satisfies 0<rho<2^K and u_0=rho modulo 2^K. Define

    Gamma_K={(a,b) in Z^2: a rho+b=0 mod 2^K}.

Every two vectors of Gamma_K have one cubic lift. For either lifted
phase both E_h and R_h have valuation at least K. Indeed
v2(E_h)=K+v2(a_h), with v2(0)=infinity, and
S_N=-rho modulo 2^K in rationals with odd denominator.

For arbitrary integer a,b, the exact condition that both E and R
have valuation at least V is

    K+v2(a)>=V, v2(a S_N-b)>=V.

If V>K it forces both coefficients to contain 2^(V-K). Dividing by
this factor reduces the condition to the K case. If V<K, multiplication
by 2^(K-V) puts the pair in Gamma_K; primitive normalization undoes
that multiplication. Rational coefficient pairs are first cleared
with their full common denominator. Thus Gamma_K, together with full
primitive division, represents every binary price in this construction.

For nonzero (a,b) in Gamma_K put g=gcd(a,b), A=a/g, B=b/g. The valid
primitive price is

    V=K-v2(g), M=max(|A|,|B|).

Whenever A u_0+B!=0,

    2^V <= |A u_0+B| <= M(u_0+1).

Relative to the unprimitive gain K-log2(max(|a|,|b|)), the improvement
is exactly log2(g)-v2(g). Thus its dyadic part is fully charged and
its odd part is refunded. No multiplier factor is silently stripped.

Both phases' E and R remain exact rational numbers. Their signs,
2-valuations, q-valuations, and outside numerator and denominator are
retained in the executable ledgers. The inequality above uses the same
primitive coefficient norm M on both sides; it does not bound the
outside parts of E or R. An upper price for an abc-style norm, or for
epsilon S+D, requires a separate theorem.

## Odd saturation of a finite image

There is also an elementary repair of an integer coefficient lattice.
If a full-rank Lambda in Z^d has determinant 2^e O, O odd, then

    Lambda+2^e Z^d

has determinant 2^e and is exactly the saturation obtained by allowing
odd denominators in lattice lifts. For proof, use the finite abelian group
Z^d/Lambda of order 2^e O. Multiplication by 2^e kills its 2-primary
part and is invertible on its odd-primary part. The image is precisely
the odd-primary subgroup; quotienting leaves order 2^e.
An element has a lift with an odd denominator precisely when its class
belongs to that subgroup. Odd denominators preserve binary valuations.

This fact removes odd image-index losses. It gives no bound on their
sizes in a different norm and no H1-specific gain. The cubic isomorphism
then allows the full Gamma_K description without any remaining
coefficient-lattice rank assumption.

## Scope

The algebra works for q=3 with either sign and for q=5 whenever the
displayed rows and chart hold. It therefore cannot by itself discriminate
the positive 3x+1 H1 case. One fixed ordinary positive integer is used
only in the final real-size comparison. A family of finite realizers
or a 2-adic source cannot replace it. The remaining cofinal arithmetic
estimate is not a premise of this claim.
