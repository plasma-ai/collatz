---
name: theory/g0_cycles/L2119_split_prime_half_cell_selection/_refutation
desc: "Exact source orbits and complete norm-bounded exclusions of the split-prime half cells."
tags: []
sources: []
created: 2026-10-26T20:10:38Z
updated: 2026-10-26T20:10:38Z
---

# theory/g0_cycles/L2119_split_prime_half_cell_selection/_refutation

***

Write an element as (u,v)=u+v*pi. Its norm is
N(u,v)=u^2+uv+2v^2, and conjugation sends (u,v) to (u+v,-v).
Thus |pi|=sqrt(2) and |q|=2 in the complex embedding. The relation
pi^2=pi-2 gives the exact division rule

    (u+v*pi)/pi = (u/2+v) - (u/2)*pi, when u is even.

The quotient O/(pi) is F_2, and pi does not divide q. Repeating this
rule until the constant coefficient is odd computes the exact valuation.
A numerator cannot be zero: qx=-1 would make q a unit, whereas N(q)=4.

The ring is norm Euclidean. For a complex quotient written in the real
basis 1,pi, choose its pi coefficient within 1/2 of an integer, then
choose its remaining coefficient so that |u+v/2|<=1/2. Its norm distance
is at most 1/4+7/16=11/16<1. The units are exactly plus and minus one,
as follows from (2u+v)^2+7v^2=4 for norm one. These facts distinguish
this example from the ordered model; none gives a real order here.

## Sources and coupled identities

Starting at the following points, iterate the exact accelerated map:

| q | Starting point | Least period | Total exponent | Number of zero heights | Range of absolute height |
|---|---|---:|---:|---:|---|
| -(1+pi) | 5 | 26 | 52 | 0 | 1 to 7 |
| -(1+pi) | -151-262*pi | 752 | 1504 | 24 | 0 to 27 |
| -(1+pi) | -7-286*pi | 752 | 1504 | 14 | 0 to 45 |
| 1+pi | 135-32*pi | 752 | 1504 | 28 | 0 to 39 |
| 1+pi | -469+350*pi | 752 | 1504 | 12 | 0 to 29 |

The [checker](evidence/main.py) derives the entire exponent word and
orbit from each stated input. It verifies closure, distinctness of all
points, least word period, exact exponents and every total. No stored
word census or numerical tolerance is used.

For half length t and total a define

    h_i = sum_(j<t) e_(i+j) - a,
    H_i = |h_i|, m_i = min(h_i,0),
    S_i = pi^(-m_i)*x_i + pi^(h_i-m_i)*x_(i+t),
    U_i = pi^(-m_i)*x_i - pi^(h_i-m_i)*x_(i+t),
    alpha_i = e_i + m_(i+1)-m_i,
    beta_i = alpha_i + H_(i+1)-H_i.

The source coordinates belong to O, U is nonzero at every phase,
S is half-periodic and U is half-antiperiodic. Both positive words
alpha and beta are half-periodic and total a. With epsilon_i the sign
of h_i, taking epsilon_i=1 when h_i=0, their equations are

    pi^alpha_i S_(i+1) = q S_i + 1 + pi^H_i,
    pi^alpha_i U_(i+1) = q U_i - epsilon_i*(pi^H_i-1).

Let rho_q(w)=sum_j q^(t-1-j)*pi^(sum_(k<j) w_k), and let rho_epsilon
insert the signs epsilon_j in this sum. Then the exact closure equations
are

    D S_0 = rho_q(alpha) + pi^H_0*rho_q(beta),
    M U_0 = pi^H_0*rho_epsilon(beta) - rho_epsilon(alpha).

Every displayed equation is checked on every source. The norms of D
and M are coprime, so the conductor ideals are coprime. Inverse
congruences follow from the same orbit equations; the checker also tests
q dividing pi^e*x_next-1 at every step. No independently chosen S or U
sequence has been substituted for the source.

## A complete finite exclusion

An integral target with word length k and total b satisfies

    pi^b = product_(i<k) (q + 1/x_i).

If every |x_i|>=R, expansion and the triangle inequality give

    |pi^b-q^k| <= ((2R+1)^k-(2R)^k)/R^k.

Therefore the strict integer inequality

    N(pi^b-q^k)*R^(2k) > ((2R+1)^k-(2R)^k)^2

forces some target point to have norm less than R^2. The program finds
and verifies such an integer R by bisection. No floating-point radius
enters the argument.

The complete lattice enumeration uses
4N(u,v)=(2u+v)^2+7v^2. It enumerates every pi-unit (u odd) of norm at
most B, and follows it up to the required period. It stops a trajectory
when it reaches a smaller key (N,u,v). This is complete for cycles:
a cycle's unique minimum key is itself enumerated and cannot be pruned
before its first return. Each first return supplies its least period
and total exponent. There is no cutoff on intermediate magnitudes.

For q=-(1+pi), all levels 1<=k<=25 with b=2k require R<=115.
The disk B=115^2-1=13224 contains 15688 pi-units. Their complete
first-return census up to 25 yields only totals (1,3). In particular
there is no (13,26) target, nor any shorter cycle on that slope.

A word of length 376, total 752, could repeat a primitive cycle of
length k dividing 376; its total would be 2k. The only needed lengths
are 1,2,4,8,47,94,188,376. For either sign of q certified upper radii
are 1,1,5,6,32,45,107,171; for q=1+pi the computed radius at level
47 is the smaller value 24. The disk B=171^2-1=29240 contains 34710
pi-units. At q=-(1+pi), its first returns through 376 have totals
(1,3),(26,52),(113,226),(213,426),(226,452). At q=1+pi the returns have totals (1,1),(63,126),(63,126),(163,326),
with two distinct cycles at (63,126). None of the
required divisor levels has total twice its period. Thus both
(376,752) half cells are empty.

For a second exact check of the small half cell, enumerate all
binomial(25,12)=5200300 positive words of length 13 and total 26.
Here D=-181+362*pi and N(D)=229327. Divisibility by D is equivalent
to both coefficients of rho_q(v)*conjugate(D) being divisible by N(D).
The checker finds no such word. This independent enumeration uses the
same ring arithmetic but not the radius or orbit-pruning argument.

## Scope of the failure

These are full unit-forcing sources over empty half cells in O. Their
Euclidean structure and two-element unit group do not supply the
missing half target. They do not satisfy the ordinary source hypothesis:
O has no real order, the scalar primes are changed, and a=2t instead of
the strict ordinary bound a<2t. Any argument using those absent
properties is outside this refutation. The target over positive
ordinary integers is neither proved nor refuted.
