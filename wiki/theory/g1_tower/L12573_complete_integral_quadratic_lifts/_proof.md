---
name: theory/g1_tower/L12573_complete_integral_quadratic_lifts/_proof
title: Complete integral quadratic head and cap lifts — argument
desc: |
  Full affine integer lift equations, exact original prices and source-image recurrence, with rank and saturation controls.
tags: []
sources: []
created: 2026-10-30T03:48:27Z
updated: 2026-10-30T03:48:27Z
---

# Complete integral quadratic head and cap lifts — argument

***

This proves [[theory/g1_tower/L12573_complete_integral_quadratic_lifts/_index|L12573]] at author standing. All displayed finite prices concern the complete coefficient arrays and the original source.

Put rho=2/3, d=m-1 and N=2m-2. For an integer series F=sum c_k z^k, write s_k=[z^k]F^2. The native lattice Lambda_m consists of integral A=P0+P1 X+P2 X^2 with deg P0<=m-1, deg P1,P2<=m-2 and A(z,F)=O(z^N). Its full weighted norm is sum_(j,a)|P_j[a]|rho^a. For an integer C put I_m(A)=3^(m-1)A(rho,-C). A form is selected when this value is nonzero; an absent selected minimum is infinity.

## Head lifts

Write K_m={B in Lambda_m:[z^N]B(z,F)=0}. The selected minima mu_m and
mu_m^+ range over all source-nonzero forms in Lambda_m and K_m,
respectively; either is infinity when its class is absent. Image gcds are
taken over the entire integer lattices, with gcd zero for the zero image.

For any polynomial A=P0+P1 X+P2 X^2 and any literal deposit delta=c z^B,

    A(z,F+delta)-A(z,F)
      =delta(P1+2P2 F)+delta^2 P2,
    r'_ell(A)=r_ell(A)+c[z^(ell-B)](P1+2P2 F)
                         +c^2 P2[ell-2B].                    (A1)

For an entire block D of deposits, replace delta by D and retain D^2,
including cross terms between the new deposits. This is an identity in the
full coefficient arrays; coefficients with negative indices are zero.
At the m -> m+1 border the new rows are N and N+1. A deposit at B=N
contributes c(P1(0)+2c0P2(0)) to row N, and
c(P1[1]+2c0P2[1]+2c1P2[0]) to row N+1. A deposit at N+1 contributes its
head derivative to the latter row. The quadratic self-term occurs at 2B.

A zero interval of F is not a zero interval of F^2. For example F=1+z^2
has no coefficient at 3 or 4, while [z^4]F^2=1. All such old-old products
remain in the contact matrices below.

Here is the full lift, including its integral solvability and exact price.
Given h=(u,v), put

    A_h=u(X-c0)+v(X^2-c0^2),
    A=A_h+z B,

where B has the OLD caps deg B0<=m-1, deg B1,B2<=m-2. Let f_k=c_k and
s_k=[z^k]F^2. Then A belongs to Lambda_(m+1) exactly when B is integral
with these caps and

    [z^k]B(z,F)=-u c_(k+1)-v s_(k+1),   0<=k<=N.       (A2)

Call this entire affine integer fiber Gamma_m(h). In particular

    H_(m+1)={h: Gamma_m(h) is nonempty},
    Gamma_m(0)=K_m.                                  (A3)

The nonempty fibers are translates of the entire K_m, not of a chosen cheap
pool. Solvability is membership of the right-hand side of (A2) in the
integer image of the full old-cap contact matrix. Smith/Hermite reduction
therefore retains every divisibility and saturation requirement.

The norm and the unchanged-source integer are EXACTLY

    ||A||_w = |c0 u+c0^2 v|+|u|+|v|+rho||B||_w,       (A4)
    I_(m+1)(A)=3^m(C+c0)(-u+(C-c0)v)+2 I_m(B).         (A5)

The constant coefficients and positive-degree coefficients are disjoint,
which proves (A4) without a triangle loss. Equation (A5) is an ordinary
integer equality. A nonzero head does not force its right side to be nonzero.
Every coefficient of F, not just the next deposit, enters (A2) through c,s.

