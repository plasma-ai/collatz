---
name: theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_proof
desc: "All binary lifts in a narrow logarithmic strip, ordinary endpoint spacing, and explicit finite and infinite consumers."
tags: []
sources: []
created: 2026-10-27T10:58:02Z
updated: 2026-10-27T10:58:02Z
---

# theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_proof

Suppose a nontrivial positive ordinary cycle satisfies X<=12m/5. Take
its primitive odd period K, exponent sum A, and exact exponent word.
Write theta=log_2(3) and Lambda=A log2-K log3, with natural logarithms
unless a base is displayed. Every exponent is positive. All odd states
are distinct, so

    2(K-1)<=X-m<=7m/5,                         (1)
    0<Lambda=sum log(1+1/(3x_i))<K/(3m).       (2)

In particular m>K when K>=4. Exact accelerated iteration from each odd
integer 3<=x<65536 falls strictly below its starting value, in at most
85 odd steps. The evidence reconstructs all these trajectories. Thus
m>=65537. This finite input is for ordinary 3x+1, not rational cycles
or another forcing sign.

## A complete physical context count

Fix a length ell>=1 with

    385ell<=3m.                                (3)

For any contiguous physical context, let A_j be its exponent prefix sums
and x_j its states, 0<=j<=ell. Put z_j=j theta-A_j. The literal rows give

    z_j=log_2(x_j/x_0)-E_j,
    E_j=sum_(i<j) log_2(1+1/(3x_i)).

The E_j are increasing and their range is less than ell/(3m log2).
Consequently the range of the z_j is strictly less than

    D_0=log_2(77/32),

because log(385/384)>1/385 and
(12/5)(385/384)=77/32. In particular 1<D_0<2. Put
d_0=D_0-1=log_2(77/64) and N=ell+1.

Translate the z_j by tau=-min z_j into [0,D_0). Since z_0=0,
0<=tau<D_0. Write t=tau modulo one and

    phi_j={t+j theta},     z_j+tau=phi_j+b_j.

Every b_j is zero or one; the value one is permitted only when
phi_j<d_0. In particular b_0 determines the integer part of tau.
The entire original exponent context is recovered from

    A_j=floor(t+j theta)+b_0-b_j.                (4)

Thus no carry or boundary choice is dropped. Allowing all eligible
binary choices can overcount legal positive-exponent contexts, which is
harmless for this upper bound.

Let B(N) be the largest number of points among
{j theta modulo one:0<=j<N} in any closed circle interval of length d_0.
As t varies, the floor vector in (4) and the eligibility vector change
only at the at most 2N translated endpoints zero and d_0. Counting both
open arcs and the endpoint patterns gives at most 4N joint patterns.
Therefore the number p(ell) of distinct physical contexts in the cycle
satisfies

    p(ell)<=4N 2^B(N).                          (5)

The endpoint factor covers coincident boundaries as well. This is a
complete upper language, not a per-word realizability claim.

For a uniform bound, 485/306 approximates theta within 1/306^2.
Compare any block of 306 circle points with the equally spaced grid of
denominator 306. Each displacement has magnitude less than 1/306.
An interval of length d_0 contains no more than floor(306d_0)+3 grid
points after expanding its two ends by 1/306. The exact inequality
77^306<2^1918 gives 306d_0<82. Hence every block has at most 84
eligible points. Splitting N into complete blocks and a remainder gives

    B(N)<=84 floor(N/306)+min(84,N modulo 306)
         <=(14/51)N+84,
    log_2 p(ell)<=86+log_2 N+(14/51)N.          (6)

The bound on a shorter remainder follows by extending it to a complete
306-point block. The evidence verifies the rational approximation and
the exposed integer comparisons.

## Ordinary endpoint spacing

Two occurrences of the same length-ell exponent word have equations
2^E y=3^ell x+C and 2^E y'=3^ell x'+C with exactly the same carry.
Their endpoints are distinct ordinary integers by primitive closure.
Subtracting shows that 3^ell divides the nonzero integer y-y'. Both
endpoints lie in [m,X]. Thus

    3^ell>X-m  implies  K<=p(ell).              (7)

Rational endpoints do not supply (7). No normalized-vertex injectivity
is assumed. Choose ell=floor(log_3(X-m))+1 when using the infinite
estimates below; the finite tests can instead use any certified upper
bound for X-m.

## All sufficiently large periods

First suppose 2^256<=K<2^327680, and write 2^d<=K<2^(d+1).
The [[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|retained
continued-fraction certificate]] bounds the relevant successor digits
by 2^32 through denominator (5/2)2^327680. If the reduced A/K is
not a convergent, Legendre's contrapositive applies. If it is a
convergent, use its successor digit. In either case, including
unreduced A/K,

    Lambda>log2/((2^32+2)K)>2^(-33)/K,
    m<2^32 K^2.                                (8)

Since X-m<2^33 K^2 and theta>19/12,

    N=ell+1<(24d+458)/19<2d.                    (9)

Here (3) follows from m>K>=2^d and 385*2d<3*2^d for d>=256.
Equations (6) and (9) give

    log_2 p(ell)<94+log_2 d+(112/323)d<d.       (10)

