---
name: research/g0_cycles/binary_circuit_tower/columns_and_descent
title: Columns and the descent lemma of the binary circuit tower
desc: |
  For the single switched excursion of the circuits 110 and 10:
  constant column sums on a flank force a large denominator, also with
  one defective column or a fixed number of intervals of change, by
  Rhin's inequality and the Subspace theorem, with thresholds that are
  not effective; the descent lemma is equivalent to the exclusion; a
  conjecture on two paths from one integer would suffice. No second
  reader has read these arguments.
tags: []
sources: []
created: 2026-12-04T03:11:29Z
updated: 2026-12-04T03:11:29Z
---

# Columns and the descent lemma of the binary circuit tower

[[research/g0_cycles/binary_circuit_tower/_index|..]]

***

**This page reports that constant column sums on a flank of the
single switched excursion force a large denominator, also with one
defective column or a fixed number of intervals of change, and that
the descent lemma proposed for that excursion is equivalent to the
exclusion. The method stops at a word whose column sums change
throughout both flanks.**
[[research/g0_cycles/binary_circuit_tower/_index|The index page has the alphabet, the coordinates, the notation and displays (1) to (3)]].

## Columns: constant column sums on a flank force a large denominator

**Statement.** Part (i) is for any word; parts (ii) to (vi) are for
the single switched excursion at its designated cut.

- **(i)** At a cut with phase `h_* >= 1`, suppose that the `r L`
  blocks before the cut are descent pairs. Read them backward from the
  cut, with digits `d_0, d_1, ...` in `{3, 4}`, and put the digits in
  `r` rows of length `L`, so that column `i` holds the digits
  `d_(jL + i)` for `0 <= j < r`. If every column has the same sum
  `D_*`, then inequality (5) below holds.
- **(ii)** For a guarded single switched excursion with `t >= 3` and
  `20 L <= t`, if the first `20 L` backward digits have constant
  column sums in 20 rows, then inequality (6) below holds. All the
  climb orientations are free.
- **(iii)** One defective column. Put `L = floor(t/20)`, and let `D_i`
  be the sum of column `i`. If the `D_i` have a common value with at
  most one exception, then `liminf (log q)/L >= (1/2) log gamma`. The
  limit is along guarded count pairs with `s + t` tending to infinity.
- **(iv)** Several intervals of change. Fix `N_I >= 1`. Suppose that
  the indices `i < L - 1` with `D_(i+1) != D_i` lie in at most `N_I`
  intervals of indices, of total length `B`. Then inequality (7) below
  holds, along the same limit. So `q > 1` for all large counts if
  `B/L <= log_32 gamma - eps` for a fixed `eps > 0`. The number
  `log_32 gamma` is `0.01955...`.
- **(v)** The climb. Read the climb digits `c_i` forward from the
  designated cut in 53 rows of length `L_U = floor(s/53)`. Then (iii)
  and (iv) hold for the column sums of the climb, with `L_U`, 19683
  and `gamma_U = 16384^53/19683^52` in the places of `L`, 32 and
  `gamma`. All the descent orientations are free.
- **(vi)** A rank condition. Fix `N_I` and `eps > 0`. For all large
  guarded counts, on every integral single switched excursion the
  differences of consecutive columns of the descent, which are vectors
  with 20 entries, span the space of rational vectors with 20 entries,
  even after the removal of `N_I` intervals of indices of total length
  at most `(log_32 gamma - eps) L`. The climb has the same condition
  with 53 entries.

The inequalities are

    5 r q h_* > (27/w^(r - 1))^L,    (5)

    q > ((1 - u^s v^t)/400) gamma^L,    gamma = 27/w^19 = 3^60/2^95,    (6)

    liminf ((N_I + 1) log q + B log 32)/L >= log gamma.    (7)

Here `gamma > 1` because `3^12 > 2^19`. In (ii) the rows need not be
equal: ten pairs `AB` in every column allow `184756^L` descent
prefixes.

