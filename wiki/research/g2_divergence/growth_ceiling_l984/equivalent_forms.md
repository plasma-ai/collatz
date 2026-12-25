---
name: research/g2_divergence/growth_ceiling_l984/equivalent_forms
title: Statements equivalent to the linear floor, stronger than it or weaker
desc: |
  Reports on statements met on the way to the linear floor of the even
  steps. All that congruences say about one word of parities is its
  least follower. The floor at the constant 1 - log_3 2 is a
  polynomial bound for every orbit and leaves no divergent orbit.
  Five statements are the floor in other words; others are L526,
  L528 or the floor for the number of gaps; and two outside tools
  give nothing. Nothing here bounds an orbit.
tags: []
sources: []
created: 2026-12-04T02:06:29Z
updated: 2026-12-24T10:51:36Z
---

# Statements equivalent to the linear floor, stronger than it or weaker

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page lists statements that are the linear floor for the even
steps in other words, or are stronger or weaker than it, each with
its argument. It proves nothing about an orbit.**

Most of these statements were posed as steps toward the floor. Each
turned out to be the floor again, or another open claim of the
corpus again, so a proof of it would be no easier than a proof of
its target. They are recorded so that they are not posed a second
time.

Three claims have forms of the floor already.
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) proves that five open statements stand or fall with the floor]].
[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565 (tier 0) has the floor as a bound on coincidences of subset sums]].
[[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|L13567 (tier 0) has it as the absence, for some K, of a pair with `t > K (1 + b(n) + E_t(n))`]].
What is here stands beside those claims and repeats none of them.
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls lists objects that have the properties of an integer orbit that a proof might use and too few even steps]].

**Standing of what is here.** Every section is a report: a statement
and its argument, taken from working texts and restated in the
notation of this folder. A second reader is a reader who did not
write the text. Each section says whether a second reader confirmed
the statement by a proof or a program of its own, or whether none
has read it. Where a section says that the argument was checked line
by line, the author of this page checked every step of the argument
as it stands here when the page was written. Where a section says
that a second reader judged a statement, that reader had the working
text and reported on it, and where it says that the argument was
derived for the page, the author of the page worked out each step
from the statement. That is one reading by the author of the page.
It is not a review, and nothing on this page has a tier.

## Notation

`T` is the shortcut map: `T(x) = x/2` for even x and `(3x + 1)/2` for
odd x. For a start `n >= 1` put `x_t = T^t(n)` and `y_t = x_t + 1`.
In y an odd step is `y -> 3y/2` and an even step is `y -> (y + 1)/2`.
`O_t` and `E_t = E_t(n)` count the odd and the even terms among
`x_0, ..., x_(t-1)`, and `b(n)` is the bit length of n. Put
`alpha = log2 3` and

    c_0 = 1 - 1/alpha = 1 - log_3 2 = 0.36907...,        alpha c_0 = alpha - 1.

**(LF_c)**, for a real `c > 0`: there is B with
`E_t(n) >= c t - B (1 + b(n))` for every `n >= 1` and `t >= 0`.
**(LF)**, the linear floor, is (LF_c) for some `c > 0`.

A **word** is a finite sequence of letters O and E; the main page of
this folder writes 1 and 0. An integer y **follows** a word w of N
letters when the orbit of `y - 1` under T has an odd term at each
letter O and an even term at each letter E, at the times
`0, ..., N - 1`. Put

    S(w) = sum of 2^j 3^(-O_j) over the positions j of the letters E of w,

with `O_j` the number of letters O before the position j. Along an
orbit `y_i = 3^(O_i) 2^(-i) (y_0 + S_i)`, where `S_i` is the same sum
over the even steps before the time i. `Z_(2)` is the ring of the
rationals with odd denominator. The integers that follow w are the
integers y with `y + S(w)` in `2^N Z_(2)`. They are one class modulo
`2^N`, and `r(w)` is its least positive member, so
`1 <= r(w) <= 2^N`.
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118 (A) (tier 0) has the class]],
and clause (f) of L13535 has the sum: the 2-adic valuation of
`y + S(w)` is the first position at which y leaves the word.

A **gap** is a maximal block of even terms, a **run** is a maximal
block of odd terms, the **head** of a run is its first term, and
`rho_N(n)` is the number of gaps among the first N terms of n.

## One window has one invariant

**Statement.** Fix a word w of N letters and put `r = r(w)`.

1. Call a pair `(Q, M)`, with Q a polynomial with integer
   coefficients and `M >= 0`, a **test** for w when `Q(y) = 0` modulo
   `2^M` at every integer y that follows w. An integer fails some
   test for w if and only if it lies outside the class of r modulo
   `2^N`.
2. Call a pair of integers `(a, b)` a **row** for w when
   `a + b y = 0` modulo `2^N` at every integer y that follows w. The
   rows are the pairs with `a + b r = 0` modulo `2^N`. For a set I of
   consecutive integers, a row with `0 < |a + b y| < 2^N` for every y
   in I exists if and only if no member of I follows w, and then a
   row with `b = 1` does it.

**Argument.** For part 1, the pair `(Y - r, N)` is a test, and every
integer outside the class fails it. An integer of the class fails no
test, by the definition of a test. For part 2, the integers that
follow w are the whole class of r, so `(a, b)` is a row exactly when
`2^N` divides `a + b r`. If I holds a member y of the class, then
`2^N` divides `a + b y`, so `|a + b y|` is 0 or at least `2^N`. If I
holds none, it lies strictly between two consecutive members
`r_0 < r_0 + 2^N` of the class, and the row `(-r_0, 1)` has
`0 < y - r_0 < 2^N` on I.

**What it says.**

- **Congruences on one word carry one number.** Whatever the degree
  and the number of the congruences that hold at the followers of one
  word, they follow from `y = r(w)` modulo `2^N`. There is no second
  small quantity on the same word to be found among them.
- **A row that does not vanish at a small head is the floor, word by
  word.** (LF_c) with the constant B says that a word of t letters,
  e of them E, has no follower `y = n + 1`, `n >= 1`, with
  `B (1 + b(n)) < c t - e`. Those y are a set of consecutive
  integers from 2 on. By part 2 this says, for each such word, that
  a row with `0 < |a + b y| < 2^t` on that set exists. So "every word
  with few letters E has such a row" is (LF), in both directions,
  and it is no step toward it.
- **The coefficients are not bounded.** The statement puts no bound
  on a and b, and the row `(-r_0, 1)` has `|a|` as large as the
  nearest follower. A statement that asks for a row with small
  coefficients, or for a row that comes from polynomials of bounded
  degree and height, asks for more. Nothing here says that such a row
  exists when I holds no follower, and nothing here says that it does
  not.

