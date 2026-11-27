---
name: theory/g0_cycles/unit_support/L10154_pell_quartic_denominators/_proof
desc: |
  Exact field, norm, quartic and denominator calculations with literal sign and multiplier controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L10154_pell_quartic_denominators/_proof

***

## Distinct fundamental fields and the precise small linear form: proved

Keep a surviving proportional junction

    u=g^s, v=g^r, n=u W_j(6u+1)^2=v V_J(2cv-1)^2,
    c=2^a, g>1, r,s odd, j,J proper full odd indices.

The two *fundamental* units are

    alpha = 6u+1 + sqrt((6u+1)^2-1),
    beta  = 2cv-1 + sqrt((2cv-1)^2-1).

Their real quadratic fields are distinct. If the fields coincided, each
would be the least integer-coefficient positive norm-one unit of that
field, so their real parts would be equal. This would give

    6g^s+1=2cg^r-1,  or  3g^s+1=cg^r,

contradicting g dividing both terms except 1. The claim uses the actual
fundamental reductions and the integer common base; distinct chosen
nonfundamental units need not have distinct fields.

Consequently log(alpha)/log(beta) is irrational. A rational ratio would
put equal positive powers in the intersection of the two quadratic fields,
which is Q. Their rational norm-one value would then be 1, contradicting
positivity and size. This rederives the needed independence, without a
linear-forms theorem.

The factor equality has the following exact form, valid also when r!=s:

    n=(alpha^j+alpha^(-j)-2)/12
     =(beta^J+beta^(-J)+2)/(4c).

Thus its logarithmic condition is

    L = j log(alpha)-J log(beta)-log(3/c)
      = 2[log(1+beta^(-J))-log(1-alpha^(-j))],
    0<L<4[alpha^(-j)+beta^(-J)].                    (P1)

The bound follows from log(1+x)<x and -log(1-x)<2x for 0<x<1/2.
The base powers cancel from the prefactors; they remain in alpha and beta.
Irrationality of the *ratio* of the two logarithms does not give the required
lower bound on this inhomogeneous expression. The missing input is a
separation strong enough for (P1), uniform over the unknown g,r,s,a, and
compatible with all the cyclic constraints. It remains **open**.

The field tests retain the least units explicitly:

| g,s,r,a | outgoing real part and squarefree radicand | incoming real part and squarefree radicand |
| --- | --- | --- |
| 11,1,1,1 | 67,1122 | 43,462 |
| 17,1,1,1 | 103,663 | 67,1122 |
| 7,3,1,4 | 2059,21630 | 223,777 |

For each radicand the small possible positive coefficients below the displayed
unit are checked exactly. The third row is the full-index prime-181 control
of L10153, not a newly matched junction.

## The elementary norm bound does not supply that separation: exact failure

Because r,s are odd, put

    n=g t^2, W_j=t/g^((s-1)/2), V_J=t/g^((r-1)/2),
    A=3g, B=cg, C=3g^s+1, D=cg^r-1.

The opposite Pell factors R,S are positive odd integers and satisfy

    C R^2-A t^2=1,        B t^2-D S^2=1.            (P2)

Here R is the outgoing V factor and S the incoming W factor. These equations
retain the actual adjacent unit offsets. The necessary power divisibility of
t, full indices, retained-prime valuations and actual source successors have
not disappeared.

Eliminating t gives

    c C R^2-3 D S^2=c+3.                            (P3)

For zeta=R sqrt(cC)-S sqrt(3D), the product of its four signed conjugate
expressions is exactly (c+3)^2. In the biquadratic case this is its field
norm. More explicitly,

    zeta = (c+3)/(R sqrt(cC)+S sqrt(3D)) > 0.

The two small conjugates and two large conjugates have a constant product.
Hence a nonzero integral-norm lower bound does not contradict the required
small real value: its actual norm is the positive integer (c+3)^2, at least
25. This is the same approximation scale the Pell equations require, not a
stronger estimate. Degeneration to a smaller field does not change the
displayed algebraic product identity.

For the matched 11 junction, (P2) is

    34 R^2-33 t^2=1,       22 t^2-21 S^2=1,
    68 R^2-63 S^2=5.

The ordinary base point t=R=S=1 has norm 25. It is not a proper-index
junction and is not a counterexample to the desired exclusion. It is a
direct check that the proposed norm-size contradiction is absent. At a
hypothetical proper junction the same norm identity still holds.

**Standing:** the norm calculation is proved. The proposed deduction that
the norm becomes a nonzero integer of absolute value below 1 is false; the
exact value is (c+3)^2. A stronger estimate than this conjugate bound is
unknown here. No transcendence estimate is cited as a premise.

## Retain both Pell equations and try rational descent

Instead of discarding (P2) into a single norm equation, multiply its two
equalities. With H=CD it gives the exact quartic

    H(RS)^2=AB t^4+(B-A)t^2-1.                      (P4)

It maps to the nonsingular cubic

    Y^2=X(X+BH)(X-AH),
    X=ABH t^2,  Y=ABH^2 tRS.                       (P5)

Indeed X+BH=BH C R^2 and X-AH=AH D S^2. The three roots are distinct
because A,B,H are positive. This reformulation is **proved**, but arbitrary
rational or integral points of the cubic do not automatically satisfy the
three required square classes, the divisibility of t, or the original
index and cyclic conditions. The unsolved integral-point problem is not
declared solved by (P5).

