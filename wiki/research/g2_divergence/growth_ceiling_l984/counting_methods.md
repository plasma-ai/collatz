---
name: research/g2_divergence/growth_ceiling_l984/counting_methods
title: Counting and digit methods for the growth ceiling, and why they stop
desc: |
  Two kinds of method, each with a post-mortem. Counting: Terras's
  bijection counts the starts with few even steps and gives
  densities, never emptiness; what is proved empty stops at a squared
  logarithm; Mazur's theorem makes L984 a statement of density zero;
  Rozier's hypothesis would give it; data on sparse words. Two-base
  digit methods: Stewart's bound and the argument of L13534, which
  reads only a logarithm of positions on one grid.
tags: []
sources: []
created: 2026-12-04T00:05:43Z
updated: 2026-12-04T06:52:07Z
---

# Counting and digit methods for the growth ceiling, and why they stop

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**The methods here count starts or read digits; none excludes a word
of the surviving class.**
[[research/g2_divergence/growth_ceiling_l984/_index|The research page of L984 has the target, its uniform form and the notation]].

## Counting, the zero-one law, and Rozier's hypothesis

By Terras's bijection, exactly `sum_(i <= e) binomial(L, i)` residues mod
`2^L` have at most `e` even steps among their first `L`. This controls
prefixes of length about `log_2 x_0` and gives density statements, never
emptiness. In numbers: at odd density 0.99 at most `2^(0.0808 t)`
residues modulo `2^t` qualify, so the starts below x with such a prefix
of some length t between `t_0` and `12 log_2 x` number
`O(x 2^(-0.9 t_0) + x^0.97)`. For `t > 12.4 log_2 x` the count exceeds
x and says nothing.

**Past the bit length.**
[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|L13536 (tier 0) counts the starts with few even steps beyond their bit length]].
Two integers of one set of `2^h` consecutive integers that agree on a
late stretch of parities, and have the same number of even steps
before it, are at the same state when it begins. So at most
`2^s k (s + 1) (N + 1)^(s/k)` integers of the set have at most
`s <= h` even steps among their first N, when k stretches fit below
N, and at most `K^(s+1)` at `N = h^(1+eta)`. This holds on any
interval and for either sign. It is useful when s is small against h;
at a fixed odd density it is above `2^h`. The integers that reach one
endpoint at one time with s even steps number at most `C v^s` for
every `v > 1.5814`, and at least about `(3/2)^s` for some endpoints.
[[research/g1_tower/mixed_mass_past_bit_length/_index|The page on the mixed mass records what these counts give for the sum over the first interval, and why a count by single endpoints says nothing about the starts with at most half of their steps even]].
The last section of this page reports a count with no h in it at the
clock `7h`: at most `(2^136 (s + 1)^2)^s` starts below `2^h` have
exactly s even steps among their first `7h`.

**Emptiness.** What is proved empty is less than what is counted. For
the positive starts below `2^h`, the following numbers of even steps
are excluded, for large h:

- up to `(log2 N)/100` among `N >= 5 (1 + h)` steps, by clause (b) of
  L13534;
- any multiple `A log2 N` at the clock `N = D h`, once
  `D >= 2^(200 A + 9)`, by its clause (c);
- about `c (log2 h)^2` at the clock `h^(1+eta)`, by the same clause;
- `h/100` at the clock `2^(3 sqrt(h))`, by clause (g) of L13535.

The uniform form asks for `h/100` at a clock `D h`, by clause (e) of
L13535. At a clock proportional to h, nothing proved passes the order
`log h`.

