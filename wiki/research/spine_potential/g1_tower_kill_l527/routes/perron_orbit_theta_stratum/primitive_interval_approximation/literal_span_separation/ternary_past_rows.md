---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/ternary_past_rows
title: Rows on the ternary past of a plateau and a barrier at the change of depth
desc: |
  A report with its derivation, for the log-depth family of L527. Rows
  that cancel the ternary past of a plateau predict its last integer.
  All but 2^(O(M/sqrt d)) of the 2^M words of a plateau have a row
  whose prediction is too small for a positive integer. On the others
  neighbouring predictions agree exactly, with no bound on their
  value. A residue test at the change of depth is defeated by legal
  words. It excludes no orbit.
tags: []
sources: []
created: 2026-12-04T02:02:27Z
updated: 2026-12-04T02:02:27Z
---

# Rows on the ternary past of a plateau and a barrier at the change of depth

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/_index|..]]

***

**This page records a reduction for the log-depth family of L527 that
builds its rows on the 3-adic side, with the derivation written out,
and a barrier to one test at the change of depth. It excludes no
orbit.**
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family has the target (Theorem A there) and the word]].
The pages beside this one build their rows on the 2-adic side, from
the contact of a window with what follows it. Here the rows cancel
what comes before.

*Report, not derived here.* The work has two steps. The second step
is sections 4 to 8 below: the determinant, the short row, the
agreement, the list with its count, and the statement for positive
integers. A second reader derived each of them again, judged them
correct as written and found nothing to repair. That reading is not a
filed review. Section 2, the first step's divisibility, is used and
proved again inside the second step, so the same reading covers it.
Section 3, the barrier of the first step, has had no second reader:
its program was run again and its proof was not checked. The programs
are not in the repository, and no figure on this page was rerun.

## 1. Setting

