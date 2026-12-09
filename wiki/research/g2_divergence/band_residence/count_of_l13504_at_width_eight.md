---
name: research/g2_divergence/band_residence/count_of_l13504_at_width_eight
title: The count of L13504 at width eight
desc: |
  Reports on the count behind L13504 at width eight. Its four-piece
  estimate gives no exponent below 0.59904..., one band holds at least
  X^(0.69928...) endpoints at a shorter clock, a witness spends almost
  all its time above X^0.8, and a next lemma on two residue tests would
  exclude a witness. A second reader judged these correct as written,
  except a figure at width four. Also two precedents in print for the
  method.
tags: []
sources: []
created: 2026-12-04T02:40:55Z
updated: 2026-12-09T08:56:14Z
---

# The count of L13504 at width eight

[[research/g2_divergence/band_residence/_index|..]]

***

**This page holds three reports on the count behind clause (a) of
L13504 at width eight, and names two precedents in print for its
method. The reports say why that count cannot reach the square root,
and state a next lemma that would exclude a witness; the lemma is not
proved.**
[[research/g2_divergence/band_residence/_index|The index of this folder has the notation, what the corpus proves, and what a report is here]].

## Width eight: the limit of the four-piece collision count

This section and the next two concern the count behind clause (a) of
L13504 at width eight. They use the notation of
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_proof|the proof page of L13504, which defines records, words, charts, tolls and the four pieces]].
In short: the record of length m of a phase has advances
`a_0, ..., a_(m-1)`, each 1 or 2, with partial sums
`A_i = a_0 + ... + a_(i-1)`. A label `b_i` in `{0, 1, 2}` has the toll
`t_i = 2^(2 - b_i)`. A list of tolls at the sites `0, ..., m - 1` has
the chart `C = sum_{i<m} 3^(m-1-i) 2^(A_i) t_i`. At width eight every
cap is 2, so a list of labels is a word of the record exactly when
`b_(i+1) < b_i + a_i` on each of its edges.

**Bridges.** A **bridge** of a record of length m is a list of labels
`b_0, ..., b_m` with `b_0 = b_m = 1` and `b_(i+1) < b_i + a_i` for
`0 <= i < m`. It has `m + 1` labels and obeys the rule on all m edges,
the last one included; its first m labels form a word of the record.
The **bridge count** of the record is the number of its bridges.

**Certificate, as reported.** At length `m = 120` and width eight, the
bridge count of every phase is above `2^133`. Over the 121 cells of
section 3 of the proof page its least value is

    12527248470280220602622019860835545288547,

which lies between `2^133` and `2^134`. It is first reached at the
cell of index 47, when the cells are numbered from 0 in increasing
order of the phase. Put `h = 133/120`.

*Certified in `L13590`.* The bridge count minimum
`12527248470280220602622019860835545288547 > 2^133` at cell 47 (and the
`L13504` word maximum `61220948552381401735666091593080771546435 < 2^136`
at cell 48) is certified in exact arithmetic by
[[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|L13590 (tier 0)]].

**The estimate.** Sections 7 to 9 of the proof page bound the
endpoints near Y of the paths with one record as follows. Put
`n = log3 Y`. Take a clock k and four disjoint pieces of the positions
`[0, k)`, of lengths `r_1, ..., r_4`. Count every string of tolls
outside the pieces. For fixed tolls outside, the endpoint confines the
sum of the four contributions of the pieces to a bounded number of
bins, and Hölder's inequality bounds the number of such quadruples of
strings by the product of the fourth roots of four energies, one for
each piece (Lemma 9.1). The energy of piece j is then bounded by the
number `Q_j` of ordered quadruples of strings on that piece with equal
sums of two charts, the equality (8.1). That last step is the
separation lemma, Lemma 6.1. It needs every difference of two sums of
charts of the piece to be smaller than `M = ceil(3^k / Y)` by a power
of Y (Lemma 7.1 (ii)), and such a difference can be of the order of
`3^(r_j)`. So the estimate is the product

    Ex * (Q_1 Q_2 Q_3 Q_4)^(1/4),

where Ex is the number of strings of tolls outside the pieces, and it
is used under the two conditions

    r_j <= k - n + o(n) for each j,    r_1 + ... + r_4 <= k.      (L)