Thus the new-head selected price is explicitly

    nu_(m+1)=min { tau(h)+rho||B||_w:
                    0!=h in H_(m+1), B in Gamma_m(h),
                    the integer (A5) is nonzero },              (A6)
    tau(h)=|c0u+c0^2v|+|u|+|v|,

with infinity if this set is empty. This is the full finite optimization
problem to which an H1 bound must apply; no unit-head assumption is inserted.

Every form has either zero or nonzero head. In the first case A=zB with
B in K_m and norm rho||B||; in the second case (A6) is its full price.
Consequently mu_(m+1)=min(rho mu_m^+,nu_(m+1)), with infinity retained.

For a complete integral basis R_i of Lambda_(m+1), take a unimodular HNF
of its two-column head matrix. Its nonzero rows supply a basis of H and
actual lifts L_i. Its zero rows are a complete basis of zK_m: a combination
of the independent nonzero head rows cannot have head zero. Consequently,

    g_(m+1)=gcd(2 g_m^+, I_(m+1)(L_1),...,I_(m+1)(L_s)),  s=rank H. (A7)

This also handles ranks one or zero. For example the actual x0=7 prefix
F=z^3+O(z^4) at order 3 has a rank-one head image, not rank two.

**Saturation correction.** If d=(d_1,...,d_r)!=0 is a jet on a free rank-r
integer basis, and d_p!=0, the raw vectors d_p e_i-d_i e_p, i!=p,
have index

    gcd(d_1,...,d_r) |d_p|^(r-2)                    (A8)

in the full integer kernel of d. Their maximal minors are, up to signs,
d_p^(r-2)d_j. The gcd of those minors is the index in their primitive
saturation. If each raw vector is divided by its own complete content
gcd(d_p,d_i), divide (A8) by the product of those contents. Further joint
saturation can still be necessary. The formula |d_p|/gcd(d) is false;
d=(2,4,6), p=1 has index 4, not 1. Full HNF kernel computations do not use that formula.

## Image and rank controls

In this section assume C>=1 and F(rho)=-C in Q_2. Put
r_k(A)=[z^k]A(z,F), g_m=gcd I_m(Lambda_m), and let g_m^+ be the
corresponding image gcd on K_m. Write alpha=log2(3), beta=alpha-1.
The head and cap identities themselves need no source-evaluation hypothesis.

For A in Lambda_m,

    I_m(A)=2^N 3^(d-N) J(A),
    J(A)=sum_(j>=0) r_(N+j)(A) rho^j in Z_2,
    I_m(A)/2^N = r_N(A) mod 2.                      (B1)

Captured forms have even first residual, and an escaping form in K_m has
valuation at least N+1. If g_m has valuation exactly N, the extra-contact
image gains at least one valuation. When v2(g_m)>N, (B1) alone gives no
one-bit increment relative to g_m. Higher layers require the entire jet sum,
not just the parity of one coefficient.

If g_m>0, then

    mu_m >= L_m := g_m/(3^d C^2).                   (B2)

If all required minima are finite from m0 through M, write
a_m=log2(mu_m^+/mu_m), g_M=2^(2M-2+e_M)o_M with o_M odd. The recurrence
and (B2) give

    sum_(m0<=m<M) a_m
       >= M-m0+e_M+log2(o_M)-O_(C,m0)(1).            (B3)

This is the fixed-source consumer. Deriving the opposite estimate from H1
would prove the intended contradiction. Calling it impossible merely because
(B3) holds would reject the whole proof-by-contradiction setup.
Infinity cannot be canceled in a ratio or a telescope. A paid construction
using fresh heads need not follow a finite extra-contact path at every order.

The statement that extra-contact cost *equals* its image-valuation step is
not proved. In particular, U_m and U_m^+ from LLL are separate UPPER bounds;
U_m^+/U_m is neither an upper nor a lower bound on mu_m^+/mu_m.
With both image ideals and both constructed bounds one may instead assert

    max(0, log2(L_m^+/U_m)) <= a_m <= log2(U_m^+/L_m).  (B4)

