---
name: research/g2_divergence/growth_ceiling_l984/cell_tests_free_walks_and_forced_orbit
title: Tests with powers of n + 1, a partition without free walks and the orbit that a system forces
desc: |
  Two reports beside the tests that carry powers of n + 1. One: a
  partition into cells of four or five integers on which every walk
  of odd steps and moves to a smaller member of the cell ends, and
  on which moves of either kind cost a fixed amount per step. Two:
  a system of tests with theta < 1 forces one start a with
  E_t(a) <= p t/2 + C, so it needs an orbit that never reaches 1.
  A second reader judged that both stand. No system is known, and
  no floor follows.
tags: []
sources: []
created: 2026-12-04T06:35:08Z
updated: 2026-12-04T06:35:08Z
---

# Tests with powers of n + 1, a partition without free walks and the orbit that a system forces

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page has two reports on the systems of tests that would prove
the linear floor (LF) by weights on the starts: a partition into
cells, of the one kind such systems are left with, on which walks
without even steps end; and a proof that a system forces one orbit
that never reaches 1. Neither proves a floor, and neither decides
whether a system exists.**

[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions defines the systems of tests that carry powers of `n + 1` on cells, and reports, read and not derived, that such a system has `k <= 2`, that for `k = 2` its cells have four or five members, and that it gives one orbit with a two-sided rate]].
[[research/g2_divergence/growth_ceiling_l984/class_proportion_criteria|Proposition 6 of the page on the class of `n + 1` modulo 3 has the cells, the condition (3) on them, and the proof that tests of the masses of cells give no rate]].

**Standing of what is here.** Each section is a report: a statement
and its argument, taken from a working text and restated here. A
second reader, who did not write the texts, judged that both
statements stand, and each section says what that reader checked.
The arguments were derived again for this page, and the finite
checks of the first section were computed again. That is one reading
and not a review. Nothing here has a tier, and no record is filed.
The programs named are not in the repository.

## Setting

T is the shortcut map, `E_t(n)` counts the even terms among the
first t terms of the orbit of n, and `y = n + 1`. An odd step is
`y -> 3y/2` and an even step is `y -> (y + 1)/2`. Put
`w_0(n) = (n + 1)^(-2)`, `P_t(n) = 4^(-E_t(n))` and
`(L f)(n) = P_1(n) f(T(n))`, so that
`(L^t f)(n) = P_t(n) f(T^t(n))`.

A **system** is: integers `k >= 1` and `s >= 1`, a real
`0 <= theta < 1`, a column `Phi` of s real functions `phi_i` on the
positive integers, an s by s matrix A and a row `alpha` with
nonnegative entries, and reals `0 <= p < 1` and C, such that

- `|phi_i(n)| <= C (n + 1)^p` for every i and n;
- the sum over `n >= 1` of `phi_i(n) w_0(n)` is at least 0, for
  every i;
- at every `n >= 1`, `L Phi (n) >= A Phi (n)` in each coordinate,
  and `alpha Phi (n) <= theta^k - P_k(n)`.

The systems of the page of reported obstructions are of this kind:
their tests are `c_i(cell of n) (n + 1)^(p_i)` with bounded `c_i`
and `p_i < 1`, and p is the largest of 0 and the `p_i`. A system
gives `S_(t+k) <= theta^k S_t` for the sums
`S_t = sum over n of w_0(n) P_t(n)`, and so (LF), by Proposition 1
of the page on the class of `n + 1` modulo 3. Whether a system
exists is open.

## A partition on which every free walk ends

**The cells.** As in Proposition 6 with `b_h = 0`: the cell of n is
given by its shell h, where `2^h <= n < 2^(h+1)`, and by the class
of n modulo an odd `q_h >= 1`. In the coordinate y the shell h is
the integers of `(2^h, 2^(h+1)]`, and two members of a cell differ
by a multiple of `q_h`.

**Walks.** A **free step** takes an even y to `z = 3y/2`: it is an
odd step of T. The shell of z is that of y or the next one. A
**move** takes z to a member `y' = z - j q` of its cell, where q is
the modulus of the shell of z and j is an integer; it is **downward**
when `j >= 0`. A **free walk** of length t is a sequence
`y_0, ..., y_t` in which each `y_(i+1)` comes from `y_i` by a free
step and a move. So `y_0, ..., y_(t-1)` are even, and the walk has
no even step of T.

