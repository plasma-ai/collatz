---
name: research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count
title: Amplification and a count in the log-depth family
desc: |
  A route to the hop bound of the log-depth family of L527 that counts
  the objects one small follower forces against the candidates, and why
  it stops: the followers have unit dilates with as many small elements
  as the trivial count allows. One proved obstruction, and reports: the
  plateau words the count does bound, how few words it leaves, a monoid
  form of the hop bound with a second reader's table, and the barrier
  for spacings.
tags: []
sources: []
created: 2026-12-04T01:20:44Z
updated: 2026-12-04T01:58:49Z
---

# Amplification and a count in the log-depth family

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|..]]

***

**This route to the hop bound counts what one small follower forces
against the candidates. It stops because the set of followers has unit
dilates with many small elements.**
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family has the target, the hop bound, the notation, and what "proved obstruction" and "report" mean here]].

One small follower of a plateau forces many objects: the heads of its
`O(M^2)` windows, and integer combinations of them. A count of those
objects against a count of candidates was tried in two forms.
**Proved obstruction:** Remark 5.3 of L13507's proof. For each of the
`2^j` words v of j letters, the least follower of `v 0^(k-j)`
multiplied by the unit `-D^j (D - A)` is below `2 D^j (D - A)` modulo
its modulus. So the set of followers has unit dilates with as many
small elements as the trivial count allows, up to the factor
`(a/h) j/(j+1)` in the exponent. A bound that is unchanged under
multiplication by units (spacing, a large sieve, a norm of the Fourier
transform, non-concentration) therefore gives nothing. The dilates are
the negative periodic and preperiodic rationals.
*Reports:* both forms of the count were reduced, with proofs that an
adversarial reader accepted, to the hop bound again at a shorter
length; a model in which the constant C varies from block to block
admits a cheap plateau, so a proof must use that C is the same at every
block; and a route through the spacings of blocks common to two
followers was reported closed by a barrier of its own.

The sections below are reports with their arguments. The first three
say which plateau words a count of this kind does bound, and how few
words it leaves. The fourth states one of the two forms of the count,
its reduction and the barrier for spacings. Each section says what
stands behind it. None of them is derived here, and none proves the
hop bound for every word.

## Notation for one plateau

Fix a depth d and write `M = M_d = 2^(d-6)`. Let `b_0 ... b_(M-1)` be
the letters of the plateau of depth d, numbered from 0, and put
`C = D - 2^d`. The heads of a follower obey the **block law**

    A 2^(b_i) y_(i+1) = D y_i + C.

So `y_(i+1) = (D / (A 2^(b_i))) (y_i + C/D)`, with a multiplier
`D / (A 2^(b_i)) = 2^(h - a - b_i)` between 2 and 8 and with
`0 < C/D < 1`. Put

    B_j = b_0 + ... + b_(j-1),    L_j = (h - a) j - B_j,    Lambda = L_M.

`2^(L_j)` is the product of the first j multipliers. Since the
multipliers exceed 2 and `C/D < 1`, every positive follower has

    2^(L_j) y_0 <= y_j < 2^(L_j) (y_0 + 2),    M < Lambda < 3M.

On a word of the family the value after the last block of the plateau
is a head of depth exactly `d + 1`. Among the positive integers that
follow the M letters and have that property let `y_*` be the least,
and put `H_* = log2(y_* + 1)`: the **entry height** of the plateau
word. The integers with the two properties are the positive members of
one residue class modulo `2^(a M + B_M + d + 2)`. The **bank** of a
head y of depth d is the odd integer `(y + 1)/2^d`.

On a realizer n of w the head that enters the plateau of depth d has
the two properties, and by the bound for the entering head on the
page of the family it has at most `log2(n + 2) + 3M` bits. So a bound
`H_* >= 3M` for the plateau words of w at infinitely many depths
excludes a realizer of w. Some reports below aim at a smaller bound,
`H_* >= Lambda + s M` with `s = 1/d` or `s = 64/d^2`.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/entry_price|The page on the entry inequality reports a reduction, which a second reader judged to stand: on a realizer, at infinitely many depths the head y that enters the plateau has log2(y + 1) below Lambda + 32 M/(d (d + 1))]].
Both smaller bounds exceed that threshold at large depths. So either
of them, for the plateau words of w at every large depth, also
excludes a realizer of w. That page writes `Lambda` and `H_*` for the
same two numbers. This page uses the reduction nowhere; it only names
the thresholds.

The earlier pages on the family state the bound for every word as an
open statement, in another notation:
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/_index|display (3) of the page on parity cylinders asks that the least absolute value of an integer numerator, over a fixed odd denominator B, that follows a plateau word exceed 2^((3 + eps) M) for every word at cofinally many depths]].
That page proves it for no class of words and checks it at
`M <= 16`. For the denominator 1 and positive integers, the reports of
the next two sections give such a bound on classes of words.

## Words with a long factor made of few pieces

*Report, not derived here.* A second reader checked the arguments of
this section, with a program of that reader's own, repaired an
earlier statement of their results, and judged the repaired
statements correct. The statements below are the repaired ones. The
repairs: the two tests are different tests; each consequence names the
length of its pieces; on a de Bruijn word a test can pass its count,
and what fails is the bound; the statement on the graph of contexts is
for contexts of `ceil(2M/d)` letters; and the two tests that fail on
one word are named. The reader's program is not in the repository and
its figures were not rerun.

The section stands beside clause (b) of
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (tier 0), which proves the hop bound with 4 bits a letter for the words made of the pairs 01 and 10, through 2^(5d/3) letters]].
In L13513 (b) the whole word is made of two words of two letters.
Here a part of the plateau word is made of few words of one given
length, and every other letter is free. A **piece** below is a word of
k letters; a block is still one letter of the plateau word with its
run and its gap.

**First test, for few distinct pieces.** In the plateau word take n
consecutive pieces of k letters each, the first starting at letter
`s >= 0`, with `s + nk <= M`. Let t be the number of distinct pieces
among them and v the largest number of ones in one of them minus the
smallest. If for some integer `1 <= r < n`

    k (n - r) > t r (k + log2(n + 1)) + t v r (r + 1)/2,        (1)

then

    H_* > h k r - L_(s+nk) - 1.                                 (2)

*Argument.* Let `u_0, ..., u_(n-1)` be the pieces, `w(u)` the number
of ones of a piece, `w_max` the largest of them, and let
`Z_i = y_(s+ik)`, `0 <= i <= n`, be the values of `y_*` at the ends of
the pieces. The block law composed over one piece gives
`A^k 2^(w(u_i)) Z_(i+1) = D^k Z_i + F(u_i)`, with an integer `F(u)`
that depends only on the piece. Iterating it r times backwards from
`Z_i`, for `r <= i < n`, gives `Z_i` as the sum of
`D^(kr) Z_(i-r) / (A^(kr) 2^(W(i,r)))` and of the r terms
`D^(k(j-1)) F(u_(i-j)) / (A^(kj) 2^(W(i,j)))`, `1 <= j <= r`, where
`W(i,j) = w(u_(i-j)) + ... + w(u_(i-1))`.

