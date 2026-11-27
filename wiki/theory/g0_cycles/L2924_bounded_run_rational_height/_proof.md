---
name: theory/g0_cycles/L2924_bounded_run_rational_height/_proof
desc: "Opposite affine block slopes produce an infinite bounded-run rational family, with exact clocks, primitive words and an elementary nonintegrality witness."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2924_bounded_run_rational_height/_proof

Put P=(1,2), E=(2). At a cut after an exponent two use
y=(x+5)/6. Direct composition gives

    P(y)=9y/8, E(y)=3y/4+1/4,
    U=P^3 E: y -> a*y+1/4, a=2187/2048>1,
    V=P^2 E: y -> c*y+1/4, c=243/256<1.

The exponent words are read from left to right. Set

    u=512/139, v=64/13, u+v=15552/1807.

Then U^r(y)=a^r(y+u)-u and V^t(y)=v+c^t(y-v).

## Choosing the counts

Fix B>=33 and epsilon>0. Choose an integer L>=max(B,512)
with 1/L<epsilon. The positive number

    theta=log(a)/log(1/c)

is irrational: theta=p/q for positive integers p,q would imply
3^(7q+5p)=2^(11q+8p). Also theta<2 because
2187*243^2<2048*256^2. The fractional parts of r*theta are
dense in the unit interval, including after any prescribed index.
Here is an elementary justification of the fact used: pigeonholing
N+1 fractional parts into N intervals gives a positive multiple
whose fractional part is within 1/N of either zero or one.
The successive multiples of that small forward or backward displacement,
up to one circuit, leave gaps at most 1/N. Thus a finite subset of
positive multiples is an arbitrarily fine net. Translating that net
by any later multiple proves density of every tail.

Apply density to the nonempty interval for which, with t=ceil(r*theta),

    1/(2L)<Lambda=t log(1/c)-r log(a)<1/L.         (1)

The interval fits inside (0,log(1/c)), since L>=512. There are
arbitrarily large r satisfying (1). Take them large enough also that
c^t<1/4 and t<2r. The fixed point of U^r V^t is

    y=(u+v)(1-c^t)/(1-exp(-Lambda))-u.             (2)

For 0<Lambda<1, Lambda/2<1-exp(-Lambda)<Lambda. Consequently

    6L<y<35L.                                    (3)

Indeed the lower bound follows from
(3/4)(u+v)-6=822/1807 and u=6656/1807; the upper follows
from 4(u+v)=62208/1807<35 and (1).

## Physical phases, minimum and height

The U boundaries increase. The V boundaries decrease to the initial
y while remaining above v. Inside each block all P boundaries increase,
and the final E step lands at the next block boundary. For x>1, the
intermediate exponent-one state (3x+1)/2 of P exceeds its endpoint
(9x+5)/8. Therefore the initial cut is the global minimum
m=6y-5. It obeys B<m<210L, so C=210L works independently of r.

At the end of U^r,

    x_r=a^r*m+(6u+5)(a^r-1)>a^r*m.

Since K=7r+5t<17r, the maximum satisfies

    M/m>a^r>a^(K/17).                             (4)

Every macro block is P^j E with j in {2,3}. The maximal runs of
twos have length two and identify exactly the block boundaries.
The cyclic block-length word 3^r 2^t has a unique 3-to-2 transition,
so it is primitive. A period of the physical word would preserve the
boundaries and induce a period of that cyclic block word. Hence the
physical word is primitive as well.

For completeness, if e_0,...,e_(K-1) is its physical word, put
E_j=sum_(i<j)e_i, A=E_K and

    Delta=2^A-3^K>0,
    rho=sum_(j=0)^(K-1) 3^(K-1-j)2^E_j.

Its fixed point is rho/Delta. Every cyclic rotation has a positive
odd numerator over the same positive odd denominator. The exact row
3*rho_i+Delta=2^e_i*rho_(i+1) therefore has precisely valuation e_i.
This verifies all rational odd-unit phases and all prescribed physical
exponents without an ordinary-integrality assumption.

Each run cut has y_i>=y, and j<=3, so its real quotient is
y_i/8^j>=y/512>1. Both ones and twos have uniformly bounded
physical run lengths, as claimed.

## Clocks and complete reset

A descent state is one whose next physical exponent is two. For
v=3(x+1)/2,

    v-1=(3x+1)/2=2*x_next,

so q=1. If the next exponent is one, then v2(x_next+1)>=2;
but that exponent one is followed by two. Writing x_next=4k-1
shows that the exponent-two condition forces k odd, hence
v2(x_next+1)=2. If the next exponent is two, then
v2(x_next+1)=1. This argument is valid in the rational odd-unit
ring as well. Thus s is respectively two or one. The next reset
is reached after exactly s physical steps. Its terminal quotient is
(x_next+1)/2^s >= (m+1)/4>1.

The raw reset equation is

    v'=3^s(v+2^q-1)/2^(q+s).

The reset intervals partition the complete physical cycle, with
sum s=K and sum(q+s)=A. Multiplication cancels the v'/v terms and
gives product (v+2^q-1)/v=2^A/3^K. Its logarithm is Lambda,
which is below epsilon by (1).

## Nonintegrality and controls

At an ordinary cut after exponent two, x is odd and x=1 modulo
three, so y=(x+5)/6 is an integer. If the two endpoints of U^r
were ordinary, the exact identity

    2^(11r)*(139*y_end+512)=3^(7r)*(139*y+512)

would force 2^(11r) to divide 139*y+512. This positive integer
is less than 139*35L+512 by (3). The divisibility is impossible
for all sufficiently large r, leaving infinitely many nonordinary
members of the constructed family.

All formulas use positive forcing +1 and multiplier three.
Positive 3x-1 cycles and 5x+1 cycles have different affine rows;
negative 3x+1 cycles violate positivity. The finite evidence checks
these comparison cycles explicitly. The rational construction never
supplies the ordinary integer differences needed by the context
spacing argument.

**Verification record.** Complete author argument; no independent
review or Lean verification is asserted. The three finite members
are replay controls, while density and (2)-(4) prove the infinite
claim. No estimate conditioned on ordinary integrality is refuted.
