---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/return_words
title: Inverse return words and the unresolved source phase
desc: Finite dictionaries give actual reciprocal summability, expanding words have fractional forcing moments, and source 27 locates the missing conversion in an exact integer phase remainder.
tags: []
sources: []
created: 2026-10-27T15:31:26Z
updated: 2026-10-27T17:19:46Z
---

# Inverse return words and the unresolved source phase

***

This route gives finite-dictionary bounds and formal-language moment
estimates, but does not prove L528. On a general divergent positive ternary
orbit, [[theory/g2_divergence/L4706_drop_charged_occupancy/_index|the unrestricted occupancy bound]]
already supplies real forcing convergence. What these word counts do not
supply is a useful arithmetic image estimate with the residue phase of one
original integer retained. All results here are author-recorded.

## A finite dictionary pays its phase errors

For a binary block w write
`q(w)y=p(w)x+B(w)`, with p=a^(odd count), q=2^(length), a=3 or 5.
Let D be a finite dictionary, m=|D|, and
`sigma=sum_(w in D)1/p(w)`. The
[[theory/g2_divergence/L4704_finite_inverse_dictionary_summability/_index|finite-dictionary theorem]]
shows that a distinct positive integer trajectory concatenated from D,
with sigma<1, has

$$N(X)\le k+X\sigma^k+m^k.$$

Here N counts its block endpoints at most X. The m^k term pays one integer
rounding error for each inverse word. Optimizing k gives sublinear endpoint
count, summability of every state reciprocal, and convergence of the normalized
forcing S. The proof uses one set of distinct ordinary integers.

For blocks `1^d 0^e`, exact finite tests give:

| Map | d choices | e choices | sigma | Counting exponent |
| --- | --- | --- | ---: | ---: |
| Ternary | 1,2 | 1 | 4/9 | 0.4608454 |
| Ternary | 1,2 | 1,2 | 8/9 | 0.9216908 |
| Ternary | 2,3 | 1 | 4/27 | 0.2663196 |
| Ternary | 1,2 | 1,2,3 | 4/3 | criterion unavailable |
| Quinary | 1,2 | 1 | 6/25 | 0.3269156 |

The same conclusion for the quinary dictionary is compatible with divergence;
S convergence is not a divergence exclusion. Signed cycles repeat states.

An unpriced extension in even-run length loses the inverse restriction.
For depth-one blocks `10^e`, e=1,2,3,4, their k-block inverse image classes
cover all units modulo 3^k. Indeed for any unit endpoint y two choices of e
make `(2^(e+1)y-1)/3` integral. These e values differ by two, and the two
predecessors differ by one modulo three. At least one remains a unit, proving
the recursive lift to every k. Positive odd y has a positive odd predecessor
of depth one by the same formula. These blocks contract forward, so this
does not construct a divergent orbit. It shows precisely why a residue-only
argument has forgotten expansion and height. Deduplicating one-step residues
does not justify multiplying a reduced pressure: maps agreeing on one digit
can act differently on later digits.

## Unsummable formal fixtures excluded by the finite theorem

Take depth-one/two blocks with one following zero, whose multipliers are
3/4 and 9/8. For gamma=0 or 9/10 construct
`P_j asymp (1+j/100)^gamma`. At step j, choose multiplier 3/4 if the
result is at least the target, otherwise choose 9/8. The target grows by
less than 9/8 per step. Induction keeps the unswapped multiplier between
the target and 3/2 times the target. For rational gamma the comparison
uses integer powers, not approximate logarithms.

Any disjoint adjacent mixed pair may be swapped: its total product is
unchanged, and its intermediate product changes by a factor at most 3/2.
Thus arbitrary such choices preserve the comparison. The forcing increments
per block are `(1/3)/P_j` or `(5/9)/P_j`, giving

$$S_j\asymp j^{1-\gamma},\qquad P_j(1+S_j)\asymp j.$$