**On file.** Clause (f) of L13535 is the case of one congruence: the
valuation of `y + S(w)` is the first mismatch.
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (tier 0) has the lattice of the pairs `(p, s)` with `p = r s` modulo `2^N`, and in its clause (d) the fact that a second pair beside an integer follower is large]].
Part 1, and part 2 as a criterion for the existence of a row, are
what this section adds.

*Report: the rows of one construction.* Read once and not derived; no
second reader has read its argument. Take a word of `M + 1` letters
that begins with a letter E, with its letters E at
`t_0 = 0 < t_1 < ...`, put `D(X) = sum over k of 3^k X^(t_k)` and
`q = 2/3`, and for a polynomial P with integer coefficients and
degree below M let Q be the power series `P/D` cut below the degree
M. The statement is that, when `t_1 < M`, the pairs
`3^(M-1) (P(q), Q(q))` are exactly the integer pairs `(A, B)` with
`A - B D(q)` in `2^M Z_(2)` and `A = B` modulo 3. Since the first M
letters have `S = D(q)` modulo `2^M`, every row of the first M
letters is one third of such a pair. The text then proves part 2
above for these rows. It notes that the coefficients of the P that
gives a prescribed row can be large, and gives no bound for them; on
the words with `M <= 10` it reports a coefficient of absolute value
83,838.

**Standing.** *Report.* The statement and its argument are from a
working text. A second reader confirmed both parts by a proof of its
own. The argument on this page was checked line by line when it was
written.

**What it does not give.** Nothing about `r(w)`. (LF) says that
`r(w)` is large for every word with few letters E, and this section
leaves that where it was.

## The floor at the constant c_0

[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (tier 0) proves that (LF_c) with `c > c_0` leaves no divergent orbit and finitely many cycles]],
and its card says that for `c < c_0` the floor is not known to give
either half of the divergence question. This section is about
`c = c_0` exactly.

**The identity.** For `n >= 1` and `t >= 0`,

    (1)   log2 y_t = log2 y_0 + alpha (c_0 t - E_t(n)) + kappa_t,

where `kappa_t >= 0` is the sum of `log2(1 + 1/y_s)` over the even
steps `s < t`. Indeed an odd step multiplies y by `3/2` and an even
step by `(1/2)(1 + 1/y)`, so
`log2 y_t = log2 y_0 + alpha O_t - t + kappa_t`, and
`alpha O_t - t = alpha (c_0 t - E_t)`. Without `kappa_t` this is the
lower bound of clause (a) of L13535.

**(PB)**, the polynomial bound: there are C and k with
`T^t(n) + 1 <= C (n + 1)^k` for every `n >= 1` and `t >= 0`.

**Statement.**

- **(a)** On an orbit that tends to infinity, `c_0 t - E_t(n)` tends
  to `+infinity`.
- **(b)** For `n >= 1` these are equivalent: the orbit of n is
  bounded; there is F with `E_t(n) >= c_0 t - F` for every t; there
  is F with `E_t(n) >= c_0 t - F` for infinitely many t.
- **(c)** Put `gamma* = 20/(19 alpha)`, so that
  `0.6641 < gamma* < 0.6642`. If there are `0 <= gamma < gamma*` and
  F with `E_t(n) >= c_0 t - gamma log2(t + 1) - F` for every t, then
  the orbit of n is bounded.
- **(d)** (LF) at `c = c_0` and (PB) are equivalent, and each gives
  that every orbit is bounded.

**Argument.** An orbit of positive integers that does not tend to
infinity takes some value twice, and is periodic from there on. So
an orbit is bounded, or it tends to infinity.

(a)
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|Clause (d) of L980 (tier 0) gives `sum over t of 1/x_t < 171` on an orbit that tends to infinity]].
Since `log2(1 + u) <= u/ln 2`, this gives
`kappa_t < 171/ln 2 < 247` for every t. By (1),
`alpha (c_0 t - E_t) > log2(y_t/y_0) - 247`, and `y_t` tends to
infinity.

(b) A bounded orbit enters a cycle. On a cycle with N elements, K of
them odd, the product of `T(x)/x` is 1, so `2^N` is the product of
`3 + 1/x` over the odd elements, which exceeds `3^K`. So `N > alpha K`,
each period adds `(N - K) - c_0 N > 0` to `E_t - c_0 t`, and
`E_t - c_0 t` is bounded below. The second statement contains the
third. If the third holds, the orbit does not tend to infinity, by
(a), so it is bounded.

(c) Suppose the orbit is not bounded, so that it tends to infinity.
Clause (c) of L980 gives `X_T > ((T + 1)/10)^(20/19)` for the largest
value `X_T` among `x_0, ..., x_T`. Take `t <= T` with `x_t = X_T`. By
(1) and the bound for `kappa_t`,

    alpha (c_0 t - E_t) > (20/19) log2((T + 1)/10) - log2(n + 1) - 247.

The hypothesis gives
`alpha (c_0 t - E_t) <= alpha gamma log2(T + 1) + alpha F`. Since
`alpha gamma < 20/19`, this fails for large T.

(d) From (PB): by (1) and `kappa_t >= 0`,
`alpha (c_0 t - E_t) <= log2(y_t/y_0) <= log2 C + (k - 1) log2(n + 1)`,
and `log2(n + 1) <= b(n)`. From (LF) at `c_0` with the constant B:
fix n and suppose that some term exceeds a level `V >= n`. Let t be
the first time with `x_t > V`. The terms `x_0, ..., x_t` are
distinct: if `x_a = x_b` with `a < b <= t`, the orbit has the period
`b - a` from a on, and `x_t` is equal to the earlier term
`x_(t - b + a)`, against the choice of t.
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 (tier 0), for distinct terms `x_0 = u, ..., x_L = v` with S odd among the first L, gives `2^L/3^S <= C_1 u/v`]],
with `C_1 = e^(K_1/3)` and `K_1 = 8/(1 - 2^(-1/40))`, a number between
465 and 466. Here `u = n`, `L = t`, and
`3^S/2^L = 2^(alpha (c_0 t - E_t(n)))`, which is at most
`2^(alpha B (1 + b(n)))` by the hypothesis. So

    V < x_t <= C_1 n 2^(alpha B (1 + b(n))) <= C_1 4^(alpha B) n^(1 + alpha B),

because `2^(b(n)) <= 2n`. So no term exceeds the right side, which is
(PB). Under (PB) every orbit is bounded. Under (LF) at `c_0`,
`c_0 t - E_t` is bounded for each n, so by (a) no orbit tends to
infinity; this needs clause (d) of L980 and not L3924.
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 (tier 0) proves (d), from L3924 and without L980, with explicit constants in both directions]].
It adds a further equivalent form, the open claim
[[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|L9002, a bound `3^(O_u(m))/2^u <= C (m + 1)^A` at the times u before this quotient first falls below 1]].

