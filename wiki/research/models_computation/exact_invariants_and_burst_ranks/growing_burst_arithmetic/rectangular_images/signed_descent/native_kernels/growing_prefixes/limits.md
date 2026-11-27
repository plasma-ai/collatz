---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/limits
title: "Exact failures of price shortcuts"
desc: "Periodic defects, native cross-ratios, nonunit companions and an explicit real-only control separate finite constructions from the open source price."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: "2026-10-28T00:00:00Z"
---

# Exact failures of price shortcuts

***

The missing implication is the source-conditioned upper bound in
[[theory/models_computation/growing_burst_arithmetic/L8200_native_bounded_directional_price/_index|L8200]], not any finite divisibility identity.
All observations here are author-recorded. The finite numbers describe
witnessed algorithmic rows, not shortest-vector optima.

## A useful row on the hard recurrence component

The balanced basis in [[theory/models_computation/growing_burst_arithmetic/L8198_balanced_recurrence_directions/_index|L8198]] uses the unimodular
companion T(a,b,c)=(b,c,-a-c), with starting states T^(-floor(2t/3))e_l.
Its height is at most 96 rho^(t/3), where rho is the real root modulus
of X^3+X^2+1. One row has a geometric evaluation separated from zero
at 128/243. Full original paired realizations have the following costs.

| t | log2 height | original bitlength | log2(B_Y/128^t) | lift bitlength |
| --- | --- | --- | --- | --- |
| 12 | 1.585 | 551 | 531.643 | 100 |
| 24 | 4.392 | 1056 | 1010.161 | 185 |
| 48 | 8.388 | 2063 | 1965.012 | 358 |
| 96 | 16.944 | 4078 | 3874.826 | 703 |
| 192 | 34.723 | 8111 | 7696.634 | 1393 |

Here B_Y is the absolute paired source bill, not the all-parity bill.
The evidence computes the complete original affine coefficients and gcd.
The word begins with N-2 zero paired digits, forcing 128^(N-2)|y_0.
It cannot occur from the beginning of one fixed positive y_0 at unbounded
N. This is a successful finite useful-direction construction, with no
cofinal payment theorem.

## A periodic defect separates one direction from a full basis

Let p be a binary period of length L with invertible circulant C, and
let D be the least denominator of C^(-1)e_0. Cyclic symmetry gives the
same denominator for every inverse column. For N>=L+1 and M=N+L+1,
repeat p through M-2 and flip its last bit at M-1. Columns 1,...,N
of the L by (N+1) digit matrix are circulant columns; column zero is
its periodic value plus or minus the last unit vector. Hence every
integer kernel row satisfies D|a_0, and some such row has a_0!=0.
Every spanning family includes a vector of height at least D.

The N by (L+1) matrix of recurrence alternatives in L8195 has rank
L+1: its first L columns contain the invertible circulant, while the
last differs from a periodic column by the first coordinate vector.
Rows 1 and L+1 distinguish that vector from the periodic subspace.

| L | N | M | log2 D | log2 conservative paired cutoff at y_0=1 |
| --- | --- | --- | --- | --- |
| 251 | 1260 | 1512 | 645.408175 | 588.732111 |
| 2039 | 6800 | 8840 | 8329.859689 | 7981.270841 |

The conservative cutoff is 115*128^M/(2*243^(N+2)). Literal periods
and exact denominators are retained in evidence; polynomial extended
gcd checks their denominators and the inequalities with integers.
This refutes the corresponding uniform single-scale whole-basis bound.
It does not refute an eventual dense-scale assertion on one original.

The useful row A(X)=X-X^(L+1), of height one, still satisfies the
kernel equations and A(128/243)>(N+1)(128/243)^M. Its source evaluation
is y_N-y_(N-L)>0. Thus the expensive a_0 direction is unnecessary for
finite usefulness. Both words have positive native paired realizers
in y_0=106 modulo 115, x_0=(36y_0-251)/115; every intermediate run
length and conductor is checked.

| L | original bits | log2(128^L/sum_(j=1)^(N+1)y_j) | lift bits | full gcd bits | primitive affine height bits |
| --- | --- | --- | --- | --- | --- |
| 251 | 10587 | -9998.857817 | 1765 | 8010 | 1991 |
| 2039 | 61884 | -53903.144562 | 14281 | 37744 | 16160 |

Neither original pays even this height-one row. The different finite
sources are not identified with a fixed infinite source. The appropriate
repair is directional selection, not an expensive spanning family.

## Projection, primitive quotient and normalization costs