For each lag `1 <= j <= r` and each of the t pieces u form the row of
integers `R(j,u,i) = 2^(j w_max - W(i,j))` when `u_(i-j) = u`, and 0
otherwise, for `r <= i < n`. Its entries lie between 0 and `2^(jv)`.
The row `(j,u)` times `D^(k(j-1)) F(u) / (A^(kj) 2^(j w_max))` is the
term of lag j at the columns i whose piece `u_(i-j)` is u. Give each
column a digit `c_i` in `{0, ..., 2^k - 1}`. A row sum
`sum_i c_i R(j,u,i)` takes at most
`1 + (n - r)(2^k - 1) 2^(jv) <= 2^(k + log2(n+1) + jv)` values, so the
`rt` row sums take at most `2^E` joint values, E being the right side
of (1). There are `2^(k(n-r))` digit vectors. By (1) two of them have
the same row sums. Let `e_i` be their difference and
`Z = sum_i e_i Z_i`. Every term of every lag cancels in Z, and what is
left is

    Z = D^(kr) sum_(r<=i<n) e_i Z_(i-r) / (A^(kr) 2^(W(i,r))).

Z is an integer, the sum is a rational whose denominator is a power of
2, and D is odd: so `D^(kr)` divides Z. Z is not 0: the block law gives
`Z_(i+1) > 2^k Z_i > 0`, so `(2^k - 1) Z_i < Z_(i+1) - Z_i`, and at the
largest i with `e_i` not 0 the earlier terms sum to less than `Z_i` in
absolute value. The same telescoping puts both digit sums in
`[0, Z_n)`, so `|Z| < Z_n`. Finally
`Z_n < 2^(L_(s+nk)) (y_* + 2) <= 2^(L_(s+nk) + 1) (y_* + 1)`. So
`D^(kr) <= |Z| < 2^(L_(s+nk) + 1) (y_* + 1)`, which is (2). The bound
is on the head that enters the plateau, also when the pieces lie far
from its start, and also when they end at the last letter.

**Second test, for two pieces.** Suppose the n pieces are each one of
two words `u_0`, `u_1`, with `w_0` and `w_1` ones, and let `l_i` in
`{0, 1}` be the label of the piece i. Fix `1 <= r <= n`, put
`m = n - r + 1`, and for `0 <= j <= r` and `0 <= i < m` put
`S(i,j) = w_(l_i) + ... + w_(l_(i+j-1))`, the number of ones of the j
pieces from the piece i on. Put

    v_j = min_i S(i,j),    delta_j = max_i S(i,j) - v_j,    T = s + (n - r) k.

If

    m k > (r + 1) log2(1 + m (2^k - 1)) + delta_0 + ... + delta_(r-1),   (3)

then

    H_* > a k r + v_r + d - L_T - k - 1.                        (4)

*Argument.* It is the first argument run forwards. Give the columns
`0 <= i < m` digits `c_i` in `{0, ..., 2^k - 1}`, and record
`sum_i c_i` and, for `0 <= j < r`, the integer
`sum_i c_i l_(i+j) 2^(S(i,j) - v_j)`. The records take at most
`(1 + m(2^k - 1))^(r+1) 2^(delta_0 + ... + delta_(r-1))` values, so by
(3) two digit vectors have the same record. For their difference
`z_i` put `K_j = sum_i z_i 2^(S(i,j))`. Then `K_0 = 0` and
`K_(j+1) = 2^(w_0) K_j + (2^(w_1) - 2^(w_0)) sum_i z_i l_(i+j) 2^(S(i,j))`,
so every `K_j` with `j <= r` is 0. The additive integer of a piece
with label l is `F(u_0) + (F(u_1) - F(u_0)) l`, so the same two zero
sums cancel the additive terms at each lag: one record for each lag
serves two pieces of different weights. With
`Z = sum_i z_i y_(s+ik)`, iterating the composed block law r times
forwards gives
`D^(kr) Z = A^(kr) sum_i z_i 2^(S(i,r)) (y_(s+(i+r)k) + 1)`; the `+ 1`
is free because `K_r = 0`. Each `y + 1` there is divisible by `2^d`,
so `2^(akr + v_r + d)` divides Z. As before `0 < |Z| < 2^k y_T`, and
`y_T < 2^(L_T + 1) (y_* + 1)`. This gives (4). The first test divides
by a power of 3 and pays one row for each piece and lag. The second
divides by a power of 2 and pays one record for each lag. They are
different tests: the reader gives two pieces, at depth 15 with
`k = n = 16` and `r = 6`, that pass (3) and fail (1), and only the
first test allows more than two pieces.

**Consequences.** Let `eps > 0`. For every large d, a plateau word
that contains one of the two following factors, anywhere, with every
other letter free, has `H_* > (4 alpha - 3 - eps) M` and
`H_* > 13M/4`.

- *Two pieces of equal weight.* The factor is `n = ceil(8M/(dk))`
  pieces of `k = d^2` letters, each one of two words with the same
  number of ones. It has `(8 + o(1)) M/d` letters. The second test
  applies with `r = floor(n/(2 + d/k)) - 1`: all `delta_j` are 0, (3)
  holds, and `k r = (4 + o(1)) M/d`. The same holds along sequences
  with `n k` asymptotic to `8M/d`, `d = o(k)` and `k = o(M/d)`.
- *Two pieces of any weights, in any order.* The factor is `n = 10 d`
  pieces of `k = ceil(M/d^(3/2))` letters, each one of two words. It
  has `(10 + o(1)) M/sqrt(d)` letters. The second test applies with
  `r = ceil(4M/(dk))`, which is `(4 + o(1)) sqrt(d)`: here
  `delta_j <= j k`, and (3) holds. The same holds along sequences
  with n asymptotic to `10 d` and k asymptotic to `M/d^(3/2)`.

The two words may be chosen anew for each factor. The length of the
pieces is part of the hypothesis: if it were left free, any stretch of
even length would be two pieces. With the first test, put
`r = ceil(4M/(dk))`. Two pieces of equal weight with
`k = 2^(ceil(2 log2 d))` and `n = 4r`, or two pieces of any weights
with `k = ceil(M/d^(3/2))` and `n = r^2 + 5r`, give
`H_* > (4 alpha - 3) M - 1`. These factors have `(16 + o(1)) M/d` and
`(16 + o(1)) M/sqrt(d)` letters. The first test also serves more than
two pieces.

`4 alpha - 3 = 3.3398...` exceeds 13/4, because `3^16 > 2^25`. So a
word of the family whose plateau words contain such a factor at an
unbounded set of depths has no realizer. The plateau word need not
repeat anything long. Take the length k a power of 2 near `d^2`, the
two pieces `1110 (10)^j 0^(2j)` and `1110 0^(2j) (10)^j` with
`j = (k - 4)/4`, and lay them out in the order of the letters of a de
Bruijn cycle of order p, where `2^p = M/k`. Then no factor of
`(p + 2) k` letters occurs twice, and `(p + 2) k = o(M/d)`. The graph
of contexts of the section on a repeated context below has no cycle on
this word, and (4) still applies to it.

**Where the tests stop: de Bruijn words.** Take as the M letters one
period of a binary de Bruijn cycle of order `d - 6`, cut anywhere.
Every factor of `d - 6` letters occurs at most once in it. For every
large d, every such word and every choice of the parameters of either
test, the count, (1) or (3), fails, or the bound, (2) or (4), is below
`Lambda`. Also the graph of contexts of such a word, with contexts of
`ceil(2M/d)` letters on each side, has no vertex of degree above one.