**The surplus of even elements on a cycle.** The argument for (b)
gives a formula. On a cycle with N elements, K of them odd, and
least element z,

    (N - K) - c_0 N = (N - alpha K)/alpha = (1/alpha) sum over the odd elements x of log2(1 + 1/(3x)),

and this number lies strictly between 0 and `K/(3 alpha z ln 2)`.
Indeed `T(x)/x` is `1/2` at an even x and `(3/2)(1 + 1/(3x))` at an
odd x, and the product of these ratios over the cycle is 1. So
`2^N/3^K` is the product of `1 + 1/(3x)` over the odd elements;
take the logarithm, and note that `(N - K) - c_0 N = N/alpha - K`.
The least element is odd, because half of an even least element
would be smaller. So `K >= 1` and the sum is positive; each of its
terms is at most `log2(1 + 1/(3z))`, and `ln(1 + u) < u`. The left
side is the number of even elements of the cycle beyond the share
`c_0`. On `{1, 2}` it is `(2 - alpha)/alpha = 0.26185...`

- **On file.**
  [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0) has the product in its clause (i) and the two bounds, for `N ln 2 - K ln 3`, in its clause (ii)]].
  What is added is the reading as a number of even elements. With
  the lower bounds on file for `N ln 2 - K ln 3`, the surplus is
  more than `1/(360 alpha K^(133/10))`, by
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|the measure of irrationality of `log2 3` of L328 (tier 1)]],
  and more than `2^(-53)/((ln 3) K^(25/6))`, by
  [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|clause (b) of L13505 (tier 0)]].
  Both bounds tend to 0 as K grows.
- **No surplus that is uniform over the cycles.** The formula holds
  on every cycle of positive rationals with odd denominator. On the
  cycles of clause (b) of L13553 with `N/K` a convergent of alpha
  from above, `N - alpha K` is below the reciprocal of the next
  denominator, so it tends to 0. So the formula alone gives no
  `c > 0` with `N - alpha K >= c` on every cycle, and a proof of
  such a bound has to use that the elements are integers. The
  corpus has no proof of one. It would hold with `c = 2 - alpha`
  under L526, and it holds for some c exactly when the cycles are
  finitely many:
  [[theory/g0_cycles/L13496_collective_cycle_margin/_index|clause (b) of L13496 (tier 1) bounds the sum of `N - alpha K` over all the cycles other than `{1, 2}` by `50/ln 2`]],
  so a bound c leaves at most `50/(c ln 2)` of them. So a uniform
  surplus is the finiteness of the set of cycles again, and no step
  toward it.
- **Standing.** *Report.* The formula is from a working text. A
  second reader judged that it stands, and corrected the text's
  words "a sum of reciprocals": the terms are logarithms, and the
  reciprocals bound them. It checked the formula with exact
  arithmetic on the rational cycle of every word of at most 14
  letters with `2^N > 3^K`, and on negative cycles, where the
  product holds and the sum is negative. The same reader judged
  that a uniform surplus, which the text posed as a target, is
  proved by nothing in the text; the paragraph above on it follows
  that reader. The argument on this page was derived for it.

**What it says.**

