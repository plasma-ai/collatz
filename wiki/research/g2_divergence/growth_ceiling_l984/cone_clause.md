---
name: research/g2_divergence/growth_ceiling_l984/cone_clause
title: The cone clause, a statement on lattice points that would give the gap floor
desc: |
  The cone clause says that Z + S(q^d, 2^(d')) is not divisible by
  2^(dM) when Z is a small integer and S has small coefficients on an
  ordered set of lattice points in a cone. At a height h it would give
  more than c log2 N gaps in every window of N >= C (1 + b(n)) terms,
  for C > 1/h. Reports: that transfer, the failure without the order,
  a one-column family that refutes it above 1/(1 + log2 3), a column
  lemma, and three barriers. Below that height it is open.
tags: []
sources: []
created: 2026-12-04T02:17:09Z
updated: 2026-12-07T09:42:30Z
---

# The cone clause, a statement on lattice points that would give the gap floor

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page states the cone clause, a statement about sums over
lattice points that would give a floor for the number of gaps of a
window. The clause is false above the height `1/(1 + log2 3)`, it is
neither proved nor refuted at or below it, and it bounds no orbit.** The
page has the clause, the transfer from it to the gap floor, two
families that limit it, a lemma on its columns, three reports on
ways of proving it that give nothing, and a statement on rows that
is the clause in other words.

**Setting.** `T` is the shortcut map, `b(n)` the bit length of n,
`q = 2/3`, `alpha = log2 3`, `delta = alpha - 1`, and `Z_(2)` is the
ring of the rational numbers with odd denominator. Gaps, circuits
and the gap floor at an entrance C are as on
[[research/g2_divergence/growth_ceiling_l984/gap_counts|the page on lower bounds for the number of gaps, which has what is reported for one marked gap and for gaps left out]].
The linear floor (LF) is the floor `E_t(n) >= c t - B (1 + b(n))`
for the even steps, with some `c > 0` and B. The clause is not known
to give it: what it would bound is a number of blocks.

**Standing of what is here.** Each report says what stands behind
it. Where a report says that the argument was checked line by line,
the author of this page followed every step as it stands on the
page; that is one reading and not a review. Nothing on this page has
a tier, and no record of a reading is filed. The programs that the
reports name are not in the repository and were not rerun.

## The clause

Let `w > 0` and `h > 0` be real. A **candidate** at `(w, h)` is the
following data.

- Integers `d, d', M >= 100` with `M <= 5 d' <= w d`.
- An integer Z with `1 <= Z <= 2^(h d M)`.
- A polynomial `S = sum_i c_i X^(l_i) Y^(u_i)` with finitely many
  terms, integer coefficients `0 < c_i <= 2^(w d)`, integer
  exponents `0 <= l_i <= M` that do not decrease with i, and integer
  exponents `u_i >= 0` that increase strictly with i.
- The cone: `d' u_i <= delta d l_i + log2 Z` for every i.
- The congruence: `Z + S(q^d, 2^(d'))` lies in `2^(d M) Z_(2)`.

**The cone clause at `(w, h)`** says that there is no candidate at
`(w, h)`. The number h is its height. The points `(l_i, u_i)` are
lattice points under a line of slope `delta d/d'`, moved up by
`(log2 Z)/d'`; the terms with one first exponent l form the
**column** l.

**Where it comes from.**
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0) puts the positions of the even steps of a window on one grid, of stride d]].
With a second grid, of stride `d'`, for the even counts, the
identity of a window becomes the congruence above: a gap with j even
terms before it has a coefficient near `2^j`, which is a small
multiple of a power of `2^(d')`.
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The last section of the page of reported obstructions states two exclusions of this kind]].
Its second one is the cone clause at the height `h = 1/10 + eps`.
Its first one has the cone `50 d' u_i <= 29 d l_i`, which is inside
the cone of the clause because `29/50 < delta`; so the cone clause
at `(w, h)` gives that first exclusion with `eta = h`.