**Argument for (i).** The backward phases are `y_0 = h_*` and
`27 y_(i+1) = 32 y_i - d_i`. They stay at least 1, because
`(32 y - 4)/27 >= y` when `y >= 4/5`, and `y_i <= w^i h_*`. Put
`Z_i = sum over j < r of y_(jL + i)` for `0 <= i <= L`. The constant
column sum gives `27 Z_(i+1) = 32 Z_i - D_*`. Put
`V_i = q (5 Z_i - D_*)`, an integer. Then

    27 V_(i+1) = 32 V_i    (0 <= i < L),

so `27^L` divides `V_0`. As `D_* <= 4r` and `Z_0 >= r`, the integer
`V_0` is positive. Hence

    27^L <= V_0 < 5 q Z_0 <= 5 q r w^((r - 1) L) h_*,

which is (5).

**Argument for (ii).** By "The switched excursion" on the index page, the phase at the
designated cut has `1 < h_* < 4/(1 - lambda)`. Put this in (5) with
`r = 20`.

**The size of the bound.** By Rhin's inequality
`1 - lambda >= n^(-13.3)/2` for a guarded word, and
`t = (s ln u + Lambda)/ln w`, so `s`, `t` and `n` grow in proportion.
With `L = floor(t/20)`, (6) gives `q > 1` at all large guarded counts.
In particular the excursion whose descent pairs are all `AB` is
excluded from some size on.

**At the strict records.** At a strict record put

    s = floor((a - b)/3),    t = b - s,    e = a - b - 3s.

Take `s` climb blocks, then `e` letters A, then `t` descent pairs.
The word has exactly `a` letters A and `b` letters B, and `s` and `t`
grow linearly with `K`, since `14/9 < alpha < 5/3`. The cap (3) holds
for the padded excursion, so (6) holds with `lambda = u^s (9/8)^e v^t`
when the column condition is put on `20 floor(t/20)` backward pairs.
Every such word is primitive, and `H >= s log2 u - eta`, which exceeds
`m^(1/3)` for large `K`. So at every large strict record the argument
excludes these tall primitive words, with every climb orientation free.

**Argument for (iii).** Let column `k` have the sum `D + e_k`, with
`0 < |e_k| <= 20`, and the other columns the sum `D`. Keep
`V_i = q (5 Z_i - D)`. Then `27 V_(i+1) = 32 V_i` for `i != k` and
`27 V_(k+1) = 32 V_k - 5 q e_k`, so

    32^L V_0 - 5 q e_k 32^(L - 1 - k) 27^k = 27^L V_L.    (8)

Put `X = 32^L V_0` and `Y = 5 q e_k 32^(L - 1 - k) 27^k`. For a
nonzero integer `z` write `[z]_6` for its positive part prime to 6.
Then `2^(5L)` divides `X`, `3^(3L)` divides `X - Y`, and
`[Y]_6 <= 100 q`. Also `X/|Y|` tends to infinity: `V_0/q` is at least
a constant times `h_* w^(19 L)`, by `y_i >= w^i h_*/5`, while
`|Y| <= 100 q 32^L`. Take the forms `X`, `Y` at the real place and at
2, and the forms `X - Y`, `Y` at 3. The product of the six absolute
values is at most

    100 q V_0 27^(-L) <= C n^(13.3) q^2 gamma^(-L),

using `V_0 < 100 q w^(19 L) h_*` and `h_* < 8 n^(13.3)`. Suppose that
`q^2 <= gamma^L e^(-c L)` on an infinite sequence, for a fixed
`c > 0`. Then the vectors `(X, Y)` have height at most `e^(C L)`, and
the product is below a fixed negative power of the height. The
Subspace theorem puts the vectors on finitely many lines through the
origin. On one line `Y/X` is constant, and here `Y != 0` and `Y/X`
tends to 0, so no line holds infinitely many of them. This is (iii).
The position `k` of the defective column is arbitrary.