*Argument for the first test.* Suppose (1) holds and the right side of
(2) is at least `Lambda`. Then `r >= M/(h k)`, because `Lambda > M`,
and `t r < n` by (1), so `t < h`. If `k >= d - 6` the n pieces are all
different and `t = n`, against `t r < n`. If `k < d - 6` then
`r > M/(h d)`. A spread `v >= 1` would make the last term of (1)
exceed M, while `k (n - r) <= M`; so all the pieces have one weight.
Put `m = ceil((d - 6)/k)`. Runs of m consecutive pieces at different
places are different, so `n - m + 1 <= t^m`. For `k >= 2 log2(2d)`
this is at most `2d 2^((d-6)/2)`. For smaller k a set of words of one
weight has `t <= 2^(k-1)`, and
`log2(t^m) <= d - 6 - (d - 6)/(2 log2(2d)) + 2 log2(2d)`. In both
cases `t^m = o(M/d^2)`, against `n > r > M/(h d)`.

*Argument for the second test.* If `k >= d - 6`, two equal pieces
would repeat a factor, so `n <= 2`, and (3) fails. If
`2 <= k < d - 6`, then `n <= 2^m + m - 1` with `m = ceil((d - 6)/k)`,
which is at most `2 sqrt(M) + O(d)`, and the right side of (4) is
`o(M)`. If `k = 1`, (3) forces `r < m/log2(m + 1)`. When
`m <= M/d^2` the right side of (4) is `o(M)`. Otherwise
`log2(m + 1) >= d - O(log2 d)` and `L_T >= m - 1`, so the right side
of (4) is at most `(alpha - 1 + o(1)) M`, below M.

The count alone can hold on these words. Cut the cycle at its factor
`0^(d-6)` and take the first 6 letters with `k = r = t = 1` and
`v = 0`: (1) holds because `5 > 1 + log2 7`, and (3) holds because
`6 > 2 log2 7`. The bounds they give are far below `Lambda`. For the
graph: a context of at least `d - 6` letters occurs once, so each
vertex lies on at most one edge. The lengths matter: the reader gives
a cut of a cycle of order 6 whose graph with contexts of one letter
has a cycle of four edges. So nothing in this section or in the
section on a repeated context bounds the entry height of a de
Bruijn word, except as follows.

**Some de Bruijn words are bounded.** For every large order p there
is a de Bruijn cycle of order p, given by an explicit procedure, with
this property. For every fixed `c >= 0` and `eps > 0`, every large d,
every p within c of `d - 6`, and every stretch of M consecutive
letters of the cycle taken as the plateau word,

    H_* >= (2 alpha - 1 - eps) Lambda,    H_* >= (3 alpha - 3/2 - eps) M.

In particular this holds for every cut of the cycle of order `d - 6`.
`3 alpha - 3/2 = 3.2548...` exceeds 13/4, because `3^12 > 2^19`. So a
realizer cannot use stretches of these cycles at an unbounded set of
depths.

*Argument, first step: a condition on the word.* Put
`R = ceil(6M/d)`. Suppose that for a sequence of plateau words there
are sets G of starting positions in `[0, M - R]`, all but `o(M)` of
them, such that for every `j <= R` the numbers of ones `B(t, j)` of
the j letters from t on, t in G, differ by at most `Delta = o(d)`.
Then `H_*/Lambda` has lower limit at least `2 alpha - 1`. The same
set G must serve every length j. Fix `0 < eps < 1`, and put
`r = floor(2 (1 - eps) Lambda/d)`, which is at most R, and
`k = ceil(sqrt(d))`. Keep the starts of G in one residue class
modulo k, chosen so that the class loses at most its share of the
positions outside G. Their intervals of k letters are disjoint and
cover all but `o(M)` letters. Give the start t a digit `x_t` with
`0 <= x_t < floor(2^(L_(t+k) - L_t))`. The digit vectors number
`2^(Lambda - o(M))`, the sums `sum_t x_t y_t` are different, and they
lie in `[0, y_M)`. For `j < r` record the sum of the digits against
`2^(B(t,j) - min_t B(t,j))`. For digits chosen uniformly its variance
is at most `2^(6k + 2 Delta) N`, with N the number of starts kept. So
for at least half of the digit vectors the r records lie in a set of
at most `2^(r ((1/2) log2 N + 3k + Delta + 5))` lists, and this
exponent is at most `(1 - eps + o(1)) Lambda`. Two digit vectors have
the same records. The block law composed over r blocks from a start t
reads
`D^r y_t = A^r 2^(B(t,r)) y_(t+r) - C sum_(j<r) D^(r-1-j) A^j 2^(B(t,j))`.
In the difference Z of the two sums every additive term cancels, so
`2^(a r)` divides Z, while `0 < |Z| < y_M`. Hence
`H_* > a r - Lambda - 1`. This is the count of
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|report 9 of the page on excluded word classes, which bounds the followers of a plateau whose factors of equal length hold nearly equal numbers of ones]],
with the positions outside G left out.

*Argument, second step: the cycle.* A state is a word of p letters,
and `w(v)` is the number of ones of a state v. Start from the shift
register that sends `x u` to `u (1 - x)`. After p steps a state has
become its complement, so the cycles of this register have length at
most `2p`. Put `K = p^(2/3)`. Call a cycle bad when it holds a state
with `|w(v) - p/2| > K`. By a bound on the tail of the binomial law,
the bad cycles hold at most a share `4p exp(-2K^2/p)` of the states.
Two cycles are neighbours when two of their states differ in one
letter, and then two of their states differ in the first letter only.
The bad cycles form a connected set, and the other cycles have a
connected set `G_0` that holds all but `o(2^p)` of the states and
whose complement is connected. Take a spanning tree of `G_0`, a
spanning tree of its complement, and one edge between them. Label the
cycles 0 and 1 by the parity of their distance from a root. For each
edge of the tree, from a cycle U to a cycle V, choose two states
`x u` in U and `(1 - x) u` in V with `2x - 1` equal to the label of V
minus the label of U; both signs are available, because taking the
complement of the pair keeps the two cycles. Swap the successors of
the two states. Each swap joins two cycles, and different edges use
different pairs. The result is one cycle through all the states, that
is a de Bruijn cycle, and the states of `G_0` are one interval of it.
Let `g(v)` be the label of the first cycle of v. Along the new cycle,
for consecutive states `v = x u` and `v' = u y`, one has
`2x - 1 + w(v') - w(v) = g(v') - g(v)`. So over any j consecutive
emitted letters, from the state `v_t` to the state `v_(t+j)`,

    2 B(t, j) - j = (g - w)(v_(t+j)) - (g - w)(v_t).

On `G_0` the function `g - w` varies by at most `2K + 1 = o(d)`.
Leave out the starts whose next `R + 1` states leave `G_0`, and the
last R starts: these are `o(M)` starts, uniformly in the cut, and the
first step applies. On these stretches the number of ones is
`M/2 + O(p)`, so `Lambda >= (3/2 - o(1)) M`, which gives the second
inequality.

The condition of the first step is not true of every de Bruijn cycle.
The source builds, and the reader checked, cycles on which it fails at
every cut: start from the register that sends `x u` to `u x`, and
join the states with at least `p/2` ones into one interval and the
others into another. Nothing here bounds their cheapest cut.