**Zero-one law (conditional).** By
[[../library/mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's
predecessor-density theorem]] (claims checked, unrefereed), the set `B` of
starts whose orbit has upper odd density one is either empty or of positive
lower natural density. If `x_0` is in `B`, take any orbit value `a` just
after an odd step. Then `a = (3x+1)/2` is congruent to 2 mod 3, so it is
not divisible by 3, and it is never an intermediate value `3m+1` of the
ordinary map. Every start whose ordinary orbit reaches `a` therefore has a
shortcut orbit sharing a tail with that of `x_0`, hence the same upper odd
density, and Mazur gives these starts positive lower density. So L984 is
equivalent to `B` having lower natural density zero. Counting would suffice
in principle. But the almost-all methods
([[../library/tao_2019_almost_all_orbits/_index|Tao (2019)]], Mazur's)
control an orbit only until it first drops, never its infinite tail.

**Rozier's hypothesis.**
[[../library/rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Rozier's
Lower Bound Hypothesis]] states `n >= j^(-C) 2^((1 - H(q/j)) j)` for a start
`n` with `q` odd steps among its first `j`, where `H` is the binary
entropy. It forces every orbit's odd density to tend to `1/2`, far beyond
L984. Its weak form at ones-ratios near one already gives the explicit form
of L984. If there are `theta < 1`, `c > 0` and `C` with `n >= 2^(c j - C)`
whenever at least `theta j` of the first `j` steps of `n` are odd, then
`O_t >= theta t` forces `t <= (log_2 x_0 + C)/c`, so every orbit has
`limsup O_t/t <= theta`. Under abc, Rozier (2023) proves this weak form
for words with exactly one even step; no such bound is recorded for words
with two or more.

**Data.** The first-moment heuristic predicts that windows
`t >= A log_2(x_0 + 1)` reach odd density at most about `theta*(A)`, where
`H(theta*) = 1 - 1/A`: `theta*(2) = 0.8899...`, `theta*(3) = 0.8260...`,
`theta*(4) = 0.7854...` and `theta*(6) = 0.7355...`. For every start with
`8 <= x_0 < 2^20`, the largest `O_t/t` over `t >= A log_2(x_0 + 1)` is
`32/35` for `A = 2` (at `x_0 = 159487`, `t = 35`), `15/19` for `A = 3`,
`17/22` for `A = 4` and `3/4` for `A = 6`. The last three are attained at
`x_0 = 31` or `27`. These maxima lie within a few hundredths of the
prediction, above it only at starts below `2^18`, and far from density
one. Rozier's own numerics test his hypothesis much further, up to `10^9`.

**Data on sparse words.** The least positive integer whose first T
letters have exactly s even letters is `min I_0(T, T - s)` in the
notation of Hypothesis 2.2. It is computed here exactly, over all
`C(T, s)` words, by a search in which every start found is replayed
letter by letter. Its bit length:

| T | s = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 500 | 490 | 485 | 476 | 471 | 463 | 458 | 451 | 445 |
| 550 | 540 | 534 | 523 | 519 | 508 | | | |
| 1000 | 989 | 981 | 974 | 966 | 961 | 950 | 943 | |

and 556 bits at `(T, s) = (600, 6)`, 647 at `(700, 7)`, and 56, 100
and 144 bits at `s = 10` and `T = 100, 150, 200`.
An earlier computation, which was not rerun here, reports 699 bits at
`(T, s) = (750, 7)`, with the even letters at the positions 12, 44,
157, 262, 415, 606 and 746, counted from 0. It is not one of the rows
counted below.

- **Against the number of words.** In all 25 rows the least start
  is within `-4.05` and `+3.26` bits of `2^T / C(T, s)`.
  Hypothesis 2.2 holds on every row with `C = 0.17`.
- **One even letter at larger clocks.** The start `2^p u - 1` with
  `u = -3^(-p) mod 2^(T-p)` has the word `1^p 0 1^(T-p-1)`: one even
  letter among its first T. At `(T, p) = (85, 56)`, `(2858, 1270)`
  and `(643921, 500108)` it has 72, 2836 and 643878 bits, which is
  6.6, 10.5 and 23.7 bits below `2^T / T`. So the least start with
  one even letter is not within a few bits of `2^T / C(T, 1)` at
  every clock, and Hypothesis 2.2 needs `C >= 1.15`: the 25 rows
  above need 0.17, and the integers below `10^9` force 0.98. The
  three starts are computed here. They were found on 3 December 2026
  by the second reader of an outside work with `gpt-6.2-astra`, in a
  search of every clock below `2^20`, every position and both signs
  of the correction; that search has its largest deficit at 643921.
  Whether the deficit is unbounded is not known.
- **At every scale tested.** The number of words whose start is at
  most `64 * 2^T / C(T, s)` runs from 42 to 83 over the rows, with
  mean `61.5`. Starts placed uniformly would give 64 on average.
- **Chains.** An odd step sends `z + 1` to `3(z + 1)/2`. So if n is
  the least start of a word, `3^j` divides `n + 1` and the last j
  letters of the word are odd, then `(2/3)^j (n + 1) - 1` is the least
  start of the word moved j places to the right, with the same number
  of even letters. The small starts therefore come in chains of ratio
  `3/2`. On these lists 1016 of the 1537 starts begin a
  chain, close to the two thirds that a start with a random residue
  modulo 3 gives; the least start always begins one; and the counts
  have about twice the variance of a Poisson count, 147 over the 25
  rows against 64.
- **What this is.** The rows at `T = 500` and `550` with `s <= 5` were
  first computed in an outside work with the model `gpt-6.2-astra` on
  2 December 2026, and the search here, a different program, gives
  them again bit for bit with the same positions. The table is
  evidence that the hypothesis is true at these sizes, at one even
  letter in a hundred and sparser. It is not a step toward a proof:
  the search runs over all words and uses nothing that tells a small
  start from a large one.

**Data by the number of runs of odd letters (report).** Computed in
an earlier work and not rerun here; its program is not in the
repository. Sort the words of N letters by their number R of maximal
blocks of odd letters; there are `C(N + 1, 2R)` words with R blocks.
In each class take the least positive integer whose first N letters
are a word of the class. At `N = 30` it has 24, 19, 13, 12, 9, 8, 6
and 5 binary digits for R from 1 to 8. At one block it is
`16776960 = 2^8 (2^16 - 1)`, with the word `0^8 1^16 0^6`. It does
not fall at every step: it is 27 at eight blocks and 41 at nine, and
at `N = 28` and 29 it is 27 at eight blocks and 39 at nine. The
number of blocks of even letters differs from R by at most one, so
this is the count of
[[research/g2_divergence/growth_ceiling_l984/gap_counts|the page that reports lower bounds on the number of gaps of a window]].
The floors on file for that count, clause (a) of L13557 and L13564,
start at `2^1000` letters. The table stops at 30 letters and says
nothing at those sizes.

**Data on the starts below `2^40`, across the density `1 - log_3 2`
(report).** The statement is read here and not recomputed. It is from
an outside work with the model `gpt-6.2-astra` of 3 December 2026,
which searched every start below `2^40`; a second session of that
model read it the same day, wrote two enumerations of its own, and
found that it stands. For every `1 <= n < 2^40` and all integers
`t >= 1` and s with `3t <= 10s <= 4t` and `E_t(n) <= s`,

    2^t / (n C(t, s)) <= 70368744177664/5317584871221 < 16,

with equality only at `(t, s, n) = (49, 15, 27)`. So when the even
steps are between three and four tenths of the steps, on both sides
of `1 - log_3 2`, a start below `2^40` is less than four bits below
`2^t / C(t, s)`. For all positive starts and 64 in place of 16, the
second reader finds the inequality at every `t <= 352` and at
`t = 354, 355, 357`; the first cell that the search leaves open is
`(t, s) = (353, 106)`. The law that the table above shows for sparse
words is therefore the same at the density where
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553]]
puts its mark, as far as starts of 40 bits show. This is data. It
gives no floor.