`T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for odd x, and
`alpha = log2 3`. Fix `n >= 1` and put

    M = 2^n,   d = n + 6,   D = 3^d,   C = D - 2^d,   v = C/D,
    a = floor(alpha d) - 2,   A = 2^a,   q = A/D,   theta = {alpha d}.

So `1/8 < q < 1/4` and `log2(1/q) = 2 + theta`. In the word of the
family the depth d is held for M blocks. Number them 0 to `M - 1`.
Block t has the letter `b_t`, which is 0 or 1, and is
`1^d 0^(a-d+b_t)`. Put `c_0 = 1` and `c_(t+1) = 2^(b_t) c_t`. For a
trajectory with this word, `y_t` is its value at the start of block t,
and `y_M` is its value at the start of the first block of depth
`d + 1`. The block law is

    A 2^(b_t) y_(t+1) = D y_t + C,     that is     y_t = q 2^(b_t) y_(t+1) - v.      (1.1)

For a positive trajectory, `2 y_t < y_(t+1) < 8 (y_t + 1)` at every
depth. The value `y_M` is the head of block `2M - 1` counted from the
start of the word, so `y_M >= K` with

    K = 2^(2M-1).

Two iterations of (1.1) are used throughout. Backward from an endpoint
t, for `j >= 0`,

    y_(t-j) = q^j (c_t/c_(t-j)) y_t - v sum_(i<j) q^i c_(t-j+i)/c_(t-j).             (1.2)

Forward over R blocks,

    y_t = q^(-R) (c_(t-R)/c_t) y_(t-R) + v sum_(r=1..R) q^(-r) c_(t-r)/c_t.          (1.3)

Both hold for every sequence of rationals that obeys (1.1), whatever
its parities.

**Rows.** Put `R = ceil(8M/d)`. A **row** at the endpoint t of width
m, with `t >= R + m`, is an integer vector `W = (W_0, ..., W_m)` with

    sum_(j=0..m) W_j c_(t-j-r)/c_(t-j) = 0     for 1 <= r <= R.                      (1.4)

Multiplied by `2^r`, equation r has integer coefficients between 1
and `2^r`. To a row belong two polynomials and two numbers:

    V(z) = sum_j W_j (c_t/c_(t-j)) z^j,
    U(z) = sum_j W_j sum_(i<j) (c_(t-j+i)/c_(t-j)) z^i,
    Q = V(q),     P = v U(q).

Summing (1.2) against W gives, for every sequence that obeys (1.1),

    sum_j W_j y_(t-j) = Q y_t - P.                                                    (1.5)

Summing (1.3), taken at `t - j`, against W, the R additive terms
cancel by (1.4), and

    sum_j W_j y_(t-j) = (D/A)^R sum_j W_j (c_(t-j-R)/c_(t-j)) y_(t-j-R).             (1.6)

The ratios `c_(t-j-R)/c_(t-j)` are powers of 1/2. So the left side lies
in `D^R Z[1/2]` when the values are in `Z[1/2]`.

A row at the endpoint M of width at most `M - R` is **affordable**
when its sup norm is at most `2^M`. The **size inequality** for a row
is `|P| < K |Q|`.

## 2. The past forces every affordable row to vanish

**Statement.** Let a positive integer have the word of the family.
On every late plateau, every affordable row has

    sum_j W_j y_(M-j) = 0,     so     Q y_M = P.                                      (2.1)

*Argument.* The sum is an integer. By (1.6) it lies in `D^R Z[1/2]`,
so D^R divides it, because D is odd. Its absolute value is at most
`(M + 1) 2^M 8^(2M) (y + 2)`, with y the starting integer, by the
growth bound. And `D^R >= 3^(8M)`, which is above `2^(12.6 M)`. For
large n the sum is 0. Then (1.5) gives `Q y_M = P`. ∎

Non-zero affordable rows exist for every word. The cube
`[0, 2^M]^(M-R+1)` has more points than its image under the R
equations, which has at most `(1 + (M - R + 1) 2^(M+R))^R` points, and
a difference of two points with one image is a row.

So if, at infinitely many plateaus of a word, some affordable row
satisfies the size inequality, no positive integer has the word: on a
late one of those plateaus (2.1) would give `y_M = P/Q`, which is
below K.

**A residue test at the change of depth.** By (1.1), `y_(M-j) = -v`
modulo `2^a` for `j >= 1`. The block that starts at `y_M` has depth
`d + 1`, so `y_M = -v'` modulo `2^a` with `v' = 1 - (2/3)^(d+1)`.
These constants have odd denominators, v is a 2-adic unit, and
`v'/v = 1 + 2^d/(3C)`. So (2.1) forces, for every affordable row,

    sum_j W_j + (2^d/(3C)) W_0 = 0     modulo 2^a.                                    (2.2)

One affordable row that violates (2.2) on a late plateau would exclude
the trajectory.

## 3. The barrier: legal words pass the residue test

*No second reader has read this section.*

**Statement.** Put `e = a - d`. For every large n and every integer
`0 <= k < 2^e` there is a choice of the letters of the plateau with

    sum_j W_j + 2^d k W_0 = 0     for every rational solution W of (1.4) at t = M, m = M - R.   (3.1)

With k the inverse of 3C modulo `2^e`, every integer row then
satisfies (2.2), affordable or not. The letters of different plateaus
are free, so this defeats the test on every late plateau of one word.
The test (2.2) therefore excludes nothing by itself.

*Argument.* Suppose a rational sequence `F_t`, defined for every
integer t, obeys a recurrence

    F_t + sum_(r=1..s) gamma_r F_(t-r) = 0     with constant gamma_r and s <= R,      (3.2)