**Statement.** There are odd integers `q_h >= 1`, `h >= 0`, with

    2 * 2^h / 9 < q_h <= 2^h / 4        for every h >= 9,

and with these two properties.

1. Every free walk with downward moves that starts in a shell
   `h_0 >= 9` is finite. In particular none returns to its start.
2. There are `delta > 0` and B such that every free walk
   `y_0, ..., y_t` with moves of either direction that starts in a
   shell `h_0 >= 9` has the sum over `i < t` of
   `log_4 max(1, y_(i+1) / (3 y_i / 2))` at least
   `delta t - B (1 + h_0)`.

These cells satisfy the condition (3) of Proposition 6 with `k = 2`,
because `4 q_h <= 2^h`, and each has four or five members: it is the
kind of partition that the report on the other page leaves for
`k = 2`.

**What it says.** The proof of Proposition 6 follows a weight along
a walk: it replaces an integer by a member of its cell whose next k
steps are odd, and takes those steps. The working text has a
criterion of that kind for the tests with powers of `n + 1` at
`k = 2`: a free walk with downward moves that tends to infinity, or
closed walks at unbounded heights whose share of even steps tends to
0, would show that the partition carries no system. No reader judged
that criterion, and it is not derived here. Statement 1 says that on
this partition no walk without even steps meets it. Statement 2 says
that allowing upward moves does not help without a cost: the sum
there is the logarithm of the factor by which the upward moves
multiply y, and it grows linearly.
So an argument by walks that is to exclude a system on every
partition of this kind has to use even steps of T. Nothing is said
here of walks with even steps.

**The argument.** *Inside one shell.* Let `X >= 1` be real and q odd
with `4q <= X < 9q/2`. Call an even y with `X < y <= 4X/3` an
**internal source** of `(X, 2X]`: its free step stays in `(X, 2X]`.
A free walk that stays in `(X, 2X]` goes from an internal source y
to the internal source in the class of `3y/2` modulo q. There is at
most one, because the internal sources `2s` have s in an interval of
length below `X/6 < q`. The move to it is downward, because
`3y/2 > 3X/2 > 4X/3`. So these walks follow a partial map on the
internal sources, the same for both directions of move, and it
depends on X only through `floor(2X)`.

*Two finite checks.* (i) For `i = 0, ..., 14` let `L_i = 128 * 2^i`,
and let `Q_i` be the i-th of

    31, 63, 123, 243, 499, 1011, 2037, 3659, 8141, 14601, 30699, 63963, 120123, 254421, 467289.

Each has `2 L_i / 9 < Q_i <= L_i / 4`. Take the shells
`(L_i, 2 L_i]` with the moduli `Q_i`, and start free walks with
downward moves at every integer of `(128, 256]`. The numbers of
integers at which they can enter the next shell are, for
`i = 0, ..., 14`,

    43, 15, 23, 8, 12, 8, 10, 10, 7, 6, 3, 5, 4, 2, 0.

So none leaves the last shell. They enter it at 2250423 and 2333529
only, which are odd and less than `2^21 + 467289`. And the partial
map of each of the fifteen shells has no cycle. (ii) The partial map
has no cycle for `(X, q) = (192, 43), (288, 67), (432, 99)`, and
none for any real `512 <= X < 1536` with the modulus `q(X)` that is
the second entry of the last of the pairs

    (1024, 127), (1143, 141), (1269, 157), (1413, 173), (1557, 193), (1737, 217),
    (1953, 243), (2187, 271), (2439, 303), (2727, 339), (3051, 381)

whose first entry is at most 2X. Each first entry after 1024 is 9
times the modulus of the pair before it, and
`4 q(X) <= X < 9 q(X) / 2` throughout. There are 2048 values of
`floor(2X)`.

