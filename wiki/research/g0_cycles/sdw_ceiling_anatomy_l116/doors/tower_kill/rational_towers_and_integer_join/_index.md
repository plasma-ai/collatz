---
name: research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/rational_towers_and_integer_join
title: Rational towers, the integer join and a gap principle for the tower kill
desc: |
  Four reports beside the tower-kill door, none derived here. Rational
  cycles with spread 2^(c sqrt m) pass the divisibility tests at any
  prescribed finite set of primes, at every rotation; a second reader
  judged that this stands. In one range the kill reduces to one
  candidate integer at a halfway cut, with an exact criterion and two
  finite failures. A divisibility between two circuits of one orbit
  extends a display of L1450. A table of the reach of a ceiling
  against a floor.
tags: []
sources: []
created: 2026-12-04T02:00:44Z
updated: 2026-12-04T02:00:44Z
---

# Rational towers, the integer join and a gap principle for the tower kill

[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/_index|..]]

***

**This page reports four results of working texts that bear on the
tower kill for cycles, and derives none of them: rational towers that
pass the divisibility tests at any prescribed finite set of primes, a
reduction of the kill in one range to one candidate integer, a
divisibility between two circuits of one orbit, and a table of how
far a ceiling against a floor can reach.** Each section gives the
statement, the argument of its text in this page's notation, and its
standing. Nothing here excludes a cycle, and nothing here has a tier.

The door asks for a bound `R <= m^c` on the ratio R of the largest to
the least run start of a nontrivial positive cycle with m circuits.
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118 (tier 0) shows that the run conditions and the gap coordinates, without closure, cannot give one]],
so a kill must use that the orbit closes. In brief:

- **Rational towers.** A test of the closure at a finite set of
  primes prescribed in advance, even at every rotation, is not
  enough, and neither is the count of fast first crossings: rational
  cycles with `log2 R` of order `sqrt m` pass both. A second reader
  judged that this stands.
- **The integer join.** For a tall cycle, the outer part of its word
  leaves one candidate integer for the least element. There is an
  exact criterion for the candidate to exist, there are classes of
  words in which it is excluded, and there are two small examples in
  which it exists and no cycle passes through it.
- **A gap principle.** Two circuits of one integer orbit satisfy a
  divisibility by a power of 2 that limits how fast the bit height
  grows. It extends a display in the proof of L1450. In a model, a
  search lowers the growth factor per circuit from `log2 3` to the
  printed value 1.3767, and no further on the constraints tried.
- **Reach.** A ceiling on the odd steps, compared with a printed
  floor, excludes no number of circuits from about
  `2.65... * 10^10` on.

**The texts.** The towers, the separation of completions and the
statement (S) below come from a first working text. The criterion,
the classes of excluded words and a proposed bound come from a second
text, which continues the first. The failure of that bound for
rationals, the exact form, the climbs and the lemma on two circuits
come from a third text, which answers the second. A fourth text is
the reading of the towers by a second reader, which also covers the
two failures of the proposed bound. The gap principle and the table
of reach come from other texts, named in their sections. None of
them is in the repository.

## Notation

The map is the shortcut map T, and K, n, m, R and `delta = log2 3` are
as on
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|the card of L116 (tier 0), which locates the factor `delta^m` of the published ceiling in towers of run starts]].
A **circuit** `(d, g)` is d odd steps followed by g even steps. A
**word** J is a sequence of circuits, with `m_J` circuits, `k_J` odd
steps and `t_J` steps in all. It acts on values by

    F_J(x) = (3^(k_J) x + rho_J) / 2^(t_J),        P_J = 3^(k_J) / 2^(t_J),

and `P_J` is its **multiplier**. A cycle word has `2^n > 3^K`, and
then

    D = 2^n - 3^K,        eta = n - K delta > 0,        2^eta - 1 = D / 3^K.

The number D is the `D(w)` of the door, and the margin `Lambda` of
L116 is `eta ln 2`. The fixed point `rho/D` of a cycle word is its
**root**. The roots of its rotations form its **rational cycle**; they
have one denominator q in lowest terms, prime to 6, and an integer
cycle is the case `q = 1`, that is `D | rho`. The **bit height** of x
is `h(x) = log2(x + 1)`.

Root a cycle word at its least run start z. Let `P_i` be the
multiplier of the part of the word before run start i, and call
`H = max_i log2 P_i` the **height** of the word. On an integer cycle

    H <= log2 R <= H + eta,        eta <= (1 + ln m) / ln 2,

so the door's `R <= m^c` says the same, up to the constant, as
`H <= c' log2(2m)`.
[[research/g0_cycles/cycle_completion_separation/_index|The page on the separation of completions has these definitions in full, the formula for the root, and the arguments for the two inequalities]].

## The candidate integer at the halfway cut

Write a cycle word, rooted at its least run start, as `U V W`. Here V
is the **halfway stretch**: the longest stretch of consecutive
circuits that contains the run start of largest `P_i` and whose run
starts all have `log2 P_i >= H/2`. Let `s, k, t` be the numbers of
circuits, of odd steps and of steps of V, and put

    L = (1 / (3 (2^eta - 1))) * (sum of 1/P_j over the odd steps j of U and of W),
    w = s 2^(-H/2) / (2^eta - 1),        M = 2^(t_U + 1) 3^(k_W),

where `P_j` is the multiplier of the part of the word before odd
step j. The number L depends on U, W, k and t only, and

    (2^eta - 1) L = rho_U / 3^(k_U) + 2^eta rho_W / 2^(t_W).

[[research/g0_cycles/cycle_completion_separation/_index|A report on its own page states the separation of completions]]:
the root of every cycle word with the same U, W, k and t, with at most
s circuits in the middle and with middle run starts at or above
`2^(H/2)`, lies in `(L, L + w)` and in one class a modulo M that U and
W fix. So when `w <= M` the only integer that can be such a root is
`x_*`, the least member of the class above L, and only if
`x_* < L + w`. That page has the full statement, its argument, and an
example with `K = 17` and `n = 27` in which `x_* = 31` lies in the
interval and is the root of no cycle.

**Separation** is the statement `x_* - L >= w`: no integer of the
class lies in the interval. When it holds, no word with these data is
the word of an integer cycle.

## Rational towers that pass divisibility tests at prescribed primes

**Statement.** It is given as a second reader of the first text wrote
it out. Where that form differs from the first text, it governs; the
differences are listed after it.

Let S be a finite nonempty set of primes `p >= 5`, and let `d >= 1`
be an integer. There are positive integers l and j, fixed by S and d,
and infinitely many numbers m of circuits, with the following
properties. For each such m there are at least `2^(c m)` cycle words
made of the blocks `A^l` and `B^j`, where `A = (2, 1)` and
`B = (1, 1)`. Each word has no proper period, and its rational cycle,
with least element z, has

    c_1 m <= z <= c_2 m,        c_3 sqrt(m) <= log2 R <= c_4 sqrt(m),        1/16 <= eta <= 1/5.

The constants c and `c_1, ..., c_4` are positive, depend on S and d
only, and are the same for all the words at one m.

*Primes.* For each p in S, the number `d_p = v_p(D)` is at least d,
and `p^(d_p)` divides `rho_i` for every `0 <= i < n`. Here `rho_i/D`
is the value of the rational cycle after i steps of the word, before
reduction. So the whole power of p in D divides the numerator at
every rotation, the cuts at even values included.

