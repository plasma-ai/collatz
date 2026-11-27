---
name: theory/g2_divergence/L4329_common_exit_square_residual/_proof
title: Common exit squares with exact residual content — proof
desc: |
  An integer normal form, its valuation threshold, full residual content and priced nonvanishing lifts.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Common exit squares with exact residual content — proof

***

Fix one ordinary positive integer source z=x+1>=2 with branches
3z/2 on even values and (z+1)/2 on odd values. Prefix rows are
R_t=(a_t,E_t), with 2^t*z_t=a_t*z+E_t and a_t=3^O_t. At an
actual odd exit T after a nonempty one-run set

    f_T(Z)=a_T*Z+b_T, b_T=E_T-2^T,
    f_T(z)=2^u*q, u=T+v2(z_T-1), q odd.

[[theory/g2_divergence/L4324_moving_exit_square_content/_index|The exit lemma L4324]]
gives gcd(a_T,b_T)=1 and q positive and prime to 6. With d=v2(z),
also v2(b_T)=d. At the first exit T=d when z is even this follows
from E_T=0. At later exits the first zero branch has deposited 2^d;
subsequent deposits have larger valuation, while multiplication by
three preserves it. The same reasoning starts with a deposit of one
when z is odd. In every case u>d.

## Shared raw coefficients

Choose three exits T_0<T_1<T_2, with no bound on the gaps. Abbreviate

    a=a_0, b=b_0, u=u_0, v=2^u,
    C_i=a_i/a, D_i=(b_i-C_i*b)/v,
    C_0=1, D_0=0, f_i=C_i*f_0+v*D_i.               (1)

These are integers. Indeed f_(t+1)=f_t at an odd state, and
f_(t+1)=3*f_t+2^t at an even state. Between the first exit and
time u there are only zero branches; every later addition is divisible
by v. Every later exit requires a new one-run, so C_i is a positive
power of three divisible by three for i>0. Consecutive exits satisfy
T_next=u+h, h>=1, hence u_i strictly increases. Since

    C_i*q+D_i=2^(u_i-u)*q_i,

D_i is odd. As b_i is prime to three and C_i is divisible by three,
D_i is prime to three as well.

Define the unsheared affine square row

    S_i=(a_i^2*z+2*a_i*b_i,b_i^2), S_i(z)=f_i(z)^2.

For any common integer weights w_i let

    A=sum w_i*C_i^2, B=sum w_i*C_i*D_i, C=sum w_i*D_i^2.

Expansion before any content division gives

    sum w_i*S_i = A*S_0+(2avB,2bvB+v^2*C).          (2)

The same identity holds for any finite number of exits. Dividing
individual rows by their different odd contents before taking this
combination would change the construction.

Every S_i has a fully specified original-prefix realization. At its
exit T write y=z_T, n=a*z+b and j=a*z+2b. Set

    c_(T+1)=n^2/2^T-j*y, c_T=j-c_(T+1).             (3)

Both coefficients are integers. Their combination of R_T,R_(T+1)
has leading coefficient a*j and value n^2, so its constant coordinate
is b^2. Distinct exits are at least two times apart; these pairs have
disjoint supports. Therefore the displayed prefix coefficient cost is
exactly

    sum_i rho_i*|w_i|, rho_i=|c_(T_i)|+|c_(T_i+1)|. (4)

This is the cost of these specified realizations, not a minimum over
all prefix dictionaries or all scalars of a primitive direction.

## Exact cancellation and its scope

Put b=2^d*s, M=2^(u-d), with s odd. The last coordinate correction
in (2) is

    E=v*2^d*(2sB+MC).                               (5)

Since gcd(s,M/2)=1, E=0 is equivalent to

    B=(M/2)*tau, C=-s*tau, tau integer.              (6)

If tau=0 this leaves A*S_0. Otherwise it leaves
A*S_0+(avM*tau,0). If A=0 as well, the primitive row is a signed
copy of Z, whose Q is exactly 2^d. Large raw valuation in this
particular elimination is removed by full content. A further charged
zero-row completion may still change its direction.