At C28,m56 the four logarithmic prices, rounded for orientation, are

    L_m       44.2123526162       U_m       44.6769787722
    L_m^+     45.2123526162       U_m^+     45.6611059496.

The exact ratios in (B4) certify 0.53<a_56<1.45. Equivalently, the lower
ratio to the power 100 exceeds 2^53 and the upper ratio to the power 20 is
less than 2^29; both checks use exact rational arithmetic.
The displayed ratio of upper prices is approximately 0.9841271774 bits; it is not a
certified acquisition cost. These exact rational inputs and intervals are
checked in [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]].

**Global monotonicity of excess is false.** For any large m choose
r=2m+2, x0=2^r-1, C=2^r. Its first r odd ordinals have no even deposits.
At orders k=m,m+1 the source is F=O(z^r), so Lambda_k has P0=0 and
arbitrary P1,P2 of degree <=k-2. Thus

    rank Lambda_k=2k-2,   g_k=3*2^r,
    e_m=4,  e_(m+1)=2.                              (B5)

These are actual positive starts, at arbitrarily large finite orders.
They disprove the unrestricted monotonicity assertion. An eventual statement
under actual H1 is still unknown, not refuted by this family, and unnecessary
for the chosen supplier.

**Universal pure-two gcd and full congruence image are false.**
The same family has odd gcd factor 3 at arbitrarily large orders, and its
point image has rank only two (P0=0), not the asserted full congruence lattice
in three coordinates. Generic-rank or eventual-H1 variants would need their
own hypotheses and proofs. Neither variant is needed for (A2)-(A7).
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] includes small controls; (B5) is an all-m family. [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] checks it at m=7,20,40.

**Captured factor price.** For a captured polynomial A set

    U=P0-C P1+C^2 P2=(2-3z)R,
    S=P1-2C P2, Q=P2,
    A=(2-3z)R+(X+C)S+(X+C)^2 Q.                     (B6)

Gauss division gives R integral, deg R<=m-2. The source identity makes
3^k C+sum_(j<=k) c_j 2^j 3^(k-j) divisible by 2^(k+1); its quotient is
the coefficient of z^k in G=(F+C)/(2-3z). Thus G is in `Z[[z]]`, and contact is exactly

    R+S G+(2-3z)Q G^2=O(z^N).                       (B7)

The division in (B6) has a polynomial, not exponential, weighted cost:

    ||R||_w <= (m-1)||U||_w/4 <= (m-1)C^2||A||_w/4. (B8)

Indeed, if y_a=R_a rho^a, then U_a rho^a=2(y_a-y_(a-1)), with zero
boundary values before and after R. Total variation is at least
2 max |y_a|; summing at most m-1 y_a proves (B8).
The reverse map (B6) has norm at most
4||R||+(1+C)||S||+(1+C)^2||Q||. Six retained C28 captured forms pass the
exact division and bound in [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]].
This is an operation on a source-zero polynomial, not a derivative-value
estimate. It creates no new selected value or contact. It does not evade
the frozen-prefix derivative payment control.

## Complete cap exchange

Old caps are (d0,d1,d2); new caps are
(d0-1,d1,d2+1); common caps are (d0-1,d1,d2). Write either candidate as
B+t z^a X^j with B at the common caps, where the old slot is (j,a)=(0,d0)
and the new one is (2,d2+1). Exactly all the contact equations are

    [z^ell]B(z,F)=-t [z^(ell-a)]F^j,  0<=ell<N,     (E2)
    ||B+t z^a X^j||_w=||B||_w+|t|rho^a,
    value=B(rho,-C)+t rho^a(-C)^j.                   (E3)

Allowed t form the integer ideal obtained from the full contact cokernel;
they need not contain 1. Each nonempty fiber is a translate of the common
contact lattice. The selected minimum is taken over **every** t and every
nonzero value in (E3), including the common lattice t=0. When clearing the
value, use 3^max(caps) separately at each side; the clearing exponent can
change in an exchange. Nothing licenses discarding the resulting odd content.