*A common outer part.* The words at one m have the same climb and
the same return, in the same order, from a designated root, which
need not be the least element. They differ in the order of a middle
part, the crest. All but at most one of them have `q > 3^(m/4)`.

*First crossings.* Take consecutive run starts `z_0, ..., z_N` of one
of these cycles, from any rotation and of any length, with
`h_i = log2(z_i + 1)` and `h_0 >= 1`. For `e >= 0` let `t_e` be the
least i with `h_i >= 16^e h_0`, when there is one. Then for every
integer `r >= 1`,

    #{ e >= 0 : t_(e+1) exists and t_(e+1) - t_e <= r } <= max(0, 1 + floor(log_16(c_0 (r + 1) / (15 h_0)))),

with `c_0 = 2 log2(3/2)`. This is the count of
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500 (tier 0), which bounds it by `e^(95 r/2)` on the orbits of positive integers]],
with the same convention: a level is crossed when it is first reached
on the segment.

**Differences from the first text.** The first text has a closed
interval for the margin inside
`(0, 1/4)` that it does not name; the form above fixes the interval
from `1/16` to `1/5`. The first text has `q > e^(c m)` with an
unnamed constant; the form above has `3^(m/4)`. The first text counts
`O(log(2 + r))` crossings; the form above is an explicit bound, for
first crossings on a segment, for every `r >= 1`. The first text says
"every rotation"; the form above includes the cuts at even values.
The numbers m are a subsequence, not all large integers.

**What it shows.** An integer cycle has `D | rho`, and by L13500 few
of its crossings are fast. The words above have a spread larger than
every power of m. They pass the test of `D | rho` at any finite set
of primes prescribed in advance, at every rotation, and their fast
first crossings are far fewer than L13500 allows. Their margin is
inside the window `(0, 1/4)` that
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1) gives for the cycles in the positive integers, on the published verification below `2^68`]].
So neither a test of the closure at prescribed primes nor that count
can give `R <= m^c`.

**What it does not show.** These limits are the second reader's.

- **Not every divisibility test.** The first word of the table below
  has `v_101(D) = 1` and `rho = 90 (mod 101)`: the prime 101, outside
  S, divides D and not the numerator. A test at primes chosen after
  the word is not covered.
- **Not every count of crossings.** A bound J on the number of levels
  `16^e h_0` reached from the least element would give
  `h_max < 16^(J+1) h_min`, and the towers violate it for large m.
  The bound above is for first crossings on a segment; following
  the same cycle again crosses the same level on every lap.
- **No integer tower.** The construction gives no cycle in the
  positive integers with a large spread. It does not show that the
  integer join of the next section is the only way to exclude one.
  L526 is open.

**Construction.** Use the circuits `A = (2, 1)` and `B = (1, 1)`:

    A(x) = (9/8)(x + 5) - 5,        B(x) = (3/4)(x - 1) + 1.

Let l be the least common multiple, over p in S, of the orders of
`9/8` modulo `p^d`. Put `d_p = v_p(9^l - 8^l)`, which is at least d.
Let j be the least common multiple, over p in S, of the orders of
`3/4` modulo `p^(d_p + 1)`. By the two forms above, the **blocks**
`A^l` and `B^j` are the identity map modulo `p^(d_p)`. Put
`alpha = l log2(9/8)` and `gamma = j log2(4/3)`. The ratio
`alpha/gamma` is irrational, since a rational value would give an
equality between a power of 2 and a power of 3.

Take `N_A` blocks `A^l` and `N_B = ceil(N_A alpha/gamma)` blocks
`B^j`, where `N_A` is 1 modulo the product of the primes of S, and

    1/16 <= N_B gamma - N_A alpha <= 1/5.

This interval lies inside `(0, gamma)`, so there are arbitrarily
large such `N_A`: the multiples of an irrational number along an
arithmetic progression are dense modulo 1. In any order of the
blocks,

    m = l N_A + j N_B,     K = 2 l N_A + j N_B,     n = 3 l N_A + 2 j N_B,     eta = N_B gamma - N_A alpha.

*The primes.* The number `(9/8)^l - 1` is `p^(d_p)` times a unit
modulo p, and `(3/4)^(j N_B)` is 1 modulo `p^(d_p + 1)`. So
`3^K/2^n - 1` is `N_A p^(d_p)` times a unit, modulo `p^(d_p + 1)`,
and p does not divide `N_A`. Hence `v_p(D) = d_p` exactly. The map of
the whole word is a product of maps that are the identity modulo
`p^(d_p)`, in every order of the blocks, so `p^(d_p)` divides its
constant term `rho`. At a cut inside a block, at an odd or an even
value, the map of the word is conjugate to this one by a part of the
word, whose multiplier is a unit modulo p, so the same holds there.

Both conditions on the counts are needed, by two words that the
second reader computed. In `A^20 B^16`, with `p = 5`, `l = j = 4` and
`N_A = 5`, which p divides, `v_5(D) = 3` and `v_5(rho) = 2`. In
`A^3 B^12`, with `p = 7`, `l = 3` and `j = 2`, where `(3/4)^2` is 1
modulo 7 and not modulo 49, `v_7(D) = 2` and `v_7(rho) = 1`. These
four valuations were recomputed for this page.

*The order of the blocks.* Put `n_0 = floor(sqrt(N_A))`, and let
`e_A` and `e_B` be the least positive integers with
`sigma = e_A alpha - gamma > 0` and `tau = e_B gamma - alpha > 0`.
Call `log2 P_i` the **level** at run start i.

- **Climb.** There are `n_0` groups, each of `e_A` blocks `A^l` and
  one block `B^j`. Together they raise the level by `n_0 sigma`.
- **Crest.** There are `N_1 = floor(N_A/4)` blocks `A^l` and
  `N_2 = floor(N_1 alpha/gamma)` blocks `B^j`, which change the level
  by `b_1 = N_1 alpha - N_2 gamma`, a number in `[0, gamma)`. Order
  them so that the first i blocks hold `floor(i N_1/(N_1 + N_2))`
  blocks `A^l`, for every i. The level then differs from a straight
  line by less than `alpha + gamma`. Exchanging the two blocks of
  some disjoint pairs of neighbouring blocks of different kinds
  changes each prefix count by at most one, so it moves the level by
  at most `alpha + gamma` more. These orders are the family.
- **Return.** There are `g_0 = floor((n_0 sigma + b_1)/tau)` groups
  of one block `A^l` and `e_B` blocks `B^j`, which bring the level
  into `[0, tau)`.
- **Bottom.** The blocks that are left, `N_A - e_A n_0 - N_1 - g_0`
  of the first kind and `N_B - n_0 - N_2 - e_B g_0` of the second,
  come in the order given by the rule of the crest. Their numbers are
  three quarters of `N_A` and of `N_B`, up to a multiple of
  `sqrt(N_A)`, so they are positive for large `N_A`. The level ends
  at `-eta`. The bottom holds three quarters of the m circuits, up to
  a multiple of `sqrt m`, so more than half of them.

*The number of orders.* Put `t_0 = alpha/gamma`,
`L_1 = l + j (1 + t_0)`, `beta_0 = min(1, t_0)/(2 (1 + t_0))` and
`J = 1 + ceil(1/beta_0)`. For large `N_A` each kind of block has a
share at least `beta_0` of the crest, so by the floor rule blocks of
one kind come in runs of length at most J. At least half of the
places where two neighbours differ can be chosen disjoint, which
gives at least `(N_1 + N_2)/(4J)` pairs. This is at least
`m/(20 J L_1)`, because `N_1 + N_2 >= N_A/5` and `m <= L_1 N_A`.
Different sets of pairs give different words from the designated
root, so there are at least `2^(m/(20 J L_1))` of them. Up to
rotation there are at least that number divided by m.