- **No divergent orbit, as a floor for one start at a time.** By (b),
  [[theory/spine_potential/L529_no_divergent_orbit/_index|L529, that no positive orbit tends to infinity]],
  says exactly this: every start has a linear floor with the
  constant `c_0` and a defect that is bounded in t. Nothing uniform
  in the start is asked. The card of L13553 names
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] and
  [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
  as the two halves of L529.
- **The defect may grow like a logarithm.** (c) is clause (c) of
  L980 read through (1). In terms of growth: L529 holds if and only
  if every orbit has `X_T <= C(n) (T + 1)^A` for some `A < 20/19`
  and every T. On a divergent orbit L980 gives
  `X_T > ((T + 1)/10)^(20/19)`.
- **The uniform floor at `c_0` is a polynomial bound.** By (d), (LF)
  at `c_0` says that every orbit stays below a fixed power of its
  start. It gives L527 and L528 together. So the item of the Roadmap
  of L13553 is settled at `c = c_0`: the floor with that constant
  gives both halves of the divergence question.
- **Nothing below `c_0`, and nothing on cycles.** For `c < c_0` the
  term `alpha (c_0 - c) t` stays in (1), and this argument gives
  nothing. (LF) at `c_0` says nothing about cycles: by the argument
  for (b) every cycle has even steps of density above `c_0`.

**What it rests on.** L980 (c), (d) and L3924, each at tier 0:
author-recorded. L980 and L3924 are statements about integers, so
(a) to (d) say nothing for rationals; the identity (1) holds for
every positive rational with odd denominator. The start `-1` has no
even step and a bounded orbit: the step from a bounded orbit to the
floor in (b) uses `x > 0`, since at `x = -1` the factor `3 + 1/x`
is 2.

**Standing.** *Report.* The statement and its argument are from a
working text. A second reader confirmed them by a proof of its own,
and added two remarks that are used above: that (LF) at `c_0` gives
no divergent orbit by clause (d) of L980 alone, and that (c) is
clause (c) of L980 read through the identity. The argument on this
page was checked line by line when it was written, against the
statements of L980 and L3924 on their cards. The identity (1) was
recomputed for this page on every start below 3000 for 59 steps.

## The floor in other words

Each statement of this section was posed as a step toward (LF) and is
equivalent to it.

### A descent on a least violation

As on the card of L13567, put `C(n, t) = 1 + b(n) + E_t(n)`. For an
integer `K >= 1` a **K-violation** is a pair `(n, t)` with
`t > K C(n, t)`, and the least K-violation is the one with the least
triple `(C(n, t), t, n)` in lexicographic order, written `(Q, t, n)`.
That no K-violation exists is (LF) with `c = 1/K` and `B = 1`, and
(LF_c) with the constant B leaves no K-violation for
`K >= max(1, B)/c`.

**Statement (D_K).** Every least K-violation `(Q, t, n)` has integers
`1 <= q <= Q` and `m >= 1` with `C(m, K q + 1) <= q`, and with
`m < n` if `q = Q`.

**Claim.** (D_K) holds if and only if there is no K-violation. So
"(D_K) for some K" is (LF).

**Argument.** If there is no K-violation, (D_K) is empty. Suppose
there is one, and let `(Q, t, n)` be the least. The pair
`(n, t - 1)` has `C(n, t - 1) <= Q` and a smaller time, so it is no
violation: `t - 1 <= K Q`, and so `t = K Q + 1`. If `(q, m)` were as
in (D_K), then `(m, K q + 1)` would be a K-violation, because
`K q + 1 > K q >= K C(m, K q + 1)`. Its triple is
`(C', K q + 1, m)` with `C' <= q <= Q`. If `C' < Q` it is smaller
than `(Q, t, n)`. If `C' = Q`, then `q = Q`, the time is
`K Q + 1 = t`, and `m < n`: smaller again. Both contradict the choice
of `(Q, t, n)`. So (D_K) fails whenever a K-violation exists.

**What it says.** A statement that gives every least violation a
start that does at least as well is the floor, and not a reduction of
it: where a violation exists, the statement is false at the least
one. What is proved about a least violation, as in clauses (a) and
(b) of L13567, is about an object that exists only if the floor
fails at that rate. For `K = 2` the least violation is
`(Q, t, n) = (14, 29, 27)`, recomputed for this page, and no pair
`(q, m)` as in (D_2) exists there.

**Standing.** *Report.* From a working text; no second reader has
read this argument. The argument on this page was checked line by
line when it was written.

### A bound at the middle of a window

**Statement (MP).** There are reals `a, beta > 0` and an integer
`h_0` such that, for every integer `h >= h_0`, no integer `n >= 1`
has both `E_(2h)(n) <= a h` and
`T^h(n) + 1 <= (3/2)^h 2^(beta h)`.

**Claim.** (MP) holds if and only if (LF) holds.

**Argument.** *From (MP).* Put `c = a/2` and
`B = max(2c/beta, 2 c h_0, c)`. Take `n >= 1` and `N >= 0`, and put
`h = floor(N/2)`. If `h < h_0` then `c N < 2 c h_0 <= B`. If
`n + 1 > 2^(beta h)` then `h < b(n)/beta`, so
`c N <= c (2h + 1) < B (1 + b(n))`. Otherwise
`T^h(n) + 1 <= (3/2)^h (n + 1) <= (3/2)^h 2^(beta h)`, so (MP) gives
`E_N(n) >= E_(2h)(n) > a h >= c N - c`. In each case
`E_N(n) >= c N - B (1 + b(n))`.

*From (LF_c) with the constant B.* Choose `a, beta > 0` with
`2c > a + B (beta + alpha a)`. Suppose that `E_(2h)(n) <= a h` and
`T^h(n) + 1 <= (3/2)^h 2^(beta h)`. By (1) with `kappa >= 0`,

    log2(n + 1) <= log2(T^h(n) + 1) - (alpha - 1) h + alpha E_h(n) <= (beta + alpha a) h,

so `b(n) <= (beta + alpha a) h + 1`. Then (LF_c) gives
`a h >= E_(2h)(n) >= 2 c h - B (2 + (beta + alpha a) h)`, that is
`h (2c - a - B (beta + alpha a)) <= 2B`, which fails for large h.

**What it says.** (MP) is the statement (EC) of L13535 with the size
of the start read at the middle of the window in place of the start.
With `a = 1/50` and `beta = 1/32`, the values at which it was posed,
it gives (LF) with `c = 1/100`, and it follows from (LF_c) with the
constant B only when `2c > 1/50 + B (1/32 + alpha/50)`. It uses that
n is an integer: for large h the rational with
`y = 2^(2h)/(2^(2h-1) - 1)` has `2h` odd steps and a middle term
below the bound.

**Standing.** *Report.* From a working text; no second reader has
read this argument. The argument on this page was checked line by
line when it was written.

### The last block of a window

**Statement (LB).** There are integers `D >= 2` and `m_0 >= 1` such
that, for every integer `m >= m_0` and every `1 <= n < 2^m`, with
`e = E_((D-1) m)(n)`,

    E_m(T^((D-1) m)(n)) > floor(m/100) - e.

**Claim.** For all integers `D >= 2`, `m >= 1` and `n >= 1`, the
inequality of (LB) is the inequality `E_(D m)(n) > floor(m/100)`.
So (LB) is the statement (EC) of L13535 word for word, with the
same D, and it holds if and only if (LF) holds.

**Argument.** The first `D m` terms of n are its first `(D - 1) m`
terms and then the first m terms of `T^((D-1) m)(n)`, so
`E_(D m)(n) = e + E_m(T^((D-1) m)(n))`. That is the claim, and
clause (e) of L13535 has the equivalence of (EC) with (LF). The
constants can also be read off directly.

*From (LF_c) with the constant B.* The pair `n = 1`, `t = 1` gives
`B >= c/2 > 0`. Take an integer `D >= max(2, (B + 1)/c)` and
`m_0 = floor(100 B/99) + 1`. For `n < 2^m`, `b(n) <= m`, so
`E_(D m)(n) >= c D m - B (1 + m) >= m - B`, and `m - B > m/100` for
`m >= m_0`.

*From (LB).* Take `n >= 1` and `t >= 0`, and put `m = floor(t/D)`.
If `m >= max(m_0, b(n))`, then `n < 2^m` and
`E_t(n) >= E_(D m)(n) > floor(m/100) = floor(t/(100 D))`, so
`E_t(n) > t/(100 D)`. Otherwise `t < D max(m_0, b(n))`, so
`t/(100 D) < (m_0 + b(n))/100`. So (LF) holds with `c = 1/(100 D)`
and `B = max(2, m_0 + 1)`.

**What it says.** The statement was posed as a condition on the last
block of m terms alone. It is not one: the budget
`floor(m/100) - e` is what the terms before the block have left. If
`e > floor(m/100)` the condition asks nothing, and if
`e = floor(m/100)` it asks for one even term in the block. The size
of the start is read at the time 0, and the term at the cut can be
far above `2^m`: for `n = 2^m - 1` and `D = 2` it is `3^m - 1`. So
(LB) is not (EC) asked of the term at the cut.

**Standing.** *Report.* From two working texts. A second reader
judged that the statement stands. It derived both directions with
the constants above, and checked the identity on every
`1 <= n < 2^19` for `D = 2, 5, 7` and on chosen starts up to
`m = 4096`, by a program of its own. Of L13535 it read the
conversions in the proof of clause (e), and it did not review the
claim. The argument on this page was derived for it.

### A bound on backward paths

In the coordinate y, a **backward path** from an integer `v >= 2` is
a finite sequence of integers that starts at v, in which each term
after the first is `R(u) = 2u/3`, allowed when 3 divides u, or
`D(u) = 2u - 1`, for the term u before it. It has f steps R and e
steps D. Every term is at least 2. Read from its last term, a
backward path is a stretch of `f + e` steps of the orbit of a
positive integer, with e even steps, that ends at `v - 1`; and every
such stretch is a backward path.

For a real C let `I_C(v)` be the supremum of `f - C e` over the
backward paths from v. A step R multiplies by `2/3` and a step D by
less than 2, so `2 (3/2)^f <= v 2^e`, and for `C >= 1.71`

    I_C(v) <= kappa_0 log_3 v,        kappa_0 = log 3/log(3/2) = 2.7095...

**Claim.** (LF) holds if and only if there are `C >= 0`, K and
`0 <= kappa < kappa_0` with `I_C(v) <= kappa log_3 v + K` for every
integer `v >= 2`.

**Argument.** *From the bound.* The first N steps of n, with e even
steps, are a backward path from `v = T^N(n) + 1` with `f = N - e`,
and `v <= (3/2)^N (n + 1)`. So

    (C + 1) e >= (1 - kappa log_3(3/2)) N - kappa log_3(n + 1) - K,

and `1 - kappa log_3(3/2) > 0` because `kappa < kappa_0`.

*From (LF_c) with the constant B.* Let a backward path from v end at
y, and put `lam = log2(3/2)`. Then `log2 y <= log2 v + e - lam f`,
and `n = y - 1` has `b(n) <= log2 y + 1`. (LF_c) for the `f + e`
steps of n gives `e >= c (f + e) - B (2 + log2 v + e - lam f)`, that
is

    f (c + B lam) <= e (1 - c + B) + B log2 v + 2B.

For `C >= (1 - c + B)/(c + B lam)` this is
`f - C e <= kappa log_3 v + 2B/(c + B lam)` with
`kappa = B alpha/(c + B lam)`, and `kappa < alpha/lam = kappa_0`
because `c > 0`.

**What it says.** The bound with the coefficient `kappa_0` is the
elementary one. Any coefficient below it, with any C, is (LF). One
form in which it was posed is `I_5(v) <= (8/3) log_3 v + K`, which
gives (LF) with `c = (1 - (8/3) log_3(3/2))/6 = 0.0026...`

**Standing.** *Report.* Two working texts derive this equivalence,
in two notations. No second reader has read either argument. The
argument on this page was checked line by line when it was written.

### Bounds that the floor gives for an empty reason

Put `q = C(n, t) = 1 + b(n) + E_t(n)`.

**Lemma.** Let `Phi(n, t) >= 0` be any quantity with
`Phi(n, t) <= A^t` for a constant `A >= 1`.

1. If (LF) holds, there is K with `Phi(n, t) <= K^q` for every n and
   t, and so `Phi(n, t) <= K^q lambda^t` for every `lambda >= 1`.
2. If moreover `Phi(n, t) >= a^t/K_0^q` for constants `a > 1` and
   `K_0 >= 1`, then a bound `Phi(n, t) <= K^q lambda^t` for every n
   and t, with some K and some `lambda < a`, gives (LF).

**Argument.** For part 1, (LF_c) with the constant B gives
`c t <= E_t + B (1 + b(n)) <= max(1, B) q`, so
`Phi <= A^t <= (A^(max(1, B)/c))^q`. For part 2, the two bounds give
`(a/lambda)^t <= (K K_0)^q`, so
`E_t(n) >= t log(a/lambda)/log(K K_0) - (1 + b(n))`.

**What it says.** For a quantity of this kind, a bound
`K^q lambda^t` with `lambda < a` is equivalent to (LF), and the
direction from (LF) uses nothing about the quantity: it holds
because t is then at most a multiple of q. Such a bound is not a
step toward the floor.

**One instance.** Put `w_i = 3^(E_i) y_i`, the integers of
[[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|the walk of clause (a) of L13563 (tier 0)]],
let `f_s` be the number of subsets of `{0, ..., t - 1}` whose `w_i`
have the sum s, and put `Z_t(n) = 2^(-t) sum over s of f_s^2`. Then
`Z_t <= 2^t`. The sums are integers between 0 and
`W = sum of the w_i`, and `W <= 2 (3/2)^t (y_0 + 3^(E_t))`, because
`w_(i+1) = (3/2) w_i` at an odd step and `(3/2)(w_i + 3^(E_i))` at
an even step. By the inequality of Cauchy and Schwarz,
`4^t <= (W + 1) 2^t Z_t`, so `Z_t >= (4/3)^t/5^q`. By the lemma, a
bound `Z_t(n) <= K^q lambda^t` with `lambda < 4/3` is (LF). The
source names five more quantities of this kind; they are not
restated here.

**Not an instance.** Clause (c) of L13565 has the bound
`lambda^N C^(E_N(n))`, with no factor in `b(n)`. There the direction
from (LF) is not empty: it uses a theorem in print.

**Standing.** *Report.* From a working text; no second reader has
read this argument. The argument on this page, with the instance,
was checked line by line when it was written.

## Forms of L528 and of L526

Two statements posed as steps toward the other open claims are those
claims again. They are not forms of (LF). A third subsection has two
relaxed maps that were used beside L526, with the reason why they
decide nothing.

### L528

As in the statement of L527, put
`D3(x) = max over k >= 0 of (3 v_2(T^k(x) + 1) - 2k)`, call x
**present-dominated** when the maximum is attained at `k = 0`, and
call `v_2(x + 1)` the depth of x. L528 says that no positive orbit
that tends to infinity has, for some V, infinitely many
present-dominated terms of depth at most V. Let H be the set of the
starts `n >= 1` whose orbit is of that kind.

**Statement (M).** Every n in H has integers `m >= 1` and
`s, t >= 0` with `T^s(m) = T^t(n)` and
`3^(O_s(m)) 2^t > 3^(O_t(n)) 2^s`.

**Claim.** (M) holds if and only if L528 holds.

**Argument.** If L528 holds, H is empty and (M) is empty. Suppose H
is not empty.
[[theory/g1_tower/L3907_proper_completion_clock_spectrum/_index|L3907 (tier 0) gives every start n of an orbit that tends to infinity a finite limit `Phi(n) >= n + 1` of `(x_t + 1) 2^t/3^(O_t)`, and for a start m that meets the orbit as above `Phi(m) = 2^(s-t) 3^(O_t(n) - O_s(m)) Phi(n)`]].
Since `Phi(n) >= n + 1`, only finitely many members of H have `Phi`
below a given bound, so `Phi` has a least value on H, at some `n*`.
If (M) held at `n*`, the inequality would give `Phi(m) < Phi(n*)`.
The orbit of m joins that of `n*`, so it tends to infinity and has
the same terms from the meeting on; being present-dominated and the
depth are properties of a term. So m is in H, against the choice of
`n*`. So (M) fails at `n*`.

**What it says.** The bound on the depth is used only to keep m in
the same set. With the set of all the starts whose orbit tends to
infinity in place of H, the same argument shows that (M) is L529.
[[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390 (tier 0) has statements about a start of least `Phi` in H]].

**Standing.** *Report.* Two working texts derive it; the reader
charged to check them did not check this argument. The argument on
this page was checked line by line when it was written, against the
statement of L3907 on its card.

### L526

[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526 says that `{1, 2}` is the only cycle of T on the positive integers]].

