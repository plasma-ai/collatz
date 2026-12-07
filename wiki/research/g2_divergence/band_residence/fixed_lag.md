---
name: research/g2_divergence/band_residence/fixed_lag
title: Width eight at a fixed lag and two limits of local tests
desc: |
  Width eight at a fixed lag and two limits of local tests. Report (a)
  is proved in parametric form on L13617 and sharpened unconditionally
  via L13632 (beta = 9219/10000) on tier-0 card L13635 to omega =
  10000/19219 > 13/25, tau = 14219/19219 < 37/50, and lag floor
  50000/2556127 = 0.0195608434... . The finite facts, primitive
  (B_12, B_17) factorization, exhaustive uniqueness, and 120-site vs
  121-site counts of reports (b)-(c) are certified on L13618.
tags: []
sources: []
created: 2026-12-04T02:40:55Z
updated: 2026-12-07T12:19:40Z
---

# Width eight at a fixed lag and two limits of local tests

[[research/g2_divergence/band_residence/_index|..]]

***

**This page holds three reports from one text. Report (a) is proved in
parametric form on
[[theory/g2_divergence/L13617_parametric_fixed_lag_return/_index|L13617 (tier 0)]]
and sharpened unconditionally via `L13632` (`beta = 9219/10000`) on
[[theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/_index|L13635 (tier 0)]]
(`omega = 10000/19219 > 13/25`, `tau = 14219/19219 < 37/50`), and the
finite constructions, primitive `(B_12, B_17)` factorization, exhaustive
uniqueness, and 120-site versus 121-site record counts of reports (b)
and (c) are certified on
[[theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/_index|L13618 (tier 0)]].
No bound at one lag is proved.**
[[research/g2_divergence/band_residence/_index|The index of this folder has the notation, what the corpus proves, and what a report is here]].

## Width eight at a fixed lag, and two limits of local tests

This section has three reports from one text. Report (a) turns a
witness on a divergent orbit into many values of the orbit, at one
height, that come back near themselves after one common number of odd
steps. Reports (b) and (c) are constructions on positive integers. They
show what a test on a few paths, and a test on short windows, cannot
exclude.

**Notation of this section.** Let `z_0, z_1, ...` be an orbit of O, so
that `z_(t+h) = O^h(z_t)`. For `h >= 0` put

    S(t, h) = e(z_t) + ... + e(z_(t+h-1)),
    B(t, h) = sum over 0 <= i < h of log2(1 + 1/(3 z_(t+i))).

Here h is a **lag**, `S(t, h)` is the **halving sum** of the h steps
from `z_t`, and `B(t, h) >= 0` is their **drift**. The product of the
ratios `z_(i+1)/z_i = (3 + 1/z_i)/2^(e(z_i))` gives

    log2(z_(t+h) / z_t) = h alpha - S(t, h) + B(t, h).            (F1)

For a path and a band system of width 8, the labels `b_i` are those of
[[research/g2_divergence/band_residence/_index|the Notation section of the index of this folder, which fixes the odd map, bands and labels]],
with `b_i = 0` when `z_i` is outside U. As in
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_proof|section 2 of L13504's proof page, which defines the tolls, the integers v_i and the advances]],
the **toll** is `t_i = 2^(2 - b_i)`, the **normalized integer** is
`v_i = t_i z_i`, and the **advance** is `a_i = e_i - b_i + b_(i+1)`.
On every step `2^(a_i) v_(i+1) = 3 v_i + t_i`. Since `z_i` is odd,
`t_i = 2^(v2(v_i))`: a normalized integer determines its toll. If `z_i`
lies in the band `[L, 8L)` then `4L <= v_i < 8L`.

A **dyadic scale** is a power of two Y. A value z is **at scale Y**
when `Y <= z < 2Y`, and the **native clock** of the scale is
`n = ceil(log3(8Y))`. The **halves** of `[Y, 2Y)` are the intervals
`[Y, sqrt(2) Y)` and `[sqrt(2) Y, 2Y)`.

A **window** of radius m is a path `z_(-m), ..., z_m`. Its **center**
is `z_0`, and its **positions** are the indices `-m <= i <= m`. The
window of radius m of a value `z_t` of an orbit is the path
`z_(t-m), ..., z_(t+m)`; its position i holds `z_(t+i)`. The source
calls a position a cut. On this page a cut is a phase, as in section 3
of L13504's proof page.

A **clean list** of length m is the list of advances

    a_i(phi) = floor(phi + (i+1) alpha) - floor(phi + i alpha)

for `0 <= i < m`, of a phase `phi`. These are the advances of a record
of length m in section 3 of L13504's proof page. Each is 1 or 2, and
no two consecutive ones are 1, because `2 alpha > 3`. At width eight
every cap is 2, so a **word** of the list is a choice of labels in
`{0, 1, 2}` with `b_(i+1) < b_i + a_i`: a label may stay, may fall,
and may rise by one at an advance 2.

The constants are

    beta  = H2(p)        = 0.9499555271...,
    omega = 1/(1 + beta) = 0.5128322087...,
    tau   = 1 - omega/2  = 0.7435838956...,
    kappa = 13.3,

so that `(1 - omega)/beta = omega`. As elsewhere in this folder,
`d_8 = 354/(360 alpha) = 0.6204142576...`. In this section `o(1)`
stands for a quantity that tends to 0 as X grows along the witness, or
as Y grows in (c). It may depend on the witness and on the fixed
parameters.

### (a) A witness has many centers at one lag