*Sizes.* Put `C_0 = 4 (1 + e_A alpha + e_B gamma + alpha + gamma)`.
The ends of the groups, the two bounds of the crest and the bounded
length of the blocks put `log2 P_i`, at every odd step i, between
`-C_0` and `n_0 sigma + C_0`: within `C_0` of `n_0 sigma` on the
crest, and within `C_0` of 0 on the bottom. The bottom has at least
`m/2` odd steps, and the word at most `2m`. Put `D_1 = 2^(1/16) - 1`
and `D_2 = 2^(1/5) - 1`, so that `2^eta - 1` lies between them. The
value at odd step i is `x_i = P_i (x_0 + (1/3) sum_(j < i) 1/P_j)`,
with `x_0` the designated root, and the bracket lies between `x_0`
and `2^eta x_0`. So `2^(-C_0) x_0 <= z <= x_0`, and the formula for
the root gives

    (2^(-2 C_0) / (6 D_2)) m <= z <= (2^(C_0 + 1) / (3 D_1)) m,        n_0 sigma <= log2 R <= n_0 sigma + 2 C_0 + 1/5.

The entrance of the crest has `P_i = 2^(n_0 sigma)` exactly, which
gives the lower bound for R. The least element is a run start,
because the odd steps of a circuit increase the value. Since
`N_A` lies between `m/L_1` and `m/l`, the number `n_0 sigma` is at
least `(sigma/(2 sqrt(L_1))) sqrt(m)` for large m and at most
`(sigma/sqrt(l)) sqrt(m)`.

*No proper period.* Suppose the circuits of the word repeat with a
period of `m/e` circuits, `e >= 2`. A full period fits inside the
bottom, so every circuit has a copy there, and a shift by one period
changes the level by `-eta/e`. Every run start would then have level
within `C_0 + eta` of 0, against the entrance of the crest for large
`N_A`. A period of the steps keeps the places where an even value is
followed by an odd one, so it is a period of the circuits. So the
least period is n, also when the counts have a common factor.

*Denominators.* Take the whole crest for the middle part V, with
`s = l N_1 + j N_2` circuits. Its run starts have level at least
`B = n_0 sigma - C_0`. By the separation of completions, two orders
of the family have roots in one interval of length
`w = s 2^(-B)/(2^eta - 1)` and in one class modulo
`M = 2^(t_U + 1) 3^(k_W)`, and their roots differ, so
`q_1 q_2 > M/w`. For large m, `w < 1`, and `k_W > m/2` from the
bottom alone. So `q_1 q_2 > 3^(m/2)`, and two denominators at most
`3^(m/4)` are impossible. The argument does not say whether one order
with an integer root exists.

*First crossings.* An odd step multiplies `x + 1` by `3/2` and an
even step lowers it, so a circuit with at most two odd steps adds at
most `c_0` to the bit height. Put `Z = 16^e h_0`. The bit height at
`t_e` is at most `Z + c_0`, also when `e = 0`. If the level `16 Z`
is first reached at most r circuits later, then
`15 Z <= c_0 (r + 1)`. So the e that are counted have
`16^e <= c_0 (r + 1)/(15 h_0)`, which is the bound. Only the depths
at most 2 are used.

**Exact replays.** The figures of this paragraph are the second
reader's computations. In its three words the groups of the climb
and of the return begin with their blocks `A^l`, and the crest and
the bottom follow the floor rule.

| S, d | `(l, j, N_A, N_B, e_A, e_B)` | `(m, K, n)` | `gcd(rho, D)` | Bits of q | `floor(z)` | `floor(log2 R)` |
| --- | --- | --- | --- | --- | --- | --- |
| `{5}`, 1 | `(4, 4, 476, 195, 3, 1)` | `(2684, 4588, 7272)` | 5 | 7267 | 2683 | 12 |
| `{5, 7}`, 1 | `(12, 28, 946, 166, 6, 2)` | `(16000, 27352, 43352)` | 1015 | 43339 | 2552 | 43 |
| `{5}`, 2 | `(20, 20, 1336, 547, 7, 3)` | `(37660, 64380, 102040)` | 275 | 102029 | 3143 | 578 |

In the first word the crest has 119 and 48 blocks, the return has 9
groups and the bottom has 285 and 117 blocks. Exchanging its first
pair on the crest also gives a denominator of 7,267 bits. All 256
sets of its first eight disjoint pairs gave different roots, closed
rational cycles, and denominators of 7,261 to 7,267 bits. The reader
tested the whole power of each prime of S at every step of each of
the three words, with `v_p(D)` equal to 1 in the first word, to 1
and 1 in the second, and to 2 in the third. It replayed the parities,
the two congruences, the bound on the product of two denominators,
the least period and the bounds on the sizes. From the designated
root of the third word, the first crossing of a factor 16 took 3,482
circuits. The first text reports the first set of counts, with
`v_5(D) = 1`, 5 dividing the numerator and 7,267 bits, for two orders
that it does not write down.

**The towers are not integer cycles.** This paragraph comes from the
second text, and no second reader has read it. That text states that
every large word of the construction, whatever the order on its
crest, has

    q > 3^(floor(b/3)) / X,

where b is the number of blocks of the bottom and X, a multiple of m,
bounds the run starts of the bottom. The bottom is a word in the two
blocks given by the floor rule, and such a word has at most `r + 1`
different factors of r blocks, for every r. Take `r = floor(b/3)`.
More than `r + 1` places of the bottom have r blocks of the bottom
before them, so two of them are preceded by the same r blocks, which
hold at least r odd steps. Their values `z_i` and `z_j` differ,
because the word has no proper period. By
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|the second inequality of L13519 (tier 0), for the states after a repeated factor with r odd steps]],
`q |z_i - z_j| >= 3^r`, and `|z_i - z_j| < X`. The same text reports,
for the first word of the table in an order of its own, two places
of the bottom that share 134 blocks, with 916 odd steps.

**On file in other forms.**
[[research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/dense_family|The dense family of the flat-cycle ruling is built from the same two circuits and has a spread of the same order, `2^(c sqrt K)`, in cells with `n = ceil(K delta)`]].
[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_index|L1052 (tier 0) has rational words whose numerator shares almost all of D, with a large least element and a spread below 16]].
[[theory/g0_cycles/L2923_bounded_clock_rational_height/_index|L2923 (tier 0) has the rational cycles of the words `A^r B^t`, with a height exponential in K]].
None of the three has the properties of the statement together. The
report adds the cancellation of the whole power of prescribed primes
at every rotation, in words with a large spread; the family of crest
orders with its bound on denominators; and the count of first
crossings.

*Report, not derived here.* This is the standing of the section. A
second reader judged that the statement above stands, in the form
given here, which is that reader's. The reader was a second session
of the same model family as the writer of the texts, charged to
assume the construction wrong and to find where; it read the argument
step by step and recomputed it in exact arithmetic on the three words
of the table. The argument above follows that reader's account and its
constants. This is a reading and not a review under the corpus's
verification rules: no record is filed, and nothing here has a tier.
The paragraph "The towers are not integer cycles" was outside that
reading. The figures of "Exact replays" are that reader's; its
program is not in the repository and the figures were not rerun
here.