At a matched junction r=s=1, C=A+1 and D=B-1. The known base point is

    P=(ABH,ABH^2),  corresponding to (t,R,S)=(1,1,1).

The elementary chord-and-tangent formulas give

    X(2P)=(AB+1)^2/4,
    Y(2P)=(AB+1)(AB-2A-1)(AB+2B-1)/8.

Adding P again yields the explicit rational triple

    F=3A^2B^2-4A^2B+4AB^2-6AB-1,
    t_3=(A^2B^2+6AB-4A+4B-3)/F,
    R_3=(A^2B^2+4AB^2-6AB+4A+1)/F,
    S_3=(A^2B^2-4A^2B-6AB-4B+1)/F.                (P6)

Signs can be changed because (P2) contains squares. Substitution verifies
both equations identically. The evidence checks these polynomial identities,
the doubling formulas and the addition giving (P6), so no elliptic-group or
integral-point result beyond the displayed algebra is consumed.

This is a first test of a concrete repair: use the rational correspondence
to produce a supported integral junction, or translate an existing common
integral point by +/-2P to obtain a smaller integral one. The two suggested
integrality properties fail at the following precise scopes.

For the literal ordinary unit-3 path 7->11->17, both exponents are 1.
Take A=33,B=22. Formula (P6) gives

    (t_3,R_3,S_3)=(531385,586741,426801)/1544927,
    1544927=929*1663.

The new consecutive states are exactly

    7*(426801/1544927)^2,
    11*(531385/1544927)^2,
    17*(586741/1544927)^2.

Both adjacent equations still have unit offset and exponent 1. Every state
is nonintegral; 929 and 1663 are outside the old support {2,3,7,11,17}.
Thus the proposed unconditional generation from the ordinary base point
fails on actual positive integer input rows.

There is also a proper *integral* common point in the unrestricted two-Pell
family A=1,B=11:

    (t,R,S)=(41,29,43),
    2*29^2-41^2=1,       11*41^2-10*43^2=1.

Translating its cubic point by +2P and -2P gives respectively

    (1081,2069,739)/2719,    (7,13,5)/17.

Both have smaller positive t, and neither is integral. This refutes integral
preservation of the unrestricted descent. It does **not** refute a theorem
restricted to c=2^a, proper full indices prime to 3 and a hypothetical cyclic
source: this control is outside those hypotheses. No such restricted
integrality theorem has been supplied. Dropping its hypothesis silently
would incorrectly enlarge the control's scope.

On the actual matched A=33,B=22 cubic, odd multiples P,3P,...,15P were also
checked in the rational formulas. Only P in this list gives integral
t,R,S; 13P has t>1 but is still rational and nonintegral. These are cubic
point multipliers, **not** asserted Pell indices. The test is not a complete
list of integral points and is not an exhaustive search for a junction.

## The denominator failure is structural at incoming exponent one

For positive unit 3, set A=3u,B=2u with u odd and u>=3. The numerator and
denominator of t_3 before cancellation are

    N=36u^4+36u^2-4u-3,
    F=108u^4-24u^3-36u^2-1.

One has F>0, F=7 mod 8, F=-1 mod u, and F=-1 mod 3. More generally,
for A=mu,B=cu, the exact Sylvester determinant is

    Res_u(N,F)=4096*c^5*m^5*(c+m)^6.                 (P7)

This is checked as a polynomial identity. Its only implication used here
is elementary: if a prime divides both evaluated polynomials, evaluation at
that root makes their Sylvester matrix singular modulo the prime, so it
divides the determinant. For m=3,c=2, any common prime of N,F is therefore
in {2,3,5}. F is prime to 6.

As 5^e is 1 or 5 modulo 8, the positive F cannot have all its prime divisors
equal to 5. Choose p|F with p!=5. It cannot cancel from t_3 by (P7), and
it does not divide u. Moreover the general polynomial F satisfies

    F=-(B-1)^2 mod (A+1),
    F=-(A+1)^2 mod (B-1).

If p also divided A+1 or B-1, it would divide both, hence would divide
2(3u+1)-3(2u-1)=5, impossible. Thus

    p does not divide 6u(3u+1)(2u-1).

The new denominator contains a prime outside the support of the two original
adjacent rows for **every** such ordinary matched base with incoming exponent
one. Since p does not divide u, the middle state u*t_3^2 is nonintegral.
This proves a failure of this particular rational correspondence; it does
not exclude other correspondences or integral points of the quartic. The
local support assertion also does not say that p is absent from every other
state of an unknown full cycle. Nonintegrality of the transformed state
already prevents using this correspondence as the required ordinary operation.



## Verification and controls

The shared entry point verifies the polynomial identities, Sylvester
determinant, exact rational additions, least-unit fixtures and denominator
witnesses. For 7->11->17 it checks both new rational adjacent equations,
with the denominator factorization 1544927=929*1663.
It also evaluates the same correspondence at the fixed positive unit-3 row,
the negative-unit cycles through 5 and 17, positive multiplier-5 cycles through
13 and 17, the rational unit state 65/47 and its ordinary offset-47 clearing.
Every original cycle is retained, and every transformed local equation is
checked. None of these transformed triples is integral. The last two have the
same t,R,S and denominator 152907537119=17*1861*4833187.

The polynomial computation checks the displayed finite algebra; it does not
classify the cubic's integer points. No independent verification, S-unit
completeness theorem, logarithmic lower-bound theorem or integral-point theorem
is consumed. The unrestricted descent control does not refute a statement
restricted to a hypothetical positive unit-3 periodic source.
