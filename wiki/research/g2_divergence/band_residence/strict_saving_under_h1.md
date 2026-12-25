---
name: research/g2_divergence/band_residence/strict_saving_under_h1
title: A strict saving for the exponent of L13495 under H1
desc: |
  A report that rows of distinct successive iterates below 2^B with depth
  fraction a hold at most 2^((g(a) - eta(a)) B) values, so that a
  divergent orbit with H1 has residence exponent at most s* - eta(2/5),
  with an unknown eta. Also a bound below 1/2 under a hypothesis on
  heights, and the limit 0.56913... of the four-piece count behind both.
  A second reader judged that the four clauses stand. Not effective.
tags: []
sources: []
created: 2026-12-04T02:40:55Z
updated: 2026-12-24T10:51:36Z
---

# A strict saving for the exponent of L13495 under H1

[[research/g2_divergence/band_residence/_index|..]]

***

**This page holds one report: under H1 the exponent `s*` of L13495
can be lowered by a positive amount of unknown size. A second reader
judged that it stands. It does not reach the exponent `1/2`.**
[[research/g2_divergence/band_residence/_index|The index of this folder has the notation, what the corpus proves, and what a report is here]].

## Under H1 the exponent of L13495 can be lowered strictly

This section uses the shortcut map T. It cites results of
[[theory/g1_tower/L13495_h1_residence_exponent/_proof|L13495's proof page by their numbers there: Lemma 1 (b) on parity words, Lemma 2 on runs of odd values, Lemma 3 on the count of pd times, and Lemma 5 on the price of windows]].

**Rows.** A **row** is an integer `B >= 1` with N consecutive values
`x_b, ..., x_(b+N-1)` of one orbit of T that are pairwise distinct and
lie in `[1, 2^B)`. The rows of a sequence may come from different
orbits. For a real a, a sequence of rows satisfies the **depth
condition at a** when, for every fixed integer `d >= 1`,

    liminf_i (1/N_i) #{t in row i : 2^d divides x_t + 1} >= a.

`2^d` divides `x_t + 1` exactly when `d_t >= d`. For `0 < a < p` put

    q_a = (p - a)/(1 - a),    g(a) = (1 - a) H2(q_a),
    e(y) = 1 - log2(1 + (1 - 2y)^4).

Here g is the function g of the remark on the weight of the score on
L13495's card, so `q_(2/5) = q` and `g(2/5) = s*`.

**(a), the strict saving.** Let `0 < a < p` with
`0 < 1 - 2 q_a < 1/sqrt 2`. There is a real `eta(a)` with
`0 < eta(a) < g(a)` such that every sequence of rows with the depth
condition at a has

    limsup_i log2(N_i)/B_i <= g(a) - eta(a).

The same `eta(a)` serves for all such sequences, and the orbits and
the starts of the rows may vary. The depth condition with `a > 0`
forces `B_i -> infinity`, because rows of bounded height have
frequency 0 at some fixed depth.

**(b), under H1.** The value `a = 2/5` satisfies the condition of (a),
since `1 - 2q = 0.2302...`. Every divergent orbit with H1 has

    limsup_{X -> infinity} log2 R_n(X)/log2 X <= s* - eta(2/5).

L13495 has `s*` on the right. The number `eta(2/5)` does not depend on
the orbit.

**(c), under a hypothesis on heights.** For a row put
`L = B + floor(B/3)`, and let u be a time of the row, chosen uniformly
among the times whose next L steps stay in the row. The **hypothesis on
heights** is that, for each fixed `eps > 0`, along the sequence of rows

    Prob( max_{0 <= k <= L} |log2 x_(u+k) - log2 x_u| > eps B ) -> 0.

If a sequence of rows satisfies this hypothesis and the depth condition
at a, for any `0 < a < p`, and `liminf_i log2(N_i)/B_i > 0`, then

    limsup_i log2(N_i)/B_i <= ((1 - a)/3) (4 H2(q_a) - e(q_a)).

If the upper limit is 0 the bound holds at once; otherwise it is
enough that the hypotheses hold along a subsequence that attains the
upper limit. At `a = 89/200` the right side is `0.49891778...`. The
source bounds it below 0.49987 by comparisons of integers. So such
rows hold fewer than `2^(B/2)` values, by a power. At this a the bound
`g(a)` alone does not give that: `g(89/200) = 0.5105...`.

**(d), the limit of the count.** Clauses (a) and (c) rest on a count
that bounds four collision probabilities separately, in Step 7 below.
Let `a = 2/5`, fix `0 < tau <= 1/3`, and put `E = floor(tau B)` and
`L = B + E`. Along `B -> infinity` there are families of words of
length L, of the kind that Step 5 calls the words of profiles, with
the following property. Let W be the number of the words, and for each
of the four pieces h of Step 7 let `pr_h(z)` be the share of the
ordered pairs of words of the piece whose numerators have sum z. Then

    liminf (1/B) log2( W * prod_{h=1}^{4} (sum_z pr_h(z)^2)^(1/4) )
        >= (1 + tau) s* - (3/5) tau >= (4 s* - 3/5)/3 = 0.56913423....

The left side is the expression that the count of Step 7 bounds from
above. So this count cannot give the exponent `1/2` from the depth
fraction `2/5`. This is a lower bound for the expression of the count.
It is not a lower bound for the number of starts below `2^B`, and it
gives no orbit.

*Report, not derived here.* A second reader judged that the four
clauses stand, as they are stated here, and found each step of the
argument below correct. Three things qualify that. The second reader
did not verify the proof of the published theorem that the argument
imports, which is
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|the finite-place rational Subspace theorem, as the library holds it from Corvaja and Zannier's paper of 2005]],
used with two variables and the places infinity, 2 and 3. It checked
the identities and inequalities of the argument on finite cases, on
real orbits and in exact arithmetic, with a program of its own; that
program is not in the repository, and finite cases do not test the
limits. And it found that the separation of Step 6 holds only for
large B, as the step says: its conclusion fails in one case at
`B = 96` and holds in every case that the reader tested from
`B = 192` to `B = 3072`. The verdict does not cover the sufficient
count at the end of this section, which is not proved. The statement
is not a claim: it has no card and no tier. No threshold in it is
effective. The number `eta(a)` comes from a compactness argument, and
no value of it is known. The decimals of this section evaluate the
displayed expressions.

### The strict saving: argument for (a)

**Step 1: three facts on a row.** Write `w_t = x_t mod 2`. For a
binary word u of length l with `|u|_1` ones, `C_u` is the integer of
Lemma 1 (b), so that `2^l T^l(y) = 3^(|u|_1) y + C_u` when y has parity
word u over l steps. Call `C_u` the **numerator** of u.

(i) The first l parity letters of a positive integer determine its
residue modulo `2^l`, and the residue determines the letters. The
first half is Lemma 1 (b). For the second, adding `2^k` to an integer
keeps its first k letters and changes its k-th iterate by an odd
number, so it changes the next letter; induction on k gives a
bijection between words of length l and residues modulo `2^l`. By the
identity above, the integers with word u are those congruent to
`-3^(-|u|_1) C_u` modulo `2^l`.

(ii) Take l consecutive steps from a time t of a row, with J ones
among `w_t, ..., w_(t+l-1)`, the l values lying in the row. Then

    log2 x_(t+l) - log2 x_t = alpha J - l + c,
    0 <= c <= (1 + ln l)/(3 ln 2).

Here c is the sum of `log2(1 + 1/(3x))` over the odd values x among
the l values. They are distinct positive integers, so c is at most
`(1 + 1/2 + ... + 1/l)/(3 ln 2)`.

(iii) Let K be the number of odd values of a row. Fact (ii) on the
whole row, with `x_b >= 1` and `x_(b+N) < 3 * 2^B / 2`, gives
`|alpha K - N| <= B + O(log N)`. So `K/N -> p` when `B = o(N)`.

**Step 2: the entropy bound, and the law at equality.** Fix a sequence
of rows with the depth condition at a. Pass to a subsequence with
`log2(N_i)/B_i -> sigma`, and let `sigma > 0`, so that `B_i = o(N_i)`.

*The law.* Repeat the N parity letters of row i cyclically, and let
`m_i` be the law of the two-sided word read from a uniformly chosen
position. It is invariant under the shift. Pass to a subsequence along
which `m_i` converges on every cylinder, to a shift-invariant law m.
Write `H_k` for the entropy, in bits, of k consecutive letters, and
`h(m) = inf_k H_k(m)/k`.

*Entropy from distinct values.* The `N - B + 1` words of length B that
start at the times `b, ..., b + N - B` are distinct: two equal words
would give two values below `2^B` that are congruent modulo `2^B`.
Conditioning on these positions gives
`H_B(m_i) >= (1 - O(B/N)) log2(N - B + 1)`. Cutting a word of length B
into blocks of length k gives `H_B(m_i) <= (B/k) H_k(m_i) + k`. So
`H_k(m)/k >= sigma` for each k, and `h(m) >= sigma`.

*The atom.* By Lemma 2, `d_t >= d` exactly when the d letters from t
are ones. The cyclic repetition changes the count at a fixed d by
`O(d/N)`. So the depth condition gives `m(1^d) >= a` for every d.
Since m is invariant under the shift, this holds for the ones on both
sides of a position, and m gives mass at least a to the constant
two-sided word of ones. Write

    m = a delta_1 + (1 - a) m',

with `delta_1` the point mass at that word and `m'` a shift-invariant
law. By (iii) the letter 1 has frequency p under m, so it has
frequency `q_a` under `m'`. The entropy of a mixture of two laws
differs from the mixture of their block entropies by at most one bit
at each block length, so `h(m) = (1 - a) h(m')`. A block entropy is at
most the sum of the entropies of its letters, so `h(m') <= H2(q_a)`.
Hence

    sigma <= h(m) = (1 - a) h(m') <= g(a).

*Equality.* Let `sigma = g(a)`. Then `H_k(m') = k H2(q_a)` for every
k, and equality in the bound by the letters makes the k letters
independent. So `m'` is the law of independent letters, each 1 with
probability `q_a`:

    (L)   m = a delta_1 + (1 - a) Bernoulli(q_a).

**Step 3: an integer uses only its own bit length.** Assume
`sigma = g(a)`. The claim of this step is

    (H)   log2(x_u)/B -> 1 in probability,

for a time u of the row chosen uniformly.

*Blocks.* Choose integers `r = r_i -> infinity`, so slowly that
`r = o(B)` and that a block of r letters read from a uniform position
is, with probability `1 - o(1)`, of one of two kinds: a **marker**
`1^r`, or a **free** block, whose share of ones is within `r^(-1/4)`
of `q_a`. The other blocks are **exceptional**. At a fixed r this
follows from (L) and the variance of a binomial count; a diagonal
choice gives `r_i`.

*A good grid.* Fix an integer M. From a uniform time u lay consecutive
blocks of length r over the next `(M + 2) B` sites. Each block of the
grid is read from a uniform position, so the expected number of
letters in exceptional blocks is `o(B)`. By Markov's inequality, with
probability `1 - o(1)` these letters number at most `eps_i B`, for
some `eps_i -> 0`. The grid meets the end of the row with probability
`O(M B/N)`.

*A count of words.* Put `kappa = H2(q_a)/(1 - q_a)`. For
`0 <= Z <= B`, consider the words of length at most B that have at
most Z zeros and that can be cut, at some offset, into blocks of
length r of the three kinds, with at most `eps_i B` letters in
exceptional blocks. Their number is at most

    (W)   2^(kappa Z + o(B)).

To see this, encode the length, the offset, the two incomplete blocks
at the ends and the kind of each complete block; this costs
`O(log B + r + B/r)` bits. Encode the exceptional letters, at most
`eps_i B` bits. A marker has one choice. A free block has at least
`r (1 - q_a - r^(-1/4))` zeros and at most
`(r + 1) 2^(r (H2(q_a) + o(1)))` choices, which is `kappa + o(1)` bits
for each of its zeros.

*Own length.* For a time v of the row put
`l_v = floor(log2 x_v) + 1`, the number of binary digits of `x_v`. It
is at most B. Consider the times v whose next `l_v` letters lie in the
row. If two such times have the same `l_v` and the same word of that
length, their values are congruent modulo `2^(l_v)` and both are below
`2^(l_v)`, so they are equal, and so are the times. So distinct times
give distinct pairs of a length and a word.

Fix `zeta > 0` and take `Z = (1 - p - zeta) B` in (W). Since
`kappa (1 - p) = g(a)`, at most `2^((g(a) - kappa zeta) B + o(B))`
times v have an own-length word of the kind that (W) counts. Now
`N = 2^(g(a) B + o(B))`. By a union bound, with probability `1 - o(1)`
none of the `M B + 1` times from u is such a time. On a good grid,
every own-length word from these times can be cut as in (W). So, with
probability `1 - o(1)`, each of them has more than `(1 - p - zeta) B`
zeros. This holds for all the `M B + 1` times at once, so the time
used next may depend on the integer just read.

*The deficit grows.* Put `delta_v = B - log2 x_v`, which is positive.
Apply (ii) with `l = l_v`. There `J <= l_v - (1 - p - zeta) B` and
`l_v <= log2 x_v + 1`, and `alpha (1 - p) = alpha - 1`. So

    log2 x_(v + l_v) <= alpha log2 x_v - (alpha - 1) B + alpha zeta B +
                        O(log2(B + 1)),

that is

    (G)   delta_(v + l_v) >= alpha delta_v - alpha zeta B -
                             O(log2(B + 1)).

Suppose that `delta_u >= c B` for a fixed `c > 0`. Choose zeta with
`alpha zeta < (alpha - 1) c/4`, and then M with `alpha^M c/2 > 1`.
Apply (G) M times, each time from the time just reached. These times
are among the `M B + 1` times from u, because each `l_v` is at most B.
For large B the deficit reached exceeds B. That is impossible, because
`x_v >= 1`. So `delta_u >= c B` has probability `o(1)`, for every
fixed c. This is (H).

*Consequences.* Apply (H) at the points of a mesh of spacing at most
`c B`, and use `|log2 x_(v+1) - log2 x_v| <= 1`. Then, over any fixed
multiple of B steps from u, `max_j |B - log2 x_(u+j)| = o(B)` in
probability. With (ii) this gives `max_{k <= 2B} |J_k - p k| = o(B)`
in probability, where `J_k` is the number of ones among the k letters
from u. Let `G_k` be the number of letters in free blocks among the
first k letters of the grid from u. Counting zeros gives, uniformly
for `k <= 2B` and in probability,

    (P)   k - J_k = (1 - q_a) G_k + o(B),    G_k = (1 - a) k + o(B).

**Step 4: the four-word estimate.** Let `r >= 1` and `0 <= j <= r`,
and take four independent words `u_1, ..., u_4`, each uniform among
the words of length r with j ones. Then, for every residue class
modulo `2^r`, the signed sum
`C_(u_1) + C_(u_2) - C_(u_3) - C_(u_4)` lies in the class with
probability at most

    (F)   (r + 1)^4 ((1 + (1 - 2 j/r)^4)/2)^r.

*Proof.* First let the letters of each word be independent, each 1
with probability `y = j/r`. For a word u let `res(u)` be the residue
modulo `2^r` of the integers with parity word u. By (i), the first i
letters of u and the low i binary digits of `res(u)` determine each
other. So, given the low i digits of the four residues, the four next
digits are independent, and each is 1 with probability y or `1 - y`.
The next digit of
`res(u_1) + res(u_2) - res(u_3) - res(u_4)` is the parity of the sum
of these four digits and of a carry that the lower digits fix. A sum
of four independent digits, each 1 with probability y or `1 - y`, is
even with probability `(1 + (1 - 2y)^4)/2` or `(1 - (1 - 2y)^4)/2`. So
each digit of the signed sum has its prescribed value with probability
at most `(1 + (1 - 2y)^4)/2`, given the lower digits, and the signed
sum lies in a given class modulo `2^r` with probability at most the
r-th power of this. Now condition the four words to have j ones each.
A binomial count with r trials and mean j equals j with probability at
least `1/(r + 1)`, so the conditioning multiplies the bound by at most
`(r + 1)^4`. On that event `C_u` is `-3^j res(u)` modulo `2^r`, by
(i), with the same odd factor for the four words. So a class for the
signed sum of the numerators is a class for the signed sum of the
residues. ∎

**Step 5: profiles, pieces and their collision probability.** Fix
`0 < tau <= 1/3` and put `E = floor(tau B)` and `L = B + E`. A
**profile** for words of length L fixes disjoint **free intervals** of
positions, the letters outside them, and the number of ones in each
free interval. Its words are all the words with these data. Consider
families of at most `2^(o(B))` profiles such that, uniformly: the
lengths of the free intervals tend to infinity and are `o(B)`; the
share of ones in each free interval is `q_a + o(1)`; and every prefix
of every word has `J_k = p k + o(B)` and `G_k = (1 - a) k + o(B)`,
where `J_k` counts the ones and `G_k` the free positions among the
first k positions.

**Count of starts.** For such a family, the positive integers
`x < 2^B` whose parity word of length L belongs to the family number
at most

    (S)   2^(B (g(a) - tau ((1 - a) e(q_a) - g(a))) + o(B)).

Steps 5 to 7 prove (S). A **piece** is an interval `[c, c + h)` of
positions that cuts no free interval; its numerator is the numerator
of the word on it. Draw the words of the free intervals independently
and uniformly. For an integer z let `pr(z)` be the probability that
two independent numerators of the piece have sum z. Then

    (E)   sum_z pr(z)^2 <= 2^(-e(q_a) G + o(B)),

where G is the number of free positions of the piece.

*Proof.* The left side is the probability that four independent
numerators of the piece satisfy `C_1 + C_2 = C_3 + C_4`. Reveal the
four words of each free interval, from the left. A free interval that
starts at offset i of the piece and has length r enters the numerator
of the piece through its own numerator, times `2^i`, times a power of
3 that is fixed because the numbers of ones are fixed. The terms of
the later positions are multiples of `2^(i + r)`. So the equality
either is already impossible or forces the signed sum of the four
numerators of this interval into one class modulo `2^r`, fixed by what
is revealed. By (F) and independence, the probability of the equality
is at most the product of the bounds (F) over the free intervals of
the piece. The shares of ones are `q_a + o(1)`. The factors
`(r + 1)^4` cost `o(B)` bits in all, because the least length of a
free interval tends to infinity. ∎

**Step 6: separation.** Let Q be a power of 2 and `P3` a power of 3
with `log2(Q P3) = O(B)`. Let `theta = Q'/Q`, where `Q'` is the
inverse of `P3` modulo Q, taken in `[0, Q)`. Let `M_0 >= 1` and `H_0`
satisfy `M_0/H_0 <= 2^(-eps B)` and `min(P3, Q)/M_0 >= 2^(eps B)`, for
a fixed `eps > 0`. Then, for large B, every integer d with
`0 < |d| <= M_0` has `||theta d|| > 1/H_0`, where `||.||` is the
distance to the nearest integer.

This is
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_proof|Lemma 6.1 of L13504's proof page, the separation lemma from the Subspace theorem]],
with the primes 2 and 3 exchanged, and the proof is the same. Suppose
`||theta d|| <= 1/H_0`. Then there are integers b and `a'` with
`P3 b - Q a' = d` and `|b| <= Q/H_0`. Both are nonzero, because
`0 < |d| < min(P3, Q)`. Put `V = P3 b` and `W = Q a'`. Take the forms
V and `V - W` at infinity, and V and W at 2 and at 3. The product of
the six absolute values is at most `|V| |d|/(P3 Q) <= M_0/H_0`, which
is at most `2^(-eps B)`, and the height of `(V, W)` is at most
`2^(O(B))`. The Subspace theorem puts all such vectors, for all B, on
finitely many lines through the origin. On a line `W = lambda V`,
`|1 - lambda| = |d|/|V| <= M_0/P3`, which tends to 0. So for large B
only the line `V = W` is left, and there `d = 0`.

**Step 7: the short arc.** Fix a profile of the family and a small
`eps > 0` with `4 eps < tau`. Cut `[0, L)` into four consecutive slots
of length `L/4 + O(1)`. In the middle of each slot take a piece of
length `h = E - 4 eps B + O(1)`, with its ends moved inward by `o(B)`
so that it cuts no free interval. Since `E <= L/4`, each piece is at
distance at least `2 eps B - O(1)` from both ends of the word.

*Sizes.* By the condition on `J_k`, each term `2^i 3^(...)` of the
numerator of a piece is at most `2^(h + o(B))`, and there are `O(B)`
terms. So a numerator of a piece, and a sum of two, is at most
`2^(h + o(B))`.

*The start as a sum.* Let R in `[0, 2^L)` be the residue of the
integers whose word of length L is a given word w. By (i),
`R = -3^(-J_L) C_w` modulo `2^L`. A piece `[c, c + h)` enters `C_w`
through its numerator C, times `2^c 3^(J_L - J_(c+h))`. So, with the
letters outside the four pieces fixed, `R/2^L` modulo 1 is a constant
minus the sum, over the four pieces, of `theta C`, where for each
piece

    theta = Q'/Q,    Q = 2^(L - c),    P3 = 3^(J_(c+h)).

Both `log2 Q` and `log2 P3` are at least `h + 2 eps B - o(B)`. Take
`H_0 = floor(2^(E - 2 eps B))`, and `M_0` twice the bound for one
numerator. By Step 6, with a smaller fixed margin in place of eps, the
points `theta z` modulo 1, for the distinct integers z that are sums
of two numerators of the piece, are more than `1/H_0` apart.

*The fourth moment of a piece.* Put
`phi(n) = Mean exp(2 pi i n theta C)`, the mean over the words of the
free intervals of the piece. Then
`phi(n)^2 = sum_z pr(z) exp(2 pi i n theta z)`, and

    (M)   (1/H_0) sum_{|n| < H_0} |phi(n)|^4
              <= K log(2 H_0) sum_z pr(z)^2,

for an absolute constant K. Indeed the left side is the sum over z and
`z'` of `pr(z) pr(z')` times
`(1/H_0) sum_n exp(2 pi i n theta (z - z'))`, and this inner sum is at
most a constant times `min(H_0, 1/||theta (z - z')||)`. The points
`theta z` are more than `1/H_0` apart. So, for each z, these bounds
add up over `z'` to at most a constant times `H_0 log(2 H_0)`. Then
use `2 pr(z) pr(z') <= pr(z)^2 + pr(z')^2`.

*The arc.* A positive integer below `2^B` with word w equals R. So
`R/2^L` lies in the arc `[0, 2^(-E))`. The Fejér kernel
`(1/H_0) |sum_{n=0}^{H_0 - 1} exp(2 pi i n x)|^2` is at least a
constant times `H_0` on this arc, because `H_0 2^(-E) -> 0`. Its
Fourier coefficients are at most 1 in absolute value and vanish for
`|n| >= H_0`. The words on the four pieces are independent. So the
probability that `R < 2^B`, given the letters outside the pieces, is
at most a constant times

    (1/H_0) sum_{|n| < H_0} |phi_1(n) phi_2(n) phi_3(n) phi_4(n)|.

By Hölder's inequality with four exponents 4, then (M) and (E), this
is at most `2^(-(1 - a) e(q_a) (E - 4 eps B) + o(B))`, because each
piece has `(1 - a)(E - 4 eps B) + o(B)` free positions. The bound does
not depend on the fixed letters.

*The count.* A profile has at most `2^(g(a) L + o(B))` words, all
equally likely, by the bound for binomial coefficients. Each word has
at most one start below `2^B`. Sum over the `2^(o(B))` profiles, and
let eps tend to 0. The exponent is
`g(a)(1 + tau) - (1 - a) e(q_a) tau`, which is (S).

**Step 8: the contradiction, and uniformity.** For the times u of Step
3, which are a share `1 - o(1)` of the row, record the kinds of the
blocks of the grid, the number of ones of each free block, the
exceptional letters and the incomplete end. This gives at most
`2^(o(B))` profiles, whose free intervals are the free blocks. Fixing
the numbers of ones keeps the conditions (P) up to `O(r)`, also inside
a free block. So (S) counts the values at these times. With
`v = 1 - 2 q_a`,

    1 - H2(q_a) >= v^2/(2 ln 2),    log2(1 + v^4) <= v^4/ln 2.

The first holds because `1 - H2((1 - v)/2)` vanishes with its first
derivative at `v = 0` and has second derivative `1/((1 - v^2) ln 2)`.
So `e(q_a) - H2(q_a) >= v^2 (1 - 2 v^2)/(2 ln 2)`, which is positive
for `0 < v < 1/sqrt 2`. Then `(1 - a) e(q_a) > g(a)`, and the exponent
of (S) is below `g(a)` for every fixed tau. But the values at these
times are distinct, lie below `2^B`, and number
`(1 - o(1)) N = 2^(g(a) B + o(B))`. This contradiction shows that no
sequence of rows with the depth condition at a has
`log2(N_i)/B_i -> g(a)`.

*Uniformity.* Suppose that no `eta(a) > 0` served. Then for each
integer `j >= 1` there would be a row, with B as large as wished, with
`log2(N)/B >= g(a) - 2/j` and with frequency at least `a - 1/j` of
`d_t >= d` for every `d <= j`. These rows form a sequence with the
depth condition at a. Its ratios `log2(N_i)/B_i` tend to `g(a)`,
because Step 2 bounds their upper limit by `g(a)`. That was excluded.
This proves (a).

### The strict saving: argument for (b)

Let the orbit be divergent with H1; its values are distinct. Suppose
that the upper limit of `log2 R_n(X)/log2 X` is a number
`sigma > 0`, and take intervals of `N_i = R_n(X_i)` consecutive values
at most `X_i` along which the ratio tends to sigma. With
`B_i = ceil(log2(X_i + 1))` each interval is a row, and
`B_i = o(N_i)`. By Lemma 3 (iii) an interval of N values at most X
holds at least `(2N - 3 log2((3X + 3)/2))/5` pd times. By H1 only
finitely many pd times of the orbit have depth below a given d. So the
frequency of `d_t >= d` on row i is at least `2/5 - o(1)`, for every
fixed d: the depth condition at `2/5` holds. Clause (a) gives
`sigma <= s* - eta(2/5)`.

### The strict saving: argument for (c)

Take `tau = 1/3`, so that `L = B + floor(B/3)`. Choose
`r -> infinity` slowly, with `r = o(B)`, so that on a grid of blocks
of length r from a uniform time the mean share of blocks `1^r` is at
least `a - o(1)`; the depth condition allows this. Then, for each
fixed `zeta > 0`, a positive share of the times u has at least
`(a - zeta) L` letters in complete blocks `1^r` among its L letters.
By the hypothesis on heights and fact (ii), a share `1 - o(1)` of the
times has `J_k = p k + o(B)` uniformly for `k <= L`.

For such a time record the number of ones of every complete block and
the incomplete end. This costs `o(B)` bits. Now every block is a free
interval, with its own share of ones `y_j`. A profile has at most
`2^(sum_j r H2(y_j) + o(B))` words. The estimate (F) holds for every
number of ones, 0 and r included. So in (E) the exponent becomes the
sum of `r e(y_j)` over the blocks of the piece. Steps 6 and 7 are
unchanged, and with `tau = 1/3` the four pieces cover all but
`O(eps B) + o(B)` positions. So the starts below `2^B` of one profile
number at most

    2^((1/4) sum_j r (4 H2(y_j) - e(y_j)) + O(eps B) + o(B)).

The function `A(y) = 4 H2(y) - e(y)` is concave on `[0, 1]`. With
`w = 1 - 2y`, its second derivative times `ln 2` is

    -16/(1 - w^2) + 16 w^2 (3 - w^4)/(1 + w^4)^2,

which is negative because `w^2 (1 - w^2)(3 - w^4) <= 3/4`. Also
`A(1) = 0`. Set aside `(a - zeta) L + O(r)` letters in blocks `1^r`.
The other blocks hold `(1 - a + zeta) L` letters and, since
`J_L = p L + o(B)`, about `(p - a + zeta) L` ones. Jensen's inequality
for A on these blocks, and then eps and zeta tending to 0, bound the
exponent by `(1/4)(1 - a) L A(q_a)`. With `L = 4B/3 + O(1)` this is
the bound of (c). The times used are a positive share of N.

*The value at 89/200.* There `1/3 < q_a < 62/185`. The source gives
`H2(q_a) < 0.921` from concavity at `1/3` and `3^200 < 2^317`, and
`e(q_a) > 0.982` from `82^500 < 2^9 81^500`. So the bound is below
`(111/600)(4 * 0.921 - 0.982)`, which is 0.49987. And
`g(89/200) >= (111/200) H2(1/3) > 1/2`, by `alpha > 19/12`.

### The strict saving: argument for (d)

Take cells of length l, with `l -> infinity` and `l = o(B)`. A cell is
`1^(2l/5)` followed by a free part of length `3l/5`. The free part is
cut into blocks of length r, with `r -> infinity` and `r = o(l)`, and
each block is any word with `floor(q r)` ones. Words made of such
cells have the prefix conditions of Step 5 at `a = 2/5`, up to `o(B)`,
on windows of `O(B)` letters. There are `2^(s* L + o(B))` such words
of length L from the start of a cell.

In a free part, a suffix of length j has at most `q j + O(r)` ones.
Since `alpha q < 1`, the numerator of a free part lies in an interval
of length `2^(3l/5 + o(l))`, and so does a sum of two such numerators.
In a piece, the coefficients of the free parts are fixed by the
numbers of ones. So the sum of two numerators of a piece of length h,
with h of order B, is determined by these sums for its free parts, and
takes at most `2^((3/5) h + o(B))` values. By the Cauchy-Schwarz
inequality `sum_z pr(z)^2 >= 2^(-(3/5) h - o(B))`.

So in Step 7, whatever bound is proved for the four sums
`sum_z pr(z)^2`, the bound for the probability of the arc is at least
`2^(-(3/5)(E - 4 eps B) - o(B))`. With the `2^(s* L + o(B))` words,
the expression is at least `2^(B ((1 + tau) s* - (3/5) tau) - o(B))`.
Since `s* < 3/5`, this exponent is least at the longest clock
`tau = 1/3`, where it is

    (4 s* - 3/5)/3 = 0.56913423....

The source adds that a bound which uses the relative phases of
different pieces, or the order of the pieces across overlapping
windows, is not limited by this.

### What the strict saving does not give

- **No number from clause (a)'s compactness argument; explicit bounds come
  from joint projection and spectral transfer operators.** Clause (a) above
  does not compute `eta(a)`: the count (S) gives `0.5699438440...` at
  `a = 2/5` and `tau = 1/3` only for the profile families it names, while
  the saving for all rows comes from the contradiction of Step 8.
  [[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611 (tier 0)]]
  supplies explicit unconditional `H1` residence exponents (`5728/10000` at
  `b = 1` and `5719/10000` at `b = 16`), and
  [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633 (tier 0)]]
  feeds
  [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]]'s
  finite-rank Base-2 spectral transfer operator into `L13611` to reach
  `5711/10000 = 0.5711` unconditionally with zero extra hypotheses (raising
  the window-maximum growth exponent to
  `10000/5711 = 1.7510068289... > 7/4 = 1.75`).
- **Not the quadratic statement.** Under H1 alone the depth fraction that is
  known is `2/5`, where clause (a) gives `s* - eta(2/5)` and `L13633` gives
  `5711/10000`. By clause (d) the four-piece separate-moment count cannot
  pass below `0.56913423...` at `a = 2/5`.
- **A larger depth fraction from a bound at the pd anchors.** On a
  divergent orbit with H1, let `b_r` be the depth at the r-th pd anchor
  (a pd time that starts a run of odd values) and `G_r` the number of
  steps from the even exit of its run to the next pd anchor. Let a be in
  `[2/5, p)`. If `limsup G_r/b_(r+1) <= (1 - a)/a`, then rows of the orbit
  with `B_i = o(N_i)` satisfy the depth condition at a, by
  [[theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/_proof|the depth step in the proof of L13690 (c2), which is written for a general fraction]].
  That step does not use `L13653`, on which other parts of `L13690` are
  conditional, and it needs no height hypothesis. Under the same bound
  on `G_r/b_(r+1)`,
  [[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_index|L15009 (c) (tier 0)]]
  proves the bound `g(a)` for the residence exponent of `R_n(X)`, by a
  different proof that uses no Subspace theorem. H1 alone gives only
  `limsup G_r/b_(r+1) <= 3/2`, which is `a = 2/5`.
- **Under the height hypothesis, spectral joint projection saturates the
  Base-2 tilted floor on arbitrary sublinear runs and slashes the
  sub-`1/2` depth threshold to `0.4328`.**
  [[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612 (tier 0)]]
  extends clause (c)'s height hypothesis to every fixed linear horizon
  `floor(L B)` (`5603/10000` at `a = 2/5`, `4996/10000 < 1/2` at
  `a = 109/250`, `4835/10000` at `a = 89/200` using `b = 16`), and
  [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633 (tier 0)]]
  sharpens every bound via `L13630`'s 420-pair Base-2 spectral menu:
  `557/1000 = 0.557` at `a = 2/5` (more than `0.0121` below clause (d)'s
  `0.56913423...`), `4999/10000 < 1/2` at `a = 541/1250 = 0.4328`
  (`1249/2500 = 0.4996 < 1/2` at `a = 433/1000`), and `4773/10000` at
  `a = 89/200`. Simultaneously,
  [[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634 (tier 0)]]
  proves the uniform Base-2 tilted lower bound across all finite `b >= 1`
  and horizons `L > 1`:
  `Floor_2^(tilt)(2/5) in (0.55673219, 0.55673220)` and unique
  sub-`1/2` root `a_tilt* in (0.43250004, 0.43250005)`, showing `L13633`
  captures `98.66%` of the gap to `Floor_2^(tilt)(2/5)` at `a = 2/5` and
  lies within `0.0003` of the Base-2 tilted sub-`1/2` lower boundary.