## The integer join

This section is about one step: whether the candidate integer `x_*`
of a tall word can be excluded. The texts call that step the integer
join, because the candidate has an integer path through the outer
part of the word, and the question is whether a middle part can join
the two ends of that path.

**The statement aimed at, (S).** The first text proposes it: for all
large m and every cycle word with no proper period, `K <= 2m` and
`H >= m^(1/3)`, separation holds at the halfway cut. For integer
cycles with `K <= 2m` it would give
`H < m^(1/3)`, so `log2 R < m^(1/3) + eta`. That is a partial kill in
the sense of the door, on the cycles with at most two odd steps per
circuit on average. The corpus has no proof of (S). What follows is
what is reported about it.

### When separation fails

**Criterion.** Fix U, W, k, t and s. Separation fails exactly when
there are positive odd integers v, x, y such that the orbit of v
follows W to x and then U to y, and

    0 < G < s P_U 2^(-H/2),        where  G = 2^t v / 3^k - y.

The number G is the **gap** of the path. If a middle part V with
counts k and t takes y to v, then `2^t v - 3^k y = rho_V`.

*Argument.* First, the integers of the class a are the integers x
with such a path. By
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118 (tier 0), part (A)]],
the integers whose first `t_U` steps are those of U form one class
modulo `2^(t_U)`, and on it `F_U(x)` is an integer. The integers x
for which `2^(t_U)` divides `3^(k_U) x + rho_U` form one class too,
and it contains the first, so the two are equal. The congruence
modulo `2^(t_U + 1)` adds that `F_U(x)` is odd. Backwards, a step
from u leads to `2u` or to `(2u - 1)/3`, and the second is odd and
positive whenever it is an integer and `u >= 1`. If the steps of W
are those of J followed by those of `J'`, then
`rho_W = 3^(k_J') rho_J + 2^(t_J) rho_J'`. So the congruence
`2^(t_W) x = rho_W (mod 3^(k_W))` gives the same congruence for
every end part `J'` of W, and each backward step along W lands on an
integer. Conversely, a path gives the two congruences.

Second, with `y = F_U(x)` and `x = F_W(v)`, and
`P_U (3^k/2^t) P_W = 2^(-eta)`, substitution gives

    G = P_U (2^eta - 1) (x - L).

So x lies in `(L, L + w)` exactly when `0 < G < s P_U 2^(-H/2)`.
Since `L >= 0`, such an x is positive.

**A test on the numerator.** A word with k odd steps, the i-th of
them after `E_i` steps, has numerator
`rho = sum_(i < k) 3^(k-1-i) 2^(E_i)`, with `E_0 = 0` and
`E_i >= i`. So `rho >= 3^k - 2^k`. Also
`rho = 3^(k-1) + 2^(E_1) rho'`, where `rho'` is the numerator of the
part of the word from its second odd step on, and is odd. Hence
`E_1 = v_2(rho - 3^(k-1))` is forced, and so is every later `E_i`:
an integer is the numerator of at most one word with k odd steps, and
k subtractions find it or show that there is none. At the example
with `K = 17`, the needed numerator is 224861 with `k = 11`. Here
`224861 - 3^10 = 4 * 41453`, and 41453 is below
`3^10 - 2^10 = 58025`, the least numerator with 10 odd steps. So no
word with 11 odd steps has numerator 224861, whatever its circuits.

### A proposed bound for the gap

**The proposal.** It is the second text's, as its next step. Let an
integer path `v -W-> x -U-> y` be given, with
W and U not empty and made of whole circuits, all its run starts
different, v and y among them, and x the least. Let integers
`s, k, t >= 1` be given with `k >= s` and `t - k >= s`, and put
`m = m_U + m_W + s`, `K = k_U + k_W + k`, `n = t_U + t_W + t`. Suppose

    K <= 2m,     n = ceil(K delta),     n - K delta < 1/4,
    x <= m^15,     y >= 2^(m^(1/3)/2) x,     1/2 <= v/y <= 2.

The proposal is that for all large m, `G > 0` implies `G >= 2m`.

**What it would give.** Take an integer cycle with `K <= 2m`,
`H >= m^(1/3)`, U and W not empty at its halfway cut,
`P_U <= 2 * 2^(H/2)`, and exit v and entrance y of V with
`1/2 <= v/y <= 2`. Its own path has `G = rho_V/3^k`, and by the bound
of the criterion `0 < G < s P_U 2^(-H/2) <= 2m`. The other conditions
hold for large m: `z <= m^15` by the bound on the least element in
the separation of completions, and the conditions on n by L13496 on
the published verification below `2^68`. So the proposal would
exclude these cycles. It would not give the tower kill: it says
nothing on heights between `log m` and `m^(1/3)`, on cycles with
`K > 2m`, or on cuts whose entrance multiplier or whose ratio `v/y`
is outside the bounds.

**It fails when rationals replace integers.** Let
`xi = log(9/8)/log(4/3)`, which is irrational, and take pairs
`(a, b)` of positive integers, with a unbounded, such that

    1/(4a) <= b - a xi <= 1/a.

Every convergent `p'/q'` of `xi` from above gives one: with
`e = p' - q' xi` and `f = floor((q' e)^(-1/2))`, take `a = f q'` and
`b = f p'`; then `f^2 q' e` lies in `[1/4, 1]`. The word is
`A^a B^b`, with `A = (2, 1)` and `B = (1, 1)` as above. Then
`m = a + b`, `K = 2a + b`, `n = 3a + 2b`, and
`eta = (b - a xi) log2(4/3)` is of the order of `1/m`. Solving
`x = B^b(A^a(x))` with `Q = 2^(-eta)`:

    x = 1 + 6 (Q - (3/4)^b) / (1 - Q),

of the order of m. From x the values rise through the a circuits A
and fall back to x through the b circuits B. So x is the least value,
the run starts are different, and the word has no proper period.

The height is `H = a log2(9/8)`. Put `a_1 = ceil(a/2)` and
`b_1 = floor(a xi/2) + 1`. Then `U = A^(a_1)`,
`V = A^(a - a_1) B^(b_1)` and `W = B^(b - b_1)` is the halfway cut:
`P_U = (9/8)^(a_1)` lies in `[2^(H/2), (9/8) 2^(H/2))`, the first run
start after V has multiplier in `[(3/4) 2^(H/2), 2^(H/2))`, and
`P_V = (9/8)^(a - a_1) (3/4)^(b_1)` lies in `(2/3, 1)`. With
`y = A^(a_1)(x)` the entrance and `v = B^(b_1)(A^a(x))` the exit,
applying V to y gives `v = P_V (y + 5) - 6 (3/4)^(b_1) + 1`, so

    G = v / P_V - y = 5 + 1/P_V - 6 (8/9)^(a - a_1).

This is positive, as every `rho_V/3^k` is, and it is below `13/2`.
For large a every condition of the proposal holds with the counts
`s = a - a_1 + b_1`, `k = 2(a - a_1) + b_1`, `t = 3(a - a_1) + 2 b_1`
of V, except that v, x and y are rationals: `x <= m^15`,
`y >= P_U x >= 2^(H/2) x` with `H >= m^(1/3)`, and
`v/y = P_V (1 + G/y)` lies in `(2/3, 2)`. So with rationals the gap
stays below `13/2` while `2m` grows.

