---
name: theory/g2_divergence/L10257_synchronized_binary_paid_sections/_proof
title: Proof of L10257
desc: |
  Cofinal synchronized paid sections on the binary instance with all hypotheses and limitations.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L10257

***

**Verification.** Complete author argument. The executable checks test the
finite witnesses and algebraic interfaces; they confer no independent standing.


## Actual macro data

Literal seven-step calculation gives ordinary deposits c=287 for 1101110
and c=251 for 1110110; both have five odd steps. Their ordinary source
residues modulo 128 are respectively 91 and 39. Thus every macro-boundary
state on the hypothesized infinite source is 3 modulo 4. The relation
128X_(i+1)=243X_i+c_i proves D_i>0 and 4|D_i. In shifted coordinates
z=n+1 the deposits are 172 and 136; they must not be interchanged with
the ordinary deposits in this argument.

## The matched literal rows

At original cut 7i, the donor cycle beginning at 1 is at 2 at time
2r-1 and has r odd steps. At original cut 7(i+1), it is at 2 at time
2r+9 and has r+5 odd steps. Both remaining conductors are q=5i-r.
The two offsets are positive and no greater than their original cuts
provided 1<=r<=floor((7i-3)/2). If 2*3^q>X_(i+1), both centers are
positive. Their odd unit numerators are

    p_i=2*3^q-X_i, p_j=2*3^q-X_(i+1), k_i=k_j=0.

The states are prime to 3 for i>=1, since a completed macro ends at 1
modulo 3. Thus these are reduced top-conductor states, requiring no
clearing step. The original affine forms F_i=(243^i,B_i) obey
F_(i+1)=243F_i+128^i c_i(0,1). Expanding

    (128^(i+1) p_j F_i-128^i p_i F_(i+1))/3^q

gives -128^i(A,B), where

    A=230*243^i+c_i*3^r,
    E=2^(7(i+1)+1)D_i,
    B=E-nA.

In particular A>0 is odd and E>0. Since gcd(A,B)=gcd(A,E), and the
power of 2 in E is coprime to A, the entire content of (A,B) is
g=gcd(A,D_i), an odd integer. Translation to the shifted original
preserves this gcd. Division yields the stated primitive pair and precision.
Both original coefficients remain in the exact quality denominator.

## Cofinal availability on the same source

Iteration of the macro recurrence gives

    X_(i+1) <= (243/128)^(i+1)(n+287/115).

For fixed r, the ratio to 3^(5i-r) is at most

    3^r*(243/128)*(n+287/115)/128^i,

which tends to zero. The offset and positive-conductor conditions also hold
eventually. Thus the construction is available at every sufficiently late
macro pair of this same hypothetical ordinary source. The argument has not
selected a different finite realizer at each cut.

## Actual first failure and its full payment

At the right boundary, the next literal block begins with two or three
consecutive odd shortcut steps, followed by one even step and then an odd
step. In shifted notation its first-return parameters are e=2 or 3 and
K=1. The actual floor is T+e, T=7(i+1). Because 4|D_i,
nu=T+1+v2(D_i)>=T+3. The primitive leading coefficient is odd, so
[[theory/g2_divergence/L4915_unweighted_actual_first_return_images/_proof|L4915's explicit original-prefix lift]]
applies at this actual anchor, with an odd initial root and a nonzero first
failure. Here is its specialization, including the scalar and coefficient row.

Write 2^T y=a z+E_T, z=n+1, y=2^e b with b odd, and
w=1+(3^e b-1)/2. For the primitive original pair (u,v), put

    m=3a, D=2^(T+e), t=(u z+v)/D,
    lambda0=m/gcd(m,u), M=4w-3,
    lambda=lambda0*M/gcd(M,lambda0*t),
    U=lambda*u/m, R=-lambda*t/M,
    S=U+2*3^(e-1)R.

All quantities shown as integers are integers; lambda, U and S are odd.
Set c_e=R, c_(e+1)=-bS, and choose c_0,...,c_(e-1) so that

    sum_(j<e) 3^j c_j=S(1+3^e b)-3^e R.

Truncated balanced ternary gives an explicit such row with price

    b|S|+|R|+m_e(S(1+3^e b)-3^e R),

where m_e is the exact minimum representation cost using 1,3,...,3^(e-1).
Its first output is lambda(u,v), and the complete output content is
lambda because (u,v) is primitive. The original prefix, full scalar,
coefficient price and both original coordinates have therefore been paid.
This does not bound that price uniformly as i or the chosen direction varies.

## Scope

The result proves conditional occurrence, ordinary nonvanishing and genuine
right-anchor eligibility for this explicit family. It does not bound its
quality from below or cover arbitrary bounded-depth return words. The
negative rational constant-block control has D_i=0 and is excluded by the
positive ordinary hypothesis. The ternary macro constants are specific to
3x+1 and supply no quinary exclusion.
