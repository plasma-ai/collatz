---
name: theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel/_proof
desc: "A defining-polynomial identity supplies the source, while exact field norms exclude all six half words."
tags: []
sources: []
created: 2026-10-26T20:10:38Z
updated: 2026-10-26T20:10:38Z
---

# theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel/_proof

***

## Construction

Put q=X+1 and let w=(1,1,1,3,1,3). Its numerator polynomial is

    R(X)=q^5+X q^4+X^2 q^3+X^3 q^2+X^6 q+X^7.

Define

    F(X)=(1+X^6)(X^10-(X+1)^6)-R(X)
        =X^16-X^12-6X^11-14X^10-20X^9-15X^8-8X^7
         -3X^6-10X^5-29X^4-40X^3-30X^2-12X-2.

The polynomial is irreducible modulo 83. An exact certificate is

    X^(83^16)=X mod F,
    gcd(F,X^(83^8)-X)=1 mod 83.

These imply irreducibility: every irreducible factor has degree dividing
16, and the second identity excludes all proper divisors of 16. The
script computes these remainders and the polynomial gcd, not a stored
irreducibility flag. Monicity then gives irreducibility over Q.

There is exactly one positive root pi. There is one sign change in F's
nonzero coefficients, and exact evaluation gives opposite signs at

    189825/100000 < pi < 189826/100000.

Let K=Q(pi), O its full ring of integers, and q=1+pi. In this paragraph
K is a number field, not an orbit length. Both pi and q are algebraic
integers, with field norms

    N(pi)=-2, N(q)=3.

Consequently their principal ideals are prime, with residue fields F_2
and F_3. In particular, q is a unit modulo pi, and pi=-1 modulo q.
The accelerated map

    T(x)=(qx+1)/pi^(v_(pi)(qx+1))

is defined on the pi-units for which the numerator is nonzero. It retains
literal forcing one. Every pi-unit has numerator divisible by pi because
O/(pi)=F_2. The selected real embedding orders O, and q>0, pi>0.
It is strictly subcritical there: q<pi^2. It also has the norm ratio
|N(q)|/|N(pi)|^2=3/4.

## Exact source and its real bounds

Take x_0=1+pi^6 and successively use the exponents of w. The polynomial
identity F(pi)=0 is exactly the closing equation for this word. The
checker separately computes all six points in Z[pi], proves that they
are distinct, and checks every prescribed valuation.

Here is why the integrality and valuation check is elementary. Write
F(X)=X g(X)-2. Then g(pi)=2/pi. For any polynomial representative
x=c_0+c_1 pi+...+c_15 pi^15 with even c_0,

    x/pi=(c_1+c_2 pi+...+c_15 pi^14)+(c_0/2)g(pi).

This is an integer polynomial. Reducing an integer polynomial modulo
the ideal (pi) gives its constant coefficient modulo two. At each step
the checker divides exactly the prescribed number of times by this
formula; the remaining constant coefficient is odd. Thus the prescribed
exponent is the exact prime valuation in the full ring O, not merely an
affine denominator. Every point is integral in Z[pi] and hence in O.

Using the rational root interval and the positive branch formula, interval
arithmetic proves every real source value exceeds 47. Approximate values,
only for orientation, are

    47.787, 73.488, 112.728, 172.640, 73.296, 112.436.

The exact calculations use rational bounds, not those decimals. The least
period is six because all six algebraic points are distinct. Total
valuation is ten. For t=3,a=5 the half-height list is

    (-2,0,0,2,0,0).

It has nonconstant absolute height, zero-height cuts, and a<2t.
The normalized sums and differences lie in O because they are sums and
differences of pi-power multiples of these same six integral points.
The differences are all nonzero. No independently selected S or U loop
has been substituted for the source.

The half conductors are D=pi^5-q^3 and M=pi^5+q^3. Exact field norms are

    N(D)=-35, N(M)=9.

Their ideals are therefore coprime. The paired-coordinate and joint
conductor identities are the same polynomial identities as in the
ordinary scalar construction. The positivity of the actual source and
the product identity give D>0 at the selected real place.

## Exhaustive empty half cell

There are exactly six positive words of length three and total five.
For each, the only possible target point is rho(v)/D. Its field norm is
computed by determinants of multiplication on Q[X]/(F):

| v | N(rho(v)/D) |
|---|---:|
| (1,1,3) | -53743/5 |
| (1,2,2) | 5389/5 |
| (1,3,1) | -6643/5 |
| (2,1,2) | -19807/5 |
| (2,2,1) | -139/5 |
| (3,1,1) | -40873/5 |

An algebraic integer has an integer field norm. None of these six points
is an algebraic integer, so the (3,5) half cell is empty even in O, not
merely in the potentially nonmaximal order Z[pi]. This avoids a hidden
integral-basis assumption. A shorter presentation on the same slope must
have length three, because gcd(6,10)=2, so none is available either.

## Inverse information

The source inverse congruences pi^e y=1 mod q hold because the inverse
point belongs to O. Here q is prime with residue field F_3 and pi=-1,
so the parity-of-exponent congruence has the same form as for 2 and 3.
The prime-square-multiplier defect of the imaginary quadratic model is
absent.

Even the ordinary deep inverse order is available. F(-1)=3 and
F'(-1)=-34 is a 3-adic unit. Taylor expansion gives a unique root of F
in Z_3 reducing to -1, with v_3(pi+1)=1. This defines a degree-one
unramified place; its prime is (q), since N(q)=3. At this place
v_3(pi^2-1)=1. Binomial expansion then gives

    ord_(O/q^k)(pi)=2*3^(k-1), k>=1.

The checker also performs the unique lifts and order tests through k=9.
The all-k assertion follows from the preceding simple-root and binomial
argument, not from that finite check. No corresponding identification of
the pi-adic completion with ordinary Z_2 is asserted.

## The exact missing ordinary-integer premise

Algebraic-integer membership and a real order do not give the discrete
integer bound |U|>=1 for nonzero U. This is visible in the source itself.
Exact outward real intervals for the six normalized differences are

    U_0 in (-.455,-.437), U_1 in (.187,.196), U_2 in (.285,.301),
    U_3 in (.437,.455), U_4 in (-.196,-.187), U_5 in (-.301,-.285).

The script checks the stronger rational intervals before rounding those
displayed endpoints outward. Every U is a nonzero algebraic integer of
absolute real value below one. This is impossible for the original
ordinary integer source. In particular the small-height sign-crossing
argument correctly excludes its scalar analogue.

The construction therefore refutes transfer to ordered algebraic
integers even after adding positivity, strict subcriticality, a<2t,
large positive source values, prime q, and the displayed inverse order.
It does not refute an argument using the discrete rank-one lattice Z,
the small unit group, the literal scalar primes 2 and 3, or a premise
requiring every nonzero ordinary difference to have absolute value at
least one. No conclusion about the original selector's truth follows.

Exact criticality at a real place would be a different condition. If a
real embedding sigma has |sigma(q)|=sigma(pi)^2, then injectivity gives
q=pi^2 or q=-pi^2 in the field. This contradicts pi not dividing q.
This elementary restriction does not exclude strictly subcritical
ordered models: the construction above supplies one explicitly.

## Verification and scope

The [evidence](evidence/_index.md) computes every displayed finite
certificate using integer polynomials, rational intervals and exact
fraction-free determinants. The all-level inverse order follows from
the simple-root argument and binomial expansion above, not from the
finite lift tests. The source is over O throughout. No construction of
an ordinary integer source or proof of the original selector follows.