**Statement.** Let a witness lie on a divergent orbit of O, that is, on
the odd values of a divergent orbit of T. Then for each X of the
witness there are a dyadic scale Y with `X^(1/4)/2 < Y <= X`, integers
`h >= 1` and s, and at least `N^(1 - o(1))` values z of the stretch
with the following properties.

- z and `O^h(z)` lie in one half of `[Y, 2Y)`.
- The halving sum of the h steps from z is s. It is the same for
  every z.
- `h <= N^(omega + o(1))` and `|h alpha - s| <= N^(-omega + o(1))`.

Moreover, for each of these z,

    0 <= O^h(z) - (3^h / 2^s) z <= Y N^(-omega + o(1)),
    0 <  |O^h(z) - z|           <= Y N^(-omega + o(1)).

Since `N >= c sqrt(X)` and `Y <= X`, this gives at least
`Y^(1/2 - o(1))` distinct values z in `[Y, 2Y)`, with one common lag h
and one common halving sum s, such that

    0 < |O^h(z) - z| <= Y^(tau + o(1)),    tau = 0.7435838956...

The scales Y are unbounded as X grows.

*Tier-0 proof and dual-spectral sharpening on file.*
[[theory/g2_divergence/L13617_parametric_fixed_lag_return/_index|L13617 (tier 0)]]
gives a self-contained parametric proof of this argument for any
divergent-orbit occupation exponent `beta in (0, 1)` (instantiated with
`L13583` at `omega = 10000/19273`, `tau = 14273/19273`), and
[[theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/_index|L13635 (tier 0)]]
upgrades every exponent unconditionally via
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632 (`beta = 9219/10000`)]]
to `omega = 10000/19219 = 0.5203184348... > 13/25`,
`tau = 14219/19219 = 0.7398407825... < 37/50`, Rhin lag floor
`omega/(2 kappa) = 50000/2556127 = 0.0195608434...` via
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], and
upper lag bound `d_8 omega = 0.3228129755...` via `L13504` (a). The
text below preserves the `L980` (`beta = H_2(p)`) version.

**Argument.** Fix X of the witness, with its band system, its N and its
stretch `z_(i_0), ..., z_(i_0+N-1)`.

*Step 1, centers and colors.* Call an index t of the stretch a
**center** when `z_t` is in U and `z_t >= X^(1/4)`. The values of the
stretch are distinct, so fewer than `X^(1/4)` of them are below
`X^(1/4)`. With the `D_0` values outside U, all but `o(N)` indices are
centers. A center has `z_t < X`, so its scale Y satisfies
`X^(1/4)/2 < Y <= X`. The **color** of a center is its scale together
with the half of `[Y, 2Y)` that holds it. There are at most
`C = 2 log2 X` colors for large X, and `C = N^(o(1))`.

*Step 2, the drift is small at most indices.* Let `A(V)` be the number
of values at most V of the orbit of T. L980 gives `A(V) < 10 V^beta`
for every `V > 0`, and the odd values are among these values. Summing
over the ranges `(2^j V, 2^(j+1) V]` gives a constant `K_1` with

    sum of 1/z_t over the t with z_t > V  <=  K_1 V^(beta - 1).

Let `D >= 1` be an integer and put `V = (N/D)^(1/beta) / log2 N`. For an
index t of the stretch look at the D values `z_t, ..., z_(t+D-1)` of
the orbit; they need not all lie in the stretch. A value at most V is
among them for at most D indices t. So at most
`10 D V^beta = 10 N/(log2 N)^beta` indices t meet a value at most V.
For every other t, `B(t, D)` is at most the sum of
`1/(3 z_(t+i) ln 2)` over `i < D`, and all these values exceed V. The
sum of these bounds over t is at most `D K_1 V^(beta - 1)`, because
each value is counted for at most D indices. So at most `N/log2 N` of
these t have `B(t, D) > D K_1 V^(beta - 1) (log2 N)/N`. That threshold
equals `K_1 (D/N)^(1/beta) (log2 N)^(2 - beta)`. The drift does not
decrease with h. Hence, for all but `o(N)` indices t of the stretch,

    B(t, h) <= (D/N)^(1/beta) N^(o(1))    for 0 <= h <= D.       (F2)

*Step 3, a lag that nearly returns.* Dirichlet's theorem gives
integers `p_1` and `q_1` with `1 <= q_1 <= ceil(N^omega)` and
`|q_1 alpha - p_1| < N^(-omega)`. Fix an integer `J >= 400 C` with
`J = N^(o(1))`, and take `D = q_1 J` in (F2). Then
`D <= N^(omega + o(1))`. Since `(1 - omega)/beta = omega`, (F2) reads
`B(t, h) <= N^(-omega + o(1))` for `h <= q_1 J`. Discard the `o(N)`
centers for which it fails.

*Step 4, pairs of centers of one color.* Split the indices of the
stretch by their residue modulo `q_1`. Each class is a progression of
step `q_1`. Cut it into blocks of J consecutive terms; there are at
most `N/J + q_1` blocks. In each block, and for each color, pair the
remaining centers of that color in increasing order. At most one is
left. So at most `C (N/J + q_1) <= N/400 + o(N)` centers are
unpaired, and at least `N/3` pairs are formed for large X. A pair is
`(t, t + d q_1)` with `1 <= d < J`. Its **type** is its color together
with d. There are at most `C J = N^(o(1))` types, so one type has at
least `N^(1 - o(1))` pairs. The pairs are disjoint, so their first
indices t are distinct, and so are the values `z_t`. For this type put
`h = d q_1` and `s = d p_1`. Then `h <= N^(omega + o(1))` and
`|h alpha - s| = d |q_1 alpha - p_1| <= N^(-omega + o(1))`.

