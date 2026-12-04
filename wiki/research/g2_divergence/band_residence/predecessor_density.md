---
name: research/g2_divergence/band_residence/predecessor_density
title: A closed route by local lower bounds on predecessor density
desc: |
  A report that the route to the quadratic statement through the disjoint
  sets of predecessors of the doubles of orbit values is closed. A lower
  bound c y^(-1/2) for the density of predecessors of 2y that reads a
  finite parity window around y, or knows y to be strictly pd, is false.
  The page states an untested bound on a whole segment that would reopen
  the route. No second reader has read the argument.
tags: []
sources: []
created: 2026-12-04T02:40:55Z
updated: 2026-12-04T02:40:55Z
---

# A closed route by local lower bounds on predecessor density

[[research/g2_divergence/band_residence/_index|..]]

***

**This page holds one report: a route to the quadratic statement by
lower bounds on densities of predecessors is closed.**
[[research/g2_divergence/band_residence/_index|The index of this folder has the notation, what the corpus proves, and what a report is here]].

## Closed route: local lower bounds on predecessor density

This section uses the shortcut map T and Lemmas 2 and 3 of
[[theory/g1_tower/L13495_h1_residence_exponent/_proof|L13495's proof page, the run law and the count of pd times on an interval]].

**The route.** A value of an orbit that is entered from an odd value
has a second predecessor, its double, which is not on the orbit. The
integers whose orbits pass through these doubles form disjoint sets,
one for each such value. If each set had lower density of order
`y^(-1/2)` at a value y, a long stay below a ceiling would use up more
than all the positive integers. For a positive integer a put

    P(a) = {n >= 1 : T^j(n) = a for some j >= 0},
    pi_a(Z) = #{n in P(a) : n <= Z},
    dens(a) = liminf_{Z -> infinity} pi_a(Z)/Z.

`P(a)` is the set of **predecessors** of a, with no bound on the time
j, and `dens(a)` is its lower density. The route needs the following
**local bound**, for one integer `D >= 1` and constants `c > 0` and
`Y_0`:

    (LB)   y >= Y_0 and 6^D divides y + 1  imply  dens(2y) >= c y^(-1/2).

The condition `6^D | y + 1` is local: it says that y is preceded by D
odd steps and followed by D odd steps, since `T(x) + 1 = 3(x + 1)/2`
for odd x.

**Statement.**

- (a) On a divergent orbit the sets `P(2 x_t)`, over the times
  `t >= 1` with `x_(t-1)` odd, are pairwise disjoint. So the sum of
  `dens(2 x_t)` over these times is at most 1.
- (b) If (LB) holds for some D, c and `Y_0`, then the quadratic
  statement holds.
- (c) (LB) is false for every D. For every `D >= 1` and `A >= 1` there
  are arbitrarily large y with `6^D | y + 1` such that
  `dens(y) <= C (ln y)/y` and `pi_y(A y) <= C' ln y`, with C depending
  on D, and `C'` on D and A. Since `P(2y)` lies in `P(y)`, the same
  bounds hold for `2y`.
- (d) The depth D may grow. For every fixed `0 < eta < 1` and
  `A >= 1` there are arbitrarily large y with `6^D | y + 1` for some
  `D >= floor((1 - eta) log_9 ln y)`, with `dens(y) <= y^(-1 + o(1))`
  and `pi_y(A y) <= y^(o(1))`.
- (e) Asking that y be present-dominated does not repair (LB). Call y
  **strictly pd** when `3 v2(y + 1) > 3 v2(T^h(y) + 1) - 2h` for every
  `h >= 1`. There are arbitrarily large strictly pd integers y, with
  `6^D | y + 1` for a D that tends to infinity with y, such that
  `dens(y) <= y^(-2/3 + o(1))` and `pi_y(A y) <= y^(1/3 + o(1))`.
- (f) Every y in (c), (d) and (e) has an orbit that reaches 1.
- (g) The same holds for any fixed finite parity window in place of
  the 2D odd steps: for each window there are arbitrarily large
  integers, at a fixed position of the window, with the bounds of (c),
  the constants depending on the window.

*Report, not derived here.* No second reader has read this argument;
only its author's text stands behind it. It uses one claim of the
corpus,
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715 (tier 2), which gives a positive proportion of the integers below X that reach 1 within (523/50) ln n steps of the ordinary map]].
The source also derives the failure of (LB) at a fixed D from a
published count of leaves of a tree of predecessors in place of L715;
that derivation is not restated here.