**Argument for (iv) and (v).** Treat both flanks at once. Write the
flank, read outward from the designated cut, as

    Q_F z_(i+1) = P_F z_i + f_i,

with the data of the table. Put `g_F = P_F/Q_F` and
`gamma_F = Q_F/g_F^(r - 1)`, which is `gamma` on the descent and
`gamma_U` on the climb.

| Flank, read from the designated cut | `P_F` | `Q_F` | digit `f_i` | rows `r` |
| --- | ---: | ---: | --- | ---: |
| Descent, backward | 32 | 27 | `-d_i` | 20 |
| Climb, forward | 19683 | 16384 | `c_i` | 53 |

With `L` the row length on the flank, put
`Z_i = sum over j < r of z_(jL + i)` and
`F_i = sum over j < r of f_(jL + i)` for `i < L`, put `F_L = F_(L-1)`,
and put `V_i = q ((P_F - Q_F) Z_i + F_i)`, an integer. Subtraction
gives

    Q_F V_(i+1) = P_F V_i + Q_F q (F_(i+1) - F_i),

and `V_0` is of the order of `q h_* g_F^((r - 1) L)`, because
`z_i` is of the order of `h_* g_F^i` on both flanks. Cover the indices
with `F_(i+1) != F_i` by disjoint intervals `I = [l, l + n_I)`, at
most `N_I` of them, of total length `B`. For each put

    U_I = sum over j < n_I of (F_(l+j+1) - F_(l+j)) P_F^(n_I - 1 - j) Q_F^j,    Y_I = Q_F q P_F^(L - l - n_I) Q_F^l U_I.

Iterating the recurrence gives `X + sum of the Y_I = Q_F^L V_L` with
`X = P_F^L V_0`. Drop the `Y_I` that are zero, and let `k` be the
number left. Then `[Y_I]_6 = q [U_I]_6`, `|U_I| <= C P_F^(n_I)`, and
`|Y_I| <= C q P_F^L`, which is of smaller order than `X`. The
arithmetic statement is

    liminf log(q^(k+1) times the product of the [U_I]_6) / L >= log gamma_F.    (9)

Suppose not: on an infinite sequence the logarithm is at most
`L (log gamma_F - c)`. Pass to a sequence with one value of `k`. Take
the coordinate forms at the real place and at the prime of `P_F`; at
the prime of `Q_F` take the coordinate forms with `X` replaced by
`X + sum of the Y_I`. As `P_F^L` divides `X` and `Q_F^L` divides
`X + sum of the Y_I`, the product of all the absolute values is at
most

    V_0 Q_F^(-L) times the product of the [Y_I]_6 <= C n^(13.3) gamma_F^(-L) q^(k+1) times the product of the [U_I]_6,

which is exponentially small in `L`, while the height is at most
`e^(C L)`. If `k > 0`, the Subspace theorem puts an infinite
subsequence in one proper rational hyperplane. Each `Y_I` is of
smaller order than `X`, so the relation has coefficient 0 on `X`. Use
it to eliminate one `Y_I`. The form at the prime of `Q_F` then has
fixed rational coefficients, coefficient 1 on `X`, and the same value
as before, and the product has lost a factor `[Y_I]_6 >= 1`. So the
same inequality holds in one dimension less. Repeating, either some
`Y_I` is forced to be 0, which is false, or only `X` is left, and then
the product is `[X]_6 >= 1`, which is not small. The case `k = 0` is
the last step alone. This gives (9). Finally the product of the
`[U_I]_6` is at most `C^(N_I) P_F^B`, and `k <= N_I`, which gives (7)
and its form on the climb. The number `N_I` is fixed throughout.

