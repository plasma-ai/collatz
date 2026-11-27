---
name: theory/g1_tower/L3737_relative_return_transport/_proof
title: Complete return energy and its paid normalizations
desc: Canonical time outer factors give the relative-weight correction, an exact rational Fourier certificate, and a full iterative balance with time-only periodic controls.
tags: []
sources: []
created: 2026-10-28T04:00:27Z
updated: 2026-10-28T04:00:27Z
---

# Complete return energy and its paid normalizations

All circle integrals use normalized Haar measure. Let
F_N(s,u)=sum_(t<N)s^t u^x_t for one fixed sequence of positive integers.
Set W_(N,d)=1+|F_N(s,u^d)|^2 and M_N=integral log W_(N,1).
Nothing in the construction assumes independence of the monomials.

## Outer factors and the exact normalization

Let A_(N,d) be the canonical time outer factor of W_(N,d), with
A_(N,d)(0,u)>0. A positive Laurent polynomial in s has such a polynomial
factor of degree at most N-1: pair its reciprocal conjugate roots, select
the zeros outside the closed disk, and fix the positive constant phase.
Equivalently the analytic Poisson integral of log W/2 gives this factor.
The strict lower bound W>=1 excludes circle zeros. It gives

    |A_(N,d)|^2=W_(N,d),
    2 log A_(N,d)(0,u)=integral_s log W_(N,d),
    integral_u log A_(N,d)(0,u)=M_N/2.

At every finite cut the factors and their inverses have bounded boundary
moduli, uniformly in u. Analytic roots are taken with positive time-zero
value. The constructions below remain time outer with the same boundedness
property and positive time-zero rows.

For any time-Hardy h with integral log|h(0,u)|>=0,

    E_(N,d)(h)=integral |h|^2 W_(N,d)
      >=integral_u |h(0,u) A_(N,d)(0,u)|^2>=exp(M_N).

The first inequality takes the constant coefficient of h A and the second
uses Jensen. Equality in this spatial-parameter class is attained by
exp(M_N/2)/A_(N,d), up to a spatial unimodular factor. This says nothing
about equality in the smaller bidisk-polynomial class.

## Relative transport through the full return

Fix 1<=N<M and odd a>=3. Put R_d=W_(M,d)/W_(N,d) and Z=integral R_2=integral R_a.
The old optimizer h_old=exp(M_N/2)/A_(N,2), retained at cut M, costs exp(M_N)Z.
Instead define

    h_new=h_old [(A_(M,a) A_(N,2))/(A_(M,2) A_(N,a))]^(1/2).

The factors have no disk zeros, so this is a legitimate analytic root.
The four time-zero logarithmic means cancel in pairs; hence
integral log h_new(0,u)=0. Direct multiplication, keeping the entire
boundary numerator, gives

    |h_new|^2 W_(M,2)=exp(M_N) sqrt(R_2 R_a),
    E_(M,2)(h_new)=exp(M_N)(Z-S),
    S=(1/2) integral (sqrt(R_2)-sqrt(R_a))^2>=0.             (1)

Jensen also gives integral sqrt(R_2 R_a)>=exp(M_M-M_N).
The relative denominators matter: (1) is not the absolute trial
integral sqrt(W_(M,2)W_(M,a)). Every row between N and M remains present.

## A strict certificate on the source 3

The shortcut orbit begins 3,5,8,4,2,1. Cut 5 includes the whole even
return after 3,5. Write beta=(3-sqrt(5))/2 and lambda=3-beta=1/beta.
At cut 2,

    A_(2,d)=sqrt(lambda)(1+beta s u^(2d)), M_2=log lambda.

The full ratios have

    Z=(14-6 beta)/5,
    lambda Z=(36-14 beta)/5>6.                            (2)

These calculations can be made without any quadrature. For |z|=1,

    1/(3+z+z^(-1))=(1/sqrt(5)) sum_(j in Z)(-beta)^|j| z^j.

The series is absolutely convergent. Multiply it by the literal finite
numerator W_(5,d). If its coefficient at (t,b) is w_d(t,b), the coefficient
of R_d at (k,l) is exactly

    (1/sqrt(5)) sum_(t,b : l-b=2d(k-t)) w_d(t,b)(-beta)^|k-t|.

Only finitely many numerator terms enter this sum. At (1,6) the
coefficients of R_2,R_3 are respectively (1+beta)/5 and (-6+9 beta)/5.
At (2,12) they are 0 and (9-21 beta)/5. Both constant coefficients are Z.
For q=Re(s u^6), it follows that

    integral q(R_2-R_3)=(7-8 beta)/5,
    integral q^2(R_2+R_3)=(37-33 beta)/10.                 (3)