## The transfer to the gap floor

*Report.* A second reader of the write-up found that it stands. The
argument on this page was checked line by line when it was written.

**Statement.** For all real `w > 0`, `h > 0` and `C > 1/h` there are
`c > 0` and `N_0` such that, for every `n >= 1` and every integer
`N >= max(N_0, C (1 + b(n)))`: if the first N terms of the orbit of
n have at most `c log2 N` gaps, there is a candidate at `(w, h)`.

**So the transfer is conditional.** If the cone clause holds at one
`(w, h)`, the gap floor holds at every entrance `C > 1/h`. A height
above `1/10` would give the entrance 10. The condition is not
proved at any height, and it is false at every height above
`1/(1 + log2 3)`, as a later section shows.

**The argument.** Let the first N terms have `rho` gaps, in order.
For the gap g let `o_g` be the number of odd terms before it. Number
the even terms of the window `0, 1, 2, ...`, and let the gap g hold
those with the numbers `e_(g-1) <= u < e_g`, where `e_0 = 0`. The
last gap may be cut by the end of the window.

*The identity.* With O the number of odd terms,

    n + 1 + sum_g q^(o_g) sum_(e_(g-1) <= u < e_g) 2^u = 2^N 3^(-O) (T^N(n) + 1).

This is identity (3.1) of
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_proof|the proof of L13555]]:
the even term with the number u is at the position `o_g + u`, and
`3^u q^(o_g + u) = 2^u q^(o_g)`.

*The size.* `e_g <= delta o_g + log2(n + 1) + g`. A block of k even
terms from x ends at `v = x/2^k`, a positive integer, so
`2^k (v + 1) = x + 2^k <= 2 (x + 1)`. A run of r odd terms
multiplies `x + 1` by `(3/2)^r`. Used in turn from n, the two give
`2^(e_g) (v + 1) <= 2^g (3/2)^(o_g) (n + 1)` for the term v after
the gap g.

*The grid.* Take an integer Q with `Q >= 400`, `Q >= 400/w` and
`(1 + alpha)/(100 Q) < (h - 1/C)/4`. Among the `Q^rho + 1` points
made of the fractional parts of `100 k o_g / N`,
`0 <= k <= Q^rho`, two lie in one box of side `1/Q`. The
difference of their two k gives an integer M, a multiple of 100
with `100 <= M <= 100 Q^rho`, such that each `M o_g / N` is within
`1/Q` of an integer `l(g)`. The `l(g)` do not decrease with g and
lie in `[0, M]`. If `rho = 0`, take `M = 100`. Put

    c = 1/(8 log2 Q),   d = floor(N/M),   d' = max(100, ceil(M/5)),   r_g = o_g - d l(g),   R = max_g |r_g|.

If `rho <= c log2 N`, then `M <= 100 N^(1/8)`,
`d >= N^(7/8)/100 - 1` and `R <= (d + 1)/Q + M`. So for large N, in
terms of w, h and C only: `d >= 100`, `5 d' <= w d`, and
`4R + rho (d' + 1) + d' <= w d`.

*The candidate.* Put `P = max(rho - 1, 0)`,
`D = 2^rho 6^R 2^(d' P)` and `Z = D (n + 1)`. For a gap g and an
integer `k >= 0` let `I(g, k)` be the set of the numbers u of the
gap g with `k d' <= u < (k + 1) d'`. For each `I(g, k)` that is not
empty, S has one term, with the exponents `(l(g), k + g - 1)` and
the coefficient

    2^rho 6^R q^(r_g) 2^(d' (P - g + 1)) sum_(u in I(g, k)) 2^(u - k d').

- *The coefficients.* `6^R q^(r_g) = 2^(R + r_g) 3^(R - r_g)` is an
  integer between 1 and `9^R`, and the inner sum is at most
  `2^(d') - 1`. So each coefficient is a positive integer below
  `2^(rho + 4R + (P + 1) d')`, which is at most `2^(w d)`.