**Statement (G).** Let G be a set of positive integers that contains
1 and whose members all have orbits that reach 1. (G) says: every
cycle Z of T on the positive integers has a member b of G and a
`t >= 0` with `T^t(b)` in Z.

**Claim.** (G) holds if and only if L526 holds.

**Argument.** If `T^t(b) = v` lies in Z, the orbit of v is the rest
of the orbit of b, which reaches 1; v is periodic, so v is 1 or 2
and Z is `{1, 2}`. For `Z = {1, 2}` take `b = 1` and `t = 0`.

In the working text G was the set of the integers joined to 1 in a
graph whose edges join two integers when their orbits meet, and the
statement asked for `T^t(b)` at one particular point of Z. Two
orbits that meet have a common tail, so every member of that set
reaches 1, and the argument is the same.

**Three more forms.** Call the **basin** of a cycle the set of the
starts whose orbit enters it.

- **(a) Descent.** Every `m > 1` whose orbit is periodic from some
  point on has an integer `0 < a < m` whose orbit meets the orbit of
  m. If L526 holds, `a = 1` does it. If the descent holds, the least
  member of the basin of a cycle other than `{1, 2}` is above 1 and
  has a smaller member of the same basin beside it, which cannot be.
- **(b) Depth.** For an odd q let `d(q)` be the least `s >= 0` such
  that some power of 2 lies in `[3^s q, 3^s (q + 1))`; there is such
  an s because `log2 3` is irrational. The statement:
  every odd q whose orbit is periodic from some point on, with
  `d(q) > 1`, has an odd member of its basin of smaller depth. If
  L526 holds, 1 is in the basin and `d(1) = 0`. Conversely take an
  odd member q of least depth in the basin of a cycle other than
  `{1, 2}`; then `d(q) <= 1`. Depth 0 gives `q = 1`. Depth 1 puts a
  power of 2 among `3q`, `3q + 1`, `3q + 2`; the first and the third
  are odd and above 1, so `3q + 1` is a power of 2 and q reaches 1.
  Both put q in the basin of `{1, 2}`.