All block heads are present-dominated with depth at most two: the next head
is at least two bits away and its depth is at most two; depths inside runs
only decrease. Consequently these are formal H2+DIV* tapes with S unbounded.
The gamma=9/10 example even meets the general polynomial upper growth
exponent 1/9. If an ordinary positive source realized one complete tape,
its orbit would diverge and hence be distinct; L4704 would force S to
converge, a contradiction. Source zero is also impossible since the tape
has odd bits. This excludes the specified classes, with no all-H2 reduction.

The explicit 2048-depth choices and four finite cone polynomials are retained
in `evidence/assets/critical_words.json`. At 20 and 32 paired blocks the
gamma=0 gains are approximately 16.33154 and 80.41599 bits; the gamma=9/10
gains are 51.13498 and 84.82109. These finite image certificates support the
construction's first test. The infinite exclusion follows from L4704, not
an extrapolation of those numbers.

## Expanding first-return code

Let C be the set of words with terminal multiplier `P=p/q>1` and all
proper-prefix multipliers at most one. For ternary words, `1<P<=3/2`.
At a positive real start x, every intermediate state is smaller than the
endpoint: `x_t=P_t(x+S_t)<=x+S_end<P_end(x+S_end)`. In particular an
actual endpoint exceeds its start.

Every hypothetical divergent positive ternary orbit has P tending to
infinity by reciprocal summability and x_L=P_L(n+S_L). After any fixed
prefix its relative multiplier is therefore unbounded, so its complete
tape parses into infinitely many first-crossing words. The weaker
subsequence conclusion also follows from L4702 and distinctness.

For a word put R=B/p. The
[[theory/g2_divergence/L4705_expanding_return_fractional_moments/_index|expanding-return moment theorem]]
proves

$$\sigma_C=\sum_{w\in C}\frac1{p(w)}<1,\qquad
J_1=\sum_{w\in C}\frac{R(w)}{p(w)}=\infty,$$

but J_eta is finite for every 0<eta<1; in particular J_(1/2)<13.
The quinary half moment is infinite. Fair bits in that proof encode formal
word weights only, not the distribution of an actual integer's selected words.

The exact dynamic program aggregates by length and odd count, storing both
word count and sum of affine numerators. At length t, adding an odd bit sends
`B_sum` to `3 B_sum+2^t count`; an even bit leaves it unchanged.
Crossings terminate immediately. Through length 512, the rational pressure
sum plus the exact tail bound gives

$$0.5171605431900<\sigma_C<0.5171605432021.$$

For a surviving prefix of multiplier P, the remaining pressure is at most P.
Thus the tail bound is exactly
`sum_(live o) count(o)*3^o/4^512`. The decimal interval above is rounded
outward from rational quantities, which the evidence recomputes.

Finite raw moments through lengths 32,128,512 are approximately
0.95116, 3.31103, 12.41370. Additive square-root majorants through length
256 are approximately 1.29683 for the ternary code and 26.94706 for the
quinary code. The majorant sums the square roots of the individual forcing
increments; it is not equal to the square root of their sum. Its coefficients
are computed exactly in Q(sqrt(2),sqrt(a)). Infinite conclusions come from
L4705's proof, not these finite values.

## The shallow-return filter leaves the raw-moment obstruction

Bounding every odd run by V makes the first raw moment finite. In L4705's
proof, the contribution of an odd increment at step j is at most 1/4 times
the probability that the prefix is allowed. The probability of avoiding V+1
consecutive ones is at most
`(1-2^(-V-1))^floor(j/(V+1))`, by disjoint chunks. This is summable.
For V=2,3, the raw sums through length 128 are approximately 0.2367571
and 0.3232269. A global run bound is stronger than H2.

For a pd start of depth at most V, the necessary envelope is
`3d_h<=3V+2h`. For V>0 this envelope alone is not a pd certificate unless
the initial depth is also fixed. For V=0 it forces an initial zero and is
the actual depth-zero pd condition. Every finite safe word can be completed
with zeros and a sufficiently late depth-two/three tail to obtain formal
H2+DIV*. No ordinary integer realization follows.