- *The order.* The first exponents `l(g)` do not decrease. Inside a
  gap the k that occur increase strictly. From a gap to the next one
  k does not decrease and g grows by 1. So the second exponents
  increase strictly.
- *The cone.* For u in `I(g, k)`,
  `k d' <= u < e_g <= delta o_g + log2(n + 1) + g`. So
  `d' (k + g - 1) - delta d l(g)` is at most
  `log2(n + 1) + g + (g - 1) d' + delta R`, and that is at most
  the number `log2 Z`.
- *The congruence.* At `(q^d, 2^(d'))` the term of `I(g, k)` is
  `D q^(o_g)` times the sum of `2^u` over u in `I(g, k)`. So
  `Z + S(q^d, 2^(d'))` is D times the left side of the identity. It
  lies in `2^N Z_(2)`, and `N >= d M`.
- *The height.* `log2(n + 1) <= b(n) < N/C` and `N < (d + 1) M`. And
  `log2 D = rho + P d' + (1 + alpha) R`. So `(log2 Z)/(d M)` is at
  most `(1 + 1/d)/C + (rho + P d')/(d M)` plus
  `(1 + alpha)((1 + 1/d)/(Q M) + 1/d)`. With `M >= 100` and the
  choice of Q this is below h for large N.

So a window with at most `c log2 N` gaps gives a candidate.

**The clause asks more than the gap floor.** In a candidate that
comes from a window, each coefficient is a fixed multiple of a block
of consecutive binary ones, and each even term is used once. A
general candidate has free coefficients. So the clause is sufficient
for the gap floor and is not known to be necessary: a candidate at a
height says nothing against the gap floor. This remark is from a
reader's summary, and no second reader has read it.

## Without the order of the second exponents the clause is false

*Report.* A second reader of the write-up found that it stands, and
ran the construction with exact integers. The argument on this page
was checked line by line when it was written.
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has the statement, as the third report of its last section]];
the construction is given here.

**Statement.** Take out of the definition of a candidate the
condition that the `u_i` increase strictly, and keep the rest, with
the smaller cone `50 d' u_i <= 29 d l_i`. Then there are such data
for all `w, h > 0`.

**The construction.** Take integers `M >= max(100, 2/h)`,
`d' >= max(100, M/5)` and `d >= max(100, 5 d'/w)`, and start with
the sum `Z = 2^(2d)`. For `t = 2d, 2d + 1, ..., d M - 1` in turn
write

    t = d i + d' j + r,   i = floor(t/d),   j = floor((t - d i)/d'),   0 <= r < d'.

If the binary digit of weight `2^t` of the sum so far, read in the
2-adic integers, is 1, add the term `2^r X^i Y^j`. Its value at
`(q^d, 2^(d'))` is `2^t / 3^(d i)`, so it clears that digit and
leaves the lower digits zero. At the end the sum lies in
`2^(d M) Z_(2)`. Every term has `2 <= i < M` and
`0 <= d' j < d <= (29/50) d i`. The terms at one point `(i, j)` have
distinct r, so their coefficients add up to less than `2^(d')`,
which is at most `2^(w d)`. And `Z = 2^(2d) <= 2^(h d M)`.

**What it shows.** The second exponent j goes back to 0 each time i
grows, so the points are not ordered as in a candidate. The data lie
inside the range `M <= 5 d' <= w d` of the clause, and not only
where M is large against `d'`. So a count of the lattice points of
the cone does not give the clause: a proof has to use that the
second exponents increase strictly, as the numbers of the even terms
of an orbit do. The second reader ran the construction at
`(d, d', M) = (8000, 100, 200)` and reports 15,840 points and a
2-adic order of 1,600,000.

## Above the height 1/(1 + log2 3) the clause itself is false

*Report.* The family is from the second reader of the write-up of
the transfer, and a later reader's summary says that a program of
its own confirmed it. The argument on this page was checked line by
line when it was written. It is filed as a report and not as a
claim.