**Data on walks that may subtract one (report).** The statements are
read here and not recomputed, except the three starts of the bullet
"One even letter at larger clocks" above. They are from an outside
work with the model `gpt-6.2-astra` of 3 December 2026 and from its
second reader, a session of the same model that searched with
programs of its own. For
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|the two-sided walks of L13555]],
let `M(t, k)` be the least start of a walk with at most k paid steps
among its first t, and `N(t, k) = 2^k (C(t, 0) + ... + C(t, k))` the
number of words with their signs.

- **A sparse range.** For every `t <= 200` and `k <= 5`, 1,191 pairs,
  `M(t, k) N(t, k) / 2^t >= 2150645/134217728`, about `2^-6`, with
  equality at `(85, 1)`.
- **One paid step.** Over every clock below `2^20`, every position
  and both signs, the least value of `M(t, 1) N(t, 1) / 2^t` is
  about `2^-23.4`, at `t = 643921` with the sign plus; it is about
  `1/71287` at `t = 7247` and about `1/429739` at `t = 19524`, both
  with the sign minus. So no bound `M >= 2^t / (C N)` holds with
  `C = 2^23`, and whether one holds with any constant is not known.
- **The least start of one word, exactly.** Let a word of t letters
  have its paid steps at the positions `p_0 < ... < p_(h-1)`, counted
  from 0, with signs `e_j`. Put
  `a = - sum_j e_j 2^(p_j) / 3^(p_j - j)`, and let r be the residue
  of a modulo `2^t` in `[0, 2^t)`. Take this word and the word with
  every sign reversed. The least start of a walk on one of them whose
  states stay positive through the time t is `2^t - |a|` when a is an
  integer, and the smaller of r and `2^t - r` when it is not. Over
  the words with at most k paid steps the first case gives exactly
  `2^t - 2^k + 1`, which is at least `2^(t-k)`. So a start below
  `2^t / N(t, k)` comes only from a word whose a is not an integer.
  For `h >= 4`, a walk from a positive start whose h-th paid step is
  its first step to 0 takes that step at the position `3h - 6` at
  the latest, so for `t > 3h` the starts that the positivity removes
  do not change with the clock. A second reader judged the write-up
  of these statements correct.