**A word on which two tests fail at once.** The first is the count of
the first step above, in the form that uses, for each length j, the
spread `u_j` of the counts `B(t, j)` over the starts t that are
multiples of `ceil(sqrt(d))`: it needs `sum_(j<r) u_j` to be small
against the digits available, which have fewer than `3M` bits in all,
at `r = r_d = ceil((2 Lambda + M/d + 1)/a)`. The second bounds a word
that begins like an eventually periodic word: if the plateau word is
the beginning of a word with a preperiod of `p_0` letters and a period
of p letters, then `H_* > a M + B_M + d - h (p_0 + p) - 1`. (The
periodic word has a rational follower x in `(-2, 0)` with an odd
denominator `q < D^(p_0 + p)`. After M blocks the rational has depth
d and the integer depth `d + 1`, so `q (y_* - x)` is a positive
integer of 2-adic valuation exactly `a M + B_M + d`.)

For every large d there is a plateau word on which both say nothing.
Put `s = floor(M/(2d))` and let t be the least multiple of
`ceil(sqrt(d))` that is at least `M/2`. The word has no two equal
factors of `ceil(8 log2 M)` letters, and
`B(t, s) - B(0, s) > s/3`. It exists by a count: for letters chosen
independently, a one with probability 1/4 in the first half of the
plateau and 3/4 in the second, the probability of two equal factors
of that length tends to 0, and the probability that the difference is
at most `s/3` is at most `18/s`. The first word in lexicographic
order with the two properties is a definite choice. On it
`u_j >= s/6` for `s <= j <= s + floor(s/6)`, and these j are below
`r_d`, so `sum_(j<r_d) u_j >= s^2/36`, more than `3M`: the first test
fails. Every eventually periodic word that begins with it has
`p_0 + p > M - ceil(8 log2 M)`, so the second bound is at most
`-Lambda + O(d log2 M)`. Neither failure says that `H_*` is small.

## All but exponentially few words, and the residual case

*Report, not derived here.* No second reader has read these arguments.
They are counts of plateau words. A count of exceptional words does
not decide the family: a realizer needs only one exceptional plateau
word at each late depth.

**A pair of digit vectors.** Put `g = a - d`,
`I = {g + 1, ..., M - 1 - g}`, `Gamma_i = 2^(L_i)` and
`B(u, v) = b_u + ... + b_(v-1)`. A **digit vector** is a family of
integers `c_i`, `i` in I, with `0 <= c_i <= 127` and
`sum_i c_i <= 127 |I| / 2`. Its **sum** is
`P(c) = sum_i c_i Gamma_i`, a rational number. Its **list** is the
`2g + 1` integers

    sum_i c_i,    sum_i c_i 2^(j - B(i-j, i)),    sum_i c_i 2^(B(i, i+j))    (1 <= j <= g).

A pair of digit vectors **certifies T** when their lists differ and
their sums differ by at most `(M/4) 2^(-T)`. *For large d, a pair that
certifies T gives `H_* > T`.*

*Argument.* Let `e = c - c'`, let `y_i` be the heads of `y_*` and
`m_i = (y_i + 1)/2^d` their banks.

1. *If `sum_i e_i m_i = 0`, the two lists agree.* Put `S = sum_i e_i`
   and `J = sum_i e_i b_(i-1)`. The block after `y_i` has at least g
   zeros, so `D m_i` is 1 modulo `2^g`, and `2^g` divides S. The block
   before `y_i` gives `2^(a+1) m_i = 2^(g+1) - 2 + b_(i-1)` modulo D,
   so D divides `F = (2^(g+1) - 2) S + J`. The positive and the
   negative part of e each sum to less than `2^d = 64 M`, and every
   coefficient of F lies in `[0, 2^(g+1))`, so `|F| < 2^(a+1) < D`
   and `F = 0`. If S were not 0, then `|J| >= (2^(g+1) - 2) 2^g`,
   which is at least `2^d` once `2g >= d`, while `|J| < 2^d`. So
   `S = J = 0`, and `sum_i e_i y_i = 0`.

   A relation `sum_i v_i y_(u_i) = 0` among heads can be shifted one
   block back: with `v'_i = v_i 2^(1 - b_(u_i - 1))` the block law
   gives `0 = D sum_i v'_i y_(u_i - 1) + C sum_i v'_i`. C is prime to
   D, so D divides `sum_i v'_i`; after `j <= g` shifts the positive
   and the negative part are below `2^(d+j) <= 2^a < D`, so the sum is
   0 and the shifted relation holds. The sums that vanish are the
   second entries of the list. A relation that also has
   `sum_i v_i = 0` can be shifted one block forward: with
   `v'_i = v_i 2^(b_(u_i))` the block
   law gives `sum_i v'_i y_(u_i + 1) = 0`. Each of these heads has a
   block after it, so each is `-C/D` modulo `2^a`, an odd residue;
   hence `2^a` divides `sum_i v'_i`, which is 0 by the same bound.
   These are the third entries. The margins of I keep every step
   inside the plateau.

2. *A sum of banks that is not 0 gives the height.* If the lists
   differ, `sum_i e_i m_i` is a non-zero integer, so
   `|sum_i e_i (y_i + 1)| >= 2^d = 64 M`. Put `Y_i = y_i + 1`. The
   block law reads `Y_(i+1) = gamma_i Y_i + tau_i`, with
   `gamma_i = D/(A 2^(b_i))` and `tau_i = 1 - 2^(-g - b_i)`. With
   `eta_M = 0` and `eta_i = (tau_i + eta_(i+1))/gamma_i` one has
   `0 <= eta_i < 1` and `Y_i + eta_i = Gamma_i (Y_0 + eta_0)`. So
   `(Y_0 + eta_0) |P(c) - P(c')|` is at least
   `|sum_i e_i Y_i| - |sum_i e_i eta_i|`, which is at least
   `64 M - 127 |I|/2` and so more than `M/2`. Since
   `Y_0 + eta_0 < 2 Y_0`, a pair that certifies T gives `Y_0 > 2^T`.

**What is known for every word.** A pair of different digit vectors
whose sums differ by at most `(M/4) 2^(-Lambda - 64M/d^2)` always
exists. At least half of the `128^|I|` vectors of digits meet the
bound on `sum_i c_i`, by replacing `c_i` with `127 - c_i`. Their sums
are different: at the largest index where two vectors differ, clear
the denominator; modulo `2^a` only a digit difference of size at most
127 times an odd number is left, and `2^a > 127`. The sums lie in
`[0, 127 Gamma_M)`, so two of them are within `512 * 2^(Lambda - 7|I|)`,
and `|I| = M - O(d)`. Nothing shows that such a pair has different
lists. By the two steps above, on a word with
`H_* <= Lambda + 64M/d^2` every such pair has `sum_i e_i m_i = 0` and
equal lists.