and `F_t = F_0 c_t` for `0 <= t < M`, while
`F_M = F_0 c_M (1 + 2^d k)`. Write (3.2) at the index `M - j`, for
`0 <= j <= M - R`, and divide by `F_0 c_(M-j)`. For `j >= 1` it reads
`1 + sum_r gamma_r c_(M-j-r)/c_(M-j) = 0`, and for `j = 0` it reads
`(1 + 2^d k) + sum_r gamma_r c_(M-r)/c_M = 0`. So the vector
`(1 + 2^d k, 1, ..., 1)` is a combination of the coefficient vectors
of the equations (1.4), and it vanishes on every solution. That is
(3.1). It remains to build such a sequence with a legal word.

Put `u_t = 2^(ceil(t/2))`. The ratio `u_(t+1)/u_t` is 1 when t is odd,
a *flat* step, and 2 when t is even, a *doubling* step. Take
`J = 2e + 2` positive weights `r_i(t)`, each equal to 1 at first, and
put

    f(t) = 1 + sum_i (r_i(t) - 1),     F_t = u_t f(t).

At a flat step some weights may double. At a doubling step some
weights may halve. The other weights keep their values. Then each
sequence `u_t r_i(t)` has ratios 1 and 2 only. If the weights that
change have sum `f(t)` before the step, then f doubles at a flat step
and halves at a doubling step, so `F_t` also has ratio 2 or 1. The
construction uses only such steps before M.

1. Start at the odd index `M - 1 - 2(e + a)` with `f = 1` and a
   *group* of one weight of value 1. Spend e pairs of steps. In each
   pair, double one fresh weight at the flat step, which takes f to 2.
   At the doubling step, halve every weight of the group, whose sum is
   1, and one more fresh weight of value 1. That takes f back to 1,
   and the halved weights are the new group. After e pairs the sums of
   subsets of the group are all the multiples of `2^(-e)` from 0 to 1.
2. One weight is still unused. For a more pairs of steps, change
   nothing at the flat step and halve this weight alone at the
   doubling step. It equals f throughout. At the index `M - 1` both
   equal `2^(-a)`, and the group is unchanged.
3. The step into M is flat. The last letter of the word is 0, so
   `F_0 c_M = u_M 2^(-a)`. In the sequence `F_t`, double at this step
   a subset of the group of sum `k/2^e`. Then
   `F_M = u_M (2^(-a) + k/2^e) = F_0 c_M (1 + 2^d k)`. After M,
   return each weight to 1 by doubling at flat steps and halving at
   doubling steps, in `O(a)` steps.

All the changes lie within `w = 10 (d + 2e + 2)` of M. Now make each
weight periodic. Put

    Delta = 4w + 4,     T = 4 (floor(sqrt((M + 2w) J Delta)) + 1) + 8 J Delta,     T_i = T + i Delta   (0 <= i < J),

and repeat the changes of weight i with the even period `T_i`, keeping
it equal to 1 elsewhere. The copies centred at M carry out steps 1 to
3. An earlier copy of weight i is centred at `M - l T_i` with
`l >= 1`. For one l the centres of different weights differ by at
least `Delta`. For different l they differ by more than `2w + 2`.
So the earlier copies that meet `[0, M]` are disjoint, and in each of
them `F_t = u_t r_i(t)` for one i. Hence `F_0 > 0`, and
`c_t = F_t/F_0` has ratios 1 and 2 up to `M - 1`: the word is legal.

Each `u_t r_i(t)` is annihilated by the shift operator
`E^(T_i) - 2^(T_i/2)`, and so is `u_t`. So `F_t` obeys (3.2) with the
characteristic polynomial `prod_i (E^(T_i) - 2^(T_i/2))`, of order

    s = sum_i T_i = O(sqrt(M) d^2 + d^3),

which is below R for large n, because `M = 2^(d-6)`. ∎

**On the same words a row satisfies the size inequality.** Take
`gamma_0 = 1` and
`W_j = gamma_j c_(M-j)/c_(M-s)` for `0 <= j <= s`. By (3.2) at the
indices `M - r` this is an integer row, with entries of `O(s + J)`
bits. The report states that its `V(q)` is a non-zero multiple of
`prod_i (1 - 2^(T_i/2) q^(T_i))` and that `|U(q)/V(q)|` is
`O(J 2^a)`, far below K. So on the words of the barrier an affordable
row satisfies the size inequality, and no positive integer has such a
word. The barrier defeats the residue test. It is not a family of
realizable words.