- **A test for the floor.** The linear floor for two-sided walks
  holds exactly when there is an integer `D >= 2` such that, for
  every `h >= 1`, no walk from a start in `[2^h, 2^(h+1))` has
  exactly h paid steps among its first `D h`. A `D` that passes gives
  the floor with the constant `1/(D + 2)`. By the remark on the card
  of L13553 that constant is at most `1/3`.

## Two-base digit methods

[[../library/stewart_1980_two_bases/theorem_1|Stewart (1980)]] bounds an
integer with few nonzero digits in two multiplicatively independent bases.
Here `y_t` has such a pair of expansions. The past word fixes it 3-adically,
`y_t = sum_(j<t, w_j=0) 2^(j-t) 3^(O_t - O_j)` modulo `3^(O_t)`, which
determines `y_t` on a density-one stretch because there `y_t < 3^(O_t)`.
The future word fixes it 2-adically.

**Post-mortem.** Both expansions have one term per even step, and any
window long enough to pin down `y_t` holds unboundedly many even steps on a
word of `S`. Baker-type and Subspace-type bounds degrade with the number of
terms, and Stewart's own bound grows only like `log log n`.

A bound of that strength does give a floor when it is added over one
orbit.
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0) proves that N steps from a start of at most `N/5` bits hold more than `(log2 N)/100` even steps, for `N >= 2^1000`]]:
a logarithm of the number of bits, as in Stewart's theorem, but for
the sum of the identity of a segment and by an elementary argument
with approximants at two orders. Applied to the intervals `[s, 4s)`
of an orbit, each from the true state at its start, it gives
`E_t >= (log2 t)^2/400` up to a term in the seed. The same sum applied
to the elementary run bound, which gives 2 even steps in each
interval, gives the floor of order `log t`. The approximants have
order twice their degree, above the `log_2 3` that
[[research/g2_divergence/growth_ceiling_l984/approximation_methods|the post-mortem on Padé pairs, on the page on approximation methods, asks for]],
at negligible heights; that is possible only
because at most `(log2 N)/100` positions fit one coarse grid, so the
argument reads no more even steps than that in a window and cannot
give a power of t.
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|Clause (a) of L13557 (tier 0) gives the grid one coordinate for each block of even steps]]:
the even steps may then be many, and what is bounded below is the
number of blocks, again by `(log2 N)/100`.
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564 (tier 0) leaves the block in which the window ends out of the count, and so gives more than `(log2 N)/101` blocks to a window with one long block that ends at least a quarter of the way in]];
a window with several long blocks is open, and
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|the page of reported obstructions has four reports on a second grid, for the even counts, that would reach it]].
Nor does another choice of windows and grids take
it past the squared logarithm: a remark on the proof page of L13534
gives a set of positions with at most `C ln^2 t` members below t that
no grid fits in any window, so that the size hypotheses of the
argument fail on every start that follows it. That limits those
hypotheses, not what the exact heights of the approximants could
give.
[[research/g2_divergence/growth_ceiling_l984/surviving_class|The argument says nothing about the ramp words of the surviving class, which have about `(2t)^(1/2)` even steps before time t]].