- **Macroscopic fixed-run families and height-flat macroscopic-run orbits
  break both clause (d) and `1/2`.**
  [[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|L13587 (tier 0)]]
  and
  [[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588 (tier 0)]]
  replace separate-moment Hölder with joint `(K + 1)`-variable Subspace
  separation on two balanced halves and weighted Fejér `L^2` Parseval
  (conditional on Schlickewei's finite-place version of Schmidt's Subspace
  Theorem as stated by Corvaja–Zannier (2005) in
  dimension at most `K + 1`). On the sawtooth cell family of clause (d)
  at any fixed macroscopic cell count `M >= 2` (`ell = floor(L/M)`,
  `L = floor(10B/7)`), `L13588 (b)` bounds the starts in `[1, 2^B)` by
  `2^((5/7) s* B + o(B))` (with `(5/7) s*` in `(0.4120361985, 0.4120361986)`),
  below both `0.56913423...` and `1/2`.
  [[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_index|L13613 (tier 0)]]
  was formulated to extend `L13588` from fixed profile families to
  arbitrary height-flat orbit rows carrying at most `K` disjoint runs of
  ones of total share at least `beta`; however, as recorded on `L13613`
  and proved in
  [[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|L13731 (tier 0)]],
  any fixed-`K` macroscopic odd run of length at least `beta L_i / K`
  forces a height jump contradicting `L13612`'s `forall eps > 0`
  height-flatness, so `L13613` holds only vacuously under its stated
  flatness hypothesis.
  [[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|L13731 (tier 0)]]
  supplies a non-vacuous sublinear-run (`K(B) -> infinity`,
  `ell = o(B)`) sawtooth Fejér start count preserving `(5/7) s*` in
  `(0.4120361985, 0.4120361986)` strictly below `1/2`, removing the
  fixed-`K` height obstruction for this structured start count (while
  orbit-level residence requires a separate positive-share theorem),
  while also
  tightening the separated `L13633`/`L13634` sub-`1/2` bracket to
  `(0.4325111055, 0.4327130023)` and proving the universal exact-integer
  fixed-pattern floor `0.5554213003...` at `a_0 = 2/5`. Combined with
  `L13633`, `L13634`, and `L13731`, the remaining height-flat obstruction
  to `R_n(X) = o(X^(1/2))` under `H1` is isolated to general non-sawtooth
  sublinear-run rows (`ell = o(B)`, `K -> infinity`) whose depth density
  stays in `[2/5, 0.4325111056)`.