**Statement.** For every `w > 0` and every `h > 1/(1 + log2 3)`
there is a candidate at `(w, h)` with one column. So the cone clause
is false at every such height. `1/(1 + log2 3) = 0.3868...`.

**The family.** Take `M >= 100` so large that there is an integer i
with `M/(1 + alpha) <= i <= h M` and `i < M`; take
`d' = max(100, ceil(M/5))` and an integer
`d >= max(100, 5 d'/w)`. Put `Z = 2^(d i)`, and let U be the least
positive residue of `-3^(d i)` modulo `2^(d (M - i))`. Write U in
the base `2^(d')`, and let S have, for each digit `c_j != 0` of U,
the term `c_j X^i Y^j`.

- The coefficients are below `2^(d')`, which is at most `2^(w d)`.
  The first exponent is i for every term, and the second exponents
  increase with the place of the digit.
- The cone holds: a digit at the place j has
  `d' j < d (M - i) <= alpha d i = delta d i + log2 Z`, because
  `i >= M/(1 + alpha)`.
- `Z <= 2^(h d M)`, because `i <= h M`.
- `Z + S(q^d, 2^(d')) = 2^(d i) (3^(d i) + U)/3^(d i)`, and
  `2^(d (M - i))` divides `3^(d i) + U`. So the sum lies in
  `2^(d M) Z_(2)`.

The second reader reports the case `d = 4096`, `d' = 100`,
`M = 100`, `i = 40`: 2,458 terms and a 2-adic order of 409,601.

**What it leaves.** At a height `h <= 1/(1 + log2 3)` the family
gives nothing, and there the corpus has no proof and no refutation
of the clause. The heights that would give the entrance 10 are
those above `1/10`. The digits of U are an arbitrary pattern of bits, so the
family is not the image of a window of an orbit, and it says nothing
against the gap floor.

## A lemma on the columns of a candidate

*Report.* A second reader confirmed this by a proof of its own. The
argument on this page was checked line by line when it was written.

Let a candidate at `(w, h)` have `w <= 1`. For a column l put
`C_l = sum c_i 2^(d' u_i)` over its terms, and let `s_l` and `e_l`
be the least and the greatest `u_i` of the column. Let `l < l'` be
two columns that follow one another, with
`d l' + d' s_(l') <= d M`, and put

    Sigma = Z + sum over the columns j < l of q^(d j) C_j.

**Lemma.**

- (1) `Sigma` is divisible by `2^(d l + d' s_l)` in `Z_(2)`, and
  `C_l` is the least positive residue of `-(3/2)^(d l) Sigma` modulo
  `2^(d (l' - l) + d' s_(l'))`.
- (2) `C_l < 2^(w d + d' e_l + 1)`, while the modulus has the
  exponent `d (l' - l) + d' s_(l')` and `s_(l') >= e_l + 1`. So at
  least `d (l' - l) + d' - w d - 1` leading binary digits of that
  residue are zero.

*Proof.* The term `q^(d j) C_j` of the column j has 2-adic order at
least `d j + d' s_j`, and that bound increases with j, because the
first exponents do not decrease and the second increase strictly.
The whole sum lies in `2^(d M) Z_(2)`, and `d M` is at least
`d l' + d' s_(l')`. So Z plus the columns up to l is divisible by
`2^(d l' + d' s_(l'))`, and `Sigma` is divisible by
`2^(d l + d' s_l)`. Hence `q^(d l) C_l` is `-Sigma` modulo
`2^(d l' + d' s_(l'))`; multiply by `(3/2)^(d l)`. For (2),
`0 < C_l <= 2^(w d)` times the sum of `2^(d' u)` over `u <= e_l`,
which is below `2^(w d + d' e_l + 1)`; and
`w d + d' e_l + 1 < d + d' (e_l + 1)`.

