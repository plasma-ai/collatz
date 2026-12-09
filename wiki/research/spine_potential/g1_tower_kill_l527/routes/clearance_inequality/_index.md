---
name: research/spine_potential/g1_tower_kill_l527/routes/clearance_inequality
title: The clearance inequality on chains of pd anchors
desc: |
  The clearance inequality k log2(1 + q) <= 1.01 h + C (k + 1) on chains
  of successive pd anchors, which would give L527. Core plateau,
  doubling, thin-set, density, drift, and audit results are now proved
  and sharpened with zero imports on tier-0 cards L13619 (d^2 engine and
  theta-Holder scaling), L13620 (Omega(d^3) bits and cubic clearance/
  doubling on almost all words), and L13622 (thin-set 9764/10000 < 42/43,
  density error 9769/10000 < 43/44, 12 U^(H_2(p_0)), and full audit).
  The full inequality remains open.
tags: []
sources: []
status: open
created: 2026-12-04T01:49:07Z
updated: 2026-12-08T22:53:40Z
---

# The clearance inequality on chains of pd anchors

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**This page states one inequality on the anchors of a single orbit that
would give L527. The plateau, doubling, thin-set, density, single-orbit
drift, and finite-audit results of both reports are now proved,
generalized, and sharpened with zero corpus imports on tier-0 claim
cards
[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]],
[[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_index|L13620]],
and
[[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|L13622]].
The full clearance inequality on every orbit remains open.**

## The inequality