**More binary digits do not help.** Put `B = floor(M^(1/5))`. The
report states: for every `tau` in `1 + 2^d Z_2` the letters of the
plateau can be chosen so that

    U(q) + V(q) tau = 0     modulo 2^B     for every integer row at t = M.            (3.3)

Here `tau` can be the 2-adic number `-y_M/v` that the later letters
fix. The construction is the same with `B - d` pairs in step 1 and B
halvings in step 2, and with the weights held for `ceil(B/a)` steps
after M. Its order is `O(sqrt(M) B^2 + B^3)`, still below R. The
report then takes a limit of finite choices to get one infinite word
that passes (3.3), with its own later letters, on every late plateau.

**Computed, not rerun.** The report's program checked 746 instances of
steps 1 to 3, with every k at each depth from 6 to 18, and the
inequalities for the periods at `n = 64`, where `d = 70`, `a = 108`
and `s = 910897326653028` against `R = 2108199322709663042`.

**The open statement the first step ends on.** For every word, at
infinitely many n: if every affordable row satisfies (2.2), then some
affordable row satisfies the size inequality `|P| < K |Q|`, with Q not
0. If the hypothesis fails, (2.2) excludes a positive integer. If the
conclusion holds, section 2 excludes it. The second step proves the
conclusion, without the hypothesis, for most words.

## 4. A determinant from the shared past

**Statement.** For two rows at one endpoint t, both of width at most
m, with numbers `(P, Q)` and `(P', Q')`,

    P Q' - P' Q   lies in   D^(R-m) Z.                                                (4.1)

So a non-zero determinant has absolute value at least `D^(R-m)`.
Clearing the two pairs one at a time would cost about `D^(2m)`.

*Argument.* Take the sequence that starts at 0 at the left end of the
plateau and obeys (1.1). Its values lie in `Z[1/2]`. No parity is
asked of it. By (1.5) and (1.6), `Q y_t - P = D^R x` and
`Q' y_t - P' = D^R x'` with x and x' in `Z[1/2]`. Eliminating `y_t`,

    P Q' - P' Q = D^R (Q x' - Q' x).

`D^m Q` and `D^m Q'` are integers, because V has degree at most m. So
`D^(m-R) (P Q' - P' Q)` lies in `Z[1/2]`. By the formulas for P and Q
it also lies in `Z[1/3]`. So it is an integer. ∎

## 5. A short row whose Q is not zero

**If `Q = 0` then `P = 0`,** for a row with `2 (m + 1) ||W|| < D^R`.
By (1.5) and (1.6) for the sequence of section 4, `P` lies in
`D^R Z[1/2]`, and it lies in `Z[1/3]`, so D^R divides it. And
`|P| <= 2 (m + 1) ||W||`, because `c_(t-j+i)/c_(t-j) <= 2^i` and
`2q < 1/2`.

**A common zero at q can be divided out.** Suppose
`U(q) = V(q) = 0`. Put
`B_t(z) = sum_(r=1..R+m) (c_(t-r)/c_t) z^(-r)`. The coefficient of
`z^(j-r)` in `V B_t` is `W_j c_(t-r)/c_(t-j)`. So the polynomial part
of `V B_t` is U, and its coefficients at `z^(-1), ..., z^(-R)` are the
equations (1.4). By Gauss's lemma `V = (D z - A) V'` and
`U = (D z - A) U'` with integer polynomials. Write
`V' = sum_j W'_j (c_t/c_(t-j)) z^j`. Comparing coefficients from the
top degree down,

    D W'_j = 2^(b_(t-j-1)) (W_(j+1) + A W'_(j+1)).