**What it says.** By (1) the sum of a column is fixed by Z, by the
sums of the columns below it, and by the place where the next column
starts. By (2) each change of column asks that a number fixed in
that way has `d (l' - l) + d' - w d - 1` zero digits at the top.

**Left out.** The source goes on to count the binary digits that are
free against those that are forced, and reads off a height below
which the count leaves no candidate. It gives that count as a guess
and not as a proof, and it is not filed.

[[research/g2_divergence/growth_ceiling_l984/cone_clause_repeated_columns|Another page reports repeated-column and repeated-block floors and distinct carries]],
and four filed tier-0 cards establish structured cone-clause floors and
carry obstructions:
[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|L13602 (repeated columns up to `1/(1 + alpha)` at `A = 0` and `r >= 5` repeated blocks)]],
[[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_index|L13603 (Local Carry-Restart and piecewise-periodic `s`-block floors at critical density `c_0`)]],
[[theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/_index|L13604 (quantitative carry-ratio floor, monotone independence, telescoped identity, and rational barrier)]],
and
[[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_index|L13606 (zero-import aperiodic automatic two-block floors for rank-1 `b`-Mahler sequences)]].

## Three reports on ways of proving the clause

Each report says what it closes and no more.

*Report: integer pairs with a constant or bounded-degree
determinant.* This one is already on file:
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|the last report of the last section of the page of reported obstructions has the statement and its standing]].
What it closes: a proof of the clause by two pairs of polynomials
with small integer coefficients whose determinant is a power of the
variable times a constant, or times a polynomial of bounded degree.
On positive rational cycles that meet every condition of a
candidate except that Z is an integer, some coefficient of such
pairs has a fixed share of `d M` binary digits. So such pairs do not
come from the order of the exponents, the signs and the size of Z
alone. What it leaves: a determinant that is not constant and is not
zero at the point, and pairs chosen with the integer Z.

*Report, not derived here: fifteen lattice points against pairs of
complementary degrees.* A second reader of the write-up found that
it stands, recomputed its rank with a program of its own, and made
the bound exact. Give `X^i Y^j` the weight `d i + d' j`. For a
polynomial S, a **pair** of order `d M` is a pair of polynomials
`(P, A)` with exponents in the cone `50 d' j <= 29 d i` such that
`P - S A` has only terms of weight at least `d M`. For integers
`k, L >= 1` put `M = 100 k`, `d' = 100 k` and `d = 100 L`; with
`L >= 5k/w` these have `M <= 5 d' <= w d`. Let S have the
coefficient 1 at the fifteen points `(k a, L f)`, where `(a, f)`
runs through

    (0,0), (13,1), (17,2), (39,3), (39,4), (39,5), (42,6), (44,8),
    (48,9), (48,10), (51,11), (51,13), (51,14), (51,16), (54,19).

The points are ordered as in a candidate and lie in that cone. The
statement: every nonzero pair of order `d M`, with rational
coefficients and any degree in Y, has degree in X at least `51 k`,
which is `0.51 M`. The second reader gives the least degree as
`51 k + ceil(4k/29)`.

- *The argument, in outline.* Multiplication by S keeps the classes
  of the exponents modulo `(k, L)`. In each class the equations for
  a pair of degree below `51 k` are one matrix of zeros and ones,
  with 795 columns for the coefficients of A. The source finds its
  rank to be 795 modulo 2, by two programs. So `A = 0`; then every
  term of P has weight below `d M`, and `P = 0`.
- *What it closes.* In one variable, Lemma 2.3 of the proof of
  L13534 has two pairs whose degrees add up to at most M. For this S
  no two pairs in two variables do. So that lemma has no form in two
  variables that holds for every S of the clause.
- *What it leaves.* It is no candidate and no statement on the
  clause. The second reader notes that this S has
  `Z + 15 >= 2^((1 - 0.54 alpha) d M)` for every Z that satisfies
  the congruence, and `1 - 0.54 alpha > 0.144`. The source also
  shows that the pairs of every S have a basis whose determinant is
  a power of X, with no bound for degrees or coefficients; that part
  stands and bounds nothing.