## A count at the clock 7h, by the two orders of L13534 (report)

*Report.* From a working text. A second reader judged that both
statements stand, and gave them the explicit constants below. The
argument is restated here and was derived again for this page, step
by step; that is one reading and not a review, and nothing here has a
tier.

Here `T` is the shortcut map on the integers `n >= 0`, with
`T(0) = 0`. For a clock q let `E_q(n) = s` be the number of even
terms among `n, ..., T^(q-1)(n)`, at the positions
`p_0 < ... < p_(s-1)`, and put `x = 2/3` and

    S_q(n) = sum over j < s of 3^j x^(p_j),        F = n + 1 + S_q(n) = 2^q 3^(-(q-s)) (T^q(n) + 1).

The second equality is Lemma 1.1 of the proof of L13534. So F lies in
`2^q Z_(2)`, the rationals with odd denominator and numerator
divisible by `2^q`. Since `p_j >= j`, `0 <= S_q(n) <= 2^s - 1`.

**Statement.**

1. *The count.* For all integers `h, s >= 1`, the number `N_h(s)` of
   the `0 <= n < 2^h` with `E_(7h)(n) = s` is at most
   `(2^136 (s + 1)^2)^s`. The same bound holds for the number of the
   distinct values of `n + floor(S_(7h)(n))` over those n.
2. *A tilt that grows.* For every real `sigma > 2/7`, with
   `d = sigma - 2/7` and `c = d/(400 ln 2)`, and every integer
   `h >= max(2^1000, 2^(276/d), exp(sqrt(ln 3/c)))`, the sum of
   `h^(-sigma E_(7h)(n))` over the `0 <= n < 2^h` is at most
   `exp(-c (ln h)^2)`.

**Argument for 1.** Put `q = 7h`, `alpha = log2 3`, `t = h/s` and
`T_0 = 10^9`.

*Three easy ranges.* If `s >= h/2`, then `2^h <= 4^s`. If `s < h/2`,
the first h parities tell the starts apart, so `N_h(s)` is at most the
number of the words of h letters with at most s letters E, which is
at most `(e t)^s`. That is enough when `t < 2^120`, and when
`s log2(s + 2) > h/T_0`, where `e t < 3 T_0 (s + 1)`. So let
`t >= 2^120` and `s log2(s + 2) <= h/T_0`.

*Cells and components.* Put `w = floor(t/T_0)` and cut `[0, q)` into
cells of `w + 1` positions. The list of the cells of the s even
positions has at most `2^(35 s)` values; fix one. A **node** is a
partition of some of the indices `j < s` into d components. Each
component I has a base `L_j` for each of its indices, and on every
start of the node `p_j = L_j + t_I` for the j of I, with one shift
`0 <= t_I <= w`. Put `c_I = sum over j in I of 3^j x^(L_j)`. The
other indices have been absorbed: on every start of the node

    F = Y + sum over I of c_I x^(t_I),        Y an integer,        1 <= Y <= 2^h + 2^s - 1.

At the first node the components are the s single indices, `L_j` is
the first position of the cell of `p_j`, and `Y = n + 1`.