L13504 takes `k = ceil(4n/3)` and each `r_j` close to `k/4`. It bounds
`Q_j` by `2^(g_8 r_j)`, with `g_8 = 354/120`, up to the factors for
marked blocks, and that gives `d_8 = g_8/(3 alpha) = 0.62041...`.
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503 (tier 1) uses the same arrangement at width four, with another clock]].

**Statement.** Let `R = 8`, and take the record of length k of one
phase, so that every edge is clean. Let Ex count only the strings
outside the pieces that occur in words of the record, and let `Q_j`
count only quadruples of strings of piece j that occur in words of the
record. Then for every clock k with `n <= k = O(n)` and every four
disjoint pieces with (L),

    Ex * (Q_1 Q_2 Q_3 Q_4)^(1/4) >= 2^((4h - alpha) n / 3 - o(n))
                                 = Y^((4h/alpha - 1)/3 - o(1)),

and `(4h/alpha - 1)/3 = 0.59904...`. So this estimate gives no
exponent below `0.59904...` at width eight, whatever the clock and the
lengths of the pieces, even if each `Q_j` is known exactly. In
particular it cannot give `1/2`. In the terms of L13504: its exponent
is `g_8/(3 alpha)`, and the limit is `(4h - alpha)/(3 alpha)`, with
`4h - alpha = 2.8483...` against `g_8 = 354/120`.

With p pieces and moments of even order `p >= 4`, in place of four
pieces and fourth moments, the same holds with
`(p h/alpha - 1)/(p - 1)`, which increases with p. With two pieces and
second moments it holds with `h/alpha = 0.69928...`. With three pieces
and third moments bounded by interpolation between second and fourth
moments, it holds with `(3h/alpha - 1)/2 = 0.54892...`. Each of these
values is above `1/2`.

**Universal separate-moment `L^p` wall and arbitrary fixed width under H1.**
[[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|L13590 (b) (tier 0)]]
generalizes this obstruction unconditionally to every piece count
`m >= 2`, every Hölder tuple `p_1, ..., p_m >= 2` with
`sum 1/p_j = 1`, and every clock `c = k/n >= 1`: every separate-moment
bound obeys
`B >= 2^(-133(2m + 1)) Y^(delta_8 / (2 - delta_8))`, where
`delta_8 = 133 / (120 alpha)` and `delta_8 / (2 - delta_8)` lies in
`(0.53761050, 0.53761051) > 1/2` (equivalent to the exact integer
inequality `2^133 > 3^80`), with equality in the exponent uniquely at
`c* = 2 / (2 - delta_8)`. Under H1,
[[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|L13586 (tier 1)]]
extends `L13569 (a)` from width 8 to every fixed real width `W > 1`
with `m = ceil(log_(3/2) W)`, giving logarithmic band residence for
every fixed width.

*Report, not derived here.* A second reader judged this write-up
correct as written, and reproduced the certificate. That reader's
wording of the result is the one used above: it is a lower bound for
the expression that the estimate computes, under the size test (L),
and not a lower bound for the number of endpoints. The argument uses no
published theorem.

**Argument.** It has four steps.

*Step 1: many strings.* Take an interval of r sites of a record at
width eight, and call a list of labels on its `r + 1` vertices **tied**
when both end labels are 1 and the rule `b_(i+1) < b_i + a_i` holds on
all r edges. The tied lists number at least `2^(133 floor(r/120))`,
which is at least `2^(h r - 133)`, at every phase. Proof: cut the
interval into `floor(r/120)` blocks of 120 sites and a remainder. By
section 3 of the proof page each block carries the record of length
120 of a phase, so it has more than `2^133` bridges. Bridges of
consecutive blocks share the label 1 at their common vertex, and the
rule on each edge is a rule of one bridge, so any choice of one bridge
for each block is legal. On the remainder put the label 1 at every
vertex; that is legal because `1 < 1 + a_i`.