For coefficient cost Ccost=sum |w_i|, any nonzero tau in (6) obeys

    Ccost >= max(M/(2 max|C_iD_i|), |s|/(max D_i^2)). (7)

For exits in a window of width W, C_i<=3^W and |D_i|<=3^W.
The latter follows by dominating the nonnegative deposit recurrence
by the all-even word: its unscaled deposit is
(3^W-2^W)*2^T, and v>=2^T. Hence this particular exact cancellation
requires

    Ccost*3^(2W) >= max(2^(u-d-1),|s|).             (8)

No such span requirement is asserted for arbitrary useful forms.
Growing windows and other mixtures are permitted.

Four squares can also have nonzero weights with A=B=C=0. The
result is then the identically zero polynomial, not a nonzero
source-kernel certificate. It must be excluded before taking a
valuation. The replay checks this guard explicitly.

## Complete integer normal form at three exits

Assume u-d>=2. Define

    J_i=2s*C_i*D_i+M*D_i^2 (i=1,2),
    2g0=gcd(J_1,J_2),
    Delta=D_1*D_2*(C_1*D_2-C_2*D_1).                (9)

Each J_i has valuation one, since C_i,D_i,s are odd and 4 divides M.
Modulo three, J_i equals M*D_i^2 and is nonzero. Thus g0 is positive
and prime to 6. Subtracting the cross products gives

    J_1*D_2^2-J_2*D_1^2=2s*Delta,
    J_1*C_2*D_2-J_2*C_1*D_1=-M*Delta.

Because gcd(2s,M)=2, these identities prove g0 divides Delta.

Choose Bezout integers w_1*,w_2* with
w_1*J_1+w_2*J_2=2g0, and put

    w_0*=-C_1^2*w_1*-C_2^2*w_2*,
    B*=sum_i w_i* C_i*D_i,
    v*=(-C_1^2*J_2/(2g0)+C_2^2*J_1/(2g0),
         J_2/(2g0),-J_1/(2g0)),
    tau=Delta/g0.                                   (10)

Every integer weight vector satisfying A=0 has a unique expression

    w=ell*w*+theta*v*, ell,theta in Z.               (11)

Indeed its residual w_1J_1+w_2J_2 is a unique multiple 2g0*ell;
the homogeneous two-coordinate solution is an integer multiple of
the primitive vector (J_2/(2g0),-J_1/(2g0)). The first coordinate is
then uniquely determined by A=0.

A direct substitution into B shows

    B(v*)=(M/2)*tau, C(v*)=-s*tau.

Using (2) and (5), the full raw row and its evaluation are therefore

    F_(ell,theta)
      =2v*(a*(B*ell+(M/2)*tau*theta),2^d*g0*ell),
    F_(ell,theta)(z)=v^2*(epsilon*ell+eta*theta),
    eta=a*(z/2^d)*tau, epsilon=F_(1,0)(z)/v^2.       (12)

The definition of epsilon is integral since every f_i(z)^2 is
divisible by v^2. It is odd: J_i/2 and g0 are odd, so w_1*+w_2*
is odd, and therefore w_0* is odd. The base square contributes
w_0*q^2 modulo two after division by v^2, and the later squares
contribute zero. Also B* is odd by the same parity computation.
Modulo three F_(1,0)(z)=2v*2^d*g0 is nonzero, so epsilon is prime
to three.

Let G=u_1-u. The exact identity

    C_1*D_2-C_2*D_1
      =C_1*2^(u_2-u)*q_2-C_2*2^(u_1-u)*q_1

gives valuation G: its second summand has strictly smaller valuation
than its first. In particular Delta is nonzero and

    v2(Delta)=v2(tau)=v2(eta)=G.                    (13)

This also proves that (10) supplies nontrivial exact cancellation
with A=E=0, rather than the identically zero polynomial.

## The valuation threshold

Let ell be nonzero with j=v2(ell)<G. In (12) the two evaluation terms
have unequal valuations, so

    v2(F_(ell,theta)(z))=2u+j

