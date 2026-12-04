---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/reverse_payment
desc: "Actual early-anchor ancestors, a broadened known guard, exact finite certificates, and the remaining unbounded-excursion input."
tags: []
sources: []
created: "2026-10-28T20:15:00Z"
updated: "2026-10-28T20:15:00Z"
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/reverse_payment

***

## Original price and an exact early anchor

Keep the original of L5511, with

    N=N0+DN*j, N0=181549864782, DN=2*3^23, j>=0,
    X=2^N, n=(2^36*X+17*2^30)/3^23-5, R=n+1.

The rank equality holds because n is positive odd and divisible by three.
Every original has the native 34-letter prefix

    W=(110)^10 0111,
    T_W(n)=(3^23*n+C)/2^34=4X-5,
    C=366562937207.

This is before L5511's common terminal source 3^A-10. Its legality follows
either from L5511's prefix or directly from n modulo 2^34. An inverse word
from this anchor with k odd inverse letters and s total letters has the form

    b=(2^s*(4X-5)-c)/3^k.

If it is a legal positive integer and b<n, then rho(b)<=b+1<R and its native
orbit meets the original at clock 34. This pays under the same H(R). Choosing
a backward branch selects a donor, not the future bits of the source.

The exact search uses accelerated odd inverses (2^a*x-1)/3, a>=1. Each is
a-1 inverse E steps followed by one inverse O. Its integrality is tested on
the actual X=2^N modulo a sufficient power of three. It is native when
reversed, since the O predecessor is odd and every E predecessor is even.
The branch label c obeys c'=2^a*c+3^k. Trailing inverse E steps alone cannot
create a smaller odd ancestor and are omitted.

For a fixed witness, b is an affine function of X. Positivity and b+1<R are
proved by exact rational comparisons at X=2^1024 and nonnegative slope of
the price gap. All originals have N>=1024. No approximate evaluation of
the enormous original is used.

## A recovered guard, with the actual merger trimmed

For every positive integer n=1275 modulo 1296, put b=(64n-33)/81. Then b is a positive odd
integer below n, and

    T_1101(n)=(27n+23)/16,
    T_1111011100(b)=(2187b+2363)/1024=(27n+23)/16.

At n=1275,b=1007 both words are native and the common value is 2153.
Increasing n by 1296 increases b by 1024, preserving the two native words.
Also n is divisible by three, so rho(n)=n+1 and rho(b)<=b+1<R.

The earlier corpus guard n=1275 modulo 5184 and b=(64n-33)/81 is the same
mechanism. Its longer meeting includes a shared suffix. Here the merger is
trimmed to source clock 4 and donor clock 10, and legality gives the larger
class modulo 1296. In L5511 every n is 11 modulo 16, and exact reduction of
its defining quotient modulo 81 gives

    n=60 modulo 81 iff j=25 modulo 27.

The numerator is reduced modulo 3^27 before division by 3^23. The exponent
period DN*27 preserves that quotient. This gives an infinite originally
priced family, not just j=25.

## First tests and the price-ceiling repair

the retained reverse-tree checker first exhausts inverse words from 4X-5 with k<=24 and
s<=40, using the common X residue modulo 3^24. It visits 216793 nodes and
finds no coefficient smaller than 2^36/3^23. The best node is exactly n,
at (k,s)=(23,34), and is divisible by three. The negative integer inverse
germ was also tested through 24 odd steps; it supplies no missing discount.
The general cycle-potential explanation is already in L5483 and L5253.

The next test retains the actual higher ternary digits. For j=0,...,39, an
odd-inverse-checkpoint coefficient ceiling 32 produces cheaper ancestors at
j=7,23,25,33. The coefficients are measured relative to X, not to the changing
state or a reset rank. The word found for j=25 is the guard above.

The repair increases the checkpoint ceiling to 512 for j=0,...,399 and
precision 192. It finds 47 positive originally affordable ancestors. Every
unsuccessful search exhausts its permitted tree: no precision or node cap
is reached. The separate native replay in the common evidence checks all
47 words, all coefficient identities, positivity, and unchanged-R prices.
The largest search has 7581 nodes. The guards from these witnesses, after
removing contained ternary cylinders, cover an exact natural-density

    6388519573/94143178827 = 0.06785961184441958...

set of j. This is the density of this finite collection of sufficient
guards, not a density theorem about all reverse certificates. A witness
with k odd inverses extends to j modulo 3^max(k-24,0), using
v3(2^DN-1)=24. The finite sample rate 47/400 is descriptive only.

For j=0 the further repair uses ceiling 8192 and precision 256. Its 45943
nodes still contain no cheaper ancestor. All permitted nodes are resolved:
15346 end at a multiple of three and 2007 are stopped by the coefficient
ceiling. No precision leaf remains. Thus it excludes this particular
bounded-coefficient supplier for this actual original, but not all inverse
ancestors: a route may pass through a larger coefficient before returning,
or may use a later forward meeting. Intermediate E letters can have up to
3/2 times the coefficient of the following O checkpoint; the ceiling is
on O checkpoints, not every intermediate native letter.

## Finite-catalogue boundary

[[theory/models_computation/source_elimination/L10017_mixed_finite_guard_obstruction/_index|The exact inverse-cut obstruction]] proves that a finite
catalogue of these words, even combined with a finite binary formal
catalogue, cannot cover every original. Its proof retains the complete
finite cut and the argument for all later inverse depths.

## Remaining input and controls

Universal early reverse payment would need an actual-positive-integer theorem
that supplies an inverse ancestor below the original n despite arbitrarily
large possible coefficient excursions and unbounded ternary guard depth.
Neither the search nor the cut proves that every integer has such an ancestor;
Collatz itself would not require an ancestor at this particular early meeting.
Alternatively one can move the meeting along the actual future and use
literal payment or canonical rank descent. A finite catalogue barrier does
not prohibit either repair or a parameter-dependent arithmetic construction.

The explicit guard uses 3x+1's native constants and both integrality tests.
At n=1275,b=1007 the 3x-1 words differ and their values at clocks 4 and 10
are 239 and 79. For 5x+1 they are 1993 and 123. Thus the guard is not a generic
payment assertion for the positive control cycles. The negative 3x-1 cycle
is used only to analyze inverse obstructions; it is not discarded.

No new K standing is claimed. General entry, every-j PAY, pointwise unblocking,
unbounded center payment, and the three block exclusions all remain open.