**Argument for (vi).** Let `f(i)` be the vector of the `r` digits of
column `i`. The differences `f(i+1) - f(i)` take values in a fixed
finite set. Suppose that, on an unbounded sequence of integral laps,
the differences left after the removal fail to span. Pass to a
subsequence on which the set of their values is fixed. Then one fixed
nonzero integer vector `(a_0, ..., a_(r-1))` is orthogonal to all of
them. Repeat the argument for (9) with the weighted sums
`Z_i = sum of a_j z_(jL + i)` and `F_i = sum of a_j f_(jL + i)`. Let
`j_0` be the largest `j` with `a_j != 0`. If `j_0 > 0`, row `j_0`
dominates and `|V_0|` is of the order of `h_* g_F^(j_0 L)`. If
`j_0 = 0`, then `|V_0|` is of the order of `h_*`, and `h_*` tends to
infinity: a bounded integer `h_*` would be one integer on a
subsequence, with one finite orbit, while the crest is at least
`u^s h_*`. So each `Y_I` is of smaller order than `X` in both cases.
All the changes of `F_i` lie in the removed intervals, and
`Q_F/g_F^(j_0) >= gamma_F`. With `q = 1`, (9) then gives
`B log P_F >= L (log gamma_F - o(1))`, against the bound on `B`.

**Standing.** *Report, not derived here.* No second reader has read
these arguments. The second reader of the valleys and the cut count
read the statement of this section and says that it did not
examine the arguments. Parts (i) and (ii) are from one write-up, and a later
write-up rederives (ii) and adds (iii) to (vi). The later write-up
reports exact checks of the identities behind (8) and (9) at the
counts `(s, t) = (216, 234)`, with the defective column first, in the
middle and last; no rerun is on file.

**Which constants are effective.** Inequalities (5) and (6) are
explicit and use no outside statement. That (6) gives `q > 1` from
some size on uses Rhin's inequality, which is explicit, so that size
is computable; the write-ups do not compute it. Parts (iii) to (vi)
use Rhin's inequality and the finite-place Subspace theorem. The
exponent 13.3 and the bases `gamma`, `gamma_U`, 32 and 19683 are
explicit. The sizes from which (iii) to (vi) hold, and the rates in
the limits, come from the Subspace theorem and are not effective. The
number `N_I` of intervals must be fixed: one coordinate for every
change of column sum would let the dimension grow, which the theorem
does not allow.

**What it does not give.** Nothing for a word whose column sums change
throughout both flanks. With one interval that spans the whole
descent, the elementary bound is `|U_I| <= C 32^L`, while (9) at
`q = 1` asks only that `[U_I]_6` be at least `gamma^(L - o(L))`. The
two are compatible.

## The descent lemma is equivalent to the exclusion

This section is about the single switched excursion at given
counts `(s, t)`. Number its blocks in time order from the designated
cut. Block `j` acts by `h -> (P_j h + c_j)/Q_j`, with `(P_j, Q_j)`
equal to `(19683, 16384)` or `(27, 32)`. Let `r_j` be its number of
letters A, which is 4 or 1, and let `p_j` be the number of them after
its letter B. In the coordinate `h + 1` the letter A is multiplication
by `9/8`, and the block sends `h + 1` to

    (3/4)(9/8)^(r_j) (h + 1) + (1/4)(9/8)^(p_j),    so    c_j = P_j - Q_j + (Q_j/4)(9/8)^(p_j).

A smaller `p_j` is a smaller `c_j`. The **least orientation** has
`p_j = 0` in every block. Put

    W_j = (product of the Q_i with i < j)(product of the P_i with i > j),    S = sum over j of W_j c_j,    T_j = W_j (Q_j/4)(9/8)^(p_j).

The `T_j` are positive integers, and at closure

    sum over j of T_j = Delta (h_* + 1).    (15)

Moving one letter A of block `j` from after the B to before it lowers
`S` by exactly `T_j/9`.

A **downward representative** of an integral orientation is a second
integral orientation at the same counts in which no `p_j` is larger
and some `p_j` is smaller. Its integer at the designated cut is
smaller. The **descent lemma** is the statement that, at large
guarded counts, every integral orientation has a downward
representative. It is a proposal of the write-ups and is not
established.

**Statement.**