At `(a, b) = (127, 52)`: `(m, K, n) = (179, 306, 485)`,
`(a_1, b_1) = (64, 26)`, `(s, k, t) = (89, 152, 241)`, the root is
between 5867 and 5868 with a denominator of 476 bits, and G is
between 6 and `61/10`.

A second reader, the reader of the towers, read this construction and
checked it at the cut described. It recomputed the instance above,
with `6.05 <= G < 6.06`, and three larger pairs in exact arithmetic:
`(6475, 2651)` and `(32927, 13481)`, each with `6.22 <= G < 6.23`,
and `(553560, 226639)`, with `6.15 <= G < 6.16`, where a is even and
the entrance multiplier is exactly `2^(H/2)`. It notes that the bound
`13/2` belongs to this cut: if only the first circuit B after the
largest run start is erased, the gap is `1/3`.

**On file in another form.**
[[theory/g0_cycles/L2923_bounded_clock_rational_height/_index|L2923 (tier 0) has the rational cycles of the same words `A^r B^t`, at pairs that keep the least element bounded, and reads them as showing that closure over the rationals gives no bound on the height]].
[[theory/g0_cycles/L2922_two_run_cycle_exclusion/_index|L2922 (tier 0) shows that no word `A^r B^t` is the word of a cycle in the positive integers]].
What the report adds is that, at the pairs above, these rational
cycles meet every size condition of the proposal at the halfway cut,
with a gap below `13/2`.

**On the same outer parts, integer paths have a large gap.** If an
integer X follows `A^(a_1)` to an odd integer Y, then
`8^(a_1) (Y + 5) = 9^(a_1) (X + 5)`, so `2 * 8^(a_1)` divides
`X + 5`. The gap of an integer path through `W = B^(b - b_1)` and
`U = A^(a_1)` is an affine function of its least element X, with
slope `P_U (2^eta - 1)`, and it takes the value G above at `X = x`.
So

    G_int = G + P_U (2^eta - 1) (X - x) >= c 9^(a_1) / m

for large a. In the same way `q (x + 5) >= 2 * 8^a` for the rational
cycle itself, so its denominator is at least `2 * 8^a/(x + 5)`.
[[research/g0_cycles/dyadic_hole_lifting/reset_height/_index|The page on the reset budget has the divisibility of `(x + 5)/6` by `8^r` for an integer at the start of r circuits A, inside an integer formulation of the words in these two circuits]].
No second reader has read the inequality for `G_int`. The reader of
the towers states the divisibility, and reports that integer paths
on three of these outer parts, at `(127, 52)`, `(6475, 2651)` and
`(32927, 13481)`, had a gap above `2m`.

**It fails for integers at 15 circuits.** Take `W = (1, 2)(1, 1)`,
`U = (5, 1)` and `V = (2, 1)^8 (1, 1)^4`. Then
`(m, K, n) = (15, 27, 43)`, `D = 1170495537221` and
`0 < eta < 1/4`.

- **The cut.** The root is `z = 17464354053083/1170495537221`,
  between 14 and 15, and it is the least run start. The largest
  `P_i` is `3^21/2^30`, above 9, so `H^3 > 15`. The run starts with
  `P_i^2 >= 3^21/2^30` are the twelve of V, so V is the halfway
  stretch.
- **The candidate.** Here `L = 9645060553883/1170495537221`, between
  8 and 9, and `M = 2^7 * 9 = 1152`. The integer 31 is in the class
  a, and `31 - L < w`, where w is `25.04...`. So `x_* = 31` and
  separation fails.
- **Its path.** The orbit of 109 follows W through 41 to 31 and then
  U to 121. So `v = 109`, `x = 31`, `y = 121`, with
  `(s, k, t) = (12, 20, 32)`. The gap is
  `G = 46250522743/3486784401`, between 13 and 14. It is below
  `s P_U 2^(-H/2)`, which is `14.59...`, and below `2m = 30`.
- **No cycle.** `T^32(121) = 911`, with 22 odd steps. A cycle needs
  109, with 20.

The example is the second text's, as a failure of separation. The
third text observes that the conditions of the proposal hold at these
values. Among them is `121^2 > 8 * 31^2`, which gives
`y >= 2^(m^(1/3)/2) x` because `15 < 27`. So the proposal is false at
`m = 15`, and "for all large m" cannot be dropped. The example also
shows that separation can fail at the halfway cut of a word whose
candidate has an integer path, with no cycle there.

The reader of the towers checked this example against the proposal,
on the integer orbit: the path, the counts, the conditions and the
gap. It notes that the example leaves the proposal for all large m
undecided. The cut, the candidate and the value `T^32(121)` were not
in its reading.

### The exact form

Fix the outer part `E = W U`, read in the order of the path, and the
counts k and t of the middle part. Put

    D = 2^(t_E + t) - 3^(k_E + k) > 0,

which is the D of any word with this outer part and these counts, and
let `C_0` be the positive odd integer at most `2D` with
`2^(t_E) C_0 = -3^k rho_E (mod D)`. There is exactly one, because D
is odd.

**Statement.** The positive values of `C = 2^t v - 3^k y`, over the
pairs of positive odd integers `(v, y)` such that the orbit of v
follows E and ends at y, are exactly the numbers `C_0 + 2 i D` with
`i >= 0`. So the positive gaps are the numbers `(C_0 + 2 i D)/3^k`.
A word `U V W` whose middle part has these counts is the word of an
integer cycle exactly when `rho_V` is one of the numbers
`C_0 + 2 i D`.

*Argument.* From `2^(t_E) y = 3^(k_E) v + rho_E`,

    D v = 2^(t_E) C + 3^k rho_E,        D y = 3^(k_E) C + 2^t rho_E.

So C satisfies the congruence that defines `C_0`. It is odd, because
`2^t v` is even and `3^k y` is odd, and D is odd, so C is `C_0`
modulo `2D`. Conversely let C be positive and odd and satisfy the
congruence. The first quotient is then an integer. So is the second:
multiply it by `2^(t_E)`, which is a unit modulo D, and use
`2^(t_E + t) = 3^(k_E + k) (mod D)`. Both are positive, and both are
odd, because C, `rho_E` and D are odd. They satisfy
`2^(t_E) y = 3^(k_E) v + rho_E`. Going back from y through the steps
of E, by `u -> 2u` at an even step and `u -> (2u - 1)/3` at an odd
one, gives 2-adic integers with the parities that E prescribes, and
ends at v. So the orbit of the integer v follows E. The same
backward reading along V, from v to y, gives the last sentence of the
statement.

**For tall words.** Let the word have `K <= 2m` and let its outer
part have at least `m^(1/3)/2` odd steps, as when
`P_U >= 2^(m^(1/3)/2)`. By
[[theory/g1_tower/L328_rhin87_effective_measure/_index|the irrationality measure of L328 (tier 1)]],
`eta > 1/(360 K^(13.3))`, so

    D / 3^k = (2^eta - 1) 3^(k_E) > (ln 2 / (360 (2m)^(13.3))) 3^(m^(1/3)/2),

which exceeds `2m` for large m. If also `P_U <= 2 * 2^(H/2)`, the
halfway stretch has `rho_V/3^k < s P_U 2^(-H/2) <= 2m`. So for such a
word and large m, `rho_V < D`, and the word is the word of an integer
cycle exactly when `rho_V = C_0`.