*The moduli.* Call `(H, u)` **special** when `u > 40` and
`128 < 2^H / 3^u < 128 + 2^(-20)`. There are infinitely many,
because `log_2 3` is irrational; fix a sequence of them whose H are
more than 60 apart. Put `q_h = 1` for `h < 9`. For a special pair
put `q_(H+i) = 3^u Q_i` for `0 <= i <= 14`, and
`q_(H-j) = 3^(u-j) q'` with `q' = 43, 67, 99` for `j = 1, 2, 3`. For
every other `h >= 9` put `v = floor(log_3 (2^h / 512))` and
`q_h = 3^v q(2^h / 3^v)`. In each case `q_h = 3^v q`, with `v = u`
or `u - j` in the special shells, and the multiples of `3^v` in the
shell, divided by `3^v`, are the integers of `(X, 2X]` with
`X = 2^h / 3^v` and with the q of a check. In the special shells X
exceeds `L_i`, or 192, 288, 432, by less than `1/64`, or `1/2`. That
changes neither the integers of `(X, 2X]`, nor `floor(2X)`, nor the
bounds on q. So the bounds of the statement hold.

*No source of a shell is met twice.* Let a free walk, with moves of
either direction, stay in the shell h and come back to a source.
After a free step and a move, `v_3(y') >= min(v_3(y) + 1, v)`,
because the move is a multiple of `3^v`. Following the cycle
repeatedly, every source on it is a multiple of `3^v`. Dividing by
`3^v` gives a cycle of the partial map of a check, which has none.
The shells of a walk never decrease. So a free walk meets each
source of a shell at most once, and one that stays in a shell is
finite.

*Powers of 3 along a walk.* Put
`r_h = max(0, floor(log_3 (2^h / 2^23)))`. Then `3^(r_h)` divides
`q_h` for `h >= 9`, because every X above is below `2^23`, and
`r_(h+1) <= r_h + 1`. A free step adds 1 to `v_3` and raises the
shell by at most 1. So by induction, with `h_i` the shell of `y_i`
and moves of either direction,

    v_3(y_i) >= min(v_3(y_0) + i, r_(h_i)).

For `i >= 2 h_0 + 1`, `r_(h_i) <= (h_0 + i) log_3 2 < i`, so
`3^(r_(h_i))` divides `y_i`.

*Into a block.* Let `(H, u)` be special and let the walk be in the
shell `H - 40` at a time `i >= 2 h_0 + 1`. Then `v_3(y_i) >= u - 40`,
because `3^40 > 2^56`. For `4 <= j <= 40` the shell `H - j` is not
special and `2^(H-j) / 3^(u-j) > 128 (3/2)^j >= 648`, so `3^(u-j)`
divides `q_(H-j)`; for `j <= 3` it does by the choice. By induction
on the steps, a term of the walk in the shell `H - j` is a multiple
of `3^(u-j)`, for `0 <= j <= 40`. So in the shells `H, ..., H + 14`
every term is a multiple of `3^u`, and the walk divided by `3^u` is a
free walk in the shells of check (i), with moves of the same
directions.

*Statement 1.* An infinite walk that stays in one shell from some
time on does not exist. Any other infinite walk passes every shell
above `h_0`, and so a special `H - 40` after the time `2 h_0 + 1`.
With downward moves it then cannot leave the shell `H + 14`, by
check (i).

*Statement 2.* The special pairs can be taken with bounded gaps as
well: the condition on `(H, u)`, with
`H = ceil(u log_2 3) + 7`, asks the fractional part of
`-u log_2 3` to lie in an open interval, and an irrational rotation
returns to an open interval with bounded gaps; a sequence whose H
are more than 60 apart can be kept with bounded gaps. So let G be
such that
for every `h >= 9` some special H has
`h + 40 <= H <= h + 40 + G`. After the time `2 h_0 + 1` the terms in
a shell h are multiples of `3^(r_h)`, and at most
`K = 3 * 2^23 + 1` integers of the shell are. None is met twice, so
the walk spends at most K steps in a shell. So in any
`N = K (G + 60)` consecutive steps after that time the walk passes
all the shells `H - 40, ..., H + 14` of some special pair. If its
moves in the shells `H, ..., H + 14` were all downward, it could
not leave the shell `H + 14`, by the paragraph on a block and check
(i). So it has an upward move at a term z of one of those shells. An upward move at z in the shell h' is at
least `q_h' > 2 * 2^h' / 9`, and `z <= 2 * 2^h'`, so it multiplies z
by at least `10/9`. Counting the disjoint groups of N steps gives
the statement with `delta = log_4 (10/9) / N` and
`B = log_4 (10/9) + 2 delta`.