*The rank.* Give each start of a node the row `(Y, (x^(t_I))_I)`.
Any `d + 1` rows have determinant 0. Adding `c_I` times the column
of I to the first column makes that column F, so the determinant
lies in `2^q Z_(2)`. Its denominator divides `3^(d w)` and its
absolute value is at most `(d + 1)! 2^(h+1)`, and
`h + 1 + alpha d w + d log2(d + 1) < q`, because
`d w <= h/T_0` and `d log2(d + 1) <= h/T_0`. So the rows have rank
`r <= d`, and r independent rows with `r + 1` columns give integers
A and `b_I`, not all 0, with

    A Y + sum over I of b_I x^(t_I) = 0        on every start of the node,
    |A| <= 2^u,   |b_I| <= 2^(h+1+u),   u = alpha d w + d log2(d + 1).

*Two tests.* If `A = 0`, the least 2-adic valuation among the
`b_I x^(t_I)` is taken twice, so `t_I - t_J = v_2(b_J) - v_2(b_I)`
for some pair. If `A` is not 0, put `e_I = A c_I - b_I`. The sum of
the `e_I x^(t_I)` is `A F`. So either every `e_I x^(t_I)` lies in
`2^q A Z_(2)`, or the least valuation is taken twice and a pair has
`t_I - t_J = v_2(e_J) - v_2(e_I)`. The sum of the `b_I x^(t_I)` is
`-A Y`, so either every `v_3(b_I) - t_I` is at least `v_3(A)`, or a
pair has `t_I - t_J = v_3(b_I) - v_3(b_J)`. A pair with a fixed
difference of shifts is merged into one component, with new bases
and one shift in `[0, w]`. That is a child node with `d - 1`
components, and there are at most `d (d - 1)` such children.

*The last child.* On the starts that are left, A is not 0 and both
tests hold for every component. Suppose `d > 100 s/log2 t`, and let I
be a component with the fewest indices, `l <= s/d < (log2 t)/100` of
them. Put `a = |A|`, `S_I = c_I x^(t_I)` and
`y = -(b_I/A) x^(t_I)`. The first test says that `y + S_I` lies in
`2^q Z_(2)`. The positions of I are distinct and below q, so
`v_2(S_I) < q` and y is not 0. The second test gives
`v_3(b_I) >= t_I`, so `a y` is an integer, and
`1 <= |a y| <= 2^(h+1+u)`.

*A bound with either sign.* If `y + S_I` is not 0, then

    |y + S_I| >= |y| (1 + a 3^s)^(-l).

Indeed put `U_k = x^(-k) (y + sum of the 3^j x^(p_j) over the j of I
with p_j < k)`. The terms left out have valuation at least k, so
`a U_k` is an integer. `U_(k+1)` is `(3/2) U_k`, or
`(3/2)(U_k + 3^j)` when `k = p_j`. A partial sum that is 0 before a
later position p of I would give `y + S_I` the valuation `p < q`,
and one that is 0 after the last would give `y + S_I = 0`. So at
each `p_j` the integers `a U_k` and `a (U_k + 3^j)` are not 0, and
`|m| <= (1 + a 3^j) |m + a 3^j|` for such integers. Multiply.

*The two orders.* The argument of section 2 of the proof of L13534
now shows that `y + S_I = 0`. Its grid, in section 3 there, is
applied to the l positions of I with `Q = 2^20`: it gives
`m = 100 k <= 100 t^(1/5)`, labels `0 <= l_j <= m`,
`D = floor(q/m)` and `p_j = D l_j + r_j` with
`|r_j| <= R <= 2D/Q`. With `B = 6^R`, the polynomial `G` with the
coefficients `B 3^j x^(r_j)` at the degrees `l_j` has integer
coefficients at most `9^R 3^s`, and with `z = x^D` and the nonzero
integer `Z = B a y`,

    Z + a G(z) = B a (y + S_I)        lies in 2^(m D) Z_(2).