D is odd, so each `W'_j` is an integer, and
`max |W'_j| <= 2 ||W||/(D - 2A)`, which is below `||W||`. Dividing by
`D z - A` raises the order of vanishing at infinity by one, so `W'` is
again a row at the endpoint t, of smaller width. Repeating, a non-zero
row within the bound above gives a row with `Q` not 0 and no larger
norm.
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/projected_error|The page beside this one has the same division, with the same bound, for rows built on the 2-adic side]].

**The selected row.** Put

    p = R + ceil(R/sqrt(d)),     mu = ceil(3 sqrt(d) (R + log2(p + 2) + 2)),     H = 2^mu.

So `p = (1 + o(1)) R` and `mu = O(M/sqrt(d))`. The cube `[0, H]^(p+1)`
has `(H + 1)^(p+1)` points, and its image under the R equations has at
most `(1 + (p + 1) H 2^R)^R`. A collision exists when
`(p + 1 - R) mu > R (R + log2(p + 2) + 1)`, and the choice of mu gives
three times that. So every endpoint `t >= R + p` has a non-zero row of
width p and norm at most H, and after the division one with `Q` not 0.
Fix the first such row in a fixed order of the box. Its
**prediction**

    z_t = P/Q

depends on the letters `b_(t-R-p), ..., b_(t-1)` only. `D^p P` and
`D^p Q` are integers of absolute value at most `2 (p + 2) H D^p`. So
in lowest terms the numerator and the denominator of `z_t` are at most
`2^G` with

    G = p log2 D + mu + log2(2 (p + 2)).

## 6. Failure of the size inequality forces the predictions to agree

**Statement.** Suppose no affordable row at M satisfies the size
inequality. Put

    S = (p + 1 - R) log2 D + 3 mu + 2 log2(p + 2) + 14,
    t_0 = max(R + p, ceil(M - (3M - 1 - S)/(2 + theta))).

Then `|z_M| >= K`, and for `t_0 <= t < M`

    z_(t+1) = (D z_t + C)/(A 2^(b_t)).                                                (6.1)

No trajectory and no integer with the word is assumed.

*Argument.* A row at t becomes a row at M by putting `M - t` zeros in
front of it. Its norm and its equations are unchanged. By (1.2) its
numbers at M are

    (P + v Q sigma,  g_t Q),     sigma = sum_(i<M-t) (c_(t+i)/c_t) q^i < 2,     g_t = q^(M-t) c_M/c_t >= q^(M-t).

Take two rows at t of width at most `p + 1` and norm at most H, with
numbers at M written `(u_1, g_t w_1)` and `(u_2, g_t w_2)`. Then
`|u_i|` and `|w_i|` are at most `X = 8 (p + 2) H`, and
`delta = u_1 w_2 - u_2 w_1` is their determinant at t. Suppose `delta`
is not 0. By (4.1), `|delta| >= D^(R-p-1)`. Put
`X_1 = max(|u_1|, |u_2|)` and `N = floor(2^M/(4H))`, and round the two
entries of `N (u_2, -u_1)/X_1` to integers `k_1, k_2`. The row
`k_1 W^(1) + k_2 W^(2)`, moved to M, has norm at most `2^M`, so it is
affordable. Its numbers satisfy

    |k_1 u_1 + k_2 u_2| <= X_1,
    |k_1 w_1 + k_2 w_2| >= N |delta|/X_1 - X >= N |delta|/(2 X_1).

The last step uses `N D^(R-p-1) > 2 X^2`, which holds for large n
because `mu + (p + 1 - R) log2 D = o(M)`. So this row satisfies the
size inequality as soon as `K g_t N > 2 X^2 D^(p+1-R)`. With
`N >= 2^(M-mu-3)`, `g_t >= q^(M-t)` and `log2(1/q) = 2 + theta`, that
holds for every `t >= t_0`: this is how S is chosen. It contradicts
the hypothesis. So `delta = 0`: any two such rows at an endpoint from
`t_0` on have proportional numbers.

