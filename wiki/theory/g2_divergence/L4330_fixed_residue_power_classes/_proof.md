---
name: theory/g2_divergence/L4330_fixed_residue_power_classes/_proof
title: Complete power classes of a fixed residual family — proof
desc: |
  Exact argument, hypotheses, integrality and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Complete power classes of a fixed residual family — proof

***


Use [[theory/g2_divergence/L4329_common_exit_square_residual/_index|L4329's complete normal form]]
at one fixed ordinary positive source. Its full content is g_theta, and
N=epsilon+eta*theta is never zero: it is nonzero modulo three. Define
odd(N)=|N|/2^v2(N). Since g_theta is odd and divides N, put
m(theta)=odd(N)/g_theta, a positive odd integer. Direct substitution gives

    Q(R_theta)/z = rho(theta)/m(theta),
    rho(theta)=2^(u-1)*|N| /
        (|2^(u-1)*N-2^d*g0|+2^d*g0*z),
    0 < rho(theta) < 1.                                      (1)

The strict inequality follows from z>1 and the nonzero positive constant
coordinate. This calculation uses full numerical content, not only an odd
divisor or a formal polynomial gcd.

## Complete exponent classes

Splitting any N into its sign, dyadic part and odd part gives exactly the
congruences in the statement with m=m(theta) and g=g_theta. Conversely,
an admitted triple g,sigma,L gives an integer theta, full content g and
primitive odd cofactor m. The second congruence requires theta only modulo
g0. Consequently both tests can be made by reducing

    sigma*g*m*2^L-epsilon modulo eta*g0,

checking divisibility by eta, then dividing by eta and applying the gcd
test modulo g0. The modulus eta*g0 is odd, so its powers of two form a
finite periodic orbit (the modulus-one case is trivial). For a fixed m
this is a complete finite test. At least one m is admitted because theta=0
is an actual row. Searching odd m therefore terminates at m_*.

Equation (1) bounds every Q strictly below z/m_*. Hold an admitted
g,sigma and exponent class for m_* fixed, and increase L by the period of
two modulo eta*g0. The content condition remains exact, |N| tends to
infinity, and rho tends to one. This proves the asserted supremum and
nonattainment. At g0=1 the condition m_*=1 reduces to the stated subgroup
test. A finite initial segment of exponents cannot replace that test.

## Necessary precision at unit residual

Every C_i for i>0 in L4329 is divisible by C_1. Thus C_1 divides B* and
Delta, hence tau_o: division by g0*2^G removes no factor of three.
It follows that C_1 divides B_theta for every theta. If g0=1 and Q>z/3,
(1) forces m(theta)=1. With L=v2(N), m=u-1-d+L>=1 and
e=O_(T_1)+v3(z/2^d), division of the evaluated row by 2^d gives

    sigma*2^m = 1 mod 3^e.                                  (2)

The order of two modulo 3^e is 2*3^(e-1). Indeed
v3(4^(3^j)-1)=j+1 follows by expanding (1+3b)^3, starting at 4-1=3;
any exponent of two giving one is even, and the same valuation calculation
then gives the asserted order. In this cyclic group the unique element
of order two is -1. For sigma=1, m is a positive multiple of the order;
for sigma=-1, m is its half modulo the order. In either case
m>=3^(e-1). This conclusion does not control the price of a lift when
all bank parameters also change.

## Exact calibrations

For z=28 and actual exits (45,49,51), the normal form has

    d=2, u=48, g0=1,
    epsilon=1538334809869591259,
    eta=817181903283661881=3^34*49.

For the positive sign the exponent classes are

    L=-45 mod (2*3^33), L=12 mod 21.

Their least nonnegative common solution and period are respectively
33354363399333093 and 77826847931777322. Modular exponentiation checks
the displayed witness without constructing 2^L; the elementary order
calculation above and direct order 21 modulo 49 verify completeness.
With theta=(2^L-epsilon)/eta, the primitive row and ratio are

    ((2^(47+L)-4)/28,4),
    Q=28/(1+108/2^(47+L)).

The original coefficients remain 2^G*w*+theta*v* in the disjoint prefix
pairs of L4329. They are enormous and have not been treated as free.
At z=566, exits (1,6,11), a=3, g0=5, eta=17829. The complete power
orbit modulo 89145 has period 564. Testing both signs, g=1,5, and every
odd m<=47 gives first m=47, with g=1, sigma=-1, L=58. This family's
supremum is 566/47. The evidence reconstructs both banks and every test.

## Integrality and controls

These are fixed-bank integer congruences. The inequality Q<=z holds for
every nonzero integer affine row at the one source z; it is the intended
consumer, not a proof that a conditional DIV+H2 supplier is impossible.
The same algebra survives in the five-map shifted lattice z=3x+1,
z=1 modulo three, with multiplier five. In the signed map z=x-1, the
cycle 4,6,9,4 gives zero form Z-4, which must be excluded before valuation.
No real limit certifies a nonzero integer value. The remaining ternary
occurrence and height input is stated in the research sketch.