`T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for odd x, on the
positive integers. Write `x_t = T^t(x)` and `alpha = log2 3`. All
logarithms have base two unless `ln` is written.

- `a_t = v_2(x_t + 1)` is the depth at time t, `h_t = log2(x_t + 1)`
  the height, and `B_t = 3 a_t - 2t` the score.
- A time t is *present-dominated* (pd) when `B_t >= B_u` for every
  `u >= t`. Ties are allowed.
- An *anchor* is the first time of a maximal run of odd terms. An
  anchor c of depth `d = a_c` has the *exit* `e = c + d`, the first
  even time after it, and the *bank* `m = (x_c + 1) / 2^d`, an odd
  integer.

A *chain* is a list `c_0 < c_1 < ... < c_k`, with `k >= 1`, of
successive pd anchors of one orbit: each `c_(i+1)` is the first pd
anchor after `c_i`. For a chain put

    d_i = a_(c_i),    e_i = c_i + d_i,    G_i = c_(i+1) - e_i,
    Q_i = 3 d_(i+1) - 2 G_i,    q = min Q_i.

`G_i` is the length of the *stretch* from the exit to the next anchor
of the chain. The stretch can hold odd runs that are not in the chain.
`Q_i = B_(c_(i+1)) - B_(e_i)` is the *clearance* at the exit `e_i`.

**The clearance inequality.** There is an absolute constant C such
that, on the orbit of every positive integer and for every chain with
`q > 0`,

    k log2(1 + q) <= 1.01 h_(c_0) + C (k + 1).

It implies L527, as the next section shows, and
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 is an open claim of the corpus]].
So the corpus has no proof of the inequality. The two reports below
found no chain that violates it.

The clearance is the corpus's own.
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 (tier 0) defines the clearance at an exit and restates H1 as clearances that tend to infinity along pd anchors]],
and
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 (tier 0) has `Q_i > 0` for successive late pd anchors of an orbit with H1]].

## Why it would give L527

L527 says that no divergent orbit has H1, that is, depths that tend to
infinity along its pd times. Suppose an orbit has H1.

- An exit has depth 0, so no late exit is pd. Since
  `h_(t+1) <= h_t + alpha - 1` and `a_t <= h_t`, the score after a time
  s is at most `3 h_s - (5 - 3 alpha)(u - s) - 2s` at time u, which
  tends to minus infinity. So the score has a maximum over the times
  after an exit `e_i`, and that maximum is above the score of the
  exit, which is not pd. Its first maximiser is an anchor: an even
  time scores below the exit, and scores fall inside a run. That
  anchor is pd, and it is the next pd anchor `c_(i+1)`. So `Q_i > 0`.
- A time with u odd steps left in the run of `c_i` has the score
  `B_(e_i) + 5u`. It is pd exactly when `5u >= Q_i`. So the least depth
  at a pd time of that run is `ceil(Q_i / 5)`, and H1 forces `Q_i` to
  infinity.

Now fix `q_0`. Take a pd anchor `c_0` so late that every later clearance
exceeds `q_0`, and apply the inequality to the chains of k hops that
start at `c_0`. Dividing by k and letting k grow gives
`log2(1 + q_0) <= C`, which fails for large `q_0`. The same argument
works with any fixed function `w(q)` that tends to infinity in place of
`log2(1 + q)`.

The two facts on the clearance are clause (E) of L577 and the first
statement of L1453. The second reader of the first report below
checked the passage from the inequality to L527.

## Bank rows and the least start of a word

Both reports use the same exact rows. In `y = x + 1` an odd step is
`y -> 3y/2` and an even step is `y -> (y + 1)/2`. The run of `c_i`
ends at `y = 3^(d_i) m_i`. Number the positions of the stretch
`0, ..., G_i - 1`, let `o_i(s)` be the number of odd steps of the
stretch after position s, let `D_i` be the number of odd steps in
`[c_i, c_(i+1))`, and put `K_i = G_i + d_(i+1)`. Carrying the added
ones to the end of the stretch gives

    2^(K_i) m_(i+1) = 3^(D_i) m_i + A_i,
    A_i = sum over the even positions s of 2^s 3^(o_i(s)).

The first step of a stretch is even, so `A_i` is odd. With
`N = K_0 + ... + K_(k-1)` and `D = D_0 + ... + D_(k-1)`, composing the
rows gives

    2^N m_k = 3^D m_0 + V,
    V = sum_(i<k) 2^(K_0 + ... + K_(i-1)) 3^(D_(i+1) + ... + D_(k-1)) A_i.

The parity word of the chain and the exact depth of its last anchor
fix `m_0` modulo `2^(N+1)`. The least positive solution is the residue
`m_*` of `(2^N - V) 3^(-D)` modulo `2^(N+1)`, and the positive
solutions are `m_* + j 2^(N+1)` with `j >= 0`. For `j >= 1` the
inequality holds with `C = 0`: since
`1 + Q_i <= 3 d_(i+1) - 1 <= 2^(d_(i+1) + 1) <= 2^(K_i)`, one has
`k log2(1 + q) <= N < log2 m_0`. So the inequality is a statement
about the least start of each word.

## First report: plateaus of one depth, a doubling schedule, general chains

*Proved, generalized, and extended past `d^2` on tier-0 cards.*
[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619 (tier 0, zero imports)]]
formalizes the universal `d^2` plateau bound, the clearance range up to
`(2.02 alpha)^2 (d / log_2 d)^2`, the doubling-schedule threshold
`3 alpha^2 / 4`, and the exact `d = 12` witness, and generalizes the
mechanism to a Hoeffding-sharpened discrepancy-adaptive engine giving
`Omega(d^((1 + theta)/theta))`-bit entry heights under `theta`-Holder
local discrepancy.
[[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_index|L13620 (tier 0, zero imports)]]
shatters the `O(d^2)` barrier to `Omega(d^3)` bits
(`(alpha^3 / 486 - o(1)) d^3`) for all but an `exp(-Omega(d))` fraction
of plateau words, extending the clearance inequality to
`A_3 (d / log_2 d)^3` (`A_3 < (1.01 alpha / 2)^3`) and excluding
doubling schedules below `(7 alpha / 48)^3 d_n^3` almost surely. The
general-chain Evertse step below remains a report.

### One depth, free gaps

**Statement.** Let `d >= 6` and `a = floor(alpha d) - 2`. Let
`X_0, ..., X_k`, with `k >= 1`, be the values at `k + 1` consecutive
anchors of the orbit of a positive integer, where hop i has d odd
steps and then `a - d + b_i` even steps. Each `b_i` is 0 or 1 and is
free. The depth of `X_k` is free. Put `H = log2(X_0 + 1)`,
`lambda_i = alpha d - a - b_i` and
`Lambda = lambda_0 + ... + lambda_(k-1)`, so that `1 <= lambda_i < 3`
and `k <= Lambda < 3k`. Then, with an absolute constant c,

    H + Lambda >= (1 - c k^(-1/8)) (a + alpha d) sqrt(Lambda).        (1)

The bound is uniform in the depth, the bits, the last depth and the
integer. This is the setting of L13513: `X_0` is a follower of the
word `b_0 ... b_(k-1)`, and `Lambda` is that claim's `Lambda`.

**Consequence.** Suppose that `X_k` has depth d as well. For every
fixed `0 < A < (2.02 alpha)^2` there is `d_0(A)` such that the
clearance inequality holds with `C = 0` on these `k + 1` anchors
whenever `d >= d_0(A)` and `1 <= k <= A (d / log2 d)^2`. Here
`(2.02 alpha)^2 = 10.25...`. The pd property is not used.

**The hop.** Put `p = 2^a`, `R = 3^d`, `u = R - 2^d` and `v = u/R`, so
`0 < v < 1`. The d odd steps multiply `X_i + 1` by `R / 2^d`, and the
even steps divide the exit value by `2^(a - d + b_i)`. So

    p 2^(b_i) X_(i+1) = R X_i + u,        X_(i+1) = 2^(lambda_i) (X_i + v).

The inverse partial multipliers add up to at most 2, so
`2^Lambda X_0 <= X_k <= 2^Lambda (X_0 + 2)`.

**Two expansions of one anchor.** Fix `1 <= r <= k/2` and a time t
with `r <= t <= k - r`. Put `P_(t,j) = b_(t-j) + ... + b_(t-1)` and
`F_(t,j) = b_t + ... + b_(t+j-1)`. Run the hop r times from the past.
Then run its inverse, `X_i = (p 2^(b_i) / R) X_(i+1) - v`, r times from
the future:

    X_t = R^r X_(t-r) / (p^r 2^(P_(t,r))) + u sum_(j=1..r) R^(j-1) / (p^j 2^(P_(t,j))),
    X_t = p^r 2^(F_(t,r)) X_(t+r) / R^r - v sum_(j=0..r-1) p^j 2^(F_(t,j)) / R^j.

**One integer with two divisors.** Let `w_t` be integers, on a set of
such times, with

    sum_t w_t 2^(-P_(t,j)) = 0   for 1 <= j <= r,
    sum_t w_t 2^(F_(t,j)) = 0    for 0 <= j < r.

Then the toll terms cancel in both expansions of
`Z = sum_t w_t X_t`. The first expansion writes Z as `R^r` times a
rational whose denominator is a power of 2. The second writes Z as
`p^r` times a rational whose denominator is a power of 3. Z is an
integer, so `(p R)^r` divides Z. Each direction alone gives one of the
two divisors; the same weights on the same anchors give both.

**Weights by counting.** Take an integer `s >= 1`. Sample the time r,
and then each time at which the sum of the `lambda_i` since the last
sample first reaches s, up to `k - r`. Consecutive sampled values grow
by a factor of at least `2^s`. Each completed interval has a sum below
`s + 3`, and the two ends discard at most 6r. So the number n of
samples has `n <= k + 1` and `n s >= s (Lambda - 6r) / (s + 3)`. Give
each sample a coefficient in `{0, ..., 2^s - 1}`. After its
denominators are cleared, the row of index j has entries between 1 and
`2^j`, so it takes at most `(n + 1) 2^(s+j)` values. The indices of the
2r rows add up to `r^2`. So if

    n s > r^2 + 2r (s + log2(n + 1)),                                 (2)

two coefficient vectors have the same 2r row sums. Their difference w
is not zero, and `|w_t| < 2^s`.

**Z is neither zero nor large.** At the last sample with `w_t` not
zero the term is at least `X_t` in size. The earlier terms add up to
less than `X_t`, by the geometric series of ratio `2^(-s)`. So
`0 < |Z| <= 2^(s+1) X_k`. With the divisor `(p R)^r` and the bound on
`X_k`,

    H >= (a + alpha d) r - Lambda - s - 2.                            (3)

**The choice.** Take `s = ceil(k^(1/4))` and
`r = floor((1 - k^(-1/8)) sqrt(Lambda))`. For large k condition (2)
holds: `n s >= Lambda - O(k^(3/4))`, the right side of (2) exceeds
`r^2` by `O(k^(3/4))`, and `Lambda - r^2 >= k^(7/8)`. The second reader
found that `k >= 2^64` is enough. Then (3) is (1).

**The consequence.** With equal depths `Q_i = 5d - 2a - 2 b_i`, so
`q = (5 - 2 alpha) d + O(1)` and `log2(1 + q) = log2 d + O(1)`. By
(1), `1.01 H / k >= (2.02 alpha - o(1)) d / sqrt(k) - 3.03` as d and k
grow. For `k <= A (d / log2 d)^2` the right side is at least
`(2.02 alpha / sqrt(A) - o(1)) log2 d`, and the coefficient is above 1.
The finitely many small k are covered by `H >= d`.

**An exact example.** These figures are reported, were recomputed by
the second reader, and were not rerun for this page. At `d = 12` take
the 20 bits `01101001100101101001` in time order and the last depth 12.
Then `a = 17`, `N = 350`, the least bank has 350 bits and `q = 24`.
With `r = 2`, the combination `X_2 - X_4 - X_5 + X_6` cancels all four
rows. It is positive, has 370 bits, and its valuations at 2 and 3 are
34 and 24, exactly `2a` and `2d`. The difference `X_5 - X_2` cancels
the past rows only and has the valuations 17 and 24. The difference
`X_4 - X_2` cancels the future rows only and has the valuations 52 and
0. All 21 anchors are pd on the whole future of that orbit.

### A doubling schedule

**Statement.** Take the depths `d_n = 64 * 2^n` for `n >= 0`. At level
n take any number `L_n >= 1` of hops of depth `d_n` as above, with
every gap bit free; the last of them arrives at the first anchor of
depth `2 d_n`. Every positive integer that follows such an infinite
schedule has

    limsup L_n / d_n^2 >= 3 alpha^2 / 4 = 1.88407...

In particular `L_n = d_n^2` at every large level is impossible, for
every choice of the bits.

**What is excluded.** A follower would be a divergent orbit with H1.
The score falls from one anchor to the next: by
`3 (d_(i+1) - d_i) - 2 (a + b_i)`, which is negative inside a level
and at most `-(2 alpha - 3) d_i + 6 < 0` at a change of level, since
`3^12 > 2^19` and `d_i >= 64`. So every anchor is pd on the whole
future, `Q_i >= (5 - 2 alpha) d_i` tends to infinity, and every pd
time has depth at least `ceil(Q_i / 5)`. The anchor values at least
double at each hop, and inside a hop the least value is at an end. For
`L_n = d_n^2` the entry heights are of the order of `d_n^2`: the depth
is of the order of the square root of the height.

**Argument.** Let `H_n` be the height at the first anchor of level n
and `Lambda_n` the sum of that level. The hop in `Y = X + 1` gives
`0 <= 2^(-Lambda) Y_k - Y_0 < 1`, so

    | H_(n+1) - H_n - Lambda_n | <= 1.                                (4)

The error is one unit for a whole level, whatever `L_n`. Put
`E = limsup Lambda_n / d_n^2`.

- **`E` finite.** Summing (4), with
  `sum_(j<n) d_j^2 / d_n^2 < 1/3`, gives `limsup H_n / d_n^2 <= E/3`.
- **`0 < E < infinity`.** Along a subsequence with
  `Lambda_n / d_n^2 -> E` the lengths `L_n` tend to infinity, so (1)
  applies and gives `E/3 >= 2 alpha sqrt(E) - E`. That is
  `E >= 9 alpha^2 / 4` when E is not zero.
- **`E = 0`.** Then `H_n` and `Lambda_n` are `o(d_n^2)`. When `L_n` is
  above a fixed bound, (1) gives
  `H_n >= d_n sqrt(Lambda_n) - Lambda_n >= d_n sqrt(Lambda_n) / 2` for
  large n. When it is not, `Lambda_n` is bounded and `H_n >= d_n`. So
  `Lambda_n <= C_1 (H_n / d_n)^2` in both cases. By (4),
  `H_(n+1) / H_n <= 1 + C_1 H_n / d_n^2 + 1/H_n <= 3/2` for large n.
  This contradicts `H_n >= d_n = 64 * 2^n`. So this case does not
  occur.
- **`E` infinite.** Then the statement holds at once.

Since `Lambda_n < 3 L_n`, `limsup L_n / d_n^2 >= E/3`, which gives the
statement.

**What the corpus already holds.** Bounds of the order of `d^2` bits
for every word of one depth are claims of the corpus.
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (a), at tier 0, gives `log X > 4 (k - d)` for every follower of every word of `k <= a^2/8` blocks]],
and
[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514 (a), at tier 0, gives about `a^2` bits for every word with enough blocks, of the order of `d^2`]].
Bound (3) is at most `(a + alpha d)^2 / 4`, about `a^2` bits,
whatever the prefix: the same order. The case `L_n = d_n^2` of the
schedule also follows from L13513 (a), with a weaker constant: by (4)
the entry height of level n is below `d_n^2 + n + H_0`, while clause
(a) at `floor(a^2 / 8)` blocks, once `d_n >= 2^14`, asks for more than
`(alpha^2 / 2) d_n^2 - O(d_n)`, and `alpha^2 / 2 = 1.25...`. What this
report adds to those claims is the
constant `3 alpha^2 / 4`, the passage to the clearance inequality, and
the two statements on general chains below.

### General chains

**A contracting prefix pays.** For every chain and every `1 <= j <= k`
with positive clearances,

    h_(c_0) >= d_j + (c_j - c_0) - alpha (D_0 + ... + D_(j-1)) - err_j,
    err_j = (3 / ln 2) sum_(i<j) 2^(-Q_i / 3).                        (5)

*Argument.* Over the first j hops the height changes by
`alpha (D_0 + ... + D_(j-1)) - (c_j - c_0) + J`, where J is the sum of
`log2(1 + 1/(x_t + 1))` over the even steps. Every even step lies in a
stretch. At distance n before `c_(i+1)` the height is at least
`d_(i+1) - (alpha - 1) n`, because a step raises the height by at most
`alpha - 1`. So stretch i gives J at most

    (2^(-d_(i+1)) / ln 2) sum_(n=1..G_i) (3/2)^n
        < (3 / ln 2) 2^(-Q_i / 3) 2^((alpha - 1 - 2/3) G_i)
        <= (3 / ln 2) 2^(-Q_i / 3),

by `3^3 < 2^5`. Then use `h_(c_j) >= d_j`.

So the clearance inequality holds, with one absolute C, on every chain
that has a prefix with
`d_j + (c_j - c_0) - alpha (D_0 + ... + D_(j-1)) >= k log2(1 + q) / 1.01`.
The error term costs at most `3.03 k / ln 2`. A chain whose every
prefix expands is the case this leaves.

**Few hops against the clearance.** For every fixed `A > 0` there is
`q_0(A)` such that the clearance inequality holds with `C = 0` on
every chain with `k log2(1 + q) <= A q` and `q >= q_0(A)`. The stretches
are free. The threshold `q_0(A)` is not effective.

*Argument.* Use the first r hops, with r fixed. The composed row has
`r + 1` positive integer terms on the right, and its left side is
`2^(N_r) m_r` with `N_r = K_0 + ... + K_(r-1)` and `m_r` odd.
[[../library/evertse_1984_sums_of_s_units/_index|Theorem 2 of Evertse's 1984 paper on sums of S-units]],
over the rationals at the places infinity, 2 and 3, with exponent
`0.01`, read at the place 2, applies: every subsum is positive, the
largest 2-adic norm of a term is 1, and the parts of the terms prime to
6 have product at most `m_0 A_0 ... A_(r-1)`. It gives

    N_r <= log2 m_0 + sum_(i<r) log2 A_i + 0.01 log2(2^(N_r) m_r) + c_r,

with a constant `c_r` that the theorem does not make explicit. This is
the use that
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 (tier 0) makes of the same theorem for a fixed number of anchors]].
Now `log2 A_i <= alpha G_i`, and the height gives
`log2(2^(N_r) m_r) <= log2 m_0 + alpha (N_r + d_0)`. With
`S_r = Q_0 + ... + Q_(r-1) = 3 N_r - 5 (G_0 + ... + G_(r-1))` and
`N_r >= S_r / 3`,

    1.01 h_(c_0) + c_r >= (1 - 0.61 alpha) N_r + (alpha / 5) S_r
                       >= ((1 - 0.01 alpha) / 3) r q.

Here `1 - 0.61 alpha > 0` by `3^5 < 2^8`. Choose
`r > 3A / (1 - 0.01 alpha)` before q grows; the slack absorbs `c_r`
when `k >= r`. When `k < r`, pd at `c_0` gives `q <= Q_0 <= 5 d_0`, and
`h_(c_0) >= d_0`, so `k log2(1 + q) < r log2(1 + q) <= 1.01 q / 5`
for large q, which is at most `1.01 h_(c_0)`.

So a family of chains on which the excess
`(k log2(1 + q) - 1.01 h_(c_0)) / (k + 1)` is unbounded must have
`q -> infinity`, `k log2(1 + q) / q -> infinity` and
`h_(c_0) / q -> infinity`.

### The inequality fails for positive rationals

For `d >= 2` put

    X = (3^d - 2^d) / (4^d - 3^d).

X is positive, its denominator is odd, and
`X + 1 = 2^d (2^d - 1) / (4^d - 3^d)`. After d odd steps the value is
`2^d X`, and d even steps return to X. So the word `1^d 0^d` repeats
for ever from X. Every anchor is pd on the whole future and every
clearance is `3d - 2d = d`. With k growing at a fixed d, the
inequality would need `C >= log2(1 + d)`. So no absolute C serves the
positive rationals with odd denominator: a proof must use that the
start is an integer.

For rationals with one fixed odd denominator g, bound (1) holds with
the loss `log2 g`, and so does the exclusion of the doubling schedule.
A general 2-adic integer follows every such word and has no height.
The step that fails for it is `(p R)^r <= |Z|`, which needs an
ordinary integer that is not zero.

### Where this argument stops

- **A ceiling of the order of `d^2`.** Condition (2) forces
  `r^2 < Lambda`, so the right side of (3) is at most
  `(a + alpha d) sqrt(Lambda) - Lambda`, and that is at most
  `(a + alpha d)^2 / 4`, whatever the prefix. At
  `k = 2^(d-6)` hops, the length of a plateau of the
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|logarithmic-depth family]],
  the term `Lambda >= k` that (3) subtracts is far larger. Starting
  again at a later anchor bounds the height of another integer.
- **One depth only.** For general pd hops the coefficients p, R and u
  of the two expansions change from hop to hop.
- **No help from sums of smooth numbers alone.**
  [[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457 (tier 0) shows that positive sums of few terms `2^a 3^b` can equal a power of 2]],
  so an error that is linear in the number of terms cannot come from
  the terms being smooth. It has to come from the order of the
  exponents along the orbit.
- **A statement left for the logarithmic-depth family.** The same
  write-up argues that a surplus on the least bank of every plateau of
  that family would exclude it, and leaves the surplus open. That
  statement belongs with that family and is not restated here.

## Second report: almost every start, and one estimate on a single orbit

*Proved, audited, and sharpened on tier-0 card.*
[[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|L13622 (tier 0, zero imports)]]
independently proves and more than doubles the power savings of this
section using an explicit 81-entry integer Lyapunov vector mod 81
(`eta_81 = 0.08122334... > 812/10000`) and exact exit-weighted piece
sums: thin-set exponent `9764/10000 < 42/43` (sharpening `95/96`),
uniform chain-density error `9769/10000 < 43/44` (sharpening `96/97`),
finite-segment occupation `A(U) <= 12 U^(H_2(p_0)) <= 12 U^(19/20)`
(sharpening `39/40`) with explicit single-orbit drift bound, and exact
recomputation of `p_64`, `[601, 33, 1]` on `x <= 131072`, the
`(p = 3, r = 2, a = 535)` least-start witness (full simulation to `1`),
and literal signed sums `10^9 B_(2,7) = 20287158.93... > 0` and
`10^9 B_(3,7) = -6917603.25... < 0` at `Y = 2^17`. The summary below
preserves the original mod-9 (`95/96`, `96/97`, `39/40`) exposition.

### The inequality outside a thin set of starts

**Statement.** Say that an odd x *begins* a chain when the chain has
`c_0 = 0` on the orbit of x. There is an absolute K such that, for
every `X >= 2`, at most `K X^(95/96)` positive integers `x <= X` begin
a chain with

    q >= 64    and    k log2(1 + q) > 1.01 log2(x + 1).               (6)

For every other start the clearance inequality holds with `C = 6` on
all the chains that begin there, because `log2(1 + q) <= 6` when
`q < 64`. The count in the argument also admits chains whose anchors were
not tested for pd.

**What it does not give.** The statement counts starts. It gives no
bound on how many anchors of one orbit lie in the exceptional set. By
the section "Why it would give L527", on an orbit with H1 every late
pd anchor lies in that set. So the statement does not bear on L527.

**A count of deep future times.** For real `u >= 0` and an integer
`t >= 0`,

    #{1 <= n <= X : 3 v_2(T^t(n) + 1) - 2t >= u}
        <= 32 e^3 (X + 1) (t + 1) 2^(-u/3 - t/16).                    (7)

*Argument.* Give each inverse path of length t that ends at z the
weight `3^o`, with o its number of odd forward steps, and let `W_t(z)`
be the total weight. Then `W_0 = 1` and
`W_(t+1)(z) = W_t(2z) + 3 W_t((2z - 1)/3)`, the second term only when z
is 2 modulo 3. Let f take the values 1, 5, 15, 1, 11, 3, 1, 1, 32 at
the residues 0 to 8 modulo 9. For each residue, `f(2z)` plus, when z
is 2 modulo 3, 3 times the largest value of f at the three possible
residues of `(2z - 1)/3`, is at most `(97/32) f(z)`. These are nine
comparisons. So
`W_t(z) <= 32 (97/32)^t`, and at most `32 (97/32)^t 3^(-o)` inverse
paths with o odd steps end at z. Next put `y_j = T^j(n) + 1` and
`d = ceil((2t + u)/3)`. On the event of (7), `y_t` is a positive
multiple of `2^d`. Since `y_(j+1) <= 3 y_j / 2` and `d >= 2t/3`, the
sum of `1/y_j` over `j < t` is at most 3, so
`y_t <= e^3 (X + 1) 3^o 2^(-t)`. That leaves at most
`e^3 (X + 1) 3^o 2^(-t-d)` values of `y_t` with o odd steps. The
product of the two counts has no `3^o`. Summing over `0 <= o <= t`
gives (7), because `(97/32)^48 < 2^77`.

**The argument for the statement, with the exponent 99/100.** Work on the
shell `B - 1 < log2(x + 1) <= B`. The first B parity letters fix x
modulo `2^B`, so each word of B letters comes from at most one x of
the shell. For `q >= 64`, `log2(1 + q) <= q/6`. So a chain as in (6)
has

    e_k >= d_1 + ... + d_k >= k q / 3 >= 2 k log2(1 + q) > 2.02 h_0 >= B:

one of its exits is at or beyond B. A word that ends at an exit is
`d_0` ones followed by pieces, each made of G letters and then d ones
with `3d - 2G >= 64`. Allow every one of the `2^G` stretches. With the
weight `2^(-2/3)` per letter, the pieces have total weight

    sum over G, d >= 1 with 3d - 2G >= 64 of 2^(G - (2/3)(G + d))
        <= 2^(-64/5) (sum_(j>=1) 2^(-j/15))^2 < 1,

since `G - (2/3)(G + d) = -(G + d)/15 - (3d - 2G)/5`. So at most
`K_0 2^(2r/3)` such words have length r. Three cases remain.

- **An exit at `3B/100 <= r <= B`.** Fill the other `B - r` letters
  freely. The sum over r is `O(2^(0.99 B))`.
- **No such exit, and a short gap.** Either `e_0 > B` and the B
  letters are all ones, or B lies between an exit `r = e_i < 0.03 B`
  and the next exit. If `G_i < 0.94 B`, the next run starts before
  `0.97 B` and its ones fill the rest. That is at most
  `2^(0.97 B + 1)` starts.
- **No such exit, and a gap `G_i >= 0.94 B`.** The value at the early
  exit is at most `2^B (3/2)^r`. From it the time `t = G_i` has the
  event of (7) with `u = 64`. Each value at time r comes from at most
  `2^r` starts. Summing (7) over `t >= 0.94 B` and `r < 0.03 B` gives
  `O((1 + B) 2^B 3^(0.03 B) 2^(-0.94 B / 16))`, which is
  `O(2^(0.99 B))` because `0.94/16 - 0.03 alpha > 0.01075`.

Summing the shells gives `O(X^(99/100))`. The exponent `95/96` comes
from the finer version of the same three cases that the next
subsection uses.

### The density of the starts of chains

**Statement.** For integers `u >= 64` and `r >= 1` let `C_r(u)` be
the set of the x that begin a chain of r hops with `q >= u`. It has a
natural density `f_r(u)`, and

    #{x <= X : x in C_r(u)} = X f_r(u) + O(X^(96/97)),

with one absolute constant for all r, u and `X >= 2`. After any fixed
genuine prefix whose last anchor has depth d, the conditional density
of one more hop with clearance at least u is exactly

    pi_d(u) = (p_u - p_(5d+1)) / (1 - p_(5d+1)).

Here `p_v` is the probability that the exit maximum is at least v for
independent fair parity letters. Uniformly in r,
`f_(r+1)(u) / f_r(u) = p_u (1 + O(2^(-2u/9)))`, and
`c^(r+1) 2^(-u/5 - r u/3) <= f_r(u) <= C^(r+1) 2^(-u/5 - r u/3)` with
absolute `c, C > 0`.

**The exit law.** Take independent fair letters after an even letter
at time 0. Let `a_t` be the number of odd letters from t to the end of
its run, and 0 at an even letter. Put
`M = max over t >= 0 of (3 a_t - 2t)` and `p_v = P(M >= v)`. With
`b_t = ceil((v + 2t)/3)`, the event `M >= v` is the union over
`t >= 1` of the events "a run starts at t and has at least `b_t` odd
letters". So

    S_v - S_v^2 / 2 <= p_v <= S_v,     S_v = 2^(-b_1) + (1/2) sum_(t>=2) 2^(-b_t).

The lower bound is the first two terms of inclusion and exclusion: two
of the events are independent or exclude each other. For
`v = 3a, 3a + 1, 3a + 2` the value of `2^a S_v` is 11/12, 5/6 and
13/24. So `p_v` is of the order of `2^(-v/3)`.

**The conditional law.** Fix a finite prefix through the exit letter
of its last anchor, of depth d, whose anchors are successive pd
anchors when scores are compared inside the prefix. The last anchor
scores 5d above its exit. So the prefix is a chain for the whole
future exactly when `M <= 5d` at that exit. In that case a new
positive exit maximum is first attained at the next pd anchor. This
gives `pi_d(u)` for `u <= 5d`. The events of two different genuine
prefixes of r hops exclude each other, since the infinite word fixes
the maximising times. Every last depth is at least
`ceil((u + 2)/3)`, which gives the uniform estimate of the ratio.

**From fair letters to integers.** There is a rule that reads only the
first B parity letters of x, that is x modulo `2^B`, and decides
membership of `C_r(u)`. It reads the first depth, then at each
selected exit before `B/32` it looks for the first maximiser of the
score at relative times below `15B/16`; it answers no if a run passes
the letters it has or a selected exit reaches `B/32`. It can differ
from the true decision in three events only.

- **A complete word that ends at an exit in `[B/32, B]`.** By the
  count `K_0 2^(2n/3)` of such words this is a fraction
  `O(2^(-B/96))` of the words of B letters.
- **A run that passes the letters read.** Then the last
  `B/32 - O(1)` letters are ones.
- **A score that is not negative at a relative time
  `t >= 15B/16` after an exit `b < B/32`.** Apply (7) with `u = 0` to
  the values at the exit, which are at most `(X + 1)(3/2)^b`, and sum
  over the at most `K_0 2^(2b/3)` words. The bound is
  `O(X 2^(-B/96))`, because `15/256 - (alpha - 1/3)/32 > 1/96`.

A bounded function of x modulo `2^B`, summed over `x <= X`, differs
from X times its mean over fair letters by `O(2^B)`. Taking
`B = floor((96/97) log2 X)` gives the count. The same three events,
applied on each shell with `X = 2^B`, give the exponent `95/96` of
the thin set.

**Reported checks.** A finite enumeration, a dynamic program on run
lengths and an exact recursion for `p_v` agree, and enclose
`397364298 <= 10^15 p_64 <= 397364299`. Among the starts up to 131072
there are 601, 33 and 1 chains of one, two and three hops at the
threshold 13.

### One estimate on a single orbit

**Statement.** Take a chain whose states at the times of
`[c_0, c_k)` are distinct positive integers, with least clearance q.
Let J be the sum of `log2(1 + 1/(x_t + 1))` over the even times t of
that interval. Then, with an absolute K,

    0 < J <= K (1 + q) 2^(-q/3).                                      (8)

The bound does not depend on the number of hops. It holds on every
chain of a divergent orbit, and on every chain that ends before the
first repeat of any orbit. J is the whole real error of the chain:
`V / (3^D m_0) = 2^J - 1`, with V and D as in the bank rows. The same
bound holds for the sum over any subset of the hops.

**Argument.**

- **Even times see a deep future.** An even time s of the interval
  lies in the stretch after some exit `e_i`. The next anchor of the
  chain is at a distance `t >= 1` with
  `3 a_(s+t) - 2t = Q_i + 2 (s - e_i) >= q`. Summing (7) over
  `t >= 1`, the number of distinct such values at most U is of the
  order of `(U + 1) 2^(-q/3)` at most.
- **Few small states.** Let `A(U)` be the number of states of the
  interval that are at most U. Then `A(U) = O(U^(39/40))`. Take
  `L = floor(log2 U)`. At most L of the shifted times `t + L` leave
  the interval. Among the others with `x_t <= U`, at most `A(U/3)`
  have `x_(t+L) < U/3`. For the rest, the word of length L has o odd
  letters with `3^(o+2) > U`, because `x_(t+L) < 3^(o+1)`. Each word
  occurs for at most two values up to U. Since `o > 5L/8 - 2`, there
  are at most `4 * 3^L 2^(-5L/8) <= 4 U^(39/40)` such words. So
  `A(U) <= A(U/3) + O(1 + log U + U^(39/40))`, and iterating gives the
  bound.
- **Shell by shell.** The even times with
  `2^b <= x_t + 1 < 2^(b+1)` give J at most
  `O(min(2^(-q/3), 2^(-b/40)))`. Use the first bound for
  `b <= ceil(40 q / 3)` and the second after it.

[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0) has a stronger count of the small states of a whole divergent orbit]];
the count above is for a finite segment, so (8) also holds before a
first repeat.

**What (8) gives.** For a set S of hops of the chain let `D_S` be its
number of odd steps, `N_S` its number of steps and `R_S` the product
of its bank ratios `m_(i+1) / m_i`. Then
`log2 R_S = alpha D_S - N_S + J_S` with `0 <= J_S <= K (1 + q) 2^(-q/3)`.
So two sets of hops with the same product of bank ratios have clocks
that nearly agree:
`|alpha (D_S - D_S') - (N_S - N_S')| <= K (1 + q) 2^(-q/3)`.

### Why a density statement does not pass to one orbit

**Statement.** Put `s = 1.01`. For every `p >= 3` and `r >= 1` there
is a chain of r hops with least clearance `3p - 2` on the orbit of a
positive integer x such that:

- x is the least positive start of the parity word of that chain;
- among all the positive starts of that word, x carries at least the
  fraction `1 / (1 + zeta(s) (2 * 3^(p r))^(-s))` of the total of
  the weights `(x + 1)^(-s)`;
- the chain goes on: its next hop is genuine and has clearance at
  least `3p - 2`.

So, with p and r growing, a start that carries nearly all the weight
of its word does continue. The conditional density `pi_d(u)`, which is
of the order of `2^(-u/3)`, is a limit over all the starts of a word
and says nothing of the least one.

**Construction.** Use r anchors of depth p with one even step between
them, and then `g = 3a - 2p` even steps to a deep anchor, of value
`2^(2a-1) - 1`, for a large odd a to be chosen. The first rows are
`2^(p+1) m_(i+1) = 3^p m_i + 1`, with clearance `3p - 2`, and they put
`m_(r-1)` in one class A modulo `3^(p(r-1))`. The last hop has
clearance `3 (2a - 1) - 2g = 4p - 3` and needs
`3^p m_(r-1) = 2^g (2^(2a-1) - 1) + 1`. With `z = 2^a` this is

    z^5 - 2 z^3 + 2^(2p+1) (1 - 3^p A) = 0   modulo 3^(p r).

It has the root `-1` modulo 3 with a derivative that is not zero, so
it has one root modulo every power of 3. Since 2 generates the units
modulo `3^(p r)`, the root fixes one odd class of a modulo
`2 * 3^(p r - 1)`. Ask also that `9^a = -7` modulo `2^(p+5)`, which
fixes an odd class of a modulo `2^(p+2)`. The two conditions agree
modulo 2, so arbitrarily large a exist.

*Why the chain is genuine.* At the exit of the deep anchor the value
plus one is `3^(2a-1)`, and every later score is at most
`3 alpha (2a - 1) < 5 (2a - 1)` above the exit. So the deep anchor is
pd on the whole future. The anchor before it is pd because
`4p - 3 <= 5p` and its gap is all even, and so on backwards.

*Why it goes on.* After that exit the next three letters are
even, odd, even, and they lead to `(9^a - 1)/8`, of depth at least
`p + 2`. So the exit maximum is at least `3 (p + 2) - 6 = 3p`.

*Why x carries the weight.* The bank of the deep anchor is 1, so
`2^N = 3^(p r) m_0 + V` with `V > 0`. So `m_0 < 2^N / 3^(p r)` is the
least bank of its class modulo `2^(N+1)`, and the other starts weigh
at most `zeta(s) (m_0 / 2^(N+1))^s` times as much as x.

**An exact instance (reported).** With `p = 3`, `r = 2` and
`a = 535`: `N = 2672`, the least bank has 2663 bits, and the next
exit has clearance 12, attained three steps after it.

**A second obstruction.** A count that contracts from one anchor to
the next on arbitrary sets of last banks is false. For k hops of depth
d with one even step each, `2^(d+1) m_(i+1) = 3^d m_i + 1`, take the
set that holds the one bank `m_k`: its preimage holds `m_0`, and
`m_k / m_0 > (3^d / 2^(d+1))^k`. The start pays all the same, since
`2^((d+1) k)` divides `(3^d - 2^(d+1)) m_0 + 1`.

### What would suffice

Put `s = 1.01`, `theta = 96/97`, and for `k >= 2`

    Z_k(u) = sum over x in C_k(u) of (x + 1)^(-s),
    G_(r,u)(x) = 1[x in C_(r+1)(u)] - 1[x in C_r(u)] pi_(d_r(x))(u),
    B_(k,u) = sum over x + 1 <= Y of (x + 1)^(-s) G_(k-1,u)(x),
    Y = (1 + u)^(k / (s - theta)).

Here `d_r(x)` is the depth of the last anchor of the chain of r hops
that x begins.

**Open statement.** There is an absolute A with
`B_(k,u) <= (A / (1 + u))^k` for every large u and every `k >= 2`.

**It would give the clearance inequality.** Over fair letters
`G_(r,u)` has mean zero on every genuine prefix of r hops, so
[[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|L13622 (b)(ii) (tier 0)]]
now supplies the depth-weighted bound directly:
`| sum_(x <= X) G_(r,u)(x) | = O(X^(9769/10000))` uniformly for `u >= 64`
and `r >= 1` (sharpening the reported `96/97` exponent via the `[0, 1]`
prefix-measurable weight `pi_(d_r(x))(u)`). By partial summation the
part of the weighted sum with `x + 1 > Y` is `O((1 + u)^(-k))` (taking
`theta = 9769/10000` or `96/97`). With
`pi_d(u) <= p_u` this gives
`Z_k <= p_u Z_(k-1) + (A' / (1 + u))^k`. Since `(1 + u) p_u` is
bounded and `Z_1(u) <= zeta(s) 2^(-s ceil(u/5))`, induction gives
`Z_k(u) <= (A'' / (1 + u))^k`. One term of `Z_k(q)` is the clearance
inequality at its chain, with the coefficient `1.01` and
`C = log2 A''`. The values of q below the range of the statement
cost a constant for each hop.

**Why the sign matters.** `B_(k,u)` keeps the negative terms of the
prefixes that do not go on. A positive bound prefix by prefix would
contradict the construction above. The write-up reduces `B_(k,u)`
further, to a sum over the first exits `z + 1 = 3^a M` in a stated
range; that form is not restated here. It reports both signs on small
cases: at the cap `Y = 2^17` and `u = 7`, the sum times `10^9` lies in
`[20401278, 20401279]` for one hop and in `[-6640171, -6640170]` for
two.

**Where it stops.** Neither the power saving of the count nor the
bound (8) gives the sign or the size of `B_(k,u)` on its range. The
clearance inequality on every orbit, and L527, stay open.