**Almost every word has a certifying pair.** All but at most
`2^((4/5 + o(1)) M)` of the `2^M` words have a pair that certifies
`Lambda + 64 M/d^2`. *Argument.* Fix the number w of ones of the word,
so that the tolerance `delta = (M/4) 2^(-Lambda - 64M/d^2)` is known.
Read the letters in order. Call a position t in I **available** when
some pair of digit vectors supported on the positions up to t has
`e_t` not 0 and sums within `delta`. Whether t is available, and a
first such pair, depend only on the letters before t. Suppose the word
has no certifying pair. At an available t the third entry of the list
with `j = 1` must agree, which reads
`e_t 2^(b_t) = - sum_(i<t) e_i 2^(b_i)`: at most one value of `b_t`
is possible. Let f be the number of positions that are not available.
The digit vectors supported on them, at least `128^f / 2` in number,
have sums more than `delta` apart, since a closer pair would make its
largest differing position available. All lie in `[0, 127 Gamma_M)`,
so `7 f <= 2 Lambda + 64M/d^2 - log2 M + O(1)`. A word without a
certifying pair is determined by its weight, its `M - |I|` letters
outside I and its letters at the positions that are not available. For
`w >= M/5` this is at most `2^((4/5 + o(1)) M)` words, because
`2 Lambda < 6M - 2w <= 28M/5`. For `w < M/5` there are at most
`2^((H + o(1)) M)` words in all, with `H = log2 5 - 8/5 < 4/5`.

A second count has a larger threshold. At most `2^(M - M/2048)` words
have no pair that certifies `25M/8`, and one of the third entries with
`j <= 32` then separates the pair. *Argument, compressed.* Cut the
word into cells of 16 letters. In each cell mark the first of its
eight pairs of adjacent letters that is 01 or 10. Turning a marked
pair around changes only one prefix count `B_t`. Leave out the digit
at each such t. Then the sums `P(c)` do not depend on how the marked
pairs are turned. Sort the sums into bins of length
`(M/4) 2^(-25M/8)`; there are at most `2^(49M/8 + O(1))` bins. In a
fullest bin the differences of the vectors span a real space of
dimension at least `M/16 - O(d)`, because each coordinate takes at
most 128 values. If no pair of the bin differs in the third entry
with a given `j <= 32`, that entry vanishes on the whole space, and
this is a system of linear equations on the turns of the marked pairs.
For some `j <= 32` its rank is at least `M/1024 - O(d)`, unless more
than `M/512` cells have no marked pair. A system of rank R in n
unknowns has at most `2^(n - R)` solutions in `{0, 1}^n`. A cell has
no marked pair for a share `2^(-8)` of its fillings, and a large
deviation bound for the number of such cells gives the count.

So a realizer must have, at every large depth, one of the at most
`2^(M - M/2048)` plateau words without a pair certifying `25M/8`,
since `25M/8 > 3M`. The height `2^(25M/8)` is also the cutoff of
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/height_search|the earlier page on a join of two prefixes, which reduces the bound for every word to a statement on prefixes of ceil(4M/a) runs and checks it up to M = 128]].

**Every word is within one letter of words that are bounded.** For
every word, at every large depth, at least `M/(100 d)` of the M words
obtained by changing one letter have a pair that certifies
`Lambda' + M/(16 d)`, with `Lambda'` the value of `Lambda` for the
changed word. *Argument, compressed.* Change `b_t`. If `b_t = 0`, the
`Gamma_i` with `i > t` are halved, and doubling the digits at `i > t`
keeps the sum. If `b_t = 1`, doubling the digits at `i <= t` doubles
the sum on the changed word. Among vectors with one value of
`sum_i c_i`, two different partial sums `sum_(i<=t) c_i` therefore
give, on the changed word, two vectors whose first list entries
differ. With digits up to 63, so that doubled digits are allowed, sort
the vectors by their sum, in bins of length
`(M/16) 2^(-Lambda - M/(16d))`, and by `sum_i c_i`. In a fullest class
the partial sums determine the vector, so the number G of positions t
at which the partial sum varies satisfies
`6 G >= 2 (3M - Lambda) - M/(16d) - O(d)`. A second count, with
digits up to 127 on the first `floor(M/(2d))` positions, gives
`6 G >= floor(M/(2d)) - 4 (3M - Lambda) - M/(16d) - O(d)`. One of the
two gives `G > M/(100 d)`. The bound is for the changed word, and no
inequality carries it back to the word itself.

**A second certificate, and the case it leaves.** Put
`k = ceil(8M/a)` and `n = M - k`. For `1 <= t <= n` the k letters from
t on, with the depth of the head after them, fix `y_t` modulo
`2^(q_t)`, where `q_t = a k + B(t, t+k) + d + 1`, and one more for
`t = n`. Write `R_t` for that residue. The block before `y_t` fixes
`y_t` modulo 3: it is `sigma_t`, the residue of
`C / (A 2^(b_(t-1)))`, which is not 0. Put `q = max_t q_t` and
`u_t = 2^(q - q_t)`. A **certificate** is a family of integers `c_t`
with

    sum_t |c_t| <= 2^M,    sum_t c_t u_t R_t = 0 mod 2^q,    sum_t c_t u_t sigma_t != 0 mod 3.

It gives `H_* > 4M - 1`: the integer `sum_t c_t u_t y_t` is a multiple
of `2^q`, it is not 0 because it is not 0 modulo 3, and it is below
`2^(M + q - min q_t + L_n + 1) (y_* + 1)`, with `min q_t >= 8M` and
`L_n < 3M`.

*All but at most `2^((22 + o(1)) M/a)` words have a certificate.* The
constant words have none: there all `R_t` agree modulo `2^(ak)` at an
odd residue, all `sigma_t` agree and `u_t <= 2`, so the second
condition forces `sum_t c_t u_t = 0`.

*Argument.* Suppose a word has no certificate. Put
`K = floor(2^M/(n q))`.

1. *A frequency.* There is an integer h modulo `2^q` such that every
   `h R_t / 2^(q_t) + u_t sigma_t / 3` is within `1/K` of an integer.
   To see it, let each `c_t` be a sum of q differences of two
   independent uniform integers in `{0, ..., K - 1}`; then
   `sum_t |c_t| <= 2^M`. The characteristic function of `c_t` at x is
   `F(x) = |K^(-1) sum_(j<K) exp(2 pi i j x)|^(2q)`, which is not
   negative. Summing the joint characteristic function over h modulo
   `2^q` keeps the event that the second condition holds, and on that
   event the third fails. So
   `sum_h prod_t F(h R_t/2^(q_t) + u_t sigma_t/3)` equals
   `sum_h prod_t F(h R_t/2^(q_t))`, which is at least 1 by its term
   `h = 0`. Some product on the left is at least `2^(-q)`; each of
   its factors is then at least `2^(-q)`, and the bound
   `1/(2 K ||x||)` for the geometric sum gives the claim.
2. *A rational path.* With `l_t` the nearest integers, the integers
   `s_t = 3 h R_t + 2^q sigma_t - 3 * 2^(q_t) l_t` are below
   `3 * 2^(q_t)/K` in absolute value, are `3 h y_t` modulo `2^(q_t)`,
   and are not 0 modulo 3. The integers
   `A 2^(b_t) s_(t+1) - D s_t`, `1 <= t < n`, are bounded by a number
   V with `log2 V = 7M + O(M/d + d)` and agree modulo
   `2^(min q_t) > 2V`: they are one integer, not 0 modulo 3. Dividing
   by the common power of 2 gives odd integers `z_t` and W, not 0 and
   at most V in absolute value, with W not divisible by 3 and
   `A 2^(b_t) z_(t+1) = D z_t + W` for `1 <= t < n`. So
   `x_t = C z_t / W` obeys the block law: a rational path with odd
   denominators through the heads 1 to n. It can have either sign.
