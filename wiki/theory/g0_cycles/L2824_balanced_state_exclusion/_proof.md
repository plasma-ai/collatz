---
name: theory/g0_cycles/L2824_balanced_state_exclusion/_proof
desc: "The specified balanced state families are excluded as ordinary sources by factor complexity and integer spacing, conditional on an explicit logarithmic estimate."
tags: []
sources: []
created: 2026-10-28T23:34:10Z
updated: 2026-10-28T23:34:10Z
---

# theory/g0_cycles/L2824_balanced_state_exclusion/_proof

***

The logarithmic estimate is the explicit input described in
[[theory/g0_cycles/L2823_ordinary_transfer_isolation/_proof|the transfer-isolation proof]].
Its source warrant is not raised here.

## Claim

None of the following words is an ordinary positive cycle word:

- L2818's `UV`, for every odd prime number of blocks r >= 3, with the
  specified least contracting count and greedy ordering;
- either source U or V in L2819's specified family r = 2^k >= 8;
- L2820's `UV`, for every odd prime r >= 3, with its specified greedy
  ordering.

An explicit cutoff for the argument below is actual odd period K = 4096.
All 91 source words of these families below the cutoff pass an exact
repeated-window exclusion; the largest has K = 4020. The infinite tail
uses no conjectured irrationality measure or unspecified complexity
constant.

## 1. Integer window separation

Let x_i and x_j be two different odd phases of one ordinary cycle. If
their next n exponent letters agree, with sum S, then the two forward
binary parity words agree for at least S+1 bits, including the next odd
bit. Thus 2^(S+1) divides x_i-x_j. One may also see this directly from
the affine n-step equation: the final phases are odd, so their difference
is even, and the multiplier 3^n is odd.

In particular, if 2^n > M, where M is the largest odd phase, every
cyclic factor of n exponent letters is different. Consequently its
factor complexity p_w(n) equals K. The use of n instead of S is
deliberately conservative: every exponent is at least one. No average
clock has been substituted for an individual window clock.

## 2. The balanced block coding has p_w(n) <= (15/2)n + 630

For either dictionary write the target block multipliers as sigma_P < 1
and sigma_N > 1, and let

    alpha = log(sigma_N), beta = -log(sigma_P),
    eta = sigma_P/sigma_N.

Both dictionaries satisfy, by exact rational comparison,

    sigma_N < sigma_P^(-2), sigma_P^(-1) < sigma_N^2,
    eta^4 > 1/16, sigma_N < 2.

Before a block kind is exhausted, the greedy log-prefix walk takes step
-beta at a nonnegative height and +alpha at a negative height. It stays
in [-beta,alpha) and is rotation by alpha on a circle of length
alpha+beta. Its P/N coding has at most m+1 factors of m blocks: the
partition endpoints for m consecutive symbols are at most m+1 points
on this circle. Adding the alternating source-state colour gives at most
2(m+1) factors.

The retained count choices give a final log multiplier in
(-4(alpha+beta),0). After a kind is exhausted, the remaining suffix is
monochrome. If it consists of P blocks, its length ell obeys

    ell*beta < alpha + 4(alpha+beta) < 14*beta.

If it consists of N blocks, ell*alpha < beta < 2*alpha. Thus in all
cases the forced suffix has fewer than 14 blocks. There is just one such
suffix and seam in U or V, and at most two in UV. The latter is a doubled
base block list with continuous alternating state colour, because r is
odd. At most 2(m+14) starting positions of cyclic m-block factors meet a
suffix or seam. All other factors belong to the coloured rotation
language. Hence the number of labelled m-block factors is at most

    2(m+1) + 2(m+14) = 4m+30.

Every source block has between 8 and 15 exponent letters. An n-letter
factor is determined by at most m = ceil(n/8)+2 labelled blocks and
its starting offset, of which there are at most 15. Therefore

    p_w(n) <= 15(4m+30) <= (15/2)n + 630.

The bound is intentionally loose. The n used below is much smaller than
the source word, so factors never need more than one traversal. The same
count also remains an upper bound when the bad-start estimate exceeds
the number of positions.