*Step 5, the halving sum and the gap.* In a pair of this type, `z_t`
and `z_(t+h)` lie in one half of `[Y, 2Y)`, so
`|log2(z_(t+h)/z_t)| < 1/2`. By (F1),

    |S(t, h) - s| <= 1/2 + |h alpha - s| + B(t, h) < 1

for large X. Both numbers are integers, so `S(t, h) = s`. Then (F1)
reads `z_(t+h) = (3^h/2^s) z_t 2^(B(t, h))`. So

    0 <= z_(t+h) - (3^h/2^s) z_t = (3^h/2^s) z_t (2^(B(t, h)) - 1)
                                <= Y N^(-omega + o(1)).

Also `|3^h/2^s - 1| <= N^(-omega + o(1))` and `z_t < 2Y`, so
`|z_(t+h) - z_t| <= Y N^(-omega + o(1))`. The gap is not zero, because
the values of a divergent orbit are distinct. With `z = z_t` this is
the statement. Finally `N^(-omega) <= c^(-omega) Y^(-omega/2)`, which
gives the exponent `tau`.

**More than one lag, and further properties.** The source states the
same for any fixed number r of centers `t, t + h_1, ..., t + h_(r-1)`
at once: Step 4 groups the centers of one color in a block into
r-tuples, with `J >= 200 r C`. It also puts more into the color, so
that the centers of the conclusion share them: the label of the center;
the list of advances on the window of radius `ceil(K n)` of the center,
for a fixed `K >= 2`; and the labels on a central stretch of `o(n)`
positions. For the lists the source uses that all but `o(N)` centers
have a window with `o(n)` bad steps whose values are all
`Y^(1 + o(1))`, and that such windows have `2^(o(n))` lists of
advances; both are the steps of sections 5 and 10 of L13504's proof
page with a longer window, and the first part of (c) below restates
them. The source also restricts the centers to those that are pd of
depth exactly one and pass the disagreement test of (c) at the native
clock;
[[research/g2_divergence/band_residence/h1_and_depth_one_visits|the section on depth-one pd visits, on the page for width eight under H1, gives a fixed positive share of such centers in a witness]].
The number of colors
stays `N^(o(1))`, so the exponents do not change.

**The range of the lag.** With the centers restricted to those with
such windows, the lag satisfies

    Y^(omega/(2 kappa) - o(1)) <= h <= Y^(d_8 omega + o(1)),

where `omega/(2 kappa) = 0.0192794...` and
`d_8 omega = 0.3181684...`. For the lower bound,
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition, which the library holds at read status claims checked, bounds a linear form in 1, ln 2 and ln 3 with integer coefficients of height H at least 2 below by H^(-13.3)]].
With `s <= 2h` it gives `|h alpha - s| >= (2h)^(-kappa)`, and
`|h alpha - s| <= N^(-omega + o(1))`. For the upper bound, each such
center ends an admissible path of clause (a) of L13504 at width eight,
so at most `Y^(d_8 + o(1))` of them are at scale Y. Hence
`N^(1 - o(1)) <= Y^(d_8 + o(1))`, and `h <= N^(omega + o(1))`. The
upper bound is conditional on the published Subspace theorem, as
L13504 is.

**A bound that would suffice.** For a dyadic scale Y, integers
`h >= 1` and s, and `eps > 0`, let `Q(Y, h, s, eps)` be the number of
odd z in `[Y, 2Y)` such that `O^h(z)` lies in the same half of
`[Y, 2Y)`, the halving sum of the h steps from z is s, and
`0 < |O^h(z) - z| <= Y^(tau + eps)`. Suppose that there are
`eta > 0`, `eps > 0` and `Y_1` with `Q(Y, h, s, eps) <= Y^(1/2 - eta)`
for every dyadic `Y >= Y_1` and all h and s. Then no witness lies on a
divergent orbit: the statement gives, at scales Y that tend to
infinity, some h and s with `Q(Y, h, s, eps) >= Y^(1/2 - o(1))`. The
count may be cut down by any property that the centers of a witness
have. The source asks for it with `K = 2`: both z and `O^h(z)` have a
given list of advances on their windows of radius `2n` and a given
label; both pass the depth test and the disagreement test of (c) at
clock n; the drift of the h steps and `|h alpha - s|` are at most
`Y^(-omega/2 + o(1))`; and h lies in the range above. It is enough to
bound the z that lie on one divergent orbit. The corpus has no proof
of such a bound. The nearest claim is L13504, whose clause (a) bounds
all centers at scale Y by `Y^(d_8 + eta)`, whatever their lag.

**What it does not give.** The statement excludes nothing by itself.
The interval of possible gaps holds `Y^(tau + o(1))` integers, and the
centers number `Y^(1/2 - o(1))`, so the statement does not even force
two centers to have the same gap. The source has no bound on the
number of z with `O^h(z)` near z at one lag, and says so. It records
one further restriction that a count may use. Since
`log2(1 + 1/(3v)) >= 1/(4v)` for `v >= 1`, a drift at most
`Y^(-omega/2 + o(1))` leaves at most `V Y^(-omega/2 + o(1))` of the h
values between z and `O^h(z)` at heights at most V, for every V. In
particular every one of them exceeds `Y^(omega/2 - o(1))`.