*Step 2: many coincidences.* Let W be the number of tied lists of a
piece of r sites. Their charts are positive integers below
`8 r 3^(r-1)`, because `2^(A_i) < 2 * 3^i` on a record (proof of Lemma
4.1) and each toll is at most 4. So the `W^2` ordered pairs have sums
among fewer than `6 r 3^r` integers. If `f(x)` is the number of pairs
with sum x, the number of ordered quadruples with equal sums is the sum
of the `f(x)^2`, and by the Cauchy-Schwarz inequality that is at least
`W^4 / (6 r 3^r)`. With step 1,

    Q >= 2^((4h - alpha) r - 532 - log2(6 r)).

*Step 3: the expression.* Fix the label 1 at each cut between a piece
and its complement, and at both ends of the path. The complement of
the four pieces consists of at most five intervals. By step 1 an
interval of l sites has at least `2^(h l - 133)` tied lists, and tied
lists on all the intervals and pieces together form a word of the
record. So `Ex >= 2^(h (k - r_1 - ... - r_4) - 665)`, and with step 2
on each piece

    Ex * (Q_1 Q_2 Q_3 Q_4)^(1/4)
        >= 2^(h k - (alpha/4)(r_1 + ... + r_4) - O(log k)).

The terms `h r_j` of the pieces cancel against the same terms of Ex.
The bound also holds when, for each string outside, only the strings
of the pieces that are compatible with it are counted: every tied
choice outside is compatible with every tied list of each piece.

*Step 4: the two conditions.* By (L) the sum of the `r_j` is at most
the smaller of `4 (k - n) + o(n)` and k. If `k <= 4n/3`, the exponent
of step 3 is at least `h k - alpha (k - n) - o(n)`, which is
`alpha n - (alpha - h) k - o(n)`; it decreases in k because
`alpha > h`, so it is at least its value at `k = 4n/3`, which is
`(4h - alpha) n / 3 - o(n)`. If `k >= 4n/3`, the exponent is at least
`(h - alpha/4) k - O(log k)`; it increases in k because `h > alpha/4`,
so it is again at least `(4h - alpha) n / 3 - O(log n)`. The two
conditions of (L) meet at `k = 4n/3`, which is the clock of L13504.
Dividing by `log2 Y = alpha n` gives the exponent
`(4h/alpha - 1)/3`.

*Other numbers of pieces.* For even `p >= 4`, take p pieces and, for
each, the number of ordered p-tuples of strings whose first `p/2`
charts and last `p/2` charts have equal sums. The sums of `p/2` charts
lie among fewer than `4 p r 3^(r-1)` integers, so this number is at
least `2^((p h - alpha) r - O(log r))`, with a constant that depends on
p. The expression of step 3 becomes at least
`2^(h k - (alpha/p)(r_1 + ... + r_p) - O(log k))`, and (L) now bounds
the sum of the lengths by the smaller of `p (k - n) + o(n)` and k. The
two conditions meet at `k = p n / (p - 1)`, where the exponent is
`(p h - alpha) n / (p - 1)`. Dividing by `alpha n` gives
`(p h/alpha - 1)/(p - 1)`, which equals
`h/alpha - (1 - h/alpha)/(p - 1)` and so increases with p. For two
pieces, the number of ordered pairs of strings with equal charts is at
least W, from the pairs of equal strings. The expression is then at
least `2^(h k - (h/2)(r_1 + r_2))` with `r_1 + r_2` at most the smaller
of `2 (k - n) + o(n)` and k, so its exponent is at least
`h n - o(n)` at every clock. For three pieces the write-up bounds the
third moment through the geometric mean of the second and fourth
moments. That mean is at least `2^((5h - alpha) r / 2)` up to a power
of r, and `(5h - alpha)/2 >= 3h - alpha` because `alpha >= h`. The
write-up uses the weaker exponent `3h - alpha`, with which the
argument of step 4 gives `(3h/alpha - 1)/2`. So `0.54892...` is a
value that the three-piece estimate cannot beat, not a value that it
reaches.

**What it does not give.** The statement is about one way of counting.
It bounds from below the expression that the estimate computes; the
number of endpoints in the target arc can be far smaller. It covers
the estimates that bound each piece by a moment of its own and use the
size test (L). It does not cover an estimate that uses the
contributions of the pieces jointly, at the arc that the endpoint
prescribes: cancellation between different pieces is not excluded. It
says nothing about any other method, and it gives no orbit and no
path. The corpus has no proof that eightfold square-root residence is
impossible, and none that it is possible; the nearest claim is
L13504, whose clause (b) stops at the exponent `0.62041...` at width
eight.