For E=span((H,1)), K=Z(1,-H), the dual contains a projected vector of
length 1/sqrt(1+H^2), whereas every nonzero integer lift has length at
least one. A small projection is not an equally small integer lift.
This is a general linear-algebra counterexample, not a native Toeplitz
counterexample. L8192's correctly scaled necessary condition survives;
it supplies no missing source-zero component of a lift.

There is also no reason to insist on a primitive source-quotient value.
For odd H>=3, the functional Ha+(H+2)b has image Z. Its minimum
weighted bill H|a|+(H+2)|b| at value plus or minus one is H^2+H-1.
For value one a solution is ((H+1)/2,-(H-1)/2), and every solution
adds an integer multiple of (H+2,-H). The resulting convex function
of that integer has its minimum at the displayed pair. Yet (1,0)
already has nonzero value and bill H. This refutes an unrestricted
claim that a primitive quotient costs no more than a useful direction.

A source-zero quotient reduction is exact when its cost is retained.
Let c represent a chosen quotient class, weight coordinates by Y, and
subtract integral vectors of the weighted source-zero lattice using
nearest-plane rounding. With z_perp the component normal to that
lattice and b_j^* its Gram-Schmidt vectors, the resulting vector obeys

    ||z||_2^2 <= ||z_perp||_2^2+(1/4)sum_j ||b_j^*||_2^2.

This follows by orthogonality and nearest-integer coefficients of
absolute value at most 1/2. If the source value is 2^L G then
(N+1)||z_perp||_2^2 >= (2^L G)^2, since every source-zero vector
has coordinate sum zero. The normal quantum and covering term cannot
be dropped. At original 837799, N=80, the retained useful full-kernel
row has log2(B_Y/2^L)=28.587; the retained quotient row has 45.115.
Neither output is an optimality certificate. No native lift upper
bound follows from the formula alone.

Native digit rows are not made uniformly small by their common content.
For even h>=4, N=2h, L=floor(3N/4), take the parity word odd except
at h+2,...,2h. Rows k=2h+1,3h+1 and columns i=h,2h contain

    [1,        1]
    [3^(h-1), 1].

Both full rows have gcd one. Its cross-ratio 3^(h-1) is invariant
under every nonzero rational row and column scaling. If the scaled
entries are nonzero integers of height H, that ratio is at most H^2,
so H>=3^((h-1)/2). The first tests h=4,12,40 use fully realized
ordinary parity words. No cofinal occurrence for one source is asserted.
A direction may still be cheap even when entries cannot all be cheap.

## Nonunit local companions

The first twelve native digits of original 27 are

    1,1,0,3,3,3,3,3,0,9,0,27.

Their unique order-six monic recurrence, in primitive integral form,
is (-255,9,3,162,-201,27,94). Its companion determinant has absolute
value 255/94, introducing primes 5,17,47. Original 703 similarly
gives (-279,189,63,18,6,3,1), with determinant 279 and prime 31.
Original 837799 gives (-813,93,-333,253,-37,109,-85,93), with
determinant 271/31. The exact Hankel matrices are invertible; the
recurrences are local and are not asserted to continue.

Conjugation preserves determinant, so these companions cannot become
integral unimodular by a 2,3-unit basis choice. The integral reversible
balancing of L8198 does not extend automatically. A repair would price
saturated lattices at the extra primes in only the desired direction.
These explicit companions are the first test; no bound on their growing
index costs is available.

## Exact block decoding

For a b-bit block with s odd bits, let its native offset be W in
2^b n'=3^s n+W. Then

    W/3^s=sum_(j:epsilon_j=1) 2^j/3^(number of ones through j).

This rational value identifies the block. For a nonzero block the
numerator W is a 3-unit, so its reduced denominator identifies s.
The smallest 2-adic order identifies the first odd position. Subtract
its term and continue; the zero value identifies the all-even block.
Thus a fixed linear recurrence for W(w_l)3^(-S_((l+1)b)) determines
the next block from finitely many preceding blocks, after multiplying
by the appropriate known power of three. It forces eventual periodicity
of the block word. The all-parity chart uses b=1 and requires no block
regularity hypothesis. The finite evidence checks the analogous block
injectivity at the literal carries for all three control maps.

## Counting and coherence do not supply the source estimate

There are 2^J binary classes modulo 128^J, but this alone says nothing
about their smallest positive member. Base-128 classes with digits
only zero and one have exactly that count, are nested, and retain the
integer one forever. For the actual paired system, escape of the least
positive admissible source is already equivalent to extinction of all
fixed positive sources: bounded minima give one bounded source at
arbitrarily large depths and hence at every depth. The native coset
and all conductor guards remain additional requirements.