- *Beside it.* The first report of the last section of the page of
  reported obstructions is about pairs of the same kind: there, for
  other S, the pairs of degree up to the larger of the least degree
  and its complement in M are proportional at the point.

*Report, not derived here: grouped ends of gaps in an inequality for
sums with no vanishing subsum.*
[[../library/evertse_1984_sums_of_s_units/theorem_2|Theorem 2 of Evertse (1984) bounds from below a sum of integers with no vanishing subsum]].
At the places infinity, 2 and 3 it bounds the 2-adic order of the
sum from above by the sum of the logarithms of the parts of the
summands prime to 6, up to a loss and a constant that depends on
the number of summands.
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (tier 1) uses it on a fixed number of runs, and does not compute the constant]].
A way to the gap floor would use it on a whole window. Let a word W
of odd and even letters be given, with `o(t)` odd letters before the
place t, and let a positive integer a follow W up to a time s, with
the term `x_s` there. For `J > s` put `O = o(J)`. The summands are
the head `3^(O - o(s)) (x_s + 1)` and, for each gap `[l, h)` of the
word between s and J, its two ends `-2^(l - s) 3^(O - o(l))` and
`2^(h - s) 3^(O - o(h))`, put into q groups of consecutive ends. If
a follows the word from s to J, their sum `D_s` is divisible by
`2^(J - s)`. So an upper bound below `J - s` for the 2-adic order of
`D_s` would exclude that.

- *The statement.* There are two families of words W of N letters,
  with N as large as one likes, of even density tending to
  `1 - 1/alpha`, with a number R of gaps that is `o(log N)`. Each
  word has a positive integer `a < 2^v`, `v = N/10 - 1`, that
  follows its first v letters, and no other positive integer below
  `2^v` does. For every `0 <= s <= v`, every J in a range that
  starts a little after v and ends at N, every way of putting the
  ends into `1 <= q <= R/1000` groups, and every choice of places
  among infinity, 2 and 3 that has the place 2: the upper bound of
  the theorem for the 2-adic order of `D_s`, with its loss set to
  zero and its constant set to 1, is more than `J - s + N/30`.
- *What it closes.* On these words the inequality, with at most
  `R/1000` groups, never comes below `J - s`. With the `2R` ends
  taken one by one, at `s = 0` and `J = N`, the same bound is at
  most `log2(a + 1) < N/10`. So the least number of groups for
  which that bound is below N lies between `R/1000` and `2R`; and
  with that many summands the constant of the theorem is not known.
- *What it does not say.* Nothing about an orbit. On every window of
  the statement the integer a has left the word before J, and the
  true 2-adic order of `D_s` is below `J - s`. So no bound for the
  number of gaps of the orbit of a follows, in either direction.
- *The class of the words.* The words are not windows with one
  marked gap. The part that a follows has two whole gaps of length
  at least `N^(4/5)`; whichever gap is marked, at least `N^(4/5)`
  even terms lie outside it.
- *Standing.* A second reader of the write-up found that the
  inequality stands as a limit of that estimate, and computed it
  with exact integers on five words. The same reader found that the
  write-up does not move the gap floor, for the reason of the third
  item. The argument is long and is not restated: it builds the
  words, chooses a few changed letters so that one common factor is
  small for all windows and groupings at once, and bounds from below
  the part prime to 6 of the head and of each group.

## A statement on rows that is the clause in other words

A statement that was posed as a step toward the clause at
`w = 2^(-40)` and `h = 1001/10000` is equivalent to the clause at
that `(w, h)`. In this section a candidate is a candidate there.

**The objects.** For a candidate put `B = 2^d`. The sum of the
column l, the sum of `c_i 2^(d' u_i)` over the terms with `l_i = l`,
is a positive integer. Write it in the base B, with the digits
`0 <= g(l, e) < B`, and put

    s(V) = sum over l and e of g(l, e) 3^(-d l) V^(l + e).