- **(c) A return map.** On the odd p put `u = (p + 1)/2`, and let
  `J(2v) = 3v`, `J(4v + 1) = 3v + 1` and `J(4v + 3) = v + 1`. In p
  the three cases are: `p = 3` modulo 4 goes to `T(p)`; `p = 1`
  modulo 8 goes to `T^2(p)`; and `p = 5` modulo 8 goes to
  `p' = (p - 1)/4`, with `T(p') = T^3(p)`. The statement: `J^r(u) = u`
  with `r > 0` only for `u = 1`.

**Argument for (c).** Along a J-orbit `p_0, p_1, ...` in the
coordinate p there are `a_i` in `{0, 1}` and integers `m_i` with
`T^(a_i)(p_i) = T^(m_i)(p_0)`: start with `a_0 = m_0 = 0`; a step of
the first two kinds, by `T^j` with j in `{1, 2}`, sets
`a_(i+1) = 0` and adds `j - a_i >= 0` to m; a step of the third kind
sets `a_(i+1) = 1` and adds `3 - a_i >= 2`. If `p_r = p_0` with
`r >= 1`, then `T^(a_r)(p_0) = T^(m_r)(p_0)` with `m_r > a_r`: with
no step of the third kind `a_r = 0` and `m_r >= 1`, and otherwise
`m_r >= 2` and `a_r <= 1`. So `p_0` or `T(p_0)` is periodic under T.
Under L526 it is 1 or 2, and then `p_0 = 1`. Conversely let Z be a
cycle other than `{1, 2}` and `p_0` an odd member of it. Every `p_i`
has `p_i` or `T(p_i)` in Z, and the odd integers of that kind are
finitely many, so the J-orbit is periodic from some point on; its
cycle does not hold 1, since then 1 or 2 would lie in Z.

**Standing.** *Report.* For (G), a second reader confirmed the
argument by a proof of its own. For (a), (b) and (c), from a working
text, no second reader has read the arguments. The arguments on this
page were checked line by line when it was written. The three cases
of J were recomputed for this page on every odd `p < 20000`.

### Two relaxed maps beside L526

The work behind (G) joined integers by paths of two relaxed kinds.
Both kinds of path exist, and neither says anything about a cycle.
For an integer `m > 0` write `odd(m)` for m divided by the largest
power of 2 in it, and for an odd `x >= 1` put
`F_1(x) = odd(3x + 1)` and `F_(-1)(x) = odd(3x - 1)`. `F_1(x)` is
the next odd term of the orbit of x under T.

**Statement.**

1. *A step `x -> 3x` added.* Let s be 1 or `-1`. For every odd
   `x >= 1` there are an `h >= 0` and odd positive integers
   `x_0 = x, ..., x_h = 1` in which each `x_(i+1)` is `3 x_i` or
   `F_s(x_i)`.
2. *Steps rounded upward.* Let a and c be odd positive integers,
   and let `X_0, ..., X_(K-1)` be a cycle of `x -> odd(a x + c)` on
   the odd positive integers: `a X_i + c = 2^(e_i) X_(i+1)`, with
   the indices modulo K. Put `u_0 = 1`, and let `u_(i+1)` be the
   least odd integer that is at least `(a u_i + c)/2^(e_i)`. Then
   `u_i = X_i` for some `i >= 0`. This holds with any element of
   the cycle as `X_0`.

**Argument.** *Statement 1 for `s = 1`.* Since `log2 3` is
irrational, there are `h, k >= 0` with
`3^h x <= 2^k < 3^h (x + 1)`; the least such h is the depth `d(x)`
of the form (b) above. Put `r_0 = 2^k/3^h`, a number of
`[x_0, x_0 + 1)`. Suppose that `r_i` is in `[x_i, x_i + 1)`. If
`3 r_i < 3 x_i + 1`, put `x_(i+1) = 3 x_i` and `r_(i+1) = 3 r_i`.
If not, `3 r_i` is in `[3 x_i + 1, 3 x_i + 3)`; write
`3 x_i + 1 = 2^e y` with y odd, and put `x_(i+1) = y = F_1(x_i)`
and `r_(i+1) = 3 r_i/2^e`, a number of `[y, y + 2^(1-e))`. So
`r_i` is in `[x_i, x_i + 1)` for every i. The number `r_h` is `2^k`
over a power of 2, and it is at least 1, so it is an integer. The
only integer of `[x_h, x_h + 1)` is `x_h`, which is odd. So
`x_h = 1`.

*For `s = -1`.* Take `3^h (x - 1) < 2^k <= 3^h x` and the intervals
`(x_i - 1, x_i]`. If `3 r_i > 3 x_i - 1`, the step is `3 x_i`. If
not, `3 r_i` is in `(3 x_i - 3, 3 x_i - 1]`, and with
`3 x_i - 1 = 2^e y` the step is `y = F_(-1)(x_i)` and
`r_(i+1) = 3 r_i/2^e` is in `(y - 2^(1-e), y]`. As before `r_h` is
a power of 2 in `(x_h - 1, x_h]`, which forces `x_h = 1`.