- **Clause (c), `L13612`, `L13613` (vacuously), `L13633` clause (c), and
  `L13731` require the height hypothesis that H1 does not supply** (and
  `L13633`'s sub-`1/2` bound requires depth fraction `541/1250 = 0.4328`,
  tightened to `0.4327130023` by `L13731`, compared to `109/250` in
  `L13612` and `89/200` in clause (c)).
- **Integers are used twice.** Step 3 uses that a positive integer is
  below 2 to the power of its own bit length. Step 7 uses that the
  starts below `2^B` lie in one arc at 0. For a rational start `A/b`
  with odd b, the residue R of its parity word satisfies
  `b R = A + k 2^L`, and a bound on `A/b` allows a translate by `k/b`
  of the arc. A 2-adic start has no height to use in Step 3.

**A sufficient count at the longer clock.** The source states one
count that would give the quadratic statement. The corpus has no proof
of it. Put `r = 1024` and `L = r floor(4B/(3r))`. For a word w of
length L let `R(w)` in `[0, 2^L)` be the residue of the integers with
parity word w, and let `P(w)` be the product law of section 3 of
L13495's proof page with `y = q` on the blocks of length r of w. The
count is the number of words w with

    -log2 P(w) <= (s* + 2/r) L,    1 <= R(w) < 2^B,

such that the L values `R(w), T(R(w)), ..., T^(L-1)(R(w))` are
distinct and below `2^B`. If this number is `o(2^(B/2))` as B grows,
then the quadratic statement holds. The argument is that of
Proposition 7 of L13495's proof page. On an interval of
`N >= c 2^(B/2)` values below `2^B` of a divergent orbit with H1, read
the word of length L from each time that is at least L before the end.
By Lemma 5 at `y = q`, the mean of `-log2 P` over these words is at
most `(s* + 1/r + o(1)) L`. By Markov's inequality a fixed positive
share of them has `-log2 P <= (s* + 2/r) L`. Their starts are distinct
orbit values, so the words are distinct and satisfy the other two
conditions. That is a fixed multiple of `2^(B/2)` words.

For one fixed divergent orbit with H1, the same `o(2^(B/2))` bound for
the words read in one interval of the orbit, uniformly in the
interval, is equivalent to `R_n(2^B) = o(2^(B/2))`: one direction is
the argument above, and the other holds because the words read in an
interval number at most `R_n(2^B)`.