3. *The count.* Put `h_0 = ceil(log2(2 V^2 + 1)/a)`. Two such paths,
   for two words with the same letters `b_1, ..., b_(h_0)`, have
   `W' z_1 - W z'_1` divisible by `2^(a h_0)` and at most `2V^2` in
   absolute value, so `z_1/W` is the same. From that value every next
   letter is forced. So the letter `b_0`, the next `h_0` letters and
   the last k letters fix at most one word without a certificate, and
   `1 + h_0 + k = (22 + o(1)) M/a`.

**The residual case.** Let a word have no certificate, and compare
its rational path with the path of `y_*`. Put `U_t = W y_t - C z_t`;
then `A 2^(b_t) U_(t+1) = D U_t`.

- If `U_1` is not 0, the product of the `n - 1` denominators divides
  `U_1`, so `2^(a(n-1) + B(1,n)) <= |U_1| <= (8 + C) V (y_* + 1)`, and
  `H_* >= a M - 15 M - O(M/d + d)`. This is of the order `d M`, the
  order of the modulus.
- If `U_1 = 0`, every `U_t` is 0: the rational path is the path of the
  integer. Then `H_* <= 7M - Lambda + O(M/d + d)`, which a small `H_*`
  allows. The value `z_1/W` is the one reduced fraction `r_1/r_2`,
  with `|r_1|` and `r_2` at most V and `r_2` odd, in a class modulo a
  power of 2 that the letters `b_1, ..., b_(h_0)` fix. For
  `C r_1/r_2` to be the head `y_1` of an integer path, `r_2` must
  divide `C = 3^d - 2^d`, and D must divide `A 2^(b_0) r_1 - r_2`.
  The one candidate is `y_0 = (C/r_2)(A 2^(b_0) r_1 - r_2)/D`.

So among the words without a certificate, a word whose reconstructed
denominator does not divide `3^d - 2^d` has an entry height of
order `d M`. What is left is the case in which the fraction read from
about `14 M/a` letters is the integer itself, at every head.

**Small rational followers have large denominators.** Let
`m = (y_* + 1)/2^d` be the least bank and `P = 2^(a M + B_M + 2)` the
modulus of the banks. If `m >= 3` and `P > 2 (m - 1)(m - 2)`, then the
least odd denominator of a reduced rational bank in `(1, 2)` that
follows the whole word, terminal depth included, is the least odd
integer greater than `P/(m - 1)`. *Argument.* A bank `u/q` with q odd
follows the word exactly when `m q - u` is a multiple of P. For
`u/q` in `(1, 2)` that multiple lies strictly between `(m - 2) q` and
`(m - 1) q`, so `q > P/(m - 1)`. The least odd integer q above
`P/(m - 1)` is below `P/(m - 2)`, because those two numbers are more
than 2 apart, and `u = m q - P` then gives a reduced bank in
`(1, 2)`. So every word has positive rational followers with banks
below 2, but on a word with a small `H_*` their denominators have
about `a M - H_*` bits. They are no source of small integers.

## A repeated context inside a plateau

*Reports, not derived here.* No second reader has read these
arguments. The principle is on file in two claims.
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 (tier 0) proves on a rational cycle that two positions which begin with the same l letters have states that differ, after the denominator is cleared, by at least 2^l]],
and
[[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|clause (a) of L13558 (tier 0) proves that a word which begins like X Y Y ... forces every positive rational follower to be large]].
The instances below apply it to one plateau of a realizer n of w.
They use that the heads up to the end of the plateau of depth d are
below `2^(6M) (n + 2)`, because fewer than `2M` blocks come before and
each multiplies `y + 2` by less than 8.

- *All long factors are different.* At every large depth the factors
  of `ceil(4M/d)` letters of the plateau word, taken at different
  positions, are different. If one factor of l letters began at the
  heads `y_i < y_j`, the same composed block law would hold from both,
  and subtracting gives `2^(a l)` dividing `y_j - y_i`, a positive
  integer below `2^(6M) (n + 2)`; but `a l` is `(4 alpha - o(1)) M`,
  which is more, because `2 alpha > 3`. Hence, for the number `p(k)`
  of different factors of k letters of the sequence `b_0 b_1 ...`,
  the lower limit of `p(k)/(k log2 k)` is at least 1/8: for
  `ceil(4M/d) <= k < ceil(8M/(d+1))` one has `p(k) >= M - o(M)` and
  `k log2 k <= (8 + o(1)) M`. So no realizer exists when the sequence
  of letters is eventually periodic, Sturmian or automatic, since then
  `p(k) = O(k)`.
  [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/_index|An earlier page notes that on a realizer two positions with the same parity factor would give a non-zero form with the weights 1 and -1, and builds words of the family on which no such pair gives a margin]];
  it does not state the exclusion above.

- *A shorter factor at special depths.* Let d be the denominator of a
  convergent to alpha from below, so that `{h} < 1/d`, and look at
  the plateau of depth `d + 1`, which has `2M` letters. On a
  realizer, at every large such d, that plateau holds no two copies
  of one factor of `ceil(7M/(d+1))` letters. The argument is the same,
  with the bound `(n + 2) 2^((7 + 2 alpha + o(1)) M)` for the heads
  there; it suffices because `7 alpha > 7 + 2 alpha`, that is
  `3^5 > 2^7`.

- *The graph of contexts is a forest.* Fix `p, q >= 1` with
  `p + q <= M`. For each cut t with `p <= t <= M - q` join the word of
  the p letters before t to the word of the q letters after t. Equal
  words before are one vertex, equal words after are one vertex, and
  two edges between the same two vertices count as a cycle. For any
  cycle, with T its largest cut and w the least number of ones of its
  words after, `H_* > h p + a q + w + d - L_T - 2`. Cuts with the same
  word before have heads that agree modulo `D^p`. Cuts with the same
  word u after have heads that agree modulo `2^(a q + |u| + d)`, where
  `|u|` is the number of ones of u, because the head after the q
  letters is `-1` modulo `2^d`. So the alternating sum of the heads
  around a cycle is divisible by `D^p 2^(a q + w + d)`. It is not 0
  and is below `2 y_T`, because the largest head exceeds the sum of
  the earlier ones. With `p = q = ceil(2M/d)` one cycle gives
  `H_* > (4 alpha - 3 - o(1)) M`. So on a realizer that graph is a
  forest at every late plateau. Four cuts that carry the four pairs
  of two words before and two words after are already a cycle, and
  the four whole contexts are then different.

- *Two factors that differ by a few interchanges.* Fix an integer
  `m >= 0`. If two factors of `ceil(4M/d)` letters, at different
  positions of the plateau of depth d, are turned into each other by
  at most m interchanges of adjacent letters `01` and `10`, then for
  large d no positive integer below `2^(2M/3)` has a parity word that
  begins with w up to the end of that plateau. Subtracting the two
  composed laws leaves `D^K (y_j - y_i)`, with `K = ceil(4M/d)`, and at
  most m further terms, each a power of 2 times a power of 3 times a
  factor that divides C times `2^c - 1` with `c <= m`. Their sum is
  divisible by `2^(a K)`. The Subspace theorem at the places infinity,
  2 and 3 forbids this for large d, in the form that
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|step 1 of report 1 on the page of excluded word classes states with its argument]].
  The depth from which it holds is not effective.