*Statement 2.* `u_i <= X_i` for every i: if `u_i <= X_i`, then
`(a u_i + c)/2^(e_i) <= X_(i+1)`, and `X_(i+1)` is odd. Put
`d_i = (X_i - u_i)/2`. The odd integers that are at least
`(a u_i + c)/2^(e_i)` are the `X_(i+1) - 2j` with
`j <= a d_i/2^(e_i)`, so `d_(i+1) = floor(a d_i/2^(e_i))`. Around
the cycle the product of the `2^(e_i)` is the product of the
`a + c/X_i`, which is above `a^K`. So K steps multiply `d_i` by a
factor below 1 that does not depend on i, and the integers `d_i`
reach 0.

**Two instances.**

- For the map with `3x - 1`: `3^5 * 16 < 2^12 < 3^5 * 17`, and the
  path of statement 1 from 17 is `17, 51, 19, 57, 171, 1`. But 17
  lies on the cycle `17, 25, 37, 55, 41, 61, 91` of `F_(-1)`, which
  does not hold 1.
- For the map with `5x + 1`: the cycle `13, 33, 83` has the
  exponents 1, 1, 5, and the rounded path of statement 2 is
  `1, 3, 9, 3, 9, 23, 5, 13, 33, 7, 19, 49, 9, 23, 59, 11, 29, 73, 13`,
  which is on the cycle at the step 18. But the orbit of 1 under
  that map is `1, 3, 1`.

**What it says.** A path to 1 with steps `x -> 3x` allowed, and a
rounded path from 1 that meets a cycle, both exist where the
conclusion "this cycle is the cycle of 1" is false. So neither is a
step toward L526. The statement (G) asks for a member of G whose
own orbit under T enters the cycle, and a relaxed path is not an
orbit.

**Refuted: statement 1 for every addend.** A working text inferred
that what was tried on cycles holds for every map with `3x + q`, q
odd. For statement 1 this is false. Under the map with `3x + 23`
the integers `5, 19, 40, 20, 10` are a cycle. From 5, neither
`x -> 3x` nor `x -> odd(3x + 23)` leads to 1: both multiply the
class modulo 23 by powers of 2 and of 3, which are squares modulo
23, and 5 is not a square modulo 23. Statement 1 uses the addends
1 and `-1` through the two intervals of length 1.

**Standing.** *Report.* From two working texts, with a second
derivation in a third. A second reader judged that both statements
stand: statement 1 for both signs and every start, and statement 2
for every a and c. It built the paths of statement 1 for the 512
odd starts below 1024 and each sign, and paths of 4,097 steps from
starts of 1,024 bits, and it checked the integers `d_i` of
statement 2 on 7,680 steps of cycles. It had no cycle of T on the
positive integers other than `{1, 2}` to test. The same reader
judged the inference for every `3x + q` broken, by the example
above. The argument on this page was derived for it, and the two
instances, the example with 23 and the paths from the odd starts
below 256 were computed again, by a program that is not in the
repository.

## Forms of the floor for the number of gaps

**(GF)**, the gap floor: there are `c > 0` and `N_0` with
`rho_N(n) > c log2 N` for every `n >= 1` and every
`N >= max(N_0, 10 (1 + b(n)))`.
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions states it in its section on a second grid, with an exclusion that would give it]].
The corpus has no proof of (GF). It is another statement than (LF):
it bounds a number of blocks by a logarithm.
[[research/g2_divergence/growth_ceiling_l984/floor_by_constant|A page on the floor at named constants reports that (LF_c) with `c > c_0` gives a linear number of gaps in every window of `N >= C_1 (1 + b(n))` terms, with a constant `C_1` above 20 in the place of 10, and that a gap floor at some entrance is a bound `N <= A (1 + b(n)) + C K^(rho_N(n))`]].

### Two long gaps

**Statement (G2).** There are `c > 0` and `N_0` such that every
`a >= 1` and every `N >= max(N_0, 10 (1 + b(a)))` whose first N
terms hold two gaps of lengths g with `g^5 >= N^4` have
`rho_N(a) > c log2 N`.

**Claim.** (GF) contains (G2). And (G2), with its c and `N_0`, gives
`rho_L(n) > c log2 L - c - 2` for every `n >= 1` and every
`L >= max(1024, 2 N_0)` with `L >= 10 (1 + b(n)) + 50 L^(4/5)`.

**Argument.** *A cell.* For an odd u prime to 3 and `G >= 1` choose g
in `[G, G + 6)` with `2^g u = -1` modulo 9, which exists because 2
has order 6 modulo 9, and put `x = 2 (2^g u + 1)/3 - 1`. Then x is
odd and prime to 3, `x + 1` is twice an odd number, `T(x) = 2^g u`,
and the next g terms are even and end at u. So x follows the word
`O E^g` and arrives at u, and `b(x) <= b(u) + g + 1`.

*The start.* Drop the even terms with which the orbit of n begins,
up to its first odd term. If that term is a multiple of 3, drop it
and the even terms after it; the odd term then reached is prime to
3. This drops `d <= b(n) + 1` terms and leaves an odd z prime to 3
with `b(z) <= b(n) + 2 - d`.

*The window.* Apply the cell twice, with
`G = ceil((2L)^(4/5))`, to get a start a whose orbit is two cells
and then the orbit of z. The cells have `p <= 2G + 12` terms, and
`b(a) <= b(z) + p`. Put `N = L - d + p`. Then

    N - 10 (1 + b(a)) >= L - 10 (1 + b(n)) + 9d - 20 - 9p >= 50 L^(4/5) - 20 - 9p >= 0,

since `9p <= 18 (2L)^(4/5) + 126 < 32 L^(4/5) + 126`. Also
`N <= 2L`, so both new gaps have `g^5 >= N^4`, and
`N >= L - d >= N_0`. So (G2) applies to `(a, N)`. The first N terms
of a are the two cells and the first `L - d` terms of z, and the
gaps of those terms of z lie in distinct gaps of the first L terms
of n. So `rho_L(n) >= rho_N(a) - 2 > c log2 N - 2`, and
`N >= L/2`.

**What it says.** A floor asked only of the windows with two long
gaps is the gap floor on the band
`L >= 10 (1 + b(n)) + 50 L^(4/5)`: two long gaps can be put in front
of any orbit for a cost of `O(L^(4/5))` terms and bits.

