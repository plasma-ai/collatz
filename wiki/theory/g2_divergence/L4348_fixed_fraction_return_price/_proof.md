---
name: theory/g2_divergence/L4348_fixed_fraction_return_price/_proof
title: Proof of the moving short-return price law
desc: |
  All-direction and all-scalar lower bound with an explicit original-prefix upper lift.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof of the moving short-return price law

***

**Verification record.** Complete author argument, tier 0; no independent
review or Lean verification is asserted.

Use E(y)=3y/2 at even y and C(y)=(y+1)/2 at odd y. The fixed source
z>=2 has P_t=(a_t,E_t), with a_t z+E_t=2^t z_t. On a support of
length S, the original coefficient row is 2^(S-j)v_j at position T+j,
its price is B=sum_j 2^(S-j)|v_j|, and its initial evaluation vanishes.
The first output F=sum_j 2^(S-j)v_j P_(T+j+1) has F(z)=2^L w,
L=T+S+1. Genuineness is v_S odd, so its leading coefficient and full
content g are odd. Require w!=0. Its primitive quality is
Q=2^(L+v2(w))*g/norm1(F).

[[theory/g2_divergence/L4345_single_c_paid_first_shift_image/_index|L4345]] gives, for m=3a_T and the image target
(A,w)=(mk,E),

    image = m Z times c Z,
    c=gcd(2u_C-1,3^(r+1)-2^(r+1)),
    u_C=3^e*y/2^e,
    mu=(2u_C-1)/(2^(r+3)*3^(e-1)),
    B_min(k,E) comparable_(e,r) y+|k|+|E-mu*k|.

Here k is odd for genuine rows and E!=0. The lower comparison covers
every original preimage; the upper comparison is an explicit integer lift.
For fixed e,r the odd conductor c is bounded, and mu/y has positive lower
and finite upper bounds. A pd anchor means 3d_(T+j)-2j<=3d_T for all
j>=0, with d_t=v2(z_t). At T+e+1 this implies 3r<=5e+2.

The elementary integer consumer is Q<=z/d, where d is the positive odd
part of the primitive evaluated value. Indeed for a primitive row f,
2^N d=|f(z)|<=z*norm1(f), since z>=2. This is used only to restrict
rows close to the finite ceiling; it is not a supplier theorem.

## Statement and notation

Fix the ordinary positive source z, 0<epsilon<=1/4, and a short-C return
E^e C E^r C as in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/all_scalar_prices|the complete scalar arithmetic]]. Let M_epsilon(T) be the least ORIGINAL
weighted price of a genuine first failure satisfying

    Q >= (1-epsilon)*z.

The minimum is over all primitive directions, all their admissible odd
scalars, and all original preimages. Write y=z_T, C_T=E_T/a_T,
m=3a_T, L=T+S+1, gamma=mz/2^L, and retain L4345's positive slope mu.
Then

    M_epsilon(T) comparable_(e,r,z,epsilon) y*(1+1/gamma)
                       comparable_(e,r,z,epsilon) y+1+C_T.       (P1)

At bounded-depth pd anchors the constants depend only on V,z,epsilon:
e<=V and 3r<=5e+2 bound e,r and their odd conductor c.

This is a moving-prefix, all-preimage price law for a FIXED fraction of the
consumer ceiling. It is not uniform as epsilon tends to zero, and does not
restore the false epsilon-asymptotic law refuted by [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/calibrations|the fixed-source phase family]]. The original
deposit C_T cannot be discarded. No assumption C_infinity<infinity or DIV
is used in (P1).

## Lower bound over every scalar

Orient a qualifying primitive row so its evaluation is positive. The
integer consumer Q<=z/d, with d positive odd, and Q>=3z/4 force d=1.
Consequently its primitive form is

    f=(u,2^L n-z u),  n=2^p, p>=0, u odd.

Put q=(1-epsilon)z>=3/2. If u<=0, Q<=1, which is impossible. Furthermore

    u >= (1-1/q)*2^L*n/z >= 2^L*n/(3z),
    u/m >= n/(3gamma),       n <= 3gamma*u/m.                  (P2)

For ANY genuine scalar s>0, its target is (k,E)=(s*u/m,s*n). L4345's
tilted size is

    H_y(k,E)=y+s*(u/m+|n-mu*u/m|).

This is valid whether or not s is the least admissible scalar. Let
kappa=mu/y. Its upper and positive lower bounds depend only on e,r.
If mu>=6gamma, (P2) gives

    H_y >= y+mu*u/(2m) >= y+mu/(6gamma).

If mu<6gamma, the baseline H_y>=y suffices, since y>=2 and
y/gamma<6/kappa. In both cases the convenient explicit bound is

    H_y >= kappa/(kappa+6) * y*(1+1/gamma).                 (P3)

L4345's lower comparison applies to EVERY original preimage of the target,
proving the required lower bound on M_epsilon. No least-scalar minimization
shortcut, census of directions, or image index substituted for content
occurs here.

## A paid upper lift

Put R=2(z+1)/epsilon. Choose the least p>=0 with a=2^p/gamma>=R, and
let v be a nearest positive odd integer to a. Thus |v-a|<=1 and

    a <= max(1/gamma,2R),
    Q(mv,2^(L+p)-z*m*v)
      = z*a/(v+z*|a-v|)
      >= z/(1+(z+1)/a) >= (1-epsilon)z.                  (P4)

The direction is primitive because mv is odd and its evaluated value is
a power of two. Use the ACTUAL image target

    k=c*v, E=c*2^p,
    F=c*(m*v,2^(L+p)-z*m*v).

Its entire content is c, and L4345 supplies a genuine integer preimage.
The tilted size obeys

    H_y <= y+c*((1+mu)*v+2^p)
         <= [1+c*(2R+1)*(1/y+kappa+gamma/y)]
                                      *y*(1+1/gamma).  (P5)

Here gamma/y<=3/2^(S+1) and kappa is bounded in terms of e,r. Apply the
explicit L4345 upper lift to prove the other half of (P1). The last equality
needed for its interpretation is exact:

    y*(1+1/gamma)
       = y + (2^(S+1)/3)*(1+C_T/z).                    (P6)

**Scope.** The lower side ranges over every
scalar and direction; the upper side is an explicit paid lift, not a claim
that this particular lift minimizes the integer price. For one fixed z=2
on its cycle, y stays 2 while C_T grows. This gives an immediate ordinary
same-source calibration for why price cannot be replaced by y alone.


## Controls and limitation

One positive integer supplies every prefix used in both bounds. A convergent
orbit, including z=2, satisfies the theorem. The signed chart has a negative
deposit and a vanishing fixed-point row at z=0, so the positive slope and
nonzero consumer hypotheses cannot be dropped. The quinary chart changes
the leading multiplier, native lattice and price constants. This local
comparison requires no DIV assumption and therefore supplies no exclusion
of divergent control orbits. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/evidence/_index|The evidence]] checks
both coordinates, full content and original prices, including arbitrary
preimages independent of the upper constructor.