The exact coherent source identities

    sigma_(N+1,M+1)(X A)=sigma_(N,M)(A),
    sigma_(N,M+1)(A)=sigma_(N,M)(A)/Q

(the second only on the smaller new kernel) also hold for
Q y'=P y+d, P=243,Q=128,d=(-P y) mod Q in {0,...,127}.
Every positive integer source has an infinite increasing trajectory.
Its digits cannot be eventually periodic: a repeated expanding period
would force (P^p-Q^p)y+B=0 with positive left side. Thus fixed-source
integrality and nesting alone do not imply eventual recurrence.
The native digit rule is essential; this larger digit alphabet is not
a Collatz counterexample. No rational-base literature theorem is used
as a missing arithmetic bound.

## The two-functional finite tests

The evidence keeps literal integer rows from fixed original trajectories,
then checks every kernel equation, source value, Gamma, full original
lift, gcd and normalized-price inequality. These are constructed upper
prices, not minima. The first five prefixes below are distinct.

| Original | N | joint rank | log2(B_Y/(2^L abs(Gamma))) | log2(mu_N/R_N) |
| --- | --- | --- | --- | --- |
| 27 | 24 | 2 | 10.330 | 7.307 |
| 703 | 48 | 2 | 10.126 | 6.879 |
| 837799 | 48 | 2 | 27.463 | 23.640 |
| 837799 | 80 | 2 | 21.340 | 19.284 |
| 63728127 | 80 | 2 | 34.067 | 31.703 |

The retained primitive short-chain originals of L5198, at r=8 and 12,
are 3832445420437052149982714874822651 and
74402956057151348434456331992187273211. Their N=64 useful-row prices
have logarithms 115.902 and 129.889. These are the original sources,
including their initial 86-step approach, not a restart at the boundary.
The earlier paired originals 17460369449073319,
105146315335394367771739, and 355984186755536391139562587, at N=48,
have price logarithms 56.152,87.502,99.512. The r=12 short-chain row
and last paired row have A=B=0, explicitly recorded without inventing
nonzero primitive content.

The 2^127-1 prefix at N=32 has joint rank one. This fits its finite
all-odd segment, not an eventual recurrence assertion. Literal positive
3x-1 cycles at 5 and 17 and 5x+1 cycles at 13 and 17 have rank zero.
Their period affine data (P,Q,B) are respectively (9,8,-5),
(2187,2048,-2363), (125,128,39), (125,128,51). They are allowed by
the algebra, which concludes eventual cyclicity only.

For odd multiplier m and actual carry c=plus or minus one, the correct
identities are 2Y'=mY+d and c(g'-mg)=-(m-1)d. The finite checks use
these constants. The positive-three height margin is
log2(3/2)<theta<1; the corresponding five-map interval
log2(5/2)<theta<1 is empty. L6000 is consumed only at its native
positive-three scope. No finite five-map trace is a divergence claim.

## The real-only version is false

Prescribe epsilon_j=0 exactly at j=2^k for k>=1, and one otherwise.
Set g_0=1, g_(j+1)=3^(1-epsilon_j)g_j, d_j=epsilon_j g_j, Y_0=1,
and 2Y_(j+1)=3Y_j+d_j over the positive rationals. Then g_j grows
only polynomially, and

    C_j=Y_j(2/3)^j=1+(1/3)sum_(h<j)d_h(2/3)^h

converges to a finite positive limit. Nevertheless n_j=Y_j/g_j tends
to infinity. The word is aperiodic. Rank at most one cannot hold on
all large scales of any increasing sequence with consecutive ratio
at most 5/4: otherwise L8196 and the digit decoder would force
periodicity. On every remaining rank-two scale, the price lower bound
forces all Gamma-useful normalized bills upward. Thus the analogue of
BQ that assumes only this real normalization and digit update is false.

This rational path becomes nonintegral at time two. Its compatible
2-adic word cannot come from a fixed positive ordinary integer. Following
the zero at 2^k, the block starting at j=2^k+1 has ell=2^k-1 odd steps.
On an ordinary native trajectory this forces

    2^ell | n_j+1,       n_j+1 <= (3/2)^j(n_0+1),
    n_0+1 >= 2^ell(2/3)^j.

The last bound tends to infinity, a contradiction for one n_0. Finite
positive realizers of word lengths 16,32,64,128 are retained and replayed.
They are different sources. The counterexample pins the missing input
at simultaneous ordinary integrality from the unchanged original; it
refutes neither L8200 nor the original paid useful-row estimate.

The first test of a stronger arithmetic repair must therefore retain
that integrality, the unbounded native digits, all affine offsets, and
the chosen direction's complete price. Repeating a larger finite census
or dropping the lift does not establish the needed cofinal bound.