**A control.** The choice of the moduli matters. With `L = 128` and
`q = 29`, which satisfies `4q <= L < 9q/2`, the sources 132, 140,
152, 170, 168, 136, 146 form a cycle of free steps and downward
moves. A partition that gives the modulus `29 * 3^u` to a shell
`(2^H, 2^(H+1)]` with `2^H / 3^u` just above 128 has that closed
free walk at the height H. So the statement is about one partition,
and not about every partition with these bounds.

**Standing.** *Report.* From a working text. A second reader judged
that the statement stands, in both parts. It computed the two finite
checks with a program of its own, in two ways; it gave an explicit
special pair, `(H, u) = (272500665, 171928773)`, with
`G = 2^30 u + 200`; it replayed check (i) at that pair with exact
integers; and it gave the control above. It notes two limits. A
start `2^M - 1` gives a free walk of M steps without any move, so
long finite free walks exist at every height. And an even step can
remove every factor 3, so the argument says nothing of walks with
even steps. The reader did not read the criterion of the working
text, nor the author's two programs. For this page the argument was
derived as above, and the checks (i) and (ii), the control and the
pair were computed again: the fifteen counts and the two last
entries are as stated, the longest paths of the partial maps have 5
to 28 sources, and
`H - 7 - u log_2 3 = 2.5812... * 10^(-9)` for the pair, against
`log_2 (1 + 2^(-27)) = 1.0748... * 10^(-8)`. The value of G was not
derived.

## One start that a system forces

**Statement.** If a system exists, there are a positive integer a,
an integer `R >= 1` and a real `C_a` such that, for every `t >= 0`,

    E_t(a) <= p t / 2 + C_a,        and one of T^t(a), ..., T^(t+R)(a) is even.

The orbit of a does not reach 1. Either it ends in a cycle other
than 1, 2, or it tends to infinity with `v_2(T^t(a) + 1) <= R` for
every t. The first case does not occur when
`p <= 2 (1 - log_3 2) = 0.7381...`

**The rate, for k = 1 and k = 2.** If moreover `k <= 2`, there are a
real `sigma` with `2^(-p) <= sigma <= theta`, an integer `m >= 0`
and `C_*, c_* > 0` such that

    P_t(n) <= C_* (n + 1)^p (t + 1)^m sigma^t        for every n >= 1 and t >= 0,
    P_t(a) >= c_* (t + 1)^m sigma^t                  for every t >= 0.

With `d = -log_4 sigma`, so that `0 < d <= p/2`:
`E_t(a) = d t - m log_4 (t + 1) + O(1)`; (LF) holds with every slope
below d and with none above d; the orbit of a tends to infinity when
`d <= 1 - log_3 2`, and ends in a cycle otherwise; and if
`d = 1 - log_3 2`, then `m >= 2`.

**What it says.** A system with `theta < 1` exists only if some
positive orbit never reaches 1. So a proof of (LF) by such a system
would need a counterexample to the Collatz conjecture, of one of two
kinds.
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|A cycle other than 1, 2 is what L526 (open) excludes]],
and
[[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_index|by L873 (a) (tier 0) an orbit with `v_2(T^t(a) + 1) <= R` has a present-dominated time in every interval of `floor(3R/2) + 1` times]],
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|so a divergent one is an orbit of the kind that L528 (open) excludes]].
The page of reported obstructions has the orbit and its rate for the
systems on cells, read and not derived. Here they are derived, for
tests that need not be read from cells, and the bound
`E_t(a) <= p t/2 + C_a` for every k. That report also has the orbit
tend to infinity with `d <= 1 - log_3 2`. Here that is derived only
in the form above: the orbit tends to infinity exactly when
`d <= 1 - log_3 2`.