## Width eight: a lower bound at the shorter clock

The **shorter clock** of a band `[X/8, X)` is `floor(log3(X/4))`. For
an endpoint z in the top octave `[X/2, X)` of the band it is about
`log3 z`, that is `0.63092... log2 z`. The clock of clause (a) of
L13504 is `ceil((4/3) log3 Y)` for endpoints in `[Y, 2Y)`, about
`0.84123... log2 Y`. So the shorter clock is three quarters of the
clock of L13504.

**Statement.** Let `h = 133/120`, and assume the certificate of the
section before this one. For every integer `l >= 1` put
`k = 120 l + 2`. There is a real L with `3^k < 2L < 3^(k+1)` such that,
with `X = 8L`, the shorter clock of the band `[X/8, X)` is k, and at
least

    2^(133 l) / (27 k (k + 1))

distinct odd integers of `[X/2, X)` are the endpoint of a path of
length k whose `k + 1` values all lie in `[X/8, X)`. As l grows this
number is `X^(h/alpha - o(1))`, and

    h/alpha = 133/(120 alpha) = 0.69928...

So for arbitrarily large X one band of width eight holds more than
`X^0.699` endpoints of paths that are clean throughout at the shorter
clock. The paths start at many different integers.

*Report, not derived here.* A second reader judged this write-up
correct as written, and called the construction effective. The
certificate it rests on is computed, as the section before this one
says. The argument uses no published theorem.

**Argument.** It has four steps.

*Step 1: a phase and its label lists.* The cuts `-i alpha` modulo 1,
for `0 <= i <= k`, are `k + 1` points of the circle, so some arc
between two neighbours has length at least `1/(k + 1)`. Let `theta`
in `[0, 1)` be the midpoint of such an arc. Then for `0 <= i <= k` the
fractional part of `theta + i alpha` lies between `1/(2 (k + 1))` and
`1 - 1/(2 (k + 1))`. Put `f_i = floor(theta + i alpha)`, so `f_0 = 0`,
and `a_i = f_(i+1) - f_i`: this is the record of length k of the phase
`theta`. Consider the lists of labels `b_0, ..., b_k` made of l
bridges, on the edges `0` to `120 l - 1`, followed by two more edges
that go from the label 1 to the label 2 as follows. If `a_(k-2) = 2`,
put `b_(k-1) = b_k = 2`. If `a_(k-2) = 1`, put `b_(k-1) = 1` and
`b_k = 2`; then `a_(k-1) = 2`, because two consecutive advances add up
to at least 3, as `2 alpha > 3`. In both cases the rule
`b_(i+1) < b_i + a_i` holds on every edge, `b_0 = 1` and `b_k = 2`.
By the certificate there are more than `2^(133 l)` such lists.

*Step 2: integers with these labels.* Fix one list. Put
`S_i = f_i + 1 - b_i`, so `S_0 = 0`, and
`e_i = S_(i+1) - S_i = a_i + b_i - b_(i+1)`, which is at least 1 by the
rule. Put `D_i = sum_{j<i} 3^(i-1-j) 2^(S_j)`. The congruence

    3^k z_0 + D_k = 2^(S_k)   (mod 2^(S_k + 1))

has exactly one solution `z_0` modulo `2^(S_k + 1)`, because `3^k` is
odd. Every positive integer `z_0` in that class is odd, and its path
has the halving exponents `e_0, ..., e_(k-1)`. Proof: for `i < k`
reduce the congruence modulo `2^(S_i + 1)`, using

    3^k z_0 + D_k = 3^(k-i) (3^i z_0 + D_i) +
                    sum_{j=i}^{k-1} 3^(k-1-j) 2^(S_j).

The `S_j` increase strictly, so only the term `j = i` of the last sum
survives, and `2^(S_k)` vanishes. That leaves
`3 (3^i z_0 + D_i) + 2^(S_i) = 0` modulo `2^(S_i + 1)`, which forces
`3^i z_0 + D_i = 2^(S_i)` modulo `2^(S_i + 1)`. Hence
`z_i = (3^i z_0 + D_i) / 2^(S_i)` is an odd integer for every
`i <= k`, and `z_(i+1) = (3 z_i + 1) / 2^(e_i)`. As `z_(i+1)` is odd,
`e_i = v2(3 z_i + 1)` and `z_(i+1) = O(z_i)`.