### (b) Four paths within span 215, for every clean list

**Statement.** In this report h is the length of a list; no lag
occurs. For every clean list `a_0, ..., a_(h-1)` there are a real
`L >= 1` and four paths of length h with the following properties.

- All their values lie in the one band `[L, 8L)`.
- Each of the four has the advances `a_0, ..., a_(h-1)` in that band.
- At every position `0 <= i <= h`, the four normalized integers differ
  by at most 215.
- The `4 (h + 1)` values of the four paths are pairwise distinct.

For each h, some clean list of length h has such paths with
`8L <= K_2 (h + 1)^2 3^h`, for an absolute constant `K_2`. The four
starts depend on the list. Nothing places the four paths on one orbit.

*Finite part certified on tier-0 card.*
[[theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/_index|L13618 (tier 0)]]
independently recomputes all five finite facts below using certified
133-bit `flint.arb` Sturmian cut separation and exact integer
arithmetic, factors `rb_53 = B_12^3 B_17` and
`rb_94 = B_12^2 B_17 B_12^3 B_17` with minimal starts
`x_12 = 2,167,070` and `x_17 = 626,262,302`, and proves exhaustively
over all `11,124 x 565,353` self-loop words that
`(x_0 = 6 mod 8, {0, 78, 94, 126})` is the unique simultaneous
self-returning offset cluster of size `>= 4` on `(B_12, B_17)`.

**The finite part, as reported.** For an integer `v >= 1` write
`t(v) = 2^(v2(v))`. For a list of advances, a **track** is a sequence
of positive integers `v_0, v_1, ...` with

    2^(a_i) v_(i+1) = 3 v_i + t(v_i),    t(v_i) <= 4,
    2^(a_i) t(v_(i+1)) > t(v_i)

at every step. The **marker** is the clean list of length 55 of the
phase 0. The **tape** of a phase `phi` is the two-sided sequence
`a_i(phi)`, over all integers i. An **end** on a tape is the place
just after an occurrence of the marker, and a **return block** is the
list of advances between two successive ends. The source reports five
facts.

1. Each of the 221 clean lists of length 220 contains the marker.
2. Among the 331 clean lists of length 330, the lists between
   successive ends are two: one of length 53 with advance sum 84, and
   one of length 94 with advance sum 149.
3. For each of these two lists, let x be the integer of the table
   below. The four sequences that start at `x`, `x + 78`, `x + 94` and
   `x + 126` and follow the first relation of the display are tracks.
   At every position they are in strict increasing order and the
   largest minus the smallest is at most 215. They end at `y`,
   `y + 78`, `y + 94` and `y + 126`, with y congruent to 6 modulo 8.
4. At every position of both lists the four integers take at least two
   residues modulo 4.
5. Five lists of length 53 and one of length 94, joined in the order
   in which they follow the first marker on the tape of phase 0, give
   four paths of 359 steps in one band, with 1,440 distinct values.

| Length | Advance sum | Lower start x | Largest span | Lower end modulo 8 |
|---:|---:|---:|---:|---:|
| 53 | 84 | 142518420527169830614274334 | 215 | 6 |
| 94 | 149 | 1876894381148901367651929822455455704122724638 | 215 | 6 |

Both values of x are congruent to 6 modulo 8. Any 220 consecutive
terms of a tape form a clean list. So by fact 1 they contain the
marker, and two successive ends are less than 220 apart. An occurrence
of the marker and the next end then fit in 330 consecutive terms,
which form a clean list. So by fact 2 every return block of every tape
is one of the two lists.

**Argument.** *A track is a path with labels.* In a track put
`z_i = v_i / t(v_i)`, which is odd, and `b_i = 2 - log2 t(v_i)`. The
first relation gives `3 z_i + 1 = 2^(a_i) (t(v_(i+1))/t(v_i)) z_(i+1)`,
and the factor before `z_(i+1)` is a power of 2 greater than 1. So
`z_(i+1) = O(z_i)` and `e(z_i) = a_i + b_i - b_(i+1)`. If every `v_i`
lies in `[4L, 8L)`, then every `z_i` lies in the band `[L, 8L)`, its
label there is `b_i`, and the advances of the path are the `a_i`.

*Translation.* Let a list of length m have advance sum s and partial
sums `A_i = a_0 + ... + a_(i-1)`. If `v_0, ..., v_m` is a track for
it, then so is `v_i + 8 * 3^i 2^(s - A_i) w`, for every integer
`w >= 0`. By induction: the new integer is congruent to `v_i` modulo
8, so it has the same toll, and
`3 * 8 * 3^i 2^(s - A_i) w = 2^(a_i) * 8 * 3^(i+1) 2^(s - A_(i+1)) w`.
So a translation of the start by `8 * 2^s w` moves the end by
`8 * 3^m w`. It changes no toll. Applied to several tracks with the
same w, it changes no difference between them.