### Predecessor density: the arguments

**(a).** Let the orbit be divergent, so its values are distinct, and
let `x_(t-1)` be odd. The orbit does not contain `2 x_t`: if
`x_s = 2 x_t` then `x_(s+1) = x_t`, so `s + 1 = t` and
`x_(t-1) = 2 x_t` is even. Let n be in `P(2 x_t)`. The orbit of n
reaches `2 x_t` and then `x_t`. If it met the orbit `(x_s)` before it
reached `2 x_t`, then `2 x_t` would be a value of `(x_s)`. So the
first value of `(x_s)` on the orbit of n is `x_t`. Hence n lies in
`P(2 x_t)` for one t only. For a finite set of such times and every Z,
the counts `pi_(2 x_t)(Z)` add up to at most Z. Divide by Z, take the
lower limit, and then let the finite set grow.

**(b).** Let the orbit be divergent with H1, and suppose that there
are `kappa > 0` and reals `X -> infinity` with intervals of
`N >= kappa sqrt(X)` consecutive values at most X. By Lemma 3 (iii)
such an interval holds at least `2N/5 - O(log X)` pd times. By H1
every pd time t from some time on has `d_t > 2D`. By Lemma 2 the
value `x_(t+D)` then has `6^D | x_(t+D) + 1`, and `x_(t+D-1)` is odd.
Moving D places forward, and dropping the times that leave the
interval, gives at least `2N/5 - O(log X) - O(1)` times s of the
interval with `x_(s-1)` odd, `6^D | x_s + 1` and `x_s <= X`. Drop also
the times before any fixed time. By (LB) the remaining times have
`dens(2 x_s) >= c X^(-1/2)`, so their sum is at least `c kappa/3` for
large X. So every tail of the series of (a) is at least `c kappa/3`.
A convergent series has tails that tend to 0. So no such kappa exists.

**A count at a common clock.** Let F be a finite set of integers in
`[3, Y]`, each of which reaches 1 in at most H steps of T. An orbit
that contains a member of F reaches 1, and the members of F on it lie
among its last H values before its first visit to 1, because the cycle
`{1, 2}` holds no member of F. So an orbit contains at most `H + 1`
members of F, and for every `Z >= 1`

    (CC)   sum over y in F of pi_y(Z) <= Z (H + 1),
           sum over y in F of dens(y) <= H + 1.

The second line is a finite sum of lower limits.

**(c).** L715 gives `c_0 > 0` such that, for every large U, at least
`c_0 U` integers below U reach 1 in at most `(523/50) ln U` steps of
the ordinary map, hence of T. Fix an integer v with `2^(-v) < c_0/2`
and drop the integers divisible by `2^v`. Removing the factors 2 of
the others maps at most v of them to one odd integer. So at least a
fixed share of U odd integers `u <= U` reach 1 in `O(ln U)` steps.

Put `K = 3^(2D)`. For each such u choose k with `0 <= k < K` and

    4^k (3u + 1) = -2  modulo 3^(2D+1),

and put

    w = (4^k (3u + 1) - 1)/3,    y = 2^D (w + 1)/3^D - 1.

Such a k exists, because 4 generates the group of the units modulo
`3^(2D+1)` that are 1 modulo 3: by induction on i, the exact power of
3 that divides `4^(3^i) - 1` is `3^(i+1)`. Then:

- w is a positive odd integer, and `3^(2D)` divides `w + 1` because
  the congruence says that `3^(2D+1)` divides `3w + 3`;
- y is a positive integer and `6^D` divides `y + 1`;
- D odd steps from y lead to w, because each multiplies `y + 1` by
  `3/2`;
- `T(w) = 4^k T(u)`, so the orbit of y joins the orbit of u after
  `1 + 2k` further steps.

For each k the map from u to y is one to one, so at most K values of u
give one y. Take `U = floor(Y/4^(K+1))`. Then `y < 4^K (U + 1) <= Y`
for large Y. The set F of these y has at least a fixed share of `U/K`
members, and each reaches 1 in at most `H = O(ln U + D + K)` steps.
For fixed D, F has at least a fixed share of Y members and
`H = O(ln Y)`. Apply (CC) with `Z = A Y`, and its second line. Fewer
than `|F|/4` members of F are below `|F|/4`. At most `|F|/8` members
have `pi_y(A Y)` above 8 times the mean bound `A Y (H + 1)/|F|`, and
at most `|F|/8` have `dens(y)` above 8 times `(H + 1)/|F|`. So some y
of order Y is left, with the bounds of (c). It reaches 1, as (f) says.

**(d).** Take `D = floor((1 - eta) log_9 ln Y)` in the same
construction. Then `K <= (ln Y)^(1 - eta)`, so `U = Y^(1 - o(1))`,
`|F| = Y^(1 - o(1))` and `H = O(ln Y)`. The y that is left has
`y = Y^(1 - o(1))`.

**(e).** *Why a pd form of (LB) would still suffice.* Fix D and a
large h. A late pd time of a divergent orbit with H1 has at least h
odd steps ahead. Those with fewer than D odd steps behind them lie
among the first D places of an odd run of length at least h. An
interval of N values meets at most `N/h + 2` such runs, so these times
number at most `D (N/h + 2)`. Letting h grow loses `o(N)` times in
(b).

*The construction.* Take `U = 2^B`, `b = floor(9B/10)` and
`r = floor(B/20)`. Each parity word of length B belongs to one integer
of `[0, 2^B)`. So all but `o(U)` integers `u < U` have at most `9b/16`
odd values among their first b values, by the binomial tail, and no
run of r odd values that starts before time b, because there are at
most `b 2^(-r) U` exceptions and `b + r <= B`. For such a u, with s
odd values among the first b,

    T^b(u) <= 3^s (2^(B-b) + 1),

because the additive term of Lemma 1 (b), divided by `3^s`, is at most
`2^b`. With `alpha < 8/5` this gives
`log2(T^b(u) + 1) <= B - b/10 + O(1)`. Before time b the depths are
below r. From time b on, by Lemma 3 (i), the score measured at `T(u)`
is at most `3 log2(T^b(u) + 1) - 2(b - 1) <= 0.93 B + O(1)`. So
`D3(T(u)) <= B` for large B.

At least a fixed share of U such u are odd, are at least `c_1 U` for a
small fixed `c_1 > 0`, and reach 1 in `O(B)` steps, as in (c). Take
`D = floor((1 - eta) log_9 B)` and choose k in the range
`ceil(B/4) <= k < ceil(B/4) + 9^D` with the congruence of (c). Define
w and y as there. Now `w = 1` modulo 4, so the odd run from y has
exactly `D + 1` values and ends at w. Then come `2k` even values, down
to `T(u)`. The scores measured at y fall strictly along the odd run.
They are negative on the even values. After them they are at most
`B - 2(D + 1 + 2k) < 0`. So y is strictly pd. The D odd values before
y are strictly pd for the same reason.

Each y has `log2 y = (3/2 + o(1)) B`. There are `2^(B - o(B))`
distinct y, and each reaches 1 in `O(B)` steps. Apply (CC) as in (c).
Some y is left with `dens(y) <= 2^(-B + o(B)) = y^(-2/3 + o(1))` and
`pi_y(A y) <= y^(1/3 + o(1))`.