*Step 3: one band for many lists.* The modulus is
`2^(S_k + 1) = 2^(f_k)`, since `b_k = 2`, and
`2^(f_k) <= 2^theta 3^k`. For `z_0` put `L_z = z_0 / 2^(1 + theta)`.
The `z_0` with `(3/4) 3^k <= L_z <= (11/8) 3^k` fill an interval of
length `(5/4) 2^theta 3^k`, longer than the modulus. So each list has
a positive `z_0` in its class with `L_z` in that range; choose one.
Put `y_i = 3^i z_0 / 2^(S_i)`. Then
`y_i = L_z 2^(x_i + b_i)`, where `x_i` is the fractional part of
`theta + i alpha`, and

    z_i / y_i = 1 + sum_{j<i} 1/(3 y_j).

Every `y_j` is at least `(3/4) 3^k`, so
`0 <= log2(z_i / y_i) <= k / 3^k`. Cut the line into bins of length
`1/(10 (k + 1))`. The numbers `log2 L_z` lie in an interval of length
`log2(11/6)`, which is less than 1, so they meet at most `9 (k + 1)`
bins. Let L be 2 to the power of the left end of a bin that holds the
most lists. For a list of that bin,

    log2(z_i / L) = b_i + x_i + log2(L_z / L) + log2(z_i / y_i),

and the last three terms add up to a number between `1/(2 (k + 1))`
and `1 - 1/(2 (k + 1)) + 1/(10 (k + 1)) + k / 3^k`, which is below 1.
So `z_i` lies in the band `[L, 8L)` with the label `b_i`, for every
`i <= k`: the path is clean throughout, and its endpoint lies in the
top octave. Also `(3/4) 3^k / 2^(1/10) < L <= (11/8) 3^k`, so
`3^k < 2L < 3^(k+1)` and `floor(log3(X/4)) = k` for `X = 8L`. At least
`2^(133 l) / (9 (k + 1))` lists are kept.

*Step 4: few lists share an endpoint.* The chart of a list is
`C = sum_{i<k} 3^(k-1-i) 2^(f_i) t_i`, and
`2^(f_i) t_i = 2^(S_i + 1)`, so `C = 2 D_k`. Two different lists have
different charts. Indeed `S_k = f_k - 1` for every list, so `D_k`
fixes the class of `z_0`, hence by step 2 the halving exponents, the
`S_i` and the labels `b_i = f_i + 1 - S_i`. By
the identity of Lemma 2.1 of the proof page,
`2^(f_k) v_k = 3^k v_0 + C` with `v_k = z_k`, because `b_k = 2`. So the
charts of the kept lists with one common endpoint `z_k` lie in one
residue class modulo `3^k`. A chart is a positive integer below
`8 k 3^(k-1)`, and that range holds at most 3k integers of one class.
So the kept lists have at least `2^(133 l) / (27 k (k + 1))` distinct
endpoints. Finally `2^(133 l) = 2^(h (k - 2))` and `3^k > X/12`, so
`2^(h k) > (X/12)^(h/alpha)`, and the factors `k (k + 1)` are
`X^(o(1))`.

**How it stands beside clause (a) of L13504.** There is no conflict.
Clause (a) counts the endpoints in `[Y, 2Y)` of admissible paths of
length `ceil((4/3) log3 Y)`, and bounds them by `Y^(0.62041... + eta)`
at width eight. Take the band system whose one band is `[X/8, X)`. For
large X, a path of that longer length whose values all lie in the band
is admissible, and its last k steps form a path of the shorter length
whose values all lie in the band. The converse fails: a path of the
shorter length need not extend backward inside the band. So the
endpoints of the paths that stay in the band at the longer clock are
among the endpoints at the shorter clock. Clause (a) bounds the first
set from above, and this section bounds the second from below. The two
together say that most of the endpoints built above end no path of the
longer length that stays in the band.