*Joining return blocks.* Let `W_1, ..., W_r` be return blocks, with
advance sums `s_1, ..., s_r`. Call an integer x' fit for them when the
four sequences from `x'`, `x' + 78`, `x' + 94` and `x' + 126` are
tracks for the joined list, are in strict order within 215 at every
position, and stand at offsets 0, 78, 94 and 126 from a lower value
congruent to 6 modulo 8 at each join and at the end. The fit integers
contain all large members of a residue class modulo
`8 * 2^(s_1 + ... + s_r)`. For `r = 1` this is fact 3 with a
translation. For the induction, let the class for `W_2, ..., W_r` be
that of `x_2` modulo `8 * 2^(s_2 + ... + s_r)`. Let x and y be the
start and the end of fact 3 for `W_1`, of length `m_1`. The starts
`x + 8 * 2^(s_1) w` lead to the lower ends `y + 8 * 3^(m_1) w`, which
are large when w is. The end is in the class of `x_2` exactly when
`3^(m_1) w` is congruent to `(x_2 - y)/8` modulo
`2^(s_2 + ... + s_r)`. Since `3^(m_1)` is odd, that is one class of w.

*Every clean list.* Let the list be the terms `j, ..., j + h - 1` of
the tape of its phase. By fact 1 there are an end at or before j and
an end at or after `j + h`. The terms between them are return blocks.
Take four tracks from a fit integer and keep their part on the list.
That gives four tracks for the list, in strict order and within 215 at
every position. Let s be the advance sum of the list. By a
translation, the same holds for every larger lower start in the same
residue class modulo `8 * 2^s`, with the same tolls and the same
differences.

*One band.* Let `phi` in `[0, 1)` be a phase of the list such that, for
some `mu > 0`, every fractional part of `phi + i alpha`, `0 <= i <= h`,
lies in `[mu, 1 - mu]`. The partial sums of the list are then
`A_i = floor(phi + i alpha)`. For a lower start `v_0` of the class put
`L = v_0 / (4 * 2^phi)`. Solving the first relation of a track,

    v_i = (3^i / 2^(A_i)) v_0 + E_i,    0 <= E_i < (8/3) i,

because each ratio `3^(i-j)/2^(A_i - A_j)` is less than 2 and each
toll is at most 4. The first term is `4L` times 2 to the fractional
part of `phi + i alpha`. The other three tracks lie above the lower
one, within 215. So all four integers at position i lie between
`4L 2^mu` and `4L 2^(1 - mu) + (8/3) h + 215`, hence in `[4L, 8L)`
once L is large. By the first step these are four paths in the band
`[L, 8L)` with the advances of the list.

*Distinct values.* As `v_0` runs over its class, each of the
`4 (h + 1)` normalized integers is `(3^i / 2^(A_i)) v_0` plus a
constant. Two of them at different positions have different slopes, so
they agree for at most one `v_0`. Two at one position differ. So all
but at most `16 (h + 1)^2` members of the class give `4 (h + 1)`
distinct normalized integers. A value of the band `[L, 8L)` determines
its normalized integer, so the values of the four paths are distinct
too.

*The size of the band.* The cuts `-i alpha`, `0 <= i <= h`, leave a
cell of length at least `1/(h + 1)`. Take the list of its midpoint, so
`mu >= 1/(2 (h + 1))`. Then L of order `(h + 1)^2` is large enough for
the band. The class has step `8 * 2^s <= 16 * 3^h`. Among its first
`16 (h + 1)^2 + 1` members above that size, one gives distinct values.
So `8L <= K_2 (h + 1)^2 3^h`.

**What it shows.** Four paths in one band can stay within a bounded
distance of one another, in normalized integers, along every clean
list of every length, while all their values differ. So no bound holds
of the form: among the paths in one band with one clean list of
advances whose normalized integers stay within a fixed distance of one
another, at most three exist, or a fourth leaves after a number of
steps bounded in terms of that distance.

**What it does not give.** The four paths start at four integers
chosen for the list. The construction does not place them on one
orbit, and nothing here concerns a divergent orbit. They do not have
the divisibility that the rows of a witness have in (c): by fact 4
their differences are never all divisible by 4, while the central
differences of those rows are divisible by a power `Y^(1/8 + o(1))`.
And four paths are a bounded number, where (c) asks for a power of Y.

### (c) Rows of a witness, and more rows at the half clock

**Rows.** Fix a real `K >= 2`. For a dyadic scale Y put
`n = ceil(log3(8Y))`, `k = ceil(K n)` and `ell = floor(n/16)`. A
**row** of radius m at scale Y is a window of radius m whose center is
at scale Y, taken with its labels, tolls, normalized integers `v_i` and
advances in a band system of width 8. A set of rows of one radius is
**aligned** when it has these three properties.

- (R1) The rows have the same advances at the positions
  `-m <= i < m`.
- (R2) The rows have the same labels at the positions
  `-ell <= i <= ell`.
- (R3) The normalized centers `v_0` of the rows are pairwise distinct
  and lie in one interval of length `Y^(3/4)`.

The **lower row** of an aligned set is the row with the least `v_0`.
The **spacings** of the set are the differences between the `v_0` of
the other rows and that of the lower row. So one lower row carries all
the spacings of the set at once.

**Two tests on a window.** Let `z_t` be the center of a window of
radius m. The **depth test at clock m** asks that `e(z_t) >= 2` and
that `3 u_j <= 3 + 2 S(t, j)` for `0 <= j < m`, where `u_j` is one
plus the number of consecutive halving exponents equal to 1 from
position j on, counted up to position `m - 1`. The **disagreement test
at clock m** asks that, for every integer c, `S(t, j) - S(t - m, j)`
differs from c at more than `m/10` of the positions `0 <= j < m`.
Here `S(t, j)` sums the first j halving exponents from the center on,
and `S(t - m, j)` the first j of the window. On an orbit, `e(z_t) >= 2`
says that `z_t` is congruent to 1 modulo 4, that is, its checkpoint
depth is 1. One plus the whole run of exponents 1 from `z_(t+j)` is
the checkpoint depth of `z_(t+j)`, and `S(t, j)` is the number of
steps of T from `z_t` to `z_(t+j)`. So a center that is pd of depth
one passes the depth test at every clock. The source takes both tests
from the depth-one reduction at width eight, which the section on
depth-one pd visits reports.

