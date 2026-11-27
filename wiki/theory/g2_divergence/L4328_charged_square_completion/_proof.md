---
name: theory/g2_divergence/L4328_charged_square_completion/_proof
title: Pure square completion and its charged prefix cost — proof
desc: |
  Exact completion progressions, the charged shear correction and a prefix-dictionary cost counterexample.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Pure square completion and its charged prefix cost — proof

***

All rows below are evaluated at the one fixed ordinary positive source
z=x+1>=2. Its branches are 3z/2 for even z and (z+1)/2 for odd z.
Write R_t=(a_t,E_t), where 2^t*z_t=a_t*z+E_t and a_t=3^O_t.
For a row F=(A,B) of nonzero value and full content g=gcd(A,B), put

    Q(F)=2^v2(F(z)/g) / ((|A|+|B|)/g).

A displayed prefix coefficient cost means the l1 norm of the integer
coefficients in the specified original-prefix dictionary. It is distinct
from primitive height and from an optimum over all possible dictionaries.

## Completion as an exact progression

At an odd exit T after a nonempty one-run, put

    a=a_T, b=E_T-2^T, n=az+b=2^u*q,
    u=T+k, k=v2(z_T-1), P=2^(2u), A0=a^2*z+2ab.

[[theory/g2_divergence/L4324_moving_exit_square_content/_index|L4324 establishes]]
gcd(a,b)=gcd(a,q)=1, q positive and coprime to 6, and n^2=P*q^2.
For kappa>0 consider

    J_m=(A0-kappa*m,b^2+kappa*m*z).

Since J_m(z)=n^2, both coordinates are divisible by q^2 exactly when

    kappa*m = A0 mod q^2.                            (1)

No inverse of z is used; z and q need not be coprime. With
h=gcd(kappa,q^2), (1) is soluble exactly when h divides A0.
If m_0 is one solution, all solutions are m_0+j*q^2/h. After division
by q^2, their rows are precisely

    (A,P-zA), A=A_* mod (kappa/h),                    (2)
    A_*=(A0-kappa*m_0)/q^2.

When h=1, the residue is q^(-2)*A0 modulo kappa. In particular,
kappa=6^d with d=v2(z) divides A0 and is coprime to q: every prefix
deposit is divisible by 2^d, and a is divisible by 3^d at an exit.
The same conclusion holds for kappa=a. In both cases (2) is kappa*Z.
This is a statement about output rows. A restricted return bank may
not contain the kernel row kappa*(1,-z); adding it requires a charged
representation rather than a new interpretation of (2).

For a progression A=r+kappa*j, the height

    H(A)=|A|+|P-zA|

strictly decreases until A=P/z and strictly increases afterwards,
because z>1. Its progression minimum is therefore among the two points
bracketing P/z. Nearest rounding need not choose the minimum: z=2,
kappa=3,P=4 gives H(3)=5 but H(0)=4. A nearest choice nevertheless
satisfies |A-P/z|<=kappa/2 and hence

    Q >= z / (1+kappa*z*(z+1)/(2P)).                 (3)

Here Q=P/H(A), even if (A,P-zA) still has dyadic content: removal of
that content divides numerator and denominator equally. Formula (3)
is a calibration at every seed, with no H2 hypothesis. When its lower
bound exceeds z/3, a pure row also beats any row with remaining odd
primitive evaluation factor at least 3, because such a row has
Q<=z/3. Without that condition pure completion need not improve Q.

## The charged shear

For a divided completed row (A,B), B=P-zA, equation (1) gives exactly

    kappa*m = -b^2/z + q^2*B/z.                      (4)

At a height minimum in kappa*Z, |B|<=kappa*z, so

    |m+b^2/(kappa*z)| <= q^2.                        (5)

This bounds a translated multiplier. A centered CRT representative
m_small has |m_small|<=q^2/2, but is generally a different choice.

For z=704,T=24 the complete exact data are

    a=1162261467, b=294741440, k=2,
    q=12197, q^2=148766809, kappa=46656,
    m_small=-61928567, m_opt=-2590964320.

The two q^2-divided rows are

    (6397157751552,570277888),
    (6397158544704,11898880).

Checking the two bracketing points proves the latter is the unique
height minimum. Its multiplier has absolute value greater than q^2.
The respective ratios are

    17592186044416/24991125115,
    70368744177664/99955788181.

Thus a small CRT representative and a height optimizer cannot be charged
the same multiplier bound.

There is also a conditional asymptotic distinction. Suppose this one
ordinary positive orbit diverges. The quantity C_T=z+E_T/a is
nondecreasing and has a limit L in (z,infinity]: every positive integer
history has a zero branch, which strictly increases E/a. At divergent
exits z_T tends to infinity. Consequently

    beta_T=b/n=1-z/(C_T*(1-1/z_T))
      -> beta=1-z/L in (0,1],                       (6)