For positive r,v and a real trigonometric polynomial psi,

    (1/2) integral (sqrt(r)-sqrt(v))^2
      >=(1/4) integral (r-v)^2/(r+v)
      >=(1/4)[2 integral psi(r-v)-integral psi^2(r+v)].     (4)

The first inequality uses (sqrt(r)+sqrt(v))^2<=2(r+v); the second
completes the square. With r=R_2,v=R_3,psi=q/3, (3)-(4) give

    S>=(47-63 beta)/360,
    E_(5,2)(h_new)<=(2514-961 beta)/360<1491/250<6.        (5)

The final strict rational comparison follows by isolating the smaller
root of beta^2-3beta+1 in the rational interval retained by the checker.
Already beta>3/8 proves the strict comparison with six. The larger
rational cosine trial in `evidence/assets/rational_trial.json` gives
the stronger upper bound 545671/100000. Its coefficients, exact Gram
contractions and strict interval comparison are replayed by the checker;
the linear solve used to discover them is not a premise.

## A current-metric update and time correction

Let h be any time outer correction with positive time-zero row,
bounded boundary modulus and inverse, and integral log h(0,u)=0.
Use it at cut N and spatial scale D. Define the complete forcing by

    Z=|h|^2 W_(M,D), e=E_(N,D)(h),
    V=F_M(s,u^D)-F_N(s,u^D),
    Delta=integral |h|^2(2 Re(V conjugate(F_N(s,u^D)))+|V|^2).

Thus integral Z=e+Delta, including the signed cross term. Put

    C_d=h(s,u^d) A_(M,dD), d=2,a,
    g=(C_2 C_a)^(1/2)/A_(M,2D).

The same calculation gives zero logarithmic normalization and

    E_(M,2D)(g)=e+Delta-S_new,
    S_new=(1/2)integral(sqrt(Z(s,u^2))-sqrt(Z(s,u^a)))^2.  (6)

No old saving has been moved into the new metric. The complete numerator
C_d, including its analytic tails, determines the saving in (6).

Set w(s)=integral_u sqrt(Z(s,u^2)Z(s,u^a)). It is positive and bounded
above and away from zero. Let B be its canonical one-variable outer
factor. Multiplying g by B(0)/B(s) preserves the time-zero coefficient
pointwise, and hence the logarithmic normalization. The new energy is

    e_plus=exp(integral_s log w),
    K=integral_s w-exp(integral_s log w)>=0,
    e_plus=e+Delta-S_new-K.                              (7)

This is the optimum over time-only multipliers k with k(0)=1:
the constant coefficient of kB bounds its norm below by B(0)^2.

## Periodic controls and an explicit restart

Let U_M(s)=integral_u W_(M,1). In literal source coefficients,

    U_M(s)=1+sum_(t,r<M : x_t=x_r)s^(t-r).

Its outer factor B_base gives h_base=B_base(0)/B_base(s), with complete
energy b_M=exp(integral_s log U_M) and time-zero value one. Choose the
less expensive of this candidate and (7), and set J=max(0,e_plus-b_M).
The exact iterative accounting is

    e_next=e+Delta-S_new-K-J.                            (8)

If the source has preperiod k and period p, the literal polynomial
1-s^p has multiplier norm squared two. In (1-s^p)F_M, at most p
initial and p terminal rows have a single monomial; at most k middle
rows have a difference of two monomials, of spatial norm squared at
most two. Every later interior row cancels. Thus its complete energy
is at most 2+2k+2p, including when M<p. The time-only optimum b_M
cannot be larger. For pure periods 1,2,3,7 this gives 4,6,8,16.

The controls are the positive signed fixed point 1, the ordinary
cycle 1,2, the signed cycle 5,7,10, and the quinary cycle through 13.
The proof retains a and the toll sign; it assumes neither control map
has a divergent orbit. For a distinct-state prefix U_M=M+1, so the
restart is merely h=1 with energy M+1.

Plain spatial updating alone preserves integral_u log|h(s,u)|^2 at
each boundary s. At the signed fixed point, W_M is independent of u,
so a retained h=1/(1+beta s) is unchanged by this update. Its full
energy grows as M/(1+beta)^2+O(1). The paid time correction in (7),
or the explicit restart, is therefore a necessary part of the stated
periodic repair. None of (6)-(8) bounds the cumulative H1 forcing.