**The argument.** *The output after t steps.* Put `r = theta^k` and
`f_t = alpha A^t Phi`. L keeps inequalities between functions and
commutes with A, and A and `alpha` are nonnegative. So
`A^t Phi <= L^t Phi` by induction, and

    f_t(n) <= L^t (r - P_k) (n) = P_t(n) (r - P_k(T^t(n))),        sum over n of f_t(n) w_0(n) >= 0.        (1)

At `t = 0` the sum of (1) is at most `r S_0 - S_k`, so `r > 0`.

*A lower bound for the size.* Let V be the span of the `phi_i`, with
the norm `|f| = sum over n of |f(n)| w_0(n)`, which is finite since
`p < 1` and is 0 only at `f = 0`. V has finite dimension, so the
coefficients of f in a basis taken from the `phi_i` are bounded by a
multiple of `|f|`, and there is `C_1` with
`|f(n)| <= C_1 (n + 1)^p |f|` for every f in V and every n. The
first `t + k` terms of the orbit of `2^(t+k) - 1` are odd. So (1)
gives `f_t(2^(t+k) - 1) <= r - 1 < 0`, and

    |f_t| >= (1 - r) 2^(-p (t + k)) / C_1.        (2)

*The leading part.* By the Jordan form of A, for `t >= s` the
function `f_t` is a sum of terms `lambda^t g_lambda(t)` over the
nonzero eigenvalues, where `g_lambda` is a polynomial in t with
coefficients in the complex span of the `phi_i`. Keep the
`lambda` with `g_lambda` not 0; there is one, by (2). Let `sigma` be
the largest modulus among them and m the largest degree of
`g_lambda` on that circle. By (2), `sigma >= 2^(-p)`. Let
`z_1, ..., z_l` be the distinct numbers `lambda / sigma` at which
the degree m is reached, and `v_j` the leading coefficients, which
are not 0. Then

    f_t / (sigma^t t^m) = H(z^t) + o(1),        H(x) = x_1 v_1 + ... + x_l v_l,

with `z^t = (z_1^t, ..., z_l^t)`. Let W be the closure of the
powers of z in the torus. Every point of W is a limit of powers
`z^t` with t tending to infinity. So for x in W, `H(x)` is a real
function, and by (1) its sum against `w_0` is at least 0. Not every
`H(z^i)` with `0 <= i < l` is 0: the matrix of the `z_j^i` is
invertible and the `v_j` are not 0.

*A positive value that returns.* Take `x_*` in W with `H(x_*)` not
0. A function that is nowhere positive and somewhere negative has a
negative sum against `w_0`. So `H(x_*)(a) > 0` for some positive
integer a. Let `eta` be a third of that value, and U the open set of
the x in W with `H(x)(a) > 2 eta`. The powers `z^j`, `j >= 0`, are
dense in W, so the sets `z^(-j) U` cover W. W is compact, so
finitely many do, with `j <= D`. So every interval `[t, t + D]` has
a u with `z^u` in U. Let `t_0` be such that the `o(1)` above, taken
at a, is below `eta` from `t_0` on. Then for those `u >= t_0`

    f_u(a) >= eta sigma^u u^m >= eta 2^(-p u) > 0.        (3)

*The orbit.* By (1) and (3), `P_k(T^u(a)) < r < 1`, so one of the k
terms from `T^u(a)` on is even; and `P_u(a) >= f_u(a) / r`, so
`E_u(a) <= p u / 2 + log_4 (r / eta)`. Every `t >= t_0` has such a u
in `[t, t + D]`, and `E_t(a) <= E_u(a)`. That gives the two bounds
of the statement, with `R = t_0 + D + k - 1` and a `C_a` that covers
the times below `t_0`. On the cycle 1, 2 half of the terms are even,
and `p < 1`, so the orbit does not reach 1. A positive orbit that
does not tend to infinity is at one value twice, and is then
periodic. A run of odd terms from x has exactly `v_2(x + 1)` terms.
[[theory/g0_cycles/L3_cycle_product_identity/_index|By L3 (ii) (tier 0) a positive cycle with e even terms among l has `2^l > 3^(l-e)`]],
so `e/l > 1 - log_3 2`, while the bound on `E_t(a)` gives
`e/l <= p/2`.