**Standing.** *Report.* From a working text. A second reader of a
working text with the same construction judged it and repaired it.
The implication holds in the form
`rho_L(n) > c log2 L - 2 - c log2(10/9)` for
`L >= max(100, ceil(10 N_0/9))`. That text also said that the
construction keeps the density of even terms, which holds only when
the number d of dropped terms is `o(L)`; the argument above claims
no density.
[[research/g2_divergence/growth_ceiling_l984/two_long_gaps|The page on windows with two long gaps has that form, both repairs, the reader's second construction, which keeps the density for every start, and what two long gaps leave free]].
The argument on this page was checked line by line when it was
written.

### Statements on the candidates of the exclusion

*Report.* The page of reported obstructions states an exclusion: no
integers `d, d', M`, no integer Z and no polynomial S of a stated
shape with `Z + S(q^d, 2^(d'))` in `2^(d M) Z_(2)`. Call such data a
candidate. A working text takes three statements that were posed as
steps toward the exclusion, each of the form "every candidate has a
stated property". For the first, the property is that at some
allowed order no integer polynomial of a stated degree and size has
a stated vanishing. The text derives, for every candidate and every
allowed order, a polynomial with that vanishing, by a count of the
points of a box against the index of a lattice. So the first
statement fails on every candidate and holds when there is none: it
is equivalent to the exclusion, at `w = 2^(-40)` and the height
`1001/10000`. A second reader judged this and repaired two steps of
the count; the constants stand.
[[research/g2_divergence/growth_ceiling_l984/cone_clause|The page on the cone clause has the statement with its constants, the argument, derived again there, and the two repairs]].
The text says that the same holds for the other two statements.
That reader did not judge them, and they are not restated here.

## Two tools that give nothing

Each of the two is a theorem in print with a hypothesis that can be
counted. Each count comes out short. The statements of the two
theorems are given as the working text quotes them, from memory.
They were not read in print for this page, and the library has no
card for either.
[[research/g2_divergence/growth_ceiling_l984/outside_counts|Another page has two more theorems from outside, a count of the solutions of an equation in powers of 2 and 3 and the inverse theorems for the concentration of signed sums, each with what it gives for a window]].

### The larger sieve

**The tool.** The larger sieve of Gallagher (Acta Arithmetica 18
(1971), 77-81), as quoted: let A be a set of integers in an interval
of length X and Q a finite set of prime powers. If for each q in Q
the set A lies in at most `nu(q)` residue classes modulo q, then

    |A| <= (sum of Lambda(q) - ln X) / (sum of Lambda(q)/nu(q) - ln X),

with both sums over Q, provided the denominator is positive.
`Lambda` is von Mangoldt's function.

**What it would need.** Take A to be the set of the `1 <= n <= X`
with `E_N(n) <= e`, with `X = 2^(delta N)`. The theorem says
something only if the sum of `Lambda(q)/nu(q)` exceeds
`ln X = delta N ln 2`.

**What is available.** The class of n modulo `2^j` is the first j
letters of its word, by L118 (A). So `nu(2^j)` is at most the number
`V_j` of the words of j letters with at most e letters E. The text
uses no odd modulus: no bound for `nu(q)` below q is at hand for an
odd q. For `e >= 2`, `V_j >= 1 + j + j (j - 1)/2`, and the sum of
`ln 2/V_j` over all `j >= 1` is below 0.9522. For `e = 1`,
`V_j = j + 1` and the sum over `j <= N` is below `ln 2 ln(N + 1)`.
For `2^j > X` the other bound for `nu(2^j)` is `|A|`, the number to
be bounded. So the powers of 2 give the denominator less than 0.9522
where `delta N ln 2` is needed: the count is short by a factor of
the order of N. The same holds for the set of the starts with at
most a given number `rho >= 1` of gaps, where again
`V_j >= 1 + j + j (j - 1)/2`.

**Standing.** *Report.* From a working text. A second reader
confirmed the count by a program of its own. The sum was recomputed
for this page: it is `0.95214...` The count shows that this
hypothesis is not met by the bounds named. It is not a proof that no
sieve gives the floor.

### A rationality criterion for a scaled series

**The tool.** The criterion of Borel and Dwork, as quoted: a power
series whose coefficients are integers outside a finite set of
primes, and which is meromorphic in a disc of radius `R_v` at the
real place and at each of those primes, with the product of the
`R_v` above 1, is a rational function.
[[research/g2_divergence/gf/pinning_package_l180/doors/mt1_below_radius_one_criterion/_index|A page on a rationality criterion below the radius 1 names the same criterion for the series of the values of an orbit]].

**The series.** Put `w_i = 3^(E_i) y_i` and
`W(z) = sum over i >= 0 of w_i z^i`. By clause (a) of L13563,
`2 w_(i+1) - 3 w_i` is `3^k` when the step i is the k-th even step,
and 0 at an odd step. So

    (2 - 3z) W(z) = 2 w_0 + z D(z),        D(z) = sum over k >= 1 of 3^k z^(t_k),

with `t_k` the position of the k-th even step.

**The count.** Let u and l be the upper and the lower limit of
`k/t_k`, the upper and the lower density of the even steps. D
converges in the complex disc of radius `3^(-u)`, in the 3-adic disc
of radius `3^l`, and in the 2-adic unit disc. The product of the
three radii is `3^(l - u) <= 1`, and it is 1 when the even steps
have a density. The criterion asks for more than 1.

**Why the start does not enter.** The three radii are read from the
parity word. For the start of the orbit, `2 w_0 + z D(z)` vanishes
at `z = 2/3` in `Z_2`, because `y_0 + S(w)` lies in `2^N Z_(2)` for
every prefix w of N letters; so W has no pole there. With another
`w_0` and the same D, the identity defines a series with that pole
and with coefficients in `Z[1/2]`. The criterion allows poles, so
the start changes no radius.

**If the hypothesis held.** If W were rational, D would be rational.
By the theorem of Skolem, Mahler and Lech the positions of its
nonzero coefficients would be periodic from some point on, so the
parity word would be, and so would the orbit.
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172 (tier 0) has that conclusion for the series of the values themselves]].
So the conclusion would be the one that L527 and L528 ask for; it is
the hypothesis that the count does not reach.

**Standing.** *Report.* From a working text. A second reader
confirmed the identity and the three radii by a proof of its own.
The identity was recomputed for this page on four starts, and the
argument for the radii was checked line by line when the page was
written. The count is for the discs in which D converges. Nothing
here shows that D has no continuation beyond them on a given orbit.

## What this page does not give

- **No bound on any orbit.** Every claim named here as open stays
  open: (LF) at every constant, (PB), L526, L527, L528, L529 and
  (GF).
- **No implication from (LF) with a constant below `c_0` to L527 or
  L528.** The section on the constant `c_0` is about that constant
  only.
- **No review.** The arguments were checked by the author of this
  page where a section says so, and by a second reader where a
  section says so. No record of a review is filed.
