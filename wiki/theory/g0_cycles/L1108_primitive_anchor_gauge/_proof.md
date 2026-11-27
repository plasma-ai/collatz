---
name: theory/g0_cycles/L1108_primitive_anchor_gauge/_proof
title: "Primitive anchor gauge: proof"
desc: "Extended floor coordinates give the same row scaling for both coefficients; global primitive normalization leaves only scales one and one half."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# Primitive anchor gauge: proof

***

Write v_i=2^d_i*y_i and a_i=2^d_i. L1090's actual odd-state recurrence
gives (U-3)v=a. Since M=2^u U^(-h) commutes with U, every power transform
obeys

    (U-3)(1-M^j)v = (1-M^j)a.

For negative as well as positive indices, the extended floors give

    (M^j v)_i = 2^(ju+C_(i-jh)-C_i) v_(i-jh).

Thus the two raw coefficient exponents acting on the original odd states are

    E_i=d_i,
    F_i=ju+C_(i-jh)-C_i+d_(i-jh).

Put e=min_i(E_i,F_i). Multiplication by 2^(-e) gives integer coefficients

    L_i=2^(E_i-e),       R_i=2^(F_i-e).

Their common gcd is one, since some exponent is zero. This is the unique
primitive normalization obtained by any common dyadic clearing followed by
division by the gcd of all entries. The two columns are distinct by the
hypothesis K not dividing jh. In particular

    x_i=L_i y_i-R_i y_(i-jh),       b_i=L_i-R_i

satisfy 2^c_i*x_(i+1)=3*x_i+b_i.

## Reanchoring

Let rho_p=Ap mod K, and fix odd index m. For i=p-m, write
delta_p=1 if rho_p<rho_m and zero otherwise. The floor carry identity is

    floor(A(p-m)/K)=C_p-C_m-delta_p.

At the new anchor q_i^(m)=q_p-q_m, so

    d_i^(m)=d_p-d_m+delta_p.

The left coefficient exponent consequently changes by
-d_m+delta_p. The right coefficient exponent changes by the same amount:

    ju+(C_(p-jh)-C_m-delta_(p-jh))
       -(C_p-C_m-delta_p)
       +(d_(p-jh)-d_m+delta_(p-jh))
      = F_p-d_m+delta_p.

If e_m is the new minimum coefficient exponent, then

    e_m=-d_m+min_p(E_p+delta_p,F_p+delta_p).

The last minimum is e or e+1, because every delta is zero or one and
an original minimum exists. The normalized coefficient ratio in row p is
therefore

    2^(-d_m+delta_p+e-e_m)=lambda_m*2^delta_p,
    lambda_m=2^(e-min_p(E_p+delta_p,F_p+delta_p)) in {1,1/2}.

This proves the coefficient identity and, by applying it to the same original
odd states and to the constant source, the identities for x and b. No
division by an output coordinate has been used. Lambda is one exactly when
some original minimum coefficient occurs in a row with rho_p>=rho_m;
otherwise it is one half.

Taking differences of the floor carry identity gives

    c_i^(m)=c_p+delta_p-delta_(p+1).

This proves the full claim. The residue rho_m takes exactly K/g values, and
all normalized expressions depend only on that threshold after intrinsic
cyclic relabeling. Hence there are at most K/g distinct anchored systems.

## Integer consumer and scope

Each normalized coefficient is an integer. Thus integer original odd states
give integer transformed states, at every anchor and every stated power.
Suppose two nonzero-difference entries have matching complete labels (c,b)
over r future transitions, with total exponent s. Subtraction gives

    2^s (x_(i+r)-x_(l+r))=3^r(x_i-x_l).

Integral states imply 2^s divides x_i-x_l. Similarly, a matching past
block of t transitions gives 3^t dividing x_i-x_l. Coprimality yields
the spacing bound abs(x_i-x_l)>=2^s*3^t. The sources must match for the
inhomogeneous terms to cancel. Zero differences are excluded from this bound;
matching full cyclic label sequences forces a zero difference, since
2^A-3^K is nonzero.

The same coefficient proof holds for any fixed odd offset and any odd
multiplier, replacing the recurrence source by the offset times b and the
factor 3 in the spacing divisor by that multiplier. The retained signed and
multiplier controls check this interface.

A dyadic gauge preserves the odd part of each coordinate denominator. It need
not preserve valuations of pair differences: different rows have different
scales, and lambda may divide by two. No arithmetic exclusion follows from
the gauge identity alone.