**What it gives and what it does not.** It closes one finite test. A
bound of the form `X^(1/2 - eta)` for the endpoints of clean paths at
the shorter clock is false at width eight. So a count of the endpoints
of the paths of that length cannot show that eightfold square-root
residence is impossible; a count must follow each value further back.
It gives no orbit: the paths have different starts, and nothing says
that many of them lie on one orbit. It gives no witness and no
divergent orbit.

### The same construction at width four

**Statement.** Put `h_4 = 1 - (2 - alpha)^2 = 0.82774...`. For
arbitrarily large X the band `[X/4, X)` holds at least
`X^(h_4/alpha - o(1))` distinct endpoints of paths of length
`floor(log3(X/4))` whose values all lie in that band, and

    h_4/alpha = 0.52224...

This is above `1/2`. So the bound `X^(1/2 - eta)` for endpoints at the
shorter clock is false at width four too.

*Report, not derived here.* No second reader has read this argument;
its write-up says that its proofs were not reviewed. The write-up
reports one computed case: at `k = 16`, of 2916 paths built this way,
1273 lie in one band, with lower edge 76255937, and have distinct
endpoints. The program is not in the repository and the figures were
not rerun. The corpus holds one other case:
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_proof|section 12 of the proof page of L13503 records 352 clean endpoints at the shorter clock in the band [X/4, X) at X = 2^16]].
The clock of L13503 is `ceil((7/10) log2 X)`, longer than the shorter
clock, so this statement does not conflict with L13503.

**Argument.** It is the argument above with two changes; the other
steps are the same and are compressed here. In a band `[L, 4L)` the
label `b_i = floor(log2(z_i / L))` is 0 or 1, the toll is
`2^(1 - b_i)`, and `v_i = 2^(1 - b_i) z_i` satisfies
`2^(a_i) v_(i+1) = 3 v_i + 2^(1 - b_i)`.

*First change: the count of label lists.* Take the phase `theta` and
the record of length k as in step 1. A list `b_0, ..., b_k` of labels
0 and 1 obeys `b_(i+1) < b_i + a_i` on every edge exactly when no edge
of advance 1 goes from the label 0 to the label 1. The edges of advance
1 number `d = 2k - f_k`, which is less than `(2 - alpha) k + 1`, and no
two of them share a vertex, because `2 alpha > 3`. Each of them allows
3 of the 4 pairs of labels, and each vertex on none of them allows
both labels. So the legal lists number `3^d 2^(k + 1 - 2d)`. Fixing
`b_0 = 0` and `b_k = 1` divides that by at most 9, for `k >= 3`. Since
`3^d 2^(-2d) = 2^(-(2 - alpha) d)`, at least `2^(h_4 k) / 9` lists
remain.

*Second change: no two lists share an endpoint.* With `b_0 = 0` put
`S_i = f_i - b_i`. Steps 2 and 3 go through with the modulus
`2^(S_k + 1) = 2^(f_k)`, with `z_0 / 2^theta` chosen between
`(6/5) 3^k` and `(14/5) 3^k`, and with a band `[L, 4L)` such that
`floor(log3 L) = k`; a bin keeps at least one list in `13 (k + 1)`.
Then `X = 4L`. At the endpoint `v_k = z_k`, because `b_k = 1`. The
tolls 1 and 2 differ modulo 3, so `2^(a_i) v_(i+1)` modulo 3 gives the
toll at i, hence `b_i`, and then
`v_i = (2^(a_i) v_(i+1) - 2^(1 - b_i)) / 3`. Going down from `i = k`,
the endpoint determines the whole list. At width eight this step
fails, because the tolls 4 and 1 agree modulo 3; that is why step 4
above counts charts in a residue class.

## Width eight: few visits far below the ceiling, and a next lemma

This section reports two consequences of L13504 for a witness of
eightfold square-root residence, and one statement that would exclude
a witness. A witness has `N >= c sqrt(X)` consecutive pairwise
distinct values of one orbit of O, of which `D_0 = o(N)` lie outside
the union U of the bands of a band system of width 8 below X.

**Statement (heights).** In a witness, for every real `tau` with
`0 < tau < 30 alpha/59`, only `o(N)` of the N values are at most
`X^tau`. Here `30 alpha/59 = 1/(2 d_8) = 0.80591...`.