- **(i)** At large guarded counts, the descent lemma holds exactly
  when no integral orientation exists.
- **(ii)** On an integral word, a nonempty set of blocks with
  `p_j > 0` whose `T_j` add up to a multiple of `Delta` gives a
  downward representative: lower each of them by one letter.
- **(iii)** Lowering by one letter every block with `p_j > 0` gives a
  word whose root `h'` satisfies identity (16) below. If no block has
  `p_j = 0`, then `h' + 1 = 8 (h_* + 1)/9` is a smaller integral root.
  If exactly one block has `p_j = 0` and `Delta > 1`, the lowered
  word has `q = Delta`.
- **(iv)** If a downward representative agrees with the word on the
  first `j` climb blocks and the last `l` descent pairs, then the
  difference of the two integers at the cut is at least
  `16384^j 27^l` and below `4/(1 - lambda)`. So a rule that produces
  representatives must change both flanks within a distance of the
  order of `log n` from the designated cut.
- **(v)** A rational word can lack every downward move in its own
  residue class. At `(s, t) = (1, 2)` the orientations with
  `c = 8483` and then `d = 4`, `d = 3` give the lap
  `51/13 -> 68/13 -> 59/13 -> 51/13`, and no lowering of it changes
  `S` by a multiple of `Delta`.
- **(vi)** The same happens at unbounded guarded counts, with
  exponentially many free orientations: fix the least orientation on
  the first `ceil(15 log n/log u)` climb blocks and on the last
  `ceil(15 log n/log w)` descent pairs. For large counts every such
  word has `q > 1`, and every lowering changes the root by less
  than 1.