**What this leaves.** Excluding the cycle is the inequality
`C_0 != rho_V`, word by word. At most one gap of the outer part is
below `2m`, and nothing here bounds `C_0` from below. In the instance
`(127, 52)` above, `E = B^26 A^64`, `C_0` has 475 bits, and the least
positive gap of an integer path is above `2^233`, on the outer part
whose rational gap is below `61/10`. Also `gcd(rho_E, D)` divides
every C, so `gcd(rho_E, D) >= 2m 3^k` would be enough for the
proposal on that outer part.

### Classes of words in which the candidate is excluded

**Two tests on the outer part.** Let `z_i` be the values of the
rational cycle of `U V W` at the run starts of W and then of U, the
entrance of V included, in the order of the path. Suppose N
consecutive ones are at most X, and a later one exceeds `2X`. Suppose
one of the following.

1. The count is large: `N > 12 (5X/4)^(19/20)`.
2. Two of the N run starts are preceded, inside the outer part, by
   the same steps, r of them odd, with `3^r > 5X/4`.

Then every integer x of the class a has `|x - z| > 2^(-eta) z/4`,
where z is the root. If moreover `s 2^(-H/2) <= 1/17`, separation
holds.

*Argument.* Let x be an integer of the class with
`|x - z| <= 2^(-eta) z/4`. It is positive, and by the criterion it
has an integer path along W and U. At a place i of U its value `u_i`
has `u_i - z_i = P_i (x - z)`, and at a place of W,
`u_i - z_i = 2^eta P_i (x - z)`. Since `z_i >= P_i z`, in both cases
`|u_i - z_i| <= z_i/4`. So the N integers of the path at the low run
starts are at most `5X/4`, and a later one is above `3X/2`. The N
integers are different: a repeated run start among consecutive ones
would make the orbit periodic among values at most `5X/4`, and it
would not reach the later one.

Under test 2, the two integers are the images of two integers by the
same steps, so their difference is a nonzero multiple of `3^r`. It
is below `5X/4`, which is impossible.

Under test 1, the count is impossible by a bound on any finite
positive orbit segment: the number `F(V)` of its different values at
most V has `F(V) <= 12 V^(19/20)`. To see it, cut the segment at its
first repeated value and put `j = floor(log2 V)`. Apart from the last
j places, the map `u -> T^j(u)` sends the places of the segment to
different places. The values `u <= V` with `T^j(u) < V/3` number at
most `F(V/3)`. For the others let o be the number of odd steps among
the j: then `T^j(u) < 3^(o+1)`, because the constant term of the j
steps is at most `2^(j-o) (3^o - 2^o)` and `V < 2^(j+1)`; so
`3^(o+2) > 2^j`. Each parity word of length j has at most two values
`u <= V`. The number of words with `3^(o+2) > 2^j` is at most
`(17/10)^2 ((27/10) (17/10)^(-log_3 2))^j`, by weighting each word
by `(17/10)^(o + 2 - j log_3 2)`, and this is at most
`(17/10)^2 V^(19/20)`, since `log_3 2 > 0.6309` and
`27^10000 < 2^9500 * 17^6309 * 10^3691`. So
`F(V) <= F(V/3) + j + 2 (17/10)^2 V^(19/20) <= F(V/3) + 7 V^(19/20)`,
and summing over `V, V/3, V/9, ...` with `3^(19/20) > 5/2` gives the
bound.
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1), clause (a), has the same count for periodic points, with 10 in the place of 12]];
the term j is the cost of an orbit that does not close.

From the distance to separation: put `c = s 2^(-H/2)`. The root
itself adds `1/3` to `(2^eta - 1) z`, so `w/z <= 3c`. If separation
failed, `x_*` and z would both lie in `(L, L + w)`, so
`1 <= x_* < (1 + 3c) z`, and then

    w / (2^(-eta) z) = c / ((2^eta - 1) z) + c/z < c (4 + 3c) <= 71/289 < 1/4

when `c <= 1/17`. So `|x_* - z| < w < 2^(-eta) z/4`, against the
distance just shown.

**On the towers of this page.** Their bottom has more than `m/2`
consecutive run starts at most `X = c m`, the entrance of the halfway
stretch is above `2X`, and `2^(H/2) >= 17 s` for large m. So test 1
gives separation for every large word of the construction, whatever
the order on its crest. No order gives an integer cycle, the one
order that the bound `q > 3^(m/4)` may leave out included. This use
of test 1 is the second text's, and no second reader has read it.

**A bound from the ratio of the two ends.** For a path of the
criterion put `Lam = 2^t v/(3^k y) - 1 = G/y`. Since `y >= P_U x`,

    0 < Lam < s 2^(-H/2) / x.

Write `v/y` in lowest terms and let `h_0` be the larger of its
numerator and its denominator. If `v != y`,
[[../library/ddamulira_luca_rakotomalala_2017_matveev_carrier/theorem_2|the lower bound of Matveev, as carried by Ddamulira, Luca and Rakotomalala (Theorem 2)]],
with the three numbers 2, 3 and `v/y`, the exponents t, `-k` and 1,
and the integers 1, 2 and `ceil(max(1, ln h_0))` for its `A_j`,
gives, with `N = max(3, k, t)`,

    (H/2) ln 2 < ln(s/x) + 2 C_3 (1 + ln N) ceil(max(1, ln h_0)),        C_3 = 1.4 * 30^6 * 3^(4.5).

If `v = y`, L328 gives `Lam > ln 2/(360 k^(13.3))` directly.

For an integer cycle take v and y to be the exit and the entrance of
its halfway stretch, and `x = z`. Then `N <= n`, n is at most a
multiple of K, and `K <= c m (H + log2(2m))` by the separation of
completions. So:

- if `h_0 <= h_1` for a fixed `h_1`, then `H <= c(h_1) log2(2m)`;
- if `h_0 <= (2m)^A`, then `H <= c(A) (log2(2m))^2`;
- if the numerator and the denominator of `v/y` in lowest terms have
  all their prime factors in a fixed finite set `S_0`, then the
  height has `H <= c(S_0) log2(2m)`.

The first and the third are of the scale of the tower kill. For the
third, write `1 + Lam` as a product of powers of 2, 3 and the primes
of `S_0`; every exponent is at most a multiple of K, because
`y <= 2^(t_U) z`, `v <= 2^(t_W) z` and `z < (120/ln 2) K^(14.3)`; and
apply the same bound with these primes. In each case the term
`log(2 + H)` that comes from `ln N` is absorbed into H. The second
text states the constants only as existing. Nothing here bounds `h_0` or
the primes of `v/y` for a general cycle.

**Climbs made of few repeated words.** Let a part of an integer orbit
with different run starts be `J_1^(r_1) ... J_e^(r_e)`, each `J_i` a
word of whole circuits and each `r_i >= 1`, and let it start at z.
Put `C = sum_i (m_(J_i) + [r_i > 1])`, where the bracket is 1 or 0.
Then every bit height on it is at most `delta^C h(z)`.

*Argument.* A run of d odd steps from u has `2^d | u + 1`, so
`d <= h(u)`; an odd step adds `delta - 1` to the bit height and an
even step does not raise it. So one circuit multiplies the bit height
of its start by at most `delta`, and one copy of a word J of `m_J`
circuits and o odd steps, from z, has
`(delta - 1) o <= (delta^(m_J) - 1) h(z)` and heights at most
`delta^(m_J) h(z)`. Now let `r > 1` copies follow z, and put
`Psi(u) = (3^o - 2^(t_J)) u + rho_J`. Then
`Psi(F_J(u)) = (3^o/2^(t_J)) Psi(u)`, so `2^(r t_J)` divides
`Psi(z)`. This integer is not 0, since a fixed point of `F_J` would
repeat a run start, and `|Psi(z)| <= 3^(t_J) (z + 1)`, since
`0 < rho_J <= 3^(t_J) - 2^(t_J)`. Hence
`r t_J <= h(z) + delta t_J`, and, multiplying by `o/t_J <= 1`,
`r o <= h(z) + delta o`. The heights in the r copies are at most
`h(z) + (delta - 1) r o <= delta h(z) + (delta - 1) delta o`, which
is at most `delta^(m_J + 1) h(z)`. Apply this to each `J_i` in turn.