The pairs of that proof are built for `G`, at the orders `99m/100`
and m, and their first entries are multiplied by a. A value of a
pair at z that is not 0 is at least `2^(D M) 3^(-D k)` and at most
`4 |Z| a 2^K`, which gives the two bounds from above for the least
degree. Where that proof uses `Z + S(x) >= Z`, the bound with either
sign is used. The errors that enter are `log2 a` and
`l log2(1 + a 3^s)`. Both are below `10^(-8) m D`:
`l log2 a <= l u <= (alpha + 1) h/T_0`, and
`l (1 + alpha s) <= (1 + alpha) h (log2 t)/(100 t)`. With
`b/D <= 8/Q + 48 t^(-4/5)` for the height `b = 4R + 3s` of `G`, the
whole error is below `10^(-4) m D`, as that proof needs; and
`log2 |Z| <= h + 1 + u + (1 + alpha) R < 0.15 m D`, below its
`0.2001 m D`. Its contradiction between the two orders follows.

*Absorbing.* So `S_I = (b_I/A) x^(t_I)`. This is positive, it lies
in `Z[1/3]`, and its 3-adic valuation is at least 0. It is a positive
integer. Add it to Y and drop I: a child with `d - 1` components.

*The leaves.* A node with `d <= 100 s/log2 t` has at most
`(w + 1)^d <= 2^(100 s)` values of the shifts. For each, F is fixed
modulo `2^q`, and Y lies in an interval shorter than `2^q`, so F is
fixed, and with it `n + floor(S_q(n)) = floor(F) - 1`. That leaves
at most `2^s` starts. A node has at most `d (d - 1) + 1` children,
each with one component fewer, so a list of cells has at most
`(1 + s^2)^s` leaves. The product of `2^(35 s)`, `(1 + s^2)^s`,
`2^(100 s)` and `2^s` is the bound.

**Argument for 2.** Put `a_0 = 0` and
`a_(i+1) = ceil(alpha a_i) + h + 2`; then `a_3 <= 7h` for `h >= 9`.
For `3 <= s <= h` one of the three stretches `[a_i, a_(i+1))` has at
most `s/3` even terms.
[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|By clause (a) of L13536 (tier 0), the starts below `2^h` with one word on such a stretch and one number of even terms before it lie within `2^s - 1` of each other]].
There are 3 stretches, at most `s + 1` numbers, and at most
`(21 e h/s)^(s/3)` words. With statement 1,

    N_h(s) <= (2^138 min(s^2, (h/s)^(1/3)))^s <= (2^138 h^(2/7))^s,

since the two powers meet at `s = h^(1/7)`. By clause (b) of L13534
a positive start below `2^h` has `E_(7h) > (log2(7h))/100` once
`7h >= 2^1000`; the start 0 has `E_(7h) = 7h`; and the `s > h`
together add at most `2^h h^(-sigma h)`. For the h of the statement
`2^138 h^(-d) <= h^(-d/2) <= 1/2`, and the sum is at most
`3 exp(-2c (ln h)^2)`, which is at most `exp(-c (ln h)^2)`.

**What it says.** The count has no h in it: at the clock `7h` a
budget of s even steps is met by at most `(C s^2)^s` starts below
`2^h`, whatever h is. Clause (e) of L13536 has the sum of statement
2 at the tilt `h^(1/2)`. The stretches alone give every
`sigma > 1/3`, and the count lowers this to `2/7`.

**What it does not give.** A bound `C^s` with a fixed base, the
exponent `2/7` itself, a bound for the sum at a fixed tilt such as
`8/5` at the clock `7h`, and the linear floor. Statement 2 is for
the starts `n >= 0`: on `[-2^h, -1]` the start `-1` has no even
step, and the sum is at least 1.

**Standing.** *Report.* The second reader followed every step and
corrected two references of the working text to sections of the
proof of L13534, and the sign of one difference in the second test.
It counted every start at seven values of h up to 16; at
`h = 641, 1024, 2048` it listed every start with at most five even
steps among `7h`, none in `[0, 2^h)`; and it checked the bound with
either sign on signed
sums at five clocks. The two orders are those of the proof of
L13534, at tier 0, used with a bank of either sign; the author of
this page followed that use against sections 2 and 3 of that proof.
No record is filed.