It is a polynomial with coefficients in `Z[1/3]` that are not
negative, `3^(d n)` times its coefficient at `V^n` is an integer,
and `s(B) = S(q^d, 2^(d'))`. For a polynomial F let `F_n` be its
coefficient at `V^n`, let `F_(<v)` be the sum of its terms of degree
below v, and put

    ||F|| = sum over n of |F_n| B^n.

Then `|F(B)| <= ||F||`, `||F G|| <= ||F|| ||G||`, and `||s|| = s(B)`.
The **allowed orders** of a candidate are the integers t with
`max(100, M - floor(M/1000)) <= t <= M`. For such a t put
`k = ceil(249 t/250)`. A **row** of order t is a polynomial A with
integer coefficients such that, with `P = (s A)_(<t)`:

- `deg A <= floor(161 t/200)`, and `A(B)` is not 0;
- P has integer coefficients;
- `||P|| + Z ||A|| < B^(249 t/250)`;
- `Z A(B) + (s A)_(<k)(B) = 0`.

**Statement.** Every candidate has a row of every allowed order. So
the statement H, that every candidate has an allowed order with no
row, is equivalent to the cone clause at `(2^(-40), 1001/10000)`: H
holds when there is no candidate, and it fails at every candidate.

**Argument.** Fix a candidate and an allowed order t.

*The lattice.* Let L be the set of the integer vectors
`(a_0, ..., a_(t-1))` for which `P = (s A)_(<t)` has integer
coefficients, with `A = sum of a_i V^i`. The coefficients of P are
`D a`, for the matrix with the entries `D_(j i) = s_(j-i)` when
`j >= i` and 0 otherwise. L has finite index in `Z^t`, a power of 3.
Clear the powers of 3 from D and take its Smith form. A diagonal
entry whose 3-adic order, after the powers are put back, is
`e < 0` asks one coordinate to be divisible by `3^(-e)`, and the
others ask nothing. So the index is 3 to the sum of those `-e`. The
sum of the r lowest orders is the least order of a nonzero minor of
D with r rows. In such a minor, with the rows J and the columns I,
every product has a denominator that divides 3 to the power
`d (sum of J - sum of I) <= d r (t - r)`. So

    [Z^t : L] <= 3^(d floor(t^2/4)).

*The box.* Put `m = floor(161 t/200)`. The integer vectors with
`0 <= a_i <= B^(179 t/200 - i)` for `i <= m` and `a_i = 0` beyond are
more than B to the power of the sum of `179 t/200 - i` over
`i <= m`, which is at least the integral of `179 t/200 - x` from 0
to `161 t/200`, that is `(31717/80000) t^2`. The index is B to the
power of at most `alpha t^2/4 < (31700/80000) t^2`, because
`3^200 < 2^317`. So two vectors of the box differ by a nonzero
element of L: a polynomial `A != 0` of degree at most m, with P
integral and `||A|| <= (t + 1) B^(179 t/200)`.

*The size.* By the cone every term of `S(q^d, 2^(d'))` is at most
`2^(w d) Z`, since `2^(delta d l) q^(d l) = 1`. The exponents `u_i`
increase strictly and `d' u_i <= (delta + h) d M`, so there are at
most `1 + 5 (delta + h) d <= 4 d` terms, and
`s(B) <= 4 d 2^(w d) Z`. Now `w d >= 500`, so `t + 1 <= 2^(w d)`
and `4 d + 1 = 2^42 w d + 1 <= 2^(w d)`. Hence

    ||P|| + Z ||A|| <= (s(B) + Z) ||A|| <= B^(179 t/200 + h M + 3 w).

Since `t >= 999 M/1000`, `h M <= (1001/9990) t`, and
`249/250 - 179/200 - 1001/9990 = 799/999000`, which times t exceeds
`3 w`. So the third condition of a row holds.