Two counts on records of length 120 at width eight are used, as in
[[research/g2_divergence/band_residence/count_of_l13504_at_width_eight|the section on the limit of the four-piece collision count, on the page for the count of L13504, which defines bridges and reports both counts]],
and are independently certified on
[[theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/_index|L13618 (tier 0)]].
Every clean record on 120 sites (119 advances, or 120 advances with a
fixed initial label `b_0`) has at most `2^(135.491149...) < 2^136`
words (whereas 120 advances with free `b_0`, i.e. 121 sites, have
between `2^(136.224950...)` and `2^(136.788045...)` words). Every
clean record of 120 advances has more than `2^133` **bridges**, where a
bridge is a choice of labels `b_0, ..., b_120` with `b_0 = b_120 = 1`
and `b_(i+1) < b_i + a_i` for `0 <= i < 120`; the exact least number of
bridges of a record is 12527248470280220602622019860835545288547
(`2^(133.202193...)`). Put

    delta_w = 136/(120 alpha) = 0.7150537...,
    delta_b = 133/(120 alpha) = 0.6992804...,
    gamma_1 = 1/4 - delta_w/8          = 0.16061828...,
    gamma_2 = (47/72) delta_b - 1/4    = 0.20647475...

**Statement, first part: what a witness supplies.** Let a witness be
given. Then for each X of the witness there are a dyadic scale Y with
`X^(1/4)/2 < Y <= X` and an aligned set of `M >= Y^(gamma_1 - o(1))`
rows of radius k, all of them windows of the stretch, in the band
system of the witness. This set has two more properties.

- At every position the normalized integers of the M rows are pairwise
  distinct, they stand in the same order at every position, and they
  span at most `Y^(3/4 + o(1))`.
- Every spacing is a multiple of `3^ell 2^(a_0 + ... + a_(ell-1))`,
  which is `Y^(1/8 + o(1))`.

The centers may be taken among those that are pd of depth one and pass
the disagreement test at clock n, when the witness has a fixed positive
share of them. So a bound `M <= Y^gamma`, with a fixed
`gamma < gamma_1`, for every aligned set of rows of radius k with
these properties, would exclude a witness. The source proposes
`gamma = 4/25`. The corpus has no proof of such a bound.

**Statement, second part: more rows at the half clock.** For
arbitrarily large dyadic scales Y there are an integer
`k' = (1/2 - o(1)) n`, a real L, a clean list of length `2k'`, and an
aligned set of
`M >= Y^(gamma_2 - o(1))` rows of radius `k'` with that list of
advances, with the following properties.

- Every row is a path of positive integers in the one band `[L, 8L)`.
- Every center is at scale Y, is congruent to 1 modulo 4, and has
  label 1. The labels of all rows are 1 at the positions
  `-ell <= i <= ell`.
- Every row passes the depth test and the disagreement test at clock
  `k'`.
- At every position the normalized integers of the M rows are pairwise
  distinct, they stand in the same order at every position, and they
  span at most `2 Y^(3/4) + O(k')`. Every spacing is a multiple of
  `3^ell 2^(a_0 + ... + a_(ell-1))`.
- The `M (2k' + 1)` values of the rows are pairwise distinct.

Since `gamma_2 > gamma_1`, a count that reads only the part of each
row within `(1/2 - o(1)) n` of its center, and only the properties
listed, must allow more rows than a witness supplies.

*Report, not derived here.* No second reader has read either argument.
The first part uses the computed count of words, and the second the
computed count of bridges. The second part also uses Rhin's
Proposition, cited in (a).

**Argument for the first part.** Only the distinctness of the values
of the stretch is used; the orbit need not be divergent.

*Good windows.* Take the centers of Step 1 of (a) that are at least
`k + 1` indices from both ends of the stretch. Section 10 of L13504's
proof page defines a potential on the values, the logarithm of the
lower edge of the band of a value in U and the logarithm of a value
outside U. It shows that along the stretch, cut down to its first and
last value in U, the variation of the potential is at most
`16 D_0 + log2 X` and the bad steps number at most `10 D_0 + log2 X`.
Each step of the stretch lies in at most `2k` windows of radius k, and
k is at most a multiple of `log2 X`. Both `D_0` and `log2 X` are
`o(N)`. So, with cutoffs that tend to 0 slowly, all but `o(N)` centers
have a window of radius k with variation `o(n)` and with `o(n)` bad
steps. In such a window every value is `Y^(1 + o(1))`, since a value
differs from 2 to its potential by a factor at most 8. By (F1), and
since labels are at most 2, for positions `i < j` of the window

    a_i + ... + a_(j-1) = (j - i) alpha + o(n).                  (F3)

*Few lists.* The lists of advances of these windows at one scale
number `2^(o(n))`. The source obtains this as in Lemma 5.1 of L13504's
proof page: the window is cut into blocks of `m'` positions, a block
is marked when it holds a bad step, and `m'` tends to infinity so
slowly that the marked blocks cover `o(n)` positions. By (F3) the
numbers `a_i + 1` have sum at most a multiple of n. This step is
compressed here.

