---
name: theory/g0_cycles/L2603_mixed_residual_dependence/_proof
desc: The full shared incidence turns noncentral dependence into denominator divisibility; the exceptional slope is equality of actual rank lifts.
tags: []
sources: []
created: 2026-10-27T21:10:00Z
updated: 2026-10-27T21:10:00Z
---

# theory/g0_cycles/L2603_mixed_residual_dependence/_proof

***

Use the notation and hypotheses of the [statement](_index.md). The matrix A
is invertible: a vector in its kernel obeys 2^E*v_0=m^K*v_0, where
E=sum e_i; these two coefficients differ because m is odd. The rank-prefix
matrix P is unimodular, hence B=AP is invertible.

The common reduced denominator of a is exactly q. Indeed y=h0+2Pa,
and conversely 2a=P^(-1)(y-h0); q is odd and P and its inverse are integral.
Subtracting rho_d(a) and dividing by d preserves that denominator, since
gcd(q,d)=1 and the numerator of each reduced coordinate difference is
divisible by d. Thus b also has common reduced denominator q.

For every admissible s, h_(2s)=h0+2P*rho_s(a) is the minimal increasing
odd integer profile with the source's residues modulo 2s and first value
at least L. Its first value is L+2*rho_s(a_0), and its successive gaps
are 2+2*rho_s(a_j). These lie in the respective minimal residue ranges.
The source rows and congruence y=h_(2s) modulo 2s imply

    B*(a-rho_s(a))/s = (c*1-A*h_(2s))/(2s),

an integer vector. In particular Bb, Bb2 and Bb3 are integral. The mixed
radix identity rho_(6d)(a)=rho_d(a)+d*rho_6(b) shows that the assumed
floor inequality is b>=rho_6(b). Both b2 and b3 are therefore nonnegative.

If one quotient is zero, b equals its integer residue vector. Then
a=rho_d(a)+db is integral, and q=1. Otherwise invertibility of B makes
dependence of the full residuals equivalent to b2=lambda*b3. Nonnegativity
and nonvanishing force lambda>0.

Put u=rho_2(b), v=rho_3(b). The dependence equation is

    (3-2lambda)b = 3u-2lambda*v.                         (1)

## The noncentral branch

For lambda!=3/2 put beta=2lambda/(2lambda-3), t=v-u. Equation (1) gives

    b=u+beta*t.                                         (2)

The six coordinate residue possibilities are

| rho_6(b) | u | v | t | b |
| --- | ---: | ---: | ---: | --- |
| 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 1 |
| 2 | 0 | 2 | 2 | 2 beta |
| 3 | 1 | 0 | -1 | 1-beta |
| 4 | 0 | 1 | 1 | beta |
| 5 | 1 | 2 | 1 | 1+beta |

If lambda>3/2, then beta>1. The t=-1 case would make b<0, so
t has entries in {0,1,2}. If lambda<3/2, then beta<0. Each case with
t>0 violates b>=rho_6(b), so t has entries in {-1,0}. The vector t
cannot be zero, since that would give b=u=v and b2=b3=0. In the negative
case some t=-1 therefore occurs; its floor 1-beta>=3 gives beta<=-2.

Write beta=p/Q in lowest terms with Q>0. Equation (2) and the exact
denominator q of b imply q divides Q. Also Bb and Bu are integral, so
(p/Q)Bt is integral. Coprimality of p and Q implies that Q divides each
coordinate of Bt. Hence q divides each coordinate as well.

Since t has one sign, every coordinate of Pt has that sign and absolute
value at most S=sum|t_j|. For each row,

    |(Bt)_i| = |2^e_i*(Pt)_(i+1)-m*(Pt)_i|
             <= max(2^e_i,m)*S.

The bound uses that the two terms have the same sign; it is not their
triangle-inequality sum. Invertibility of B and t!=0 ensure Bt!=0.
The nonzero coordinate divisible by q now gives

    q <= max_i|(Bt)_i| <= max(m,2^max(e_i))*S
      <= 2K*max(m,2^max(e_i)).

For a positive multiplier-three unit source, some exponent is at least
two: if all exponents were one then closure gives y_i=-1. Thus the last
bound specializes to q<=2^(max(e_i)+1)*K. It imposes no contradictory
restriction at q=1.

## The central branch

For lambda=3/2, equation (1) is exactly u=v. Conversely u=v makes
b2=(3/2)b3. Retain the hypothesis that both vectors are nonzero, so
this is a well-defined proportionality ratio.

The radix formulas give

    h_(4d)=h_(2d)+2d*P*u,
    h_(6d)=h_(2d)+2d*P*v.

Thus u=v if and only if these two profiles coincide. Their common
profile is congruent to y modulo 12d. Its first coordinate is at most
L+4d-2, and each adjacent gap is at most 4d, as seen from h_(4d).
These already lie in the minimal ranges for modulus 12d, so the common
profile equals h_(12d). The reverse implication follows by subtracting
the two displayed lift formulas and using invertibility of P.

## Scope and controls

The proof consumes the actual increasing order and the same coordinate
in both adjacent affine rows. Its divisibility conclusion uses integer
forcing, not merely unrelated integral edge moments. Ordinary integrality
enters the zero-vector implication q=1; no later exclusion of that case
is supplied.

The 3x-1 and 5x+1 controls satisfy the classification whenever its
coprimality and floor hypotheses hold. The offset-five and offset-59
controls also satisfy it. These are allowed because neither exact forcing
one nor the multiplier-three positive-unit minimum argument is a premise
here. The trivial source has zero quotient vectors. The written proof
does not infer a whole-target theorem from its finite tests.