For the last inequality use log_2 d<=d/16 for d>=256 and
94*5168<(5168-2115)*256. The logarithmic inequality holds at 256
and propagates, for example because (257/256)^16<2 and the adjacent
ratio decreases. This contradicts (7).

Now let K>=2^327680, again with 2^d<=K<2^(d+1). The bound in
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]] is

    m<(2^18433/3)K^(17/3).

It yields X-m<2^18433 K^(17/3), and therefore

    N<(68d+221302)/19<4d,
    log_2 p(ell)<3286+log_2 d+(952/969)d<d.     (11)

Condition (3) again follows from (1). For the last comparison use
log_2 d<=d/16384 for d>=327680. At the initial value its right side
is 20 and 327680<2^20; its derivative exceeds that of log_2 d on
the entire range, since log2>2/3. The remaining comparison is

    3286*969*16384 < (17*16384-969)*327680,

and only improves with d. This contradicts (7). These two ranges
leave only K<2^256.

## Exact finite remainder

The following checks are all reconstructed by the local evidence, with
rational bounds for logarithms. To bound log((b+1)/(b-1)), b=2,3,
use the first 600 terms of

    2 sum_(j>=0) 1/((2j+1)b^(2j+1)).

The omitted positive tail is less than
2b^2/((2*600+1)b^(2*600+1)(b^2-1)). The intervals certify every
integer part and every continued-fraction digit consumed below.

For 1<=K<65536, (2) and m>=65537 force A=ceil(K theta).
For every such K, compute a positive rational lower bound lambda for
A log2-K log3, and M=floor(K/(3lambda)). Cases with M<65537
are excluded. For the remaining 15756 cases choose the least ell
with 3^ell>7M/5. All satisfy (3) using m>=65537.
Compute B(ell+1) exactly: sort the rational circle representatives
3^j/2^floor(j theta), duplicate them after multiplication by two, and
count the largest window with endpoint ratio at most 77/64.
Equation (5) is below K except in these cases:

| K | A | M | ell | 4(ell+1)2^B(ell+1) |
| --- | --- | --- | --- | --- |
| 306 | 485 | 99780 | 11 | 768 |
| 612 | 970 | 99780 | 11 | 768 |
| 971 | 1539 | 330749 | 12 | 1664 |
| 1277 | 2024 | 212745 | 12 | 1664 |
| 1583 | 2509 | 174547 | 12 | 1664 |
| 1636 | 2593 | 583287 | 13 | 1792 |
| 2966 | 4701 | 1166399 | 14 | 3840 |
| 3631 | 5755 | 1505448 | 14 | 3840 |
| 15601 | 24727 | 285817586 | 19 | 20480 |

Enumerate every word whose prefix ratios 3^j/2^A_j have range ratio
strictly below 77/32. Such a word can use only exponents one and two:
an exponent at least three alone changes that ratio by at least 8/3.
A complete prefix tree retaining both possible next letters gives

| ell | 11 | 12 | 13 | 14 | 19 |
| --- | --- | --- | --- | --- | --- |
| complete words | 96 | 136 | 176 | 240 | 928 |

Each count is below the corresponding K, so (7) excludes all nine.

For 65536<=K<2^256, first suppose the reduced A/K is not a regular
convergent. Legendre's contrapositive and (2) give m<K^2, since
log2>2/3. For each integer 16<=d<256, choose the least ell with
3^ell>(7/5)2^(2d+2). The exact check gives (3) using m>K>=2^d,
and 4(ell+1)2^B(ell+1)<2^d throughout these 240 intervals.

Otherwise write A/K=p/q in lowest terms, an upper convergent. Then
m<q/(3(p log2-q log3)), independently of the repetition factor
K/q. The exact logarithm intervals produce all 81 upper convergents
with q<=2^256, stopping only after a certified denominator above that
cap. Repeat the minimum and context comparisons for their q values.
Whenever the minimum cap is at least 65537, condition (3) holds.
Equation (5) is below q except at (p,q)=(485,306) and
(24727,15601); the complete word counts 96 and 928 above are below
q in these cases too. Since K>=q, all multiples are excluded as well.
Primitivity has not been confused with coprimality of K and A.

This exhausts every possible positive integer K and proves 5X>12m.

## Controls and verification scope

One closed ordinary source supplies both the distinct integer endpoints
in (7) and the product identity (2). The sign-dependent steps are the
positive defect, the ordinary 3x+1 small-minimum descents and the
one-sided logarithm consumers. The 3x-1 cycle through five has
X/m=7/5, and the evidence retains it: its defect is negative and its
minimum does not pass the 3x+1 descent test. The 17-cycle is also
retained. Multiplier five has a different rotation and logarithm;
its positive cycles through 13 and 17 are retained with their literal
rows. None is excluded by substituting it into a multiplier-three input.

A rational control is the mechanical word of counts (306,485). Its
minimum exceeds 65537 and its spread is below 12/5, but its endpoints
are nonintegral. The evidence finds repeated contexts at the spacing
length and checks that their difference divided by 3^ell is nonintegral.
Thus large rational minima and the strip language alone are not enough.

The argument is author-recorded. The local evidence reconstructs the
finite remainder and the constants in (6), (10), and (11). Its 600-term
logarithm intervals are not a replacement for L2920's much larger
certificate in (8); that certificate and L2921 retain their own standing.