*For cycles.* Fix `C_1`. If the climb U of an integer cycle, from
its least element z to the entrance y of the halfway stretch, is
such a product with `C <= C_1`, then `R <= (2m)^(c(C_1))`. Indeed
`H/2 <= log2(y/z) <= h(y) <= delta^(C_1) h(z)`, and
`h(z) <= c log2(2K)` by the bound on the least element. So every run
start has bit height at most `c' log2(2K)`, hence
`K <= c' m log2(2K)` and `K <= c'' m log2(2m)`; then
`log2 R <= H + eta <= c''' log2(2m)`. A climb `A^(a_1)` has
`C = 2`. The third text notes that a climb with no long repeated word
has C of the order of m, and the bound then says nothing.

### A divisibility test for words in two circuits

This is the lemma that the third text proposes as the next step. It
is not proved.

Take a circular word of m circuits, each `A = (2, 1)` or
`B = (1, 1)`, with both present and no proper period. For a
rotation, let `k_i` and `t_i` be the numbers of odd steps and of
steps before circuit i, and put

    S_A = sum over the circuits i that are A of  2^(t_i) 3^(K - k_i - 2).

In the coordinate `x - 1` the circuit A is `u -> (9u + 6)/8` and B is
`u -> 3u/4`, so the root x of the rotation has `D (x - 1) = 6 S_A`.
As D is prime to 6, the root is an integer exactly when D divides
`S_A`, and the rotation with the least `S_A` is rooted at the least
element.
[[research/g0_cycles/binary_circuit_tower/_index|The page on the binary circuit tower has this sum, written S, with the argument for the closure, and reports what restricts an integer closure for every order of these two circuits]].
The proposed lemma: for all large m, if `0 < eta < 1/4` and
`H >= m^(1/3)`, then D does not divide the least `S_A`. For these two
circuits the entrance multiplier is below `(9/8) 2^(H/2)` and the
ratio of exit to entrance lies between `2/3` and `2^eta`, so the
conditions of the proposal on the cut hold of themselves. The corpus
has no proof of the lemma.

### Not restated here

The same texts contain further statements that this page does not
restate: an equivalence between the tower kill and a polynomial bound
for the largest element of a cycle in terms of its period; the remark
that a bound `T^j(x) <= C (1 + x + j)^A` for all orbits would give
(S); a construction of failures of separation from integer paths
whose missing part is `A^a B^b`; a bound on heights from the ancestor
v alone; a form of test 1 for low run starts that are not
consecutive; a test on several rotations of one cycle; open rational
paths with gaps as small as wanted and denominators a power of one
odd prime; a variant of the towers with margin of the order of
`1/m`; and controls on the maps `3x - 1` and `5x + 1` and on maps
with branches that depend on a residue.

### Standing

*Report, not derived here.* This section restates the second and the
third text. The reader of the towers read and checked two parts of
it, at the instances named there: the failure of the proposal for
rationals, and its failure on the integer path with 15 circuits.
That reader states that the criterion and the general bounds on
heights were outside its reading. So no second reader has read the
criterion, the test on the numerator, the exact form, the two tests
on the outer part, the bound from the ratio of the two ends, the
bound for climbs of few repeated words, or the lemma on two circuits.
The third text answers a question of the second and is not a reading
of its arguments. The arguments are given so that they can be
checked; that is not a review. The corpus has no proof of (S), of the
proposal for large m, or of the lemma on two circuits, and
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, which a tower kill would not settle by itself, is open]].

Some finite figures were recomputed for this page, in exact integers
and fractions, by short programs that are not in the repository: the
example with 15 circuits (D, z, L, M, the twelve high run starts, the
class of 31, the path, the gap and its two bounds, and
`T^32(121) = 911` with 22 odd steps); the instance `(127, 52)` (the
counts, the place of the root, the 476 bits, the bounds on G, and the
475 bits of `C_0` with the bound `2^233`); and the test on the
numerator 224861. They agree with the texts. The bound of Matveev is
used as the library's card states it, and its proof is not verified
here.

## A gap principle with powers for two circuits of one orbit

**Setting.** Number the circuits of the orbit of a positive integer
in order. Circuit i is `(d_i, g_i)` and starts at `z_i`, with
`z_i + 1 = 2^(d_i) u_i` and `u_i` odd. Put

    b_i = 2^(g_i) - 1,        N_i = g_i + d_(i+1).

After the `d_i` odd steps the value is `3^(d_i) u_i - 1`, and after
the `g_i` even steps it is `z_(i+1) = 2^(d_(i+1)) u_(i+1) - 1`. So

    3^(d_i) u_i + b_i = 2^(N_i) u_(i+1).                                        (H)