*The rate.* Summing (1) gives `S_(t+k) <= r S_t`, and
`|f_t| <= 2 r S_t`, because the negative part of `f_t` has the
smaller sum. With (3) this gives `sigma <= theta`. Let J be the
supremum of `|f_t| / ((t + 1)^m sigma^t)`, which is finite. If the k
terms of the orbit of n from the time t on are odd, then (1) gives
`(1 - r) P_t(n) <= |f_t(n)| <= C_1 (n + 1)^p J (t + 1)^m sigma^t`,
and `P_(t+k)(n) = P_t(n)`. If one of them is even,
`P_(t+k)(n) <= P_t(n) / 4`, and `4 sigma^k > 1` because
`sigma > 1/2` and `k <= 2`. So the first bound of the rate passes
from t to `t + k`, with
`C_* = max(C_1 J / ((1 - r) sigma^k), sigma^(-1))`. The second is
(3) with `P_t(a) >= P_u(a)` and `u <= t + D`. The first gives (LF)
with every slope below d, and the second refutes every slope above d
at the start a. If the orbit of a tends to infinity, then
`T^t(a) = a 3^(t - E_t(a)) 2^(-t) Q_t`, where `Q_t` is the product
of `1 + 1/(3x)` over the odd terms x before t and is `e^(o(t))`; as
`T^t(a) >= 1`, `d <= 1 - log_3 2`. If it ends in a cycle,
`d = e/l > 1 - log_3 2`. If `d = 1 - log_3 2`,
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683 (tier 0) gives that the sum of the reciprocals of the terms of a divergent orbit converges]],
so `Q_t` is bounded and `T^t(a)` lies between two constant multiples of
`(t + 1)^(m log_4 3)`. As `log_4 3 < 1`, the sum of the reciprocals
would diverge for `m <= 1`.

**Controls.** The second reader gives three, and the first two were
computed again for this page. *The rows at every n.* With `k = 1`,
`theta = 1/2`, `A = alpha = 1`, `phi(1) = 2` and `phi(n) = -1` for
`n >= 2`, the sum against `w_0` is positive and both rows hold at
every `n >= 2`; they fail at `n = 1`. Here `p = 0`, and no start has
`E_t` bounded with an even term in every interval of length R. *The
sign of the sum.* With `phi = -1` everywhere both rows hold at every
n, and the sum is negative. *The length k.* The step from t to
`t + k` in the rate needs `4 sigma^k >= 1`, which
`sigma >= 2^(-p)` gives for `k <= 2` only: at `sigma = 5/8`,
`4 sigma^3 < 1`. The statement itself holds for every k.

**One more consequence.** The start a can be taken from a finite set
that depends on the span V alone. The f in V with `|f| = 1` and a
sum of at least 0 against `w_0` form a compact set, each of them is
positive at some integer, and so finitely many integers serve for
all of them; `H(x_*)` divided by its norm is one of them. So if every
integer of such a set has an orbit that reaches 1, no system has
that span.

**Standing.** *Report.* From a working text. A second reader judged
that the statement stands as a conditional one, for every k, and
that the rate stands for `k <= 2`; it wrote out the constants R and
`C_a`, and stated the hypotheses in full: the bound on the tests,
the sign of their sums, and the two rows at every `n >= 1`. It
tested the identities behind (1) on every
start up to 16384 and the three controls, and it followed (1), the
sign that returns and the two bounds of the rate on a start whose
first 6144 steps repeat the word odd, odd, even. It did not read the
working text that restricts the systems on cells to `k <= 2`, and no
system with `theta < 1` was at hand on which to test the conclusion.
For this page the argument was derived as above. The remark on
`p <= 0.7381...` and the two cases of the orbit by the size of d are
this page's.

## What this page does not give

- **No system, and no proof that none exists.** The second section
  says what a system would force. The first says that one way to
  exclude systems on a partition does not work without even steps.
- **No floor.** (LF) is not proved or refuted here, and nothing is
  said of any orbit of T that exists.
- **Not a statement on every partition.** The first section builds
  one partition; the control shows another with a closed free walk.
- **No review.** The statements were judged by a second reader and
  derived again by the author of this page.