Compare the selected row at `t + 1` with the selected row at t moved
one place. The second has the numbers `(P + v Q, q 2^(b_t) Q)` at
`t + 1`. Both values of Q are not 0. Proportionality is
`z_(t+1) = (z_t + v)/(q 2^(b_t))`, which is (6.1). The selected row at
M is affordable, so `|z_M| >= K`. ∎

## 7. The list of words that can fail, and its count

**Statement.** Of the `2^M` words of a plateau, at most
`2^(R+p+t_0+g)` have no affordable row that satisfies the size
inequality, with `g = ceil(G/log2 D) + 1`. This is `2^(O(M/sqrt(d)))`
at every large depth. When `theta <= 1/2` it is `2^((40 + o(1)) M/d)`,
and that occurs at infinitely many depths.

*Argument.* Let a word fail. At `t_0` the denominator of `z_(t_0)` is
at most `2^G`, so its 3-adic valuation is at least `-G/alpha`. By
(6.1) each step gives `v_3(z_(t+1)) >= min(0, d + v_3(z_t))`, because
C is a unit at 3. So `z_i` is 3-integral for `i >= t_0 + g`. In that
range `z_(i+1)` allows at most one letter with a 3-integral
predecessor: the letter b must satisfy

    A 2^b z_(i+1) = C     modulo D,     and then     z_i = (A 2^b z_(i+1) - C)/D.      (7.1)

If both letters passed, subtraction would give `A z_(i+1) = 0` modulo
D and then `C = 0` modulo D. So the last `R + p` letters fix `z_M`,
and `z_M` fixes the letters from place `t_0 + g` on. Only the first
`t_0 + g` letters are free.

For the size, `S = O(M/sqrt(d))`, `R + p + g = O(M/d)`, and
`2 + theta < 3` gives `t_0 <= max(R + p, (S + 1)/3 + 1)`. The second
reader computed the leading term of the exponent as
`(8/3)(9 + alpha) M/sqrt(d)`, about `28.2 M/sqrt(d)`. When
`theta <= 1/2`, `t_0 = R + p` for large d and `g = (1 + o(1)) R`,
which gives `(5 + o(1)) R`. ∎

**From which depth.** With these constants the argument needs
`M > S - 5`. The second reader computed in exact integers that this
first holds at `n = 7165`, where `d = 7171`, and that the bound
`(40 + o(1)) M/d` needs `d >= 28,522`. Every check that goes with the
argument is at small parameters, since the argument starts at
`M = 2^7165`.

**Two consequences, as the report states them.** For independent fair
letters, almost surely every late plateau has an affordable row that
satisfies the size inequality. The words for which that fails on all
late plateaus form a set of Hausdorff dimension 0.

**A complement for words of low rank.** Fix `0 < eta < 1` and put
`m = floor((2 - eta/2) M/log2 D)`. If the equations (1.4) at `t = M`,
on the columns 0 to m, have rank at most `(2 - eta) M/log2 D`, then
some row satisfies the size inequality. Keep independent equations
only: there are at most `(1 - eta/(4 - eta)) (m + 1)` of them. The
cube argument gives a non-zero row of width m with
`log2 ||W|| = O(R + log m)`, with a constant that depends on eta.
After the division of section 5, `|Q| >= D^(-m)`, because `D^m Q` is a
non-zero integer. So `|P/Q| <= 2^((2 - eta/2) M + o(M))`, below K. A
word whose last `R + m` letters are constant has rank one. The second
reader notes that this is the only place where named words are
excluded.

## 8. Positive integers: one candidate prefix