for every theta. In its leading coordinate after removal of 2v,
B*ell has valuation j, while (M/2)*tau*theta has valuation at least
G+1. The full content consequently has dyadic valuation u+1+j.
The primitive evaluation therefore has valuation exactly u-1,
independent of theta. This is a failure of the least-residual
precision attempt throughout the stated region, not just at a sampled
finite set of coefficients. At ell=1 the remaining odd content is
exactly gcd(B*+(M/2)*tau*theta,g0), since the other coordinate is
2^d*g0 and the leading factor a is a power of three.

To pass this threshold, set ell=2^G, tau_o=tau/2^G and eta_o=eta/2^G.
Both tau_o and eta_o are odd. Divide the raw row by its displayed
factor 2v*2^G to obtain

    R_theta=(a*B_theta,2^d*g0),
    B_theta=B*+(M/2)*tau_o*theta,
    R_theta(z)=2^(u-1)*(epsilon+eta_o*theta).         (14)

The parameter B_theta is odd. Since a is a power of three and g0
is prime to six, the FULL numerical content is exactly

    g_theta=gcd(B_theta,g0),
    H_theta=(a*|B_theta|+2^d*g0)/g_theta.             (15)

In particular the full a=3^O_(T_0) survives in the primitive leading
coefficient. No unaccounted three-primary content is available.

The value in (14) is congruent to 2^d*g0 modulo three and is never
zero, for every integer theta. Equivalently epsilon is a three-adic
unit and eta_o is divisible by three. This is arithmetic nonvanishing
at the source, with no real-convergence or growth-rate premise.

The formal factor accounting is separate. A=0 kills the quadratic
coefficient of sum_i w_i*f_i(Z)^2 BEFORE evaluation at z. Thus
(12) is an equality of affine polynomials, not only a linearization
using Z^2=zZ. After the displayed division, distinct theta give
different leading coefficients and the same nonzero constant in (14).
They have no common nonconstant factor in Q[Z]. Their numerical
content remains precisely (15).

For any requested extra precision L>=1, solve

    theta=-epsilon*eta_o^(-1) mod 2^L.              (16)

Let L_theta=v2(epsilon+eta_o*theta). Nonvanishing has already been
proved, so this valuation exists and is at least L. The exact ratio is

    Q(R_theta)=g_theta*2^(u-1+L_theta)
                  /(a*|B_theta|+2^d*g0).             (17)

The same theta determines the original weights 2^G*w*+theta*v*.
No independent choice of favorable precision and favorable height is
made. For fixed ell, (4) is a sum of positive multiples of absolute
values of affine functions of theta. It is convex and piecewise linear;
an integer minimum is attained at a floor or ceiling of one of the
three coefficient zeros. For theta=r+2^L*j the same argument applies
to j. This proves exact cost optimization within the displayed family,
including (16), without an unjustified coefficient cutoff.

## A complete ordinary-source instance

Source z=704 and exits (20,24,27) give

    C=(1,27,81), D=(0,19,89), g0=1,
    Delta=1461024, G=5, B*=-3324325347,
    epsilon=-96076316099909, eta=691815217525344,
    w*=(46458134091,-165702314,11330415),
    v*=(-334530355104,1193170045,-81586741).

A price-minimizing lift of (16) for L=1 has theta=5, with weights

    (-185991484608,663376177,-45360425).

It has primitive row (17902963080361053,64), precision 21,
Q=2097152/17902963080361117, and displayed prefix cost
141065506816295731624192. At requested L=32 the minimizing lift
achieves 38 extra bits, with ratio
288230376151711744/29648301954895151304373405. These are exact
first tests, not estimates for cofinal moving banks.

The replay checks nonconsecutive banks and exits associated with actual
global pd anchors, in addition to consecutive triples. All finite positive
ternary fixtures used for those anchors eventually reach 2,3; the
infinite cycle tail is included when certifying their global pd status.
They supply no divergent H2 instance. The signed cycle retains its
vanishing kernel, and the quinary controls retain the shifted lattice
and multiplier five. The normal-form calculation has corresponding
controls there, so it is not itself a ternary-specific forcing input.