*Choosing the rows.* There are at most `2 log2 X` scales. So at least
`N^(1 - o(1))`, hence at least `Y^(1/2 - o(1))`, of these centers
share a scale Y and a list of advances; this is (R1). Their normalized
centers lie in `[Y, 8Y)` and are distinct, because the odd part of
`v_0` is the center. Cut `[Y, 8Y)` into at most `7 Y^(1/4) + 1`
intervals of length `Y^(3/4)`; one of them holds at least
`Y^(1/4 - o(1))` of the centers. Fix also the set of marked blocks,
which is one of `2^(o(n))` sets. At the positions `-ell <= i <= ell`,
the labels on each sub-block of 120 positions of an unmarked block
form a word of its record, so they are one of fewer than `2^136`; the
other positions number `o(n)` and have three labels each. So the
labels at these positions are one of at most
`2^((136/120) 2 ell + o(n)) = Y^(delta_w/8 + o(1))` lists. Fixing the
most frequent one gives (R2) and (R3) for
`M >= Y^(1/4 - delta_w/8 - o(1))` rows. Without the computed count,
the bound `3^(2 ell + 1)` for the lists of labels gives
`Y^(1/8 - o(1))` rows.

*Order and span.* Let two rows have normalized integers `u < v` at one
position, with the common advance a to the next. The next ones are
`(3u + t(u))/2^a` and `(3v + t(v))/2^a`, with `t(.) = 2^(v2(.))` as in
(b). Their difference is `(3 (v - u) + t(v) - t(u))/2^a >= 0`, because
tolls lie between 1 and 4. It is not zero: equal normalized integers
have equal odd parts, and the two rows hold values of the stretch at
two different indices. So the strict order of the rows passes from each
position to the next, and for the same reason it cannot change going
back. For the span, the difference `Delta_i` of two rows satisfies
`2^(a_i) Delta_(i+1) = 3 Delta_i + xi_i`, where `xi_i` is a
difference of two tolls, so `|xi_i| <= 3`. By (F3) every ratio
`3^(j-i)/2^(a_i + ... + a_(j-1))` and its inverse are `Y^(o(1))`. So
`|Delta_i| <= Y^(o(1)) (|Delta_0| + 3k)` at every position, and
`|Delta_0| <= Y^(3/4)`.

*Divisibility.* On the positions `-ell <= i < ell` the two rows have
equal tolls, so `2^(a_i) Delta_(i+1) = 3 Delta_i` there. Write `A^-`
for the sum of the advances at the positions `-ell <= i < 0` and `A^+`
for the sum at the positions `0 <= i < ell`. From `-ell` to 0 the
relation gives `2^(A^-) Delta_0 = 3^ell Delta_(-ell)`, so `3^ell`
divides `Delta_0`. From 0 to `ell` it gives
`2^(A^+) Delta_ell = 3^ell Delta_0`, so `2^(A^+)` divides `Delta_0`.
By (F3) the product `3^ell 2^(A^+)` is
`9^ell Y^(o(1)) = Y^(1/8 + o(1))`.

**Argument for the second part.** Positions are numbered `0, ..., T`
here, with `T = 2k'` and the center at `k'`.

*The clock and the phase.* Choose the even integer `T = n - O(log n)`
with `8 * 3^T <= Y/n^3`. Put `A_i = floor(phi + i alpha)` for a phase
`phi` in `[0, 1)`, and ask that the advance at `k'` is 2. The phases
with this property form an arc of length `alpha - 1`, whose ends are
cuts. The cuts `-i alpha`, `0 <= i <= T`, cut it into at most `T + 2`
pieces; take `phi` in the middle of a longest piece. Then every
fractional part of `phi + i alpha`, `0 <= i <= T`, is at distance at
least `(alpha - 1)/(2T + 4)` from 0 and from 1.

*The words.* Give label 1 to the positions 0 and T and to the positions
from `k' - ell` to `k' + ell`. Number the positions of each half from
its first one: `j` in the past half is the position `j`, and `j` in the
future half is the position `k' + j`. On the `ceil(k'/9)` positions
from `j = floor(k'/4)` give the past half label 0 and the future half
label 2. On the `ceil(k'/9)` positions from `j = floor(k'/2)` give the
past half label 2 and the future half label 0. For large n these four
stretches are disjoint and miss the central positions. A constant
stretch of labels is a legal part of a word, and a bounded number of
positions joins such a stretch to label 1, because a label may fall at
any step and may rise by one at an advance 2, and one of any two
consecutive advances is 2. Fill the remaining positions with bridges
of 120 steps, one after another, and with label 1 on what is left over.
The remaining positions number at least `(47/72) n - O(log n)`, where
`47/72 = 1 - 1/8 - 2/9`: the central positions take `n/8` and the four
stretches `2n/9`. Each bridge can be chosen in more than `2^133` ways.
So the words number at least
`2^((133/120)(47/72) n - O(log n)) = Y^((47/72) delta_b - o(1))`.

*The disagreement test.* The halving exponents of a word are
`e_i = a_i + b_i - b_(i+1)`. So the sum of the first j exponents of a
half is the sum of its first j advances, plus 1, minus its label at j.
The two sums of advances are the integer part of `j alpha` or one
more, so they differ by at most 1. Hence
`S(k', j) - S(0, j)` lies in `[-3, -1]` on the first pair of stretches
and in `[1, 3]` on the second. Every integer c is missed on one whole
pair, that is at `ceil(k'/9) > k'/10` positions.