**Statement (narrower bands).** In a witness, choose in each band
`[L_j, 8 L_j)` any interval `[L'_j, 5 L'_j)` that it contains. Then
the share of the N values that lie outside the union of the chosen
intervals has a positive lower limit.

*Report, not derived here.* A second reader judged both statements
correct as written. Both rest on
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1), which is conditional on a published Subspace theorem]],
so they are conditional on that theorem too, and not effective.

**Argument (heights).** It runs the proof of clause (b) of L13504,
section 10 of the proof page, with `sigma = 1/2`, and stops the last
sum early. Fix `tau` and choose `eta > 0` with
`tau (d_8 + eta) < 1/2`. Take `rho`, `eps` and `Y_0` from clause (a)
of L13504 for `R = 8` and this `eta`. The steps of section 10 on the
potential and on the windows use `sigma` only through `sigma > 0`.
With `sigma = 1/2` they show the following. Apart from at most
`D_0 + X^(1/4) + k_max + K (D_0 + log2 X)` indices, every index t of
the stretch has a value `z_t` in U that is the endpoint, in
`[Y_t, 2 Y_t)`, of a path admissible for `Y = Y_t`, the power of 2
with `Y_t <= z_t < 2 Y_t`. Here K depends on `rho` and `eps` only, and
the number of excepted indices is `o(N)`. The values are distinct. By
clause (a), for each power of 2, Y, at least `Y_0`, at most
`Y^(d_8 + eta)` of them lie in `[Y, 2Y)`. Summing over the powers of 2
up to `X^tau` only, the values `z_t <= X^tau` number at most

    o(N) + K' X^(tau (d_8 + eta)),

for a constant `K'`. This is `o(N)`, because `N >= c sqrt(X)` and
`tau (d_8 + eta) < 1/2`. The condition on `tau` is `tau d_8 < 1/2`,
and `1/(2 d_8) = 360 alpha / 708 = 30 alpha/59`.

**Argument (narrower bands).** The chosen intervals have
`L_j <= L'_j <= (8/5) L_j`. So
`L'_(j+1) >= L_(j+1) >= 16 L_j >= 10 L'_j` and
`5 L'_j <= 8 L_j <= X`: they are the bands of a band system of width 5
below X. Clause (b) of L13504 for `R = 5` and `sigma = 1/2` gives
`delta > 0` such that, for large X, more than `delta N` of the values
lie outside their union.

**What these give.** A witness must spend almost all its time above
`X^0.8`. And whatever part of width five is chosen in each band, a
fixed positive share of its values lies outside the chosen parts. The
corpus has no proof that excludes a witness of that kind.

**A next lemma (open).** For an integer `n >= 1` put `P = 3^n`. A
**schedule** of length n is a list `a = (a_0, ..., a_(n-1))` of
integers, each at least `-1`, with partial sums `A_0 = 0` and
`A_j = a_0 + ... + a_(j-1)`. A list of labels `b_0, ..., b_n` in
`{0, 1, 2}` **fits** the schedule when `a_i + b_i - b_(i+1) >= 1` for
`0 <= i < n`. For a schedule and a list that fits it put

    B(a, b) = sum_{i<n} 3^(n-1-i) 2^(A_i + 2) 2^(2 - b_i),

a positive integer, since `A_i >= i - 2`. Consider sequences of pairs
of schedules `a^-` and `a^+`, one pair for each n, such that for both
schedules `max_{j <= n} |A_j - alpha j| = o(n)`, and the sites
`0, ..., n - 1` split into `o(n)` consecutive runs and `o(n)` further
sites, where on each run the advances are those of the record of some
phase. The lemma asks for one `delta > 0` such that, for every such
sequence, at most `P^(1/2 - delta + o(1))` integers w with
`1 <= w <= P` satisfy, for some list `b^-` that fits `a^-` and some
list `b^+` that fits `a^+`,

    2^(A_n^- + 2) w = B(a^-, b^-)   (mod P),
    4 P w + B(a^+, b^+) = 0   (mod 2^(A_n^+ + 2)),
    b_n^- = b_0^+,    v2(w) = 2 - b_n^-.                          (N)