**(g).** The source gives this in outline. For a window of length l
with s ones that ends at an integer w, Lemma 1 (b) gives
`2^l w = 3^s z + C` for its first value z. Prescribe
`2^l w = C` modulo `3^s`. Then the steps of the window, taken
backward from w, are integers, and they are positive when w is large.
The relation `3w + 1 = 4^k (3u + 1)` gives w any class modulo `3^s`
with some `0 <= k < 3^s`, as in (c). A fixed position of the window is
an increasing affine function of w. The number of u that give one
value, and the added time to 1, are bounded in terms of the window.
So (CC) gives the bounds of (c) with constants that depend on the
window.

### Why the route is closed, and what is left

A lower bound for `dens(2y)` that reads only a finite parity window
around y, or that also knows y to be strictly pd, is false at the
scale `y^(-1/2)` that (b) needs. The route would need a lower bound of
that size, and (c) to (g) show that none follows from such local
data. The known lower bound for one target does not help either:
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Krasikov and Lagarias's Theorem 6.1 gives at least x^0.84 predecessors below x for every target not divisible by 3, beyond a threshold that depends on the target]],
which is consistent with (c).

**A necessary condition that stays.** By (a), on a divergent orbit
with H1 and intervals of `N >= kappa sqrt(X)` values at most X, for
every fixed `lambda > 0` only `o(N)` of the times s with `x_(s-1)` odd
can have `sqrt(x_s) dens(2 x_s) >= lambda`. To see this, drop the
first `floor(sqrt N)` times of the orbit; the other such times number
at most `sqrt(X)/lambda` times a tail of the series of (a). So small
densities must occur at a positive share of the values in arbitrarily
long odd runs.

**What would reopen it.** The counterexamples treat one value at a
time. They do not use that the values lie on one long path. The source
states a bound of that kind and neither proves nor refutes it. Let
`X = 2^B`. Take N consecutive values `x_0, ..., x_(N-1)` of an orbit
of T, pairwise distinct and at most X, with `X^(1/3) <= N <= sqrt(X)`.
Mark a time t when `x_(t-8), ..., x_(t+7)` exist and are odd. Suppose
that at least `N/3` times are marked, and let E be the set of the
`2 x_t` over the marked t. The bound is: there are absolute `c > 0`
and `B_0` such that, for `B >= B_0`,

    Phi_X(E) >= c N/sqrt(X),

where `Phi_X(E)` is the share, by the weights `1/n`, of the integers n
in `(X^2, X^4]` whose orbit enters E within `64 B` steps. The source
says that the range of n, the 16 odd values and the time `64 B` are
choices for a finite test. Segments with N of order `X^(1/3)` may be
used to refute it, and a family of segments with
`Phi_X(E) sqrt(X)/N -> 0` would do so.

The source shows that this bound would give the quadratic statement.
For a divergent orbit let `U_j` be the union of the `P(2 x_t)` over
the times `t >= j` with `x_(t-1)` odd. Fix b. Each integer up to b
lies in at most one of the sets, by (a), and the values of the orbit
exceed b from some time on. So for large j the orbit of every member
of `U_j` stays above b. By
[[../library/tao_2019_almost_all_orbits/theorem_1_3|Tao's Theorem 1.3 on almost bounded orbit minima]],
in the equivalent form of Remark 1.4 of that paper, which the library
card does not extract, the set of the integers whose orbit stays above
b has upper logarithmic density that tends to 0 as b grows. So the
upper logarithmic density of `U_j` tends to 0, and `Phi_X(E)` tends to
0 along segments of the orbit that start later and later. If
`R_n(X)/sqrt(X)` did not tend to 0, the orbit would have such segments
with N of order `sqrt(X)`, and H1 with Lemma 3 (iii) would mark at
least `N/3` of their times. The bound would then keep `Phi_X(E)` away
from 0.
