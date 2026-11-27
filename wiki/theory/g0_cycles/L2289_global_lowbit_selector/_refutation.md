---
name: theory/g0_cycles/L2289_global_lowbit_selector/_refutation
desc: "Two sparse near-critical rational cycles pass every pair and canonical lowbit triangle test."
tags: []
sources: []
created: 2026-10-26T22:19:00Z
updated: 2026-10-26T22:19:00Z
---

# theory/g0_cycles/L2289_global_lowbit_selector/_refutation

***

The claim being refuted is
[[theory/g0_cycles/L2289_global_lowbit_selector/_index|L2289]]. A
counterexample defeats the statement itself.

## The two cycles

Both words are held in `evidence/assets/refuting_words.json` as
exponent runs. A word (a_0,...,a_305) determines the unique rational
solution of x_(i+1)=(3x_i+1)/2^(a_i), indices modulo 306, namely
x_0=C/(2^485-3^306) with C the usual cycle numerator. The replay
checks that each exponent is literally v_2(3x_i+1), that the orbit
closes, that the 306 states are distinct and that no proper rotation
of the word equals it. All states are positive odd localized
rationals with one common denominator d prime to six; d has 476 bits.

W1 consists of 264 exponents in {1,2}, namely 237 ones and 27 twos,
followed by 42 exponents in {3,4,5,6}. Its minimum is x_0, about
1431.14. Its least pair norm is about 2.3606. Its least canonical
triangle norm is about 1.2844, at indices (13,8,5) in increasing u
order with coefficients (-4,5,-1). W2 differs from W1 at 20 positions;
it was reached by adjacent swaps and unit transfers that preserve K
and the exponent total. Its minimum is x_0, about 1257.75. Its least
pair norm is about 3.1120, and its least canonical triangle norm is
about 1.6191, at (12,7,1) with coefficients (-8,9,-1). The decimals
describe the exact comparisons the replay makes; they are not inputs.

On both words all 46665 pair differences are nonzero with
strip23(n_i-n_j)>=d, and all 4728720 canonical triangle values are
nonzero with stripped numerator at least the common denominator. Hence
every pair and canonical lowbit circuit has norm at least one. Both
cycles are primitive, positive and have minimum above one, so they
satisfy every hypothesis of L2289 and neither alternative of its
conclusion.

## A larger bounded family

On W2 the replay also checks every primitive zero-sum vector b with
three nonzero entries in [-3,3], up to sign, on every triple of
states, in odd coordinates. All 42558480 values are nonzero, and every
norm is at least one. Equality occurs: a_3=2 and a_4=1 give

\[
 3x_3-x_4-2x_5=3x_3-\frac{3x_3+1}{4}-\frac{9x_3+7}{4}=-2,
\]

of norm one. Such row relations hold on every orbit with the same
local exponents, so they can never certify nonintegrality.

This is not a failure of every bounded family. Both words have exact
four-point certificates in the constant-and-lowbit kernel; the
[[research/g0_cycles/dyadic_hole_lifting/lowbit_circuits|circuit analysis]]
gives their coefficients and their decomposition into a pair and a
triangle. W2 also has 2x_1-5x_5+3x_305 of nonzero norm below 1/3.
The replay checks these scope witnesses and the exact zero
3x_0-5x_1+2x_2=0 on each word. The refuted statement and the
height-three enlargement remain false; a larger uniform selector is open.

## Why the cycles exist

The product of the rows gives
sum(log(1+1/(3x_i)))=485 log 2-306 log 3, about 0.0010222. So the
states are large on average. The words put few states near the
minimum: a climb by runs of exponent one separated by single twos,
then a steep descent. Long runs at small states are avoided because
of an exact identity. If a_0=...=a_(r-1)=1 and a_r>1, then
v_2(x_0+1)=r+1 and x_(j+1)-x_j=(3/2)^j(x_0+1)/2 for j<r.
Each of these r pair differences has norm

\[
 \frac{x_0+1}{2^{r+1}\,3^{v_3(x_0+1)}},
\]

which is below one whenever x_0+1<2^(r+1)3^(v_3(x_0+1)). The words
were found by sampling such shapes and then improving them by local
exchanges; the search records are not evidence, and the replay checks
the final words from scratch. The research page distinguishes the
tested failures from the unproved heuristic for further bounded families.