where z/infinity=0. The fact that a divergent ordinary positive orbit
tends to infinity follows from finite-state repetition; it is not a
property assumed for formal tapes. Equations (4)--(5), with fixed
kappa=6^d, now imply

    delta_opt/n^2 -> -beta^2/z,
    |m_opt|/q^2 -> infinity.                        (7)

Indeed the error after division by n^2 is at most kappa/P, and the
main term of m_opt/q^2 is -P*beta_T^2/(kappa*z).

For centered representatives delta_small/n^2 tends to zero. The
constant coordinate divided by n^2 tends to beta^2. The leading
coordinate divided by n^2 is (1-beta_T^2)/z plus a vanishing error.
Both coordinates are eventually positive. For the leading coordinate,
this also covers beta=1: since E_T/a is a sum of nonnegative terms
bounded by sum_(j<T)2^j, C_T<=z+2^T, and
A0/q^2=P*(1-beta_T^2)/z tends to infinity, whereas
|delta_small|/q^2<=kappa/2. It follows that

    Q(J_m_small) -> z/(1+(z-1)*beta^2) < z.          (8)

No finite reciprocal-sum theorem is needed. These formulas distinguish
choices within a family; they do not bound every charged mixture or
refute a supplier on the hypothetical DIV+H2 class.

## Equal output modules have unequal charged preimages

Let z=2^d*w, w odd. Before the first zero branch the initial one-run
has length d, so

    R_0=(1,0), R_(d+1)=(3^d,2^d).

Every E_t is divisible by 2^d: the first nonzero deposit is 2^d,
and later additions have higher dyadic valuation. Thus

    span_Z{all R_t}={(A,B):2^d divides B}
                   =span_Z{R_0,R_(d+1)}.            (9)

The primitive kernel is explicitly

    (3^d*w+1)R_0-w R_(d+1)=(1,-z).                 (10)

For (A,B) in (9), its unique early-basis coefficients are

    c_(d+1)=B/2^d, c_0=A-3^d*B/2^d.                (11)

At z=704 the later prefix

    R_53=(450283905890997363,314752798008263616)

has cost one when it is itself a generator. In the two early prefixes
R_0,R_7 it has coefficients

    (-3134947183921880388,4918012468879119)

and cost 3139865196390759507. This difference survives optimization
over every nonzero output scalar. The primitive direction is

    (150094635296999121,104917599336087872).

Its constant coordinate is divisible by 64, so the least allowed
early scalar is one, whose unique coefficients are

    (-1044982394640626796,1639337489626373).

Their cost is 1046621732130253169; every other nonzero scalar
multiplies it by an integer of absolute value at least one. The later
dictionary attains the same primitive direction at cost one through
scalar three. Equality of output modules therefore gives no
cost-preserving conversion, including in the all-scalar model.

## Moving representations and bilinear comparison

At an actual odd exit y=z_T,

    (y+1)R_T-y R_(T+1)=a*(1,-z),                    (12)

with displayed cost 2y+1. For a pure value P=2^N with N>=T and
leading coordinate A=a*j, the row (a*j,P-z*a*j) has the integral
representation

    c_(T+1)=2^(N-T)-j*y,
    c_T=(y+1)*j-2^(N-T).                            (13)

This is an actual charged realization, not a conclusion about its
least price in a larger bank. Similarly, for two exit forms (a,b),(c,e)
with values 2^u*q and 2^v*r, the product row is

    (ac*z+ae+bc,be), value 2^(u+v)*q*r.

Clearing q*r with a kernel modulus coprime to q*r gives the analogous
progression modulo kappa and the exact correction

    delta=-be/z+q*r*(2^(u+v)-z*A)/z.                 (14)

The same charged-height issue remains in this tested bilinear repair.

Finally full odd clearing need not improve Q at fixed raw precision.
At z=77032, original prefixes 3 and 7 with weights (272,363) give
primitive row (10073,2904), Q=4194304/12977. The best pure completion
at the same raw precision has primitive row (27,17288),
Q=2097152/17315, which is smaller. Both outputs are reconstructed by
the retained replay; there is no claim about minimum all-scalar cost
of the completed direction.

## Controls and limits

The replay includes exits with gcd(z,q)>1, the full charged dictionary
counterexample, signed cycle 4,6,9,4 and quinary sources z=3x+1=1 mod 3.
The signed kernel Z-4 vanishes and is excluded before any valuation.
The multiplier-five controls have growth 5/2 and use (2*5)^d in place
of 6^d. The congruence mechanisms work there as well; they are not a
ternary-specific forcing estimate. The useful same-source height
selection on DIV+H2 histories remains open.