## 3. An ordinary member would have spread less than 2^56

Put L = eta^4 and U = sigma_N. All boundary prefix multipliers lie in
[L,U], including the monotone exhausted tail, and the total Lambda lies
in (L,1). Every cyclic segment product is therefore in [L^2/U,U/L].

Write the two target block maps as z -> sigma_B*z + kappa_B. The exact
constants obey max(kappa_B)/min(kappa_B) < 8. Expanding the fixed-point
sum at each target block boundary yields

    z_max/z_min < 8 U^2/L^3 < 2^17.

Both block kinds occur. A minimum target boundary cannot be the output
of the expanding N block. If it is the output of P, its input is at
least the minimum, so z_min >= kappa_P/(1-sigma_P) > 1. This last
inequality is checked from the displayed rational constants.

The source boundary maps are (z+5)/2, (z+3)/4, or 4z +/- 3. At z>1
all are between z/4 and 7z. Thus the ratio of source boundary maxima
and minima is less than 28*2^17 < 2^22.

Every within-block source prefix has at most 15 letters and clock at
most 24. Its affine map a*x+c has

    2^(-24) <= a < 2^9,   0 <= c < 2^9.

The upper bounds follow by replacing every exponent by one, which gives
a=(3/2)^j and c=(3/2)^j-1; the lower bound uses 3^j >= 1. On a
hypothetical ordinary source each boundary x is an integer >=1, so
a*x+c < 2^10*x. Hence the ratio of the largest and smallest *whole
source phases* is less than 2^34*2^22 = 2^56.

This is a bound on a single admitted ordinary source. It does not assert
that a normalized rational source has integer spacing.

## 4. The explicit infinite tail

Direct iteration in the shared evidence's `util/structured.py` checks every odd positive start at
most 33000 reaches 1. Thus any nontrivial ordinary cycle has minimum
above 33000. The held printed linear-form input, with the floor
qualification in L135 Part C, applies:

    Lambda_log = A log 2 - K log 3
               > exp(-13.3(0.46057 + log K)).

The ordinary product identity and log(1+t)<t give

    x_min < K/(3 Lambda_log) < 2^8 K^14.3.

The second constant is deliberately weaker than L135's certified
c_3 < 7.26. Combined with the spread bound,

    M < 2^64 K^14.3 < 2^64 K^15.

Set b=ceil(log_2 K) and n=64+15b. Then 2^n>M, so Part 1 requires
p_w(n)=K. But Part 2 gives

    p_w(n) <= 1110 + (225/2)b < K       (K >= 4096).

At K=4096 the upper bound is 2460. For b>=13 it is less than
2^(b-1), first at b=13 and thereafter by doubling versus linear
growth. This proves the strict comparison throughout the tail.

The displayed linear-form estimate is an explicit hypothesis of this claim. Its
statement and proof reference were read in the held Simons--de Weger
transcription, Lemma 12; Rhin's underlying theorem is not re-proved
here. This calculation does not claim new independent warrant for it.

## 5. Complete finite prefix and controls

If r>=256, either odd-list source has K>=16r>=4096. For smaller r,
the shared evidence's `util/structured.py` checks every odd prime r>=3 and keeps exactly the
sources of K<4096. For even lists, r>=512 gives K>=8r>=4096, so the
six powers 8,16,32,64,128,256 cover the finite prefix, for both U and V.
There are 91 such source words. At each, exact rotated carries give
the diameter H; the checker finds n such that every n-letter factor
has 2^(S+1)>H, and verifies p_w(n)<K.

The positive 3x-1 and negative unit controls do not satisfy the positive
unit hypotheses used in Part 4. The multiplier-five controls do not
satisfy these block identities or the multiplier-three linear form.
Changed-forcing integer examples remain valid: multiplying a rational
cycle by q multiplies its diameter by q and removes the asserted unit
spacing contradiction. Arbitrary unbalanced block lists have not been
shown to satisfy the complexity or spread bounds above.