The identity of (iii) is

    9 (h' + 1) - 8 (h_* + 1) = (1/Delta) sum over the blocks with p_j = 0 of W_j Q_j/4.    (16)

**Argument.** (i) If an integral orientation exists, take one with
the least `S`. A downward representative of it would be integral with
a smaller `S`, so it has none, and the lemma fails. If none exists,
the lemma holds for want of a case. By (6) the least orientation is
not integral at large counts, so the orientation of least `S` has
blocks that could be lowered: the lemma does not fail for the trivial
reason. So a proof of the lemma for these minimal words is a proof of
the whole exclusion for the single switched excursion.

(ii) and (iii). The moves lower `S` by the sum of the `T_j/9`, and
`gcd(9, Delta) = 1`. For (iii), write (15) for both words: the blocks
with `p_j > 0` have `T_j` multiplied by `8/9` and the others keep
`T_j = W_j Q_j/4`. If no block has `p_j = 0`, then `h' + 1` has a
denominator that divides 9 and also `Delta`, so it is an integer. If
exactly one block has `p_j = 0`, its term in (16) is a unit modulo
`Delta`.

(iv) Let `g` be the difference of the two integers at the cut. Carry
it forward through the `j` common climb blocks: `16384^j` divides
`g`, because the ends are integers. Carry it backward through the
`l` common pairs: `27^l` divides `g`. And `0 < g < h_*`, with (3).

(v) Here `n = 24`, `K = 15` and `Delta = 2428309`; the guard is
`3^60 < 2^96 < 2 * 3^60`. The weights `W_j` are 729, 442368 and
524288. The largest lowering takes `c` from 8483 to 7395 and `d` from
4 to 3, and lowers `S` by `729 * 1088 + 442368 = 1235520`, which is
below `Delta`. So no lowering keeps `S` in its residue class modulo
`Delta`. The denominator 13 is the same at the crest.

(vi) Sum the weights of the free blocks as geometric series. The
whole range of the root over these words is at most

    (lambda (2465/3299) u^(-J) + v^E/5)/(1 - lambda),

with `J` and `E` the numbers of fixed blocks, and this is below 1 for
large counts by Rhin's inequality. A lowering stays among these words,
so it changes the root by less than 1 and not by 0. The `E` fixed
pairs with `d = 3` give `27^E | q (5 h_* - 3)`, as in the argument for
(5), with `0 < 5 h_* - 3 < 20/(1 - lambda)`, so `q > 1`. Guarded
counts of every size exist, for instance `t = ceil(s ln u/ln w)`. The
write-up adds that words of this kind can also satisfy the rank
condition of the columns on both flanks.

**Two further limits stated with it.** No single affine change of
coordinate carries a word to a lowered word when both descent
orientations occur: it would have to fix the digit 3, and then either
it is the identity or it gives a negative climb constant. And another
phase of the same cycle cannot serve as the representative in general:
if the first two climb blocks are `AAAAB` and the last pair is `AB`,
the designated cut of an integral lap is the least state of the whole
cycle, so a strictly smaller image belongs to a different cycle.

**Standing.** *Report, not derived here.* No second reader has read
this argument. Part (vi) uses Rhin's inequality. The write-up reports
exact checks of (16) and of every single flip of a descent pair on
all 2220 words at `(s, t)` equal to `(1, 2)`, `(2, 3)` and `(3, 4)`,
and that the 20 orientations at `(1, 2)` have 20 different residues
of `S`; no rerun is on file.

**What it leaves.** The descent lemma is not weaker than the
exclusion it was meant to give. By (v) and (vi) a rule for the
representative cannot rest on the counts, the guard and the multiplier
`lambda` alone, since rational words share them: it must use that the
word is integral. Equation (15) also allows the whole sum to be the
only subsum that is a multiple of `Delta`, with a block of `p_j = 0`
in it. The write-up has no way to force a usable subsum.

## A sufficient next lemma

**Statement.** For an integer `M >= 1`, let `E(M)` be the least
positive integer from which both of these paths of `M` steps exist,
each step taking an integral branch:

- forward, `z -> (19683 z + c)/16384` with `c` one of 7395, 7907,
  8483, 9131 and 9860;
- backward, `z -> (32 z - d)/27` with `d` one of 3 and 4.

Each pair of strings of choices fixes one class modulo `16384^M` and
one modulo `27^M`, so `E(M)` exists. The proposed lemma is

    liminf of log E(M)/log M > 4.1163051    as M tends to infinity.

If it holds, no single switched excursion is integral at large guarded
counts, whatever its column sums.

**Argument for the sufficiency.** By the theorem of Wu and Wang,
`Lambda >= n^(-kappa - eps)` for each `eps > 0` and large `n`. The cap
(3) then gives `h_* <= 8 n^(kappa + eps)`. An integral lap has both
paths of length `M = min(s, t)` from `h_*`, so `E(M) <= h_*`, and `M`
is of the order of `n`. For `eps` below the gap of the lemma this is
a contradiction for large `n`.

**Standing.** *Report, not derived here.* The lemma is a conjecture of
one write-up; the corpus has no proof of it, and no second reader has
read the sufficiency. The size from which it would exclude is not
effective as stated, since the threshold of the theorem used is not
stated. The write-up notes that long paths with different crest ends
could refute this lemma and leave the descent lemma undecided: the
lemma asks more than the exclusion needs.

**Two earlier forms.** An earlier write-up asks, for all large `s`,
that whenever both decodings from one integer `h = 15 mod 24` below
the cap (3) finish, with a first climb block that begins with A and a
last pair `AB`, their ends at the crest differ. It adds that few
integers need testing: the first `j` climb blocks fix `h` modulo
`2^(14 j)` and the last pair fixes it modulo 27, so at most
`C (1 + X^((log2 5)/14))` candidates remain below `X = 4/(1 - lambda)`.
A second write-up asks, at the strict records, that `lambda` lie
outside the interval (13) of [[research/g0_cycles/binary_circuit_tower/filters_and_counts|the page of filters and counts, which has that interval for `lambda`]] for every pair of decodings of the least
lengths `j` and `l` with `C_U u^(-j) <= n^(-15)` and
`(4/5) w^(-l) <= n^(-15)`. Both are conjectures.