**Statement.** Build a list as follows. For each string of `R + p`
last letters take the prediction `z_M`. Keep it only if it is a
positive odd integer, at least K, with `v_2(z_M + 1) = d + 1`. Go
backward by (7.1), with the constants of each earlier block's depth,
as far as the first block of the word. Ask at each block for a
positive odd integer and, on the last `R + p` blocks, for the letters
of the string. Keep the prefix of `2M - 1` letters and the starting
integer. The list has at most `2^(R+p)`, that is
`2^((16 + o(1)) M/d)`, entries. Then a word has a positive integer
with that word if and only if its prefix is on the list at every large
n.

*Argument.* If a positive integer has the word, (2.1) holds for the
selected row on every late plateau, so `z_M = y_M`, and every backward
step is the true one. Conversely, each accepted backward step is a
true block of the map: with `g_i` the number of even steps,
`y_i + 1 = 2^(d_i) (2^(g_i) y_(i+1) + 1)/3^(d_i)` has 2-adic
valuation exactly `d_i`. Let `y^(n)` be the starting integer at level
n. It is at most `z_M`, so at most `2^(O(M))`. The integers `y^(n)`
and `y^(n+1)` have the same first `M d` parities, so they agree
modulo `2^(Md)`, and both are below `2^(Md)` for large n. So they are
equal, and the common integer has the whole word. ∎

**What this is.** It is an equivalence, not a reduction: the words
that stay on the list are exactly the words of positive integers, so
showing that no word stays on it is Theorem A. The second reader adds
two remarks. First, the constant 16 is not sharp and no row is needed
for it. For an integer trajectory, (1.3) with k in place of R gives
`y_M` modulo `D^k` from the last k letters alone, and
`y_M < 2^(7M)`. So the last `ceil(7M/(alpha d))` letters, about
`4.42 M/d`, already fix `y_M`. Second, a word that fails section 6
carries more than the list uses. If `v_2(z_t) < 0`, then by (6.1) the
power of 2 in the denominator grows by `2^a` at each step, which the
bound `2^G` allows on the last `(1 + o(1)) R` steps only. So for
`t_0 + g <= t <= M - (1 + o(1)) R` the number `z_t` is a rational
with denominator prime to 6 and height at most `2^G`, about
`2^(12.7 M)`, that follows the letters of the plateau.

## 9. Where it stops, and the pages beside it

**It excludes no orbit.** The word of a positive integer fails the
size inequality on every late plateau, by section 2 and `y_M >= K`.
So every such word lies in the lists of section 7, and the count says
nothing about it. Section 6 forces the predictions to agree and gives
no bound for the number they agree on. Nothing here acts on a word
whose predictions agree.

**The open statement of section 3 is as hard as the family.** It
implies Theorem A, because a positive integer with the word makes it
fail on every late plateau. It is not easier on the words that no
positive integer has: changing the first letter of a word does not
change the statement, and at most one of the two words has a positive
integer. So a proof of it for the words with no positive integer would
prove it for every word.

**The sign is not used.** The report states that, with the odd step
`(3x - 1)/2`, the sign of the constant in (1.1) changes and the
divisibility of section 2, the determinant of section 4, the unique
backward letter of section 7 and the barrier of section 3 all remain.
The second reader did not check that remark.

**Comparison with the pages beside this one**, as the second reader
made it and as checked here against the pages linked:

- the division of section 5 is on
  [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/projected_error|the page on the projected error, as its bound (1)]];
- "two independent evaluated pairs, or exact collinearity with one
  number left to bound" is the alternative (4) to (7) of that page.
  The agreement of section 6 with no bound on `z_M` is the same open
  branch, reached from the other side;
- the unique backward letter (7.1) is on
  [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/carry_states|the page on carry states, as its displays (5) and (6), for a fixed odd denominator]];
- lists of candidates from a short string of letters, each continued
  by its forced letters, are on
  [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/height_search|the page on the join of two prefixes, which works from the first letters of a plateau and not from the last]].

The second reader found on those pages no bound of the kind (4.1) for
a determinant, no derivation of collinearity from a failed size
inequality, and no count of words. The reader did not read about forty
pages of that tree in full.