*The depth test.* The exponent at the center is `2 + 1 - 1 = 2`. On
the central positions the exponents are the advances, so no two
consecutive ones are 1. So `u_0 = 1`, and `u_j <= 2` with
`S(k', j) >= 2` for `1 <= j < 8`. In any word, six consecutive
exponents 1 would need six advances with sum at least
`floor(6 alpha) = 9` and so a rise of 3 in the labels; hence
`u_j <= 6` always. For `j >= 8`, `S(k', j) >= floor(8 alpha) = 12`.
In each case `3 u_j <= 3 + 2 S(k', j)`.

*Integer paths.* Fix a word, with exponents `e_0, ..., e_(T-1)`,
partial sums `S_i = e_0 + ... + e_(i-1)` and
`D_i = sum over j < i of 3^(i-1-j) 2^(S_j)`. Let `z_0` be a positive
integer with

    3^T z_0 + D_T congruent to 2^(S_T) modulo 2^(S_T + 1).

Then `z_0` is odd and its path has exactly these exponents. Indeed
`2^(S_i) z_i = 3^i z_0 + D_i` along a path with these exponents, and
`3^T z_0 + D_T` is `3^(T-i)` times `3^i z_0 + D_i` plus terms
`3^(T-1-j) 2^(S_j)` with `j >= i`. Among those the term `j = i` has
2-adic valuation `S_i` and the others have more. The whole has
valuation `S_T > S_i` for `i < T`. So `3^i z_0 + D_i` has valuation
exactly `S_i`, for every `i <= T`, which is what the path needs step
by step. The congruence fixes `z_0` modulo `2^(S_T + 1)`. Both end
labels are 1, so `S_T = A_T`, and `2^(S_T + 1) < 4 * 3^T < Y/n^2`.
Different words have different exponents, hence different `z_0`.

*One band.* Let `L` be such that `L 2^(1 + f) = 3Y/2`, where f is the
fractional part of `phi + k' alpha`, and put `y_0 = 2L 2^phi`. Choose
the `z_0` of the congruence in `[y_0, y_0 + Y/n^2]`, which is longer
than the modulus. Put `v_i = 2^(2 - b_i) z_i` with the labels of the
word. Then `2^(a_i) v_(i+1) = 3 v_i + 2^(2 - b_i)`, so

    v_i = (3^i / 2^(A_i)) v_0 + E_i,    0 <= E_i < (8/3) i,

as in (b), and the first term is `4L` times 2 to the fractional part
of `phi + i alpha`, up to a factor `1 + O(1/n^2)`. The margin of the
phase is of order `1/T`, which is larger. So every `v_i` lies in
`[4L, 8L)`: the value `z_i` lies in the band `[L, 8L)` with the label
`b_i` of the word, and the advances of the path are those of the
clean list. The center is `(3Y/2)(1 + O(1/n^2))`, so it is at scale Y.
It is congruent to 1 modulo 4 because its exponent is 2.

*Many rows in a short interval.* Two paths with the same normalized
center have starts within `O(T)` of each other, by the display solved
for `v_0`. So the words give at least `Y^((47/72) delta_b - o(1))`
distinct normalized centers. They lie in `[4L, 8L)`, which
`O(Y^(1/4))` intervals of length `Y^(3/4)` cover. One interval holds
`M >= Y^(gamma_2 - o(1))` of them. These rows are aligned: (R1) and
(R2) hold by construction and (R3) by the choice of the interval.

*Order, span and distinct values.* The divisibility step of the first
part applies, so the central differences of two rows are nonzero
multiples of `3^ell 2^(a_(k') + ... + a_(k'+ell-1))`, a power
`Y^(1/8 + o(1))`. At another position the difference is the central
one times a ratio between `1/2` and 2, plus `O(T)`. So it is not zero
and keeps its sign, and it is at most `2 Y^(3/4) + O(T)`. Two rows at
one position have different normalized integers, with ratio
`1 + O(Y^(-1/4))`. Equal values would need equal normalized integers,
or a ratio 2 or 4. So their values differ. If a value at position i of
one row equalled a value at position `j != i` of another row, or of
the same row, then (F1) from the two centers, whose ratio is
`1 + O(Y^(-1/4))`, would put `(i - j) alpha` within
`O(Y^(-1/4) + T/Y)` of an integer. Rhin's Proposition puts it at
distance at least `(2T)^(-kappa)` from every integer, and T is of the
order of `log2 Y`. So all the values are distinct.

**What it shows.** A witness supplies an aligned set of
`Y^(gamma_1 - o(1))` rows, and a proof would have to bound such sets
below that. The second part gives `Y^(gamma_2 - o(1))` rows of
positive integers that have every listed property of the rows of a
witness on windows of radius `(1/2 - o(1)) n`: one list of clean
advances, common central labels, centers in one interval of length
`Y^(3/4)`, the divisibility of the spacings, the depth test and the
disagreement test at that clock, and distinct values. So a count that
uses only windows of that radius and only these tests cannot give the
bound.

**What it does not give, and where it stops.** The rows of the second
part start at integers chosen one by one. The construction does not
place them on one orbit, and no lag joins them. Their radius is about
`n/2`, not the radius `ceil(K n)` of the rows of a witness: at a
longer clock the congruence for `z_0` has a modulus far larger than
the interval in which `z_0` must lie, and the construction stops. The
source says that these two things, the longer clock and a fixed lag
between rows, remain for a proof to use, and it proposes the count at
a fixed lag of (a) as the next one to try. The corpus has no bound of
either kind.