- *A stopping rule, and a count.* Let `eps >= 0`. Stop a word at the
  first j with `a j + 2 B_j >= (h - a + eps) M - d - 1`. The banks
  that follow the first j letters, with a head of depth d after them,
  are one class modulo `2^(a j + B_j + 1)`, and the least bank of a
  longer prefix is the least bank of a shorter one plus a multiple of
  its modulus. If that multiple is not 0 at some step after j, then
  `H_* + B_M > d + a j + 2 B_j + 1`, so `H_* > Lambda + eps M`. So a
  word with `H_* <= Lambda + eps M` runs from the least bank of its
  stopped prefix with no further lift, and its later letters are
  forced by the valuations met on the way. Each stopped prefix has at
  most one such completion. For `eps = 1/d` this leaves at most
  `2^(((2 + {h})/alpha + O(1/d)) M/d)` words with
  `H_* <= Lambda + M/d`.
  [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/height_search|The earlier page on a join of two prefixes has the same mechanism in another notation: a prefix of j runs with 2^(aj) > 2H holds at most one integer of absolute value at most H, and its later gaps are forced]].

These instances are why the words that remain have no repeated
context, like the de Bruijn words above, and why every count ends at
one integer for each short prefix.

## A monoid form of the hop bound, and the barrier for spacings

*Report, not derived here.* This is one of the two forms of the
count. A second reader checked the reduction below line by line,
recomputed its constants, and judged it to stand; the wording repairs
that reader asked for are in the statement below. The same reader
computed the table. The barrier that follows has had no second reader.

**The lists.** Put

    J = ceil(M/d),    r = ceil(3 (M + J)/a),    e_1 = 3 (M + J + r),    e_2 = e_1 + a + 8.

Start two sets at `{0}`. In the first, work modulo `D^J` and apply J
times the two maps `p -> (D p + C)/(A 2^b)`, `b = 0, 1`, taking the
union at each step. In the second, work modulo `A^J` and apply J times
the two maps `f -> (A 2^b f - C)/D`. Let `Z_d` be the set of integers
`0 < z < 2^(e_1)` that are the least non-negative representative,
modulo `D^J A^J`, of a pair of one element of each set. Let `<Z_d>` be
the set of sums of elements of `Z_d`, with repetition, the empty sum 0
included. It is a monoid under addition. It can be `{0}`, and its
elements can have a common divisor.

**The reduction.** For every large d: if some word of M letters has a
positive follower y with `y + 2 <= 2^(3 (M - d))`, then every multiple
of C that is at least `2^(e_2)` lies in `<Z_d>`. So if, at infinitely
many depths, some multiple of C in `[2^(e_2), 2^(e_2 + 1))` is not in
`<Z_d>`, then `HB(d, 2^(d-6), 3)` holds at those depths and Theorem A
follows, as on the page of the family. The statement on the missing
multiple is not proved.

*Argument.*

1. *Consecutive heads give every large multiple of their greatest
   common divisor.* Let `x = x_0, x_1, ..., x_r` be consecutive heads
   of a follower, `r >= 1`, let `t_i = a i + b_0 + ... + b_(i-1)` for
   the letters of their blocks, `t = t_r`, and `g = gcd(x, C)`. Since
   x is odd, the block law gives `gcd(x, x_1) = g`, and g divides
   every head. Claim: if `x/g <= 2^t`, every multiple N of g with
   `N >= 256 A 8^r x` is a sum of the heads `x_0, ..., x_r` with
   non-negative integer coefficients.

   Put `F_0 = 0` and `F_i = D F_(i-1) + 2^(t_(i-1))`. Then
   `2^(t_i) x_i = D^i x + C F_i`, `F_1 = 1`, and every `F_i` with
   `i >= 1` is odd. Put `p_i = 2^(t - t_i) F_i`. For an integer
   `0 <= H < 2^t` choose digits `v_r, ..., v_2` in turn, with
   `0 <= v_i < 2^(t_i - t_(i-1))`, so that
   `H - sum_(j>=i) v_j p_j` is divisible by `2^(t - t_(i-1))`; one
   digit does it each time, because `F_i` is odd. Put
   `v_1 = (H - sum_(i>=2) v_i p_i)/p_1`, an integer. The numbers
   `C F_i/2^(t_i)` are the heads of the real orbit from 0, between 1
   and `2 * 8^i`, so `p_i/p_1 < 2 * 8^i` and
   `-8 A 8^r < v_1 < 2A`. With `W = 8 A 8^r`, the digits
   `u_1 = v_1 + W` and `u_i = v_i` are not negative, and
   `sum_i u_i p_i = W p_1 + H`. For `S_H = sum_(i=1..r) u_i x_i` the
   identity for `2^(t_i) x_i` gives
   `2^t S_H/g = (C/g)(W p_1 + H)` modulo `x/g`. Both `2^t` and `C/g`
   are units there, so as H runs through `0 <= H < x/g`, the number
   `S_H/g` meets every class modulo `x/g`. Each `S_H` is below
   `256 A 8^r x`, because `x_1 < 16 x`, `x_r < 3 * 8^r x` and the
   heads at least double. For N as in the claim take H with
   `S_H/g = N/g` modulo `x/g`; then `N - S_H` is a non-negative
   multiple of x.

2. *On a cheap plateau.* Let `y_0 + 2 <= 2^(3(M - d))` and take
   `x_i = y_(J+i)`, `0 <= i <= r`. For large d, `2J + r <= M`, so each
   of these heads has J blocks before it and J after it on the
   plateau. The J blocks before fix the head modulo `D^J` as the image
   of 0 under their J maps, and the J blocks after fix it modulo `A^J`
   in the same way. The heads are below `2^(e_1)`, by
   `y_(i+1) + 2 < 8 (y_i + 2)`, and `D^J A^J > 2^(e_1)` for large d,
   because `2 alpha > 3`. So each head is the least representative of
   its pair and lies in `Z_d`. Also
   `x/g < 2^(3M + 3J) <= A^r <= 2^t` and `256 A 8^r x < 2^(e_2)`. By
   step 1 every multiple of g from `2^(e_2)` on is in `<Z_d>`, and g
   divides C.

**What the second reader computed.** The figures below come from that
reader's own program. The program is not in the repository and the
figures were not rerun.

| Depth | J | Elements of `Z_d` | Bits of the least | A multiple of C in the interval is missing |
| --- | --- | --- | --- | --- |
| 7 | 1 | 0 | none | yes: 536871896 |
| 8 | 1 | 1 | 21 | yes: 549755818235 |
| 9 | 1 | 2 | 25 | no |
| 10 | 2 | 8 | 55 | no |
| 11 | 3 | 32 | 93 | no |
| 12 | 6 | 2,048 | 208 | no |
| 13 | 10 | 524,288 | 364 | no |
| 14 | 19 | 137,438,953,472 | 764 | no |
| 15 to 64, 66, 68 | `ceil(M/d)` | not counted | not counted | no, by the argument below |