**Statement.** Let i and j be circuits of one orbit and `a, c >= 1`
integers. Put `e = c d_j - a d_i`, `p = max(e, 0)`, `p' = max(-e, 0)`
and

    Y = 3^p (-b_i)^a u_j^c - 3^(p') (-b_j)^c u_i^a.

Then `2^min(N_i, N_j)` divides Y. If `a + c` is odd, `Y != 0`. If
`Y != 0`, then

    min(N_i, N_j) <= 1 + max( delta p + a g_i + c log2 u_j ,  delta p' + c g_j + a log2 u_i ).

*Argument.* By (H), `3^(a d_i) u_i^a = (2^(N_i) u_(i+1) - b_i)^a`,
which is `(-b_i)^a` modulo `2^(N_i)`. Multiply by `3^p u_j^c`. In the
same way `3^(c d_j) u_j^c` is `(-b_j)^c` modulo `2^(N_j)`; multiply
by `3^(p') u_i^a`. The two left sides are equal, because
`p + a d_i = p' + c d_j`. Subtracting gives the divisibility. If
`a + c` is odd the two terms of Y have opposite signs, so Y is not 0.
A nonzero multiple of `2^N` is at least `2^N` in absolute value, and
`|Y|` is at most twice its larger term, with `b_i < 2^(g_i)`.

**Three extensions in the same texts.**

- **Blocks.** Composing (H) over the consecutive circuits from i to
  `i' - 1` gives `3^d u_i + b = 2^N u_(i')`, with d the sum of the
  depths, N the sum of the `N_t`, and b a positive integer. The same
  proof gives the statement for two blocks.
- **The maps 3x + q.** Let `q >= 1` be prime to 6, as in the text;
  the proof uses only that q is odd. Let `T_q(x) = (3x + q)/2` for
  odd x and `T_q(x) = x/2` for even x. A circuit starts at z with
  `z + q = 2^d u`, and (H) becomes
  `3^(d_i) u_i + q b_i = 2^(N_i) u_(i+1)`. For equal powers, `a = c`,
  the number `3^p b_i^a u_j^a - 3^(p') b_j^a u_i^a` is divisible by
  `2^min(N_i, N_j)`: the proof gives this number times `(-q)^a`, and
  q is odd. So q does not enter. With unequal powers a power of q
  stays on one term.
- **Adjacent circuits.** Take `j = i + 1`, `a = c = 1`,
  `d_(i+1) >= d_i` and `Y != 0`, and use (H) once more to bound
  `u_(i+1)`. Then `min(N_i, N_(i+1))` is at most
  `log2 u_i + max((delta - 1) d_(i+1), g_(i+1)) + 2`. The bound that
  (H) alone gives is `N_i < log2 u_i + delta d_i + 1`.

**What L1450 has, and what is added.**
[[theory/g1_tower/L1450_unequal_toll_pair_exclusion/_proof|Display (1) of the proof of L1450 (tier 0) is the divisibility for two adjacent circuits with `a = c = 1` and the second run at least as deep as the first]]:
with tolls `A = 2^g - 1` and `B = 2^h - 1`, depths `d <= e` and
`s = e - d`, it reads `B r = A 3^s u (mod 2^K)`, where r and u are
the least residues that the odd parts of the two run starts must
have and K is the smaller of the two `N`. L1450 uses it for one
schedule of depths and gaps. The reported statement extends the
display in four ways: to any two circuits of one orbit, adjacent or
not, with either order of the depths; to powers a and c, with
`Y != 0` whenever `a + c` is odd; to blocks of circuits; and to the
maps `3x + q`, without q when the powers are equal.

**The case Y = 0 occurs.** On the trivial cycle every pair has
`Y = 0`. The texts report that among the odd starts below `2^18`
exactly two have `Y = 0` at their first two circuits with
`a = c = 1`, namely 195 and 293, and that on cycles of maps
`3x + q` the case is common. For 195 the first two circuits have
`(d, u, g) = (2, 49, 3)` and `(3, 7, 2)`, and
`Y = 3 * (-7) * 7 + 3 * 49 = 0`. For 293 they have `(1, 147, 3)` and
`(3, 7, 2)`, and `Y = 9 * (-7) * 7 + 3 * 147 = 0`. These two were
checked by hand for this page.

**Rates in a model.** The text that states the lemma measures, in a
model, what it can give for the growth of the bit height along an
orbit.
Circuit i has depth `d_i`, an odd part of `log2 u_i` bits, a gap
`g_i` and height `h_i = d_i + log2 u_i`, with
`h_(i+1) = log2 u_i + delta d_i - g_i`. Terms of lower order are
dropped and the case `Y = 0` is left out. An adversary chooses a
periodic pattern of the shares `d_i/h_i` and `g_i/h_i` that satisfies
`d_i <= h_i` and the inequalities of the statement, and maximizes the
mean growth factor of h per circuit. The rates below are the best
that a random search with refinement found, with periods up to 6.
Each is a lower bound for the supremum of its model. The decimals
without dots are the text's, to four places.

| Constraints of the model | Best rate found | Pattern, as the text gives it |
| --- | --- | --- |
| `d_i <= h_i` only | `delta = 1.5849...` | every run of full depth |
| pairs of circuits, `a = c = 1` | 1.4509 | full, full, shallow; `(delta^2 + delta (delta - 1)^2)^(1/3) = 1.4509...` |
| also pairs of blocks of two | 1.4313 | full, half; `sqrt(delta (delta + 1)/2) = 1.4312...` |
| also powers up to 2, up to 3, up to 4 | 1.3799, 1.3774, 1.3767 | the last has period 4 |

**A floor for the method.** A stationary pattern passes every pair
constraint: every circuit has an odd part of `s d_i` bits and a gap
of lower order, with `s^2 + (delta - 1) s = delta (2 - delta)`, so
`s = 0.5697...`, and its rate is
`(delta + s)/(1 + s) = 1.3726...`; the text prints 0.5696 and
1.3727. At these values the inequality for adjacent circuits holds
with equality. With powers up to 4 the text reports a stationary
pattern of rate 1.3691 and the pattern of period 4 of rate 1.3767,
which pass every constraint tried: powers up to 4, blocks of up to
two circuits, and pairs up to 8 circuits apart. Its conclusion is
that these constraints alone give no rate below 1.376, and no bound
polynomial in the number of circuits.

**What it does not give.** The statement uses no closure, so by L118
it cannot bound the spread of a circuit pattern; what it limits is
the growth of the bit height in terms of the odd parts `u_i`. Its
inequalities hold by size alone when the runs are short against the
bit heights of their starts; the same text gives the condition
`d_i + d_(i+1) <= h_i - 2` for consecutive circuits as sufficient,
as a remark and not as a theorem. No bound
`h(z_(i+k)) <= C_1 rho^k (h(z_i) + C_2)` with `rho < delta` is
proved; that text states one as a target. Such a bound would
lower the base `delta` of the published ceiling that L116 analyses,
and it would not be a tower kill.

*Report, not derived here.* This is the standing of the section. The
statement and its proof are from one working text, and the form for
`3x + q` is from a later one. No second reader has read the proof,
and this page is not a review of it. The texts report that
the divisibility held in every case of several program runs: 51,120
pairs of circuits, 42,525 pairs of blocks and 27,000 cases with
powers on orbits of T, and 63,720 cases on cycles of maps `3x + q`.
Those programs are not in the repository and were not rerun. The
rates are values of a search: they are not certified and were not
rerun. The three closed forms were evaluated for this page, which is
where `1.4312...`, `0.5697...` and `1.3726...` come from.

## Reach of a ceiling against a floor

*Report, not derived here.* The figures of this section are data of
a working text, and they were not rerun. The exclusions of a given
number m of circuits on file compare a ceiling on K with a printed
floor on K:
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0) does so for 92 to 98 circuits, on two published statements]].
A working text computed how far such a comparison could go if the
ceiling came from an ideal bound: any r consecutive circuits that
start at z have at most `h(z)` odd steps together. No such bound is
proved;
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (tier 1) has `lam h(z) + C(r, lam)` for every `lam > 1`, with a constant that is not effective]].
The ideal bound is applied to `ceil(m/r)` successive blocks of r
circuits, starting from the published bound on the least element, and
the reach is the largest M such that for every m from 92 to M the
resulting ceiling is below the floor printed in
[[../library/hercher_2023_no_mcycles_91/_index|Table 1 of Hercher's Corollary 24]]
for m circuits.

| r | 1 | 2 | 3 | 4 | 8 | 16 | 64 | 128 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| reach, m at most | none | 162 | 240 | 320 | 584 | 1152 | 4366 | 8320 |

For `r = 1` the ideal bound is the true bound `d <= h(z)` on one
circuit, and it excludes no m from 92 on. The text adds that a
constant `3r` in place of zero in the ideal bound changes no entry.
It also adds that the printed floor for every m is
`K >= 7.20 * 10^10`, and that a word with the density of odd steps of
a cycle has runs of mean length `delta/(delta - 1) = 2.7095...`, so
that a ceiling which also holds for rational cycles is not below
that multiple of m. On this reading a ceiling against that floor
excludes no m above `7.20 * 10^10` divided by that mean, which is
`2.65... * 10^10`; the text prints `2.7 * 10^10`. The step from
the mean to every ceiling is the text's reasoning and not a theorem.
The table was
computed in floating point by a program that is not in the
repository; the rows of the printed table between those it uses are
left out, so the last two entries use floors that are too low. This
agrees with part (C) of L116, seen from the exclusions of single
values of m: a floor of fixed size does not meet a ceiling that grows
with m.