Here `A_n^-` and `A_n^+` are the last partial sums of the two
schedules. The two congruences test one integer w against the n steps
before it and the n steps after it.

*Report, not derived here.* A second reader judged the lemma correct
as a sufficient condition: if it holds, no witness exists. The corpus
has no proof of the bound itself, and the write-up calls it
conjectured. The reduction, as the write-up outlines it, uses the
identity of Lemma 2.1, the potential of section 10 and the records of
sections 3 and 5 of the proof page of L13504. It does not use the
Subspace theorem.

**Why it would suffice, in outline.** The write-up gives this
reduction in a paragraph, and this page compresses it in the same way.
Let z be a value of a witness, in a band, with label b and
`Y <= z < 2Y` for a power of 2, Y. Put `n = ceil(log3(8Y))` and
`w = 2^(2 - b) z`, so `1 <= w < 8Y <= P` and `v2(w) = 2 - b`. Take the
n steps of the orbit that end at z and the n steps that start at z,
with their advances `a_i = e_i - b_i + b_(i+1)` and their labels; a
value outside U has the label 0, as in L13504. The identity (2.2) of
the proof page of L13504 reads
`2^(A_n + 2) v_n = 4 P v_0 + B(a, b)` on each half. On the first half
`v_n = w`, which gives the first congruence of (N) modulo P. On the
second half `v_0 = w`, which gives the second congruence. The label of
z is the last label of the first half and the first label of the
second. So every such z gives a w that passes (N) for the two
schedules of its own orbit. The other steps are those of sections 5
and 10 of the proof page, taken on both sides of z: the potential
keeps `N - o(N)` values z whose two halves have `o(n)` bad edges and
a variation of the potential of `o(log Y)`; the product of the ratios
`z_(i+1)/z_i` then gives `|A_j - alpha j| = o(n)`; and Lemma 3.2, with
a block length that grows slowly, gives the runs and at most
`2^(o(n))` pairs of schedules. A bound `P^(1/2 - delta + o(1))` for
each pair, summed over the pairs and over the powers of 2 up to X,
then leaves fewer than `N - o(N)` values, while the values are
distinct. This page does not check those steps in detail.

**What is known about the count.** Each schedule alone admits many
lists. The write-up reports that at length 120 and width eight every
record has fewer than `2^136` words; this figure is computed, the
program is not in the repository, and the figure was not rerun in the
repository. So one half alone has at most `2^(136 n / 120 + o(n))`
lists, that is `P^(0.71505... + o(1))`. A schedule that is the record
of one phase has at least `P^(0.69928... - o(1))` of them, by step 1
of the section on the limit of the four-piece count. Both exponents
are above `1/2`. So counting the lists of one half cannot prove the
lemma: what is missing is a bound for the integers w that pass both
congruences at once.
[[research/g2_divergence/band_residence/h1_and_depth_one_visits|The section on two counts of midpoints, on another page of this folder, reports a bound for the w whose two halves nearly agree]],
and
[[research/g2_divergence/band_residence/count_of_centers|the page on where the count of centers stops reports what is known beyond that]].

## Precedents in print for the method

The count of L13504 codes the values of a path by labels inside a band
and counts label words with carries. Two published results count
numbers confined to an interval, or to a set of digits, in a comparable
way. L13504's card names neither.

- [[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_1|Flatto, Lagarias and Pollington's Theorem 1.1 bounds by a power of x the number of positive reals up to x whose products with the powers of p/q all have their fractional parts in one short interval]],
  under two conditions on the interval that the library's page states.
- [[../library/abram_lagarias_2014_3adic_cantor_intersections/theorem_1_6|Abram and Lagarias's Theorem 1.6 presents by a finite labelled graph the 3-adic integers that have only the digits 0 and 1 together with given integer multiples of them, and gives the Hausdorff dimension of that set as the logarithm to base 3 of a Perron eigenvalue]].

The library holds both statements at read status claims checked, with
the proofs not verified. They are precedents for three parts of the
method: confinement to an interval, coding by a finite alphabet, and
the count of carries by the states of a graph. Neither counts the
integers that end a path of the odd map in an interval, and no report
of this folder uses either.