Even restricting the return code to such depth-zero pd starts leaves J_1
infinite. Force K initial zeros. The chance that a later run violates
`3d_h<=2h` is at most
`sum_(h>=K) 2^(-floor(2h/3)-1)`, which tends to zero with K. The probability
of ever crossing after those zeros is at most 2^(-K). For sufficiently large
K there is therefore positive probability of a safe path that never crosses.
It has infinitely many zeros almost surely.

Tilt the fair measure by the multiplier P. The resulting bits have odd
probability 3/4 and positive logarithmic drift. From any sufficiently late
safe prefix ending in zero, the probability under this tilted measure of
a future envelope violation is uniformly less than 1/2: use the same
geometric union bound with 3/4 in place of 1/2. Conditioning the next bit
to be odd changes the bound by only a fixed factor. Crossing occurs almost
surely under the tilted measure. Starting at multiplier z, the explicit
change of measure on terminal words gives

$$\mathbb E_{\rm fair}[1/P_\tau;\text{safe crossing}]
=z\,\mathbb E_{\rm tilt}[P_\tau^{-2};\text{safe crossing}]
\ge (2/9)z.$$

The next odd forcing increment consequently contributes at least 1/18
on each sufficiently late live safe prefix ending in zero. The sum of the
probabilities of those prefixes is infinite, since the safe noncrossing
event has positive probability and infinitely many zeros. Tonelli proves
divergence of the restricted raw moment. The fractional bound still applies
to this subset. This is a formal-language obstruction, not a divergent orbit.

## Exact finite-height phase and the open conversion

For w in C, or a concatenation of k C words, let r be its least positive
source residue modulo q. It is nonzero: source zero never has an odd bit.
The least positive endpoint is `y0=(p r+B)/q`. All positive integer endpoint
realizations are exactly y0+p*j, j>=0. Thus

$$N_w(X)=\max\left(0,1+\left\lfloor\frac{X-y_0}{p}\right\rfloor\right).
\tag{1}$$

The density term X/p omits a phase error. Source 27 refutes discarding it
even in a bound on distinct endpoints. Its first fourteen expanding endpoints
are

`27,41,62,71,107,161,242,350,395,593,890,1079,1619,2429,3644`.

At X=4096, k=14 there is at least one endpoint, whereas
`4096 sigma_C^14<0.401`. At X=2048, k=12 the endpoint 1619 exists, whereas
`2048 sigma_C^12<0.750`. This is one actual positive history, not a family
of changing finite realizers.

All sources 1 through 4096 are replayed in the evidence. Nonreturn is certified
only by a complete repeated-state cycle of multiplier below one, never a
timeout. There are 838 such nonreturns, and the maximum occurring first-return
length is 76. Grouping all realizations by exact word independently checks
(1) for X=128,512,2048,4096 and k=1,2,4,8. At X=4096,k=8 there are 90
source paths to eight distinct endpoints, with total positive per-word floor
remainder approximately 89.5346.

Along one hypothetical actual sequence, with return starts X_j and relative
forcing R_j, the exact identity is

$$\frac{n+S_{\rm end}}{n+S_{\rm start}}=1+\frac{R_j}{X_j}.$$

Since the terms are nonnegative, S convergence is equivalent to
`sum_j R_j/X_j<infinity`: convergence of the product is equivalent to
convergence of the sum, using the elementary logarithm bounds once terms
are small. The finite formal sum `sum_w R(w)^eta/p(w)` does not imply
this source-selected series by itself. On an actual divergent positive
ternary orbit, the series nevertheless converges by L4706. Thus a second
proof of that convergence is not a missing input to the image sketch.

The finite dictionary pays its phase errors as m^k. No uniform replacement
for the integer phase term in (1) is supplied by the infinite formal code.
In particular, for a prefix with q>n, y0 is exactly the actual endpoint,
whereas the real forcing remainder is sublinear in that endpoint. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/phase_and_descent|phase distinction]]
and the [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/paid_support|paid image construction]]
state the remaining arithmetic obligation. Summability alone does not
exclude the cofinal shallow returns.