At depths 12 to 64 and at 66 and 68, `D^J A^J < 2^(e_1)`, so every
pair gives an element of `Z_d`. There the reader argued that every
residue modulo `D^J A^J` is a sum of at most `K = J (D - 1) + A - 1`
elements, found four elements whose two diagonal sums differ by
exactly `D^J A^J`, and concluded that every integer from
`K (K + 2) D^J A^J` on is a sum; that number is below `2^(e_2)` at
each of those depths. At 65, 67 and every depth from 69 on,
`D^J A^J > 2^(e_1)`, some pairs give no element, and the reader left
open whether a multiple is missing. So the statement on the missing
multiple is neither proved nor refuted at any large depth. The reader
also recorded that the monoid loses information: at depth 14 an
enumeration with 20 blocks on each side gave a least representative of
804 bits, above the 786 bits that a follower below `2^(3(M - d))`
would allow at that cut, so the hop bound with 3 bits a letter holds
there, while the interval at depth 14 is covered.

**Two more statements of the same kind.** The second reader read the
monoid form only. The sources give two further statements, each
reported with a proof that it gives `HB(d, 2^(d-6), 3)` at the depths
where it holds.

- *A missing leading word.* With the cutoff `2^(3M + 6J)` in place of
  `2^(e_1)`: at infinitely many depths, some string of `floor(d/16)`
  binary digits is not the leading string of any element of the list.
  The reason: the J heads `y_J, ..., y_(2J-1)` of a cheap follower are
  in the list, and their binary logarithms move, modulo 1, by the
  rotation by h, up to `3 * 2^(-J)`, whatever the letters. By the
  measure of irrationality of alpha in
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
  the J points leave no gap as long as `2^(-floor(d/16))`.
- *A missing interval.* The sums `sum_i u_i x_i` with
  `0 <= u_i <= 8` of `floor(J/8)` consecutive heads of a cheap
  follower leave no gap longer than the first head, up to 8 times the
  sum of the heads. So in a suitable dyadic interval each of
  `2^(floor(J/16))` equal parts holds at least `2^(floor(J/8) - floor(J/16))`
  such sums. A part with fewer elements of the list of all such sums,
  at every scale and at infinitely many depths, would suffice.

**The barrier for spacings.** Write `U = D^J`, `V = A^J`, `P = U V`
and `X = 2^(e_1)`. Each element of the first set has a label, its word
of J letters before the cut, and each element of the second set its
word of J letters after. The **contacts** of the two lists are the
powers of 3 and of 2 that divide the differences of two labelled
elements, capped at U and at V. They hold every spacing that is
forced by the letters two words have in common, the multiplicity of
every word, and every count of elements in a class modulo a power of
one of the two primes.

1. *The count of `Z_d`.* `log2 max(1, |Z_d|) <= (3/alpha + o(1)) J`.
   Two words before the cut that agree on the k letters nearest the
   cut and differ at the next give residues that differ by `D^k`
   times a unit modulo `D^(k+1)`. Two words after the cut that first
   differ after common letters of raw length t, each with a letter
   beyond, give residues whose difference has 2-adic valuation
   exactly `a + t`. So modulo `2^e` the residue depends only on the
   prefix stopped as soon as `t + a >= e`. Fix the word before and a
   prefix after stopped at `T = ceil(e_1 - log2 U)`: two such centres
   agree modulo `U 2^T >= X`, so at most one lies in `(0, X)`. The
   stopped prefixes number at most `2^(ceil(T/a))`.
2. *The exponent `3/alpha` cannot be lowered from the contacts.*
   Multiply both lists by one unit u modulo P that is 1 modulo
   `(A D)^(d^2)`. Every contact is kept. For a suitable u the periodic
   points of a period of p letters with `floor(p/2)` ones, with
   `p/J -> 3/alpha`, all become positive integers below X, and there
   are at least `2^p/(p + 1)` of them. (The periodic point of a period
   v is `-C F(v)/K` with `K = D^p - 2^(a p + s)`, s its number of
   ones, and `u = -e K` with e the inverse of `-K` modulo
   `(A D)^(d^2)` sends it to `e C F(v)`.)
3. *Lists with the same contacts that contain no gap.* Put
   `Q = (A D)^(floor(J/8))`, `p = floor(J/2)`, K as above,
   `H = K (D - A)(D - 2A)`, e the inverse of `-H` modulo Q, and
   `Phi(x) = C Q - e H x` modulo P. Phi is a permutation, it is the
   identity modulo Q, and it keeps every contact at every precision.
   It sends the fixed points `-C/(D - A)` and `-C/(D - 2A)` of the two
   constant words to `C w_0` and `C w_1`, with
   `w_0 = Q + e K (D - 2A)` and `w_1 = Q + e K (D - A)`. These are
   positive, below X, and `gcd(w_0, w_1) = 1`. Since
   `C w_0 w_1 < 2^(e_2)` for large d, every multiple `C m` with
   `m >= w_0 w_1` is `i C w_0 + j C w_1` with `i, j >= 0`.

So the contacts, with the residues of the true lists up to the radius
`floor(J/8)`, cannot show that a multiple of C is missing, or that
`Z_d` is small. What the true lists have beyond them is where the
deeper residues lie at the origin of the integers: a pair that a
negative rational `n/b` represents, with b prime to 6 and
`-2 < n/b < 0`, has no positive representative below X once
`b (X + 2) <= P`, and Phi moves that origin.

Three further statements of the source bear on the same point.

- *Shorter lists have no gap.* For large d and every radius j with
  `ceil(h) + 1 <= j <= floor(e_1/log2(A D))`, form the two lists with
  j maps in place of J. Their least representatives are all below X,
  and their sums include every integer from `2^(e_2)` on. The largest
  such j is about `3J/(2 alpha)`. So a missing multiple can only come
  from the letters beyond that radius.
- *A second moment.* Let S be the set of least representatives modulo
  P of all pairs. If the sum over ordered pairs `z != z'` in S of
  `max(0, 1 - dist(z, z')/(2X))`, with dist the distance on the circle
  of length P, is below 1, then no two elements of S are within X of
  each other, at most one lies in `(0, X)`, and a multiple of C is
  missing. Averaged over all units u modulo P, with `u S` in place of
  S, that sum is at most `12 X |S| (|S| - 1)/P`, which tends to 0.
- *The average does not reach the multiplier 1.* At the unit
  `u = (D - A)(D - 2A)` the sum is at least 1 at every large depth:
  the fixed points of the two constant words become `-C (D - 2A)` and
  `-C (D - A)` modulo P, at distance `C A`, far below X. So an
  estimate that is small on the average over unit multipliers can fail
  at an explicit multiplier of `O(d)` bits. This is a second witness
  for the first of the three things that a proof must use on the page
  of the family: the multiplier is 1.

**Averaging over multipliers in the other form of the count.**
*Report, not derived here; the statement on the average has had no
second reader.* In the other form each word of
`n = M - ceil(M^(2/3))` letters has a residue modulo `D^n`, the head
at which its least follower ends, and an interval, and a follower
below `2^(3(M - d))` forces at least `ceil(M^(2/3))` words whose
residue, multiplied by any small unit u, falls in its interval, so a
small unit with fewer such hits at infinitely many depths would give
Theorem A; the number of hits averaged over all units is exactly 1,
but averaged over the units small enough to be used it is reported to
exceed 1 at every large depth, by more than `1/(6 A (D - A))`, and to
equal 1 plus the part due to the words with a small positive rational
follower, which nothing bounds, so the average yields no unit with
few hits.