*The value at B.* Put `Q = P(B) + Z A(B)`, an integer. Then

    Q = (Z + s(B)) A(B) - (s A - P)(B).

The first term is in `B^M Z_(2)` by the congruence. The terms of
`s A - P` have degree at least t and coefficients in `Z[1/3]`, so
its value is in `B^t Z_(2)`. So `B^t` divides Q, and
`|Q| <= ||P|| + Z ||A|| < B^t`. Hence `Q = 0`.

*A root at B.* If `A(B) = 0`, then `P(B) = 0`. Write
`A = (V - B) U` and `P = (V - B) R` with integer polynomials. Then
`V^t` divides `(V - B)(s U - R)`, so it divides `s U - R`, and
`R = (s U)_(<t)`. For `F = (V - B) G` of degree `m' < t`,
`G_j = sum over e > j of F_e B^(e-j-1)`, so
`B ||G|| <= m' ||F||`, and `m' < t <= w d < B`. So U and R have
norms below those of A and P, and the step above gives
`R(B) + Z U(B) = 0`. Replace A by U and repeat. The degree falls, so
this ends at an A with `A(B)` not 0.

*The last degrees.* For `k <= n < t`,
`|P_n| < B^(249 t/250 - n) <= 1`, so `P_n = 0`. So
`P = (s A)_(<k)`, and `Q = 0` is the fourth condition.

**What it says.** H was posed as a weaker statement than the clause:
one order at each candidate, and rows of a bounded degree and size.
It is not weaker. A proof of H is a proof that there is no
candidate, and the rows that H asks to exclude exist by a count
whenever a candidate does. The count uses nothing of a candidate
but the congruence, the cone and the sizes, and it does not say what
the rows are. The argument proves neither H nor the clause.

**Standing.** *Report.* From a working text. A second reader judged
the equivalence and repaired two steps; the constants of the
statement did not change. In the step on the size the text bounded
`h M/t` by 0.1002, which is below the exact `1001/9990`, and left
out the factors `t + 1` and `1 + 4 d 2^(w d)`; the step above is the
repaired one. In the step on a root at B the text divided once and
kept the equality at B, which says nothing of the quotients; the
norms of the quotients and the step on the value at B are needed
again. That reader built rows with exact integers on the orbits of
1, 3, 27 and `2^257 - 1` at `B = 2`, compared the index with the
minors on two followers, and found that the bound for the index is
attained on a follower of the word of `d r` odd letters, one even
letter and `d (t - r) - 1` odd letters, where `s = V^r/3^(d r)`. It
had no candidate to run. The text says that two further statements,
on a small tail and on a second row, are equivalent to the clause in
the same way; that reader did not judge them and they are not filed.
The argument was derived again for this page, and the formula for
the index was compared with a count of the lattice on 24 small
matrices.

## Small sizes do not test the clause

The clause asks `d, d', M >= 100`. A solution of the congruence at
smaller values, for instance with `d <= 60`, is not a candidate and
would not refute the clause; and a search there that finds none does
not support it. The searches for ordered solutions that the second
readers report are at such sizes: all have `d' = 1` and `M <= 32`,
with d up to 100. Their figures are not filed here.

## What this page does not give

- **No bound on any orbit, and nothing for or against the linear
  floor.** The clause would give a floor for the number of gaps, by
  a logarithm.
- **No proof of the general clause at any height.** At heights above
  `1/(1 + log2 3)` the clause is false. At heights up to that number
  filed tier-0 cards establish positive height floors for structured
  families (`L13602` repeated columns and `r >= 5` blocks, `L13603`
  piecewise-periodic `s`-block runs, `L13606` rank-1 `b`-Mahler
  aperiodic two-block runs) and general carry obstructions (`L13604`),
  while the general clause remains open.
- **No way to the clause.** The three reports close three ways and
  leave the others open: pairs whose determinant is not constant,
  pairs chosen with the integer Z, and any use of the order of the
  second exponents.
