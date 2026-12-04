---
name: research/g1_tower/shifted_pairs_meeting
desc: |
  The share U_h(d) of the pairs of starts n and n + d below 2^h whose
  orbits share no value within 21h + 5 steps. A count of the kind in
  L13538 makes it small for every d, and its tending to zero for every
  d gives the conjecture by L13522. The first step of a proof by
  shifts, at d = 2^floor(h/8), is tested on the mirror map 3x - 1,
  where two starts that end in different cycles never meet: the
  sampled share of such pairs falls from 0.44 at 64 bits to 0.16 at
  16384 bits and stays there to 131072 bits. As far as the sample goes
  the first step is false for the mirror map, so a proof of it for
  3x + 1 must use the sign. For 3x + 1 itself, a share of the pairs
  that is bounded below at every size measured first meet only near
  the cycle of 1, so for them the first step is the statement that
  both starts reach 1. No step is proved.
tags: []
sources: []
created: 2026-12-02T10:59:00Z
updated: 2026-12-04T02:19:09Z
---

# research/g1_tower/shifted_pairs_meeting

[[research/g1_tower/_index|..]]

[[research/g1_tower/shifted_pairs_meeting/evidence/_index|evidence/]]: Checks for the page on pairs of starts at a shift: the clock of the
target up to 20 bits, the arithmetic of its two propositions, the
three cycles of the mirror map with exact counts of pairs that end
apart at 16 and 20 bits, a rerun of the first three rows of the
sampled census with their seed, the figures the page derives from
the retained rows, and exact counts at 8, 12 and 16 bits of where
the pairs of the map itself first share a value.

***

This page records one route to the statement that every positive
orbit reaches 1, through pairs of starts at a fixed distance, and
what a control on the mirror map says about its first step. `T` is
the shortcut map: `T(x) = x/2` for even x and
`(3x + 1)/2` for odd x. `a_q(n)` is the number of odd terms among
`n, T(n), ..., T^(q-1)(n)`.

**Standing of what is here.** The two propositions of "Where the
target sits" are proved on this page, the second on
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 (tier 0)]].
They were derived by the page's author, Claude Fable 5.2; nobody else
has read them and no review is filed. The numbers of "The test on the mirror
map" are data: exact counts at 16 and 20 bits and a sampled census
above, computed for this page by the program under `evidence/`. The
reading of "What the test says about the route" rests on that
sample. In "Where the pairs of T first share a value" the exact
counts are computed by the same program, and the rows at larger sizes
are measurements of an outside work, read once and not recomputed
here. The two reports under "A proof by shifts" are arguments of
outside works and are not derived here; each says what stands behind
it. Nothing on this page has a tier.

## The target

For an integer `h >= 1` put `N = 2^h` and `Q = 21h + 5`, and let
`P(n)` be the set of the terms `T^i(n)` with `0 <= i <= Q`. For an
integer `0 <= d < N` put

    U_h(d) = #{1 <= n < N - d : P(n) and P(n + d) have no common term} / N.

**Target.** The largest of the `U_h(d)` over `0 <= d < N` tends to 0
as h grows. One sequence of h is enough for Proposition 2.

Two orbits with a common term agree from there on, so a pair counted
by `U_h(d)` has not merged within Q steps. The two starts may reach
the common term at different times.

## Where the target sits

**Proposition 1.** For every `h >= 1` and every `0 <= d < 2^h`,

    U_h(d) <= 2 #{1 <= n < 2^h : a_(21h)(n) > 12h} / 2^h.

*Proof.* Let `1 <= n < N` and suppose that the terms `T^j(n)` with
`0 <= j < 21h` are all at least 6. An odd term `x >= 7` is multiplied
by `(3 + 1/x)/2 < (19/6)/2` and an even term by `1/2`, so with
`a = a_(21h)(n)`

    1 <= T^(21h)(n) <= n (19/6)^a / 2^(21h) < (19/6)^a / 2^(20h).

Since `19^3 = 6859 < 6912 = 32 * 6^3`, this gives `2^(5a/3) > 2^(20h)`
and `a > 12h`. So a start below N with `a_(21h)(n) <= 12h` has a term
among `1, ..., 5` at some index below `21h`. Each of these reaches 1
within five more steps, so 1 is in `P(n)`. If n and `n + d` both have
this property, `P(n)` and `P(n + d)` share the term 1. Hence each pair
counted by `U_h(d)` holds a start with `a_(21h) > 12h`, and for a
fixed d a start lies in at most two pairs.

The same argument gives `U_h(d) <= 2 E_h`, where `E_h` is the share of
the starts below N that do not reach 1 within Q steps.

[[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538 (tier 0), clause (a), turns the count on the right into the conjecture at this horizon]]:
if `#{n < 2^h : a_(21h)(n) >= 12h} = o(2^h)` along one sequence of h,
every positive orbit reaches 1. The pair `(L, tau) = (21, 12)` lies in
its second range, `tau < kappa + (3/5)(L - 2 kappa) = 12.118...` with
`kappa = 1/(2 - log2 3)`, and on the edge of its first,
`tau < (3/5)(L - 1) = 12`. So the target is implied by a hypothesis
that is already known to give the conjecture.

**Proposition 2.** If the largest of the `U_h(d)` over `0 <= d < 2^h`
tends to 0 along one sequence of h, every positive orbit reaches 1.

*Proof.* Suppose the orbit of some positive integer misses 1. Divide
it by its power of 2, take one odd step, and divide by the power of 2
again. The result t is odd, lies on the same orbit, so its orbit
misses 1, and is prime to 3 because `3x + 1` is. Put
`D = 2^(2^(2^163))`. For `N = 2^h >= D t`, L13522 with `X = N` gives a
set A of at least `N/D` odd integers in `[N/32, N)` whose orbits
reach 1, and a set B of at least `N/(D t^(25/11))` odd integers in the
same interval whose orbits reach t. An orbit from B never reaches 1.
So no orbit from A shares a term with an orbit from B, at any time.
Each pair `(a, b)` with a in A and b in B is counted by `U_h(d)` at
`d = |a - b|`, with n the smaller of the two, and `1 <= d < N`. So the
sum of `N U_h(d)` over `1 <= d < N` is at least `|A| |B|`, and

    max over d of U_h(d) >= |A| |B| / N^2 >= 1/(D^2 t^(25/11))

for every such h. This contradicts the hypothesis.

So the target lies between two statements on file: the count of
L13538 (a) at the horizon 21 implies it, and it implies the
conjecture. It is not known to be weaker than the first.

## A proof by shifts

The target asks for every shift `d < 2^h`. A proof that goes by the
size of d has a first step: *for `d = 2^floor(h/8)`, all but
`o(2^h)` of the pairs `(n, n + d)` below `2^h` share a term within
`21h + 5` steps.* Later steps would take larger powers of 2 and then
the shifts near `2^h`. No step is proved.

**Below the first step: shifts below every power of `2^h`.** *Report,
not derived here.* The argument is from an outside work. A second
reader read it once and did not derive it again. Another reran samples
that agree with it and did not prove its second step again. It rests on
the proof of
[[theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/_index|L12442 (tier 0), the almost sure merger at equal clocks of a Haar 2-adic start and its image under a fixed affine relation]],
which is author-recorded and has no review. Formal mergers are defined
under "Where the pairs of T first share a value".

*Statement.* Let `D_h >= 1` be integers with `log2 D_h = o(h)`. Then
the largest, over `0 <= d <= D_h`, of the share of the `0 <= n < 2^h`
for which the pair `(n, n + d)` has no formal merger at a clock
`t <= h` tends to 0. A formal merger at a clock `t <= h` is a common
term within `21h + 5` steps, so `U_h(d)` tends to 0 uniformly in
`d <= D_h`.

*Setting.* Let X be a Haar 2-adic integer and `Y = X + d`, with the
tracks `X_s = T^s(X)` and `Y_s = T^s(Y)`. Each of X and Y is Haar, so
its letters are independent fair bits, and the first s letters of both
tracks are fixed by X modulo `2^s`. Write
`X_s = (3^a/2^s) X + B_X(s)` and `Y_s = (3^a'/2^s) Y + B_Y(s)`, with
`a = a_s(X)`, `a' = a_s(Y)` and real offsets `B >= 0`. An
*equal-count time* is a time s with `a = a'`. There `Y_s - X_s` is an
ordinary integer: it is a 2-adic integer and a rational whose
denominator is a power of 2. Its absolute value is the *carry*. A
carry 0 at an equal-count time is a formal merger.

*What is taken from the proof of L12442.* Each item holds given the
history up to an equal-count time, because that history is one residue
of X and the rest of X is Haar.

- **Return.** The time `tau` to the next equal-count time has
  `P(tau > u) <= C_0 u^(-2/5)`, uniformly in the carry. This is its
  display (1).
- **Drift.** The next carry `c'` has mean of `c'^(1/10)` at most
  `r c^(1/10) + C_3`, with `r < 1`. This is its display (2).
- **Absorption.** From each carry, the carry 0 is reached almost
  surely.
- **Walk.** While the two odd counts differ, their difference changes
  only at a letter where the tracks disagree, by `+1` or `-1` with
  equal chances given the past. From a difference `e > 0` the mean
  number of steps to the next such letter is at most `C + v_2(e)`.
- **Offsets.** The means of `B_X(s)^(1/2)` and `B_Y(s)^(1/2)` are
  bounded uniformly in s.

*Step 1: `d <= 2^(h^(1/3))`.* Time 0 is an equal-count time with carry
d. Let `c_1, c_2, ...` be the carries at the next equal-count times,
with 0 absorbing. Fix K with `r^K 2^(1/10) <= 1` and put
`k = ceil(K h^(1/3))`. By the drift, the mean of `c_k^(1/10)` is at
most `r^k d^(1/10) + C_3/(1 - r)`, which is at most `1 + C_3/(1 - r)`.
By the return tail, each `min(tau, h)` has mean `O(h^(3/5))`. If the
first k returns take more than `h/2` steps, their truncated times sum
to at least `h/2`; by Markov's inequality this has probability
`O(k h^(3/5)/h) = O(h^(-1/15))`. Again by Markov's inequality,
`c_k > B` has probability `O(B^(-1/10))`. For the finitely many carries
`c <= B`, the chance of no absorption within `floor(h/2)` more steps
tends to 0 as h grows. Let h and then B tend to infinity. The chance of
no formal merger by the clock h tends to 0, uniformly in
`d <= 2^(h^(1/3))`.

*Step 2: `d <= D_h`.* Put
`t_0 = ceil(max(sqrt(h), 10 log2(D_h + 1)))` and
`J = ceil(sqrt(h t_0))`. Both are `o(h)`, and `J/t_0` tends to
infinity.

1. At the time `t_0` the difference e of the two odd counts has mean
   absolute value at most `sqrt(t_0)`, since each count is binomial
   with `t_0` fair trials.
2. From `t_0` on, by the walk, the difference at the letters of
   disagreement is a simple symmetric walk until it reaches 0. By
   reflection, the chance that it has not reached 0 after J jumps from
   e is `O(|e|/sqrt(J))`. Averaged over e this is `O(sqrt(t_0/J))`,
   which tends to 0.
3. The jumps fit the clock. Before J jumps the difference is at most
   `t_0 + J <= 2h`. For a free simple walk `S_i` from 0, the chance
   that `2^m` divides `e + S_i` is at most `2^(1-m) + O(1/sqrt(i + 1))`,
   because the binomial law is unimodal on its lattice with largest
   atom `O(1/sqrt(i + 1))`. Summing `C + v_2` over `m <= log2(2h)` and
   `i < J` bounds the mean time to reach 0, or to make J jumps, by
   `O(J + sqrt(J) log h)`, which is `o(h)`. Stopping the walk at 0 only
   lowers this bound. So outside a probability `o(1)` there is an
   equal-count time s with `t_0 <= s <= h/2`.
4. Outside a probability `o(1)`, `a_s(X) <= 9s/16` for every
   `t_0 <= s <= h`, by a binomial tail and `t_0 >= sqrt(h)`. Outside a
   probability `O(1/h)`, both offsets are below `h^4` at every time up
   to h, by the bound on their square roots, Markov's inequality and a
   union over the times.
5. At the first equal-count time `s >= t_0` the multiplier
   `3^a/2^s` is at most `2^(-s/10)`, since `log2 3 < 8/5`, and
   `2^(-s/10) d <= 1` because `s >= 10 log2(D_h + 1)`. So the carry is
   at most `1 + h^4`.
6. That event is fixed by X modulo `2^s`, and the rest of X is Haar.
   Step 1 with the clock `floor(h/2)`, whose range `2^((h/2)^(1/3))`
   exceeds `1 + h^4` for large h, gives a formal merger within
   `floor(h/2)` more steps outside a probability `o(1)`.

*Step 3: from Haar starts to integers.* Whether X and `X + d` merge
formally by the clock h depends on X modulo `2^h` only: the first h
letters of both tracks do, and at an equal-count time the two values
agree exactly when the two affine maps, which have the same
coefficient, have the same constant term. So the share among
`0 <= n < 2^h` is the Haar probability. ∎

*What it does not give.* The first step of the route is at
`d = 2^floor(h/8)`, where `log2 d` is not `o(h)`. There the same work
notes that an equal-count time s in `[3h/4, h]` with
`a_s <= 33 s/64` has `d 3^(a_s)/2^s <= 2^(-h/160)`, which is its reason
for the exponent `1/8`, and that two losses remain: the return may
miss that interval, and the two offsets may differ by an integer that
is not small. It proves nothing at that shift. The exact counts
below show the gap at small sizes: at 16 bits and the shift 4, a
formal merger by the clock h occurs for 11076 of 65531 pairs.

*It carries no sign.* The statement is about residues modulo `2^h`. The
mirror map is `x -> -T(-x)`, so the pair `(x, x + d)` merges formally
under the mirror map at a clock t exactly when the pair
`(y, y + d)`, `y = -x - d`, does under T. Over a full set of residues
modulo `2^h` the two maps therefore have the same number of formal
mergers by the clock h, for every d. A second reader computed the share
of the pairs with a formal merger by the clock h for both maps at 12,
16 and 20 bits, and found the same value to four digits at every shift
tried. So the statement holds for the mirror map as well, where pairs
that end in different cycles never meet. It is not a step of a proof
that must use the sign.

*Samples, not rerun.* A second reader's samples of the share of
pairs with a formal merger by the clock h, for T: at `d = 1`, `0.43`,
`0.48`, `0.55`, `0.59`, `0.64`, `0.71` and `0.81` at
`h = 32, 64, ..., 2048`; at `d = h^2`, `0.02`, `0.08`, `0.17`, `0.24`
and `0.38` at `h = 32, 64, ..., 512`. The shares rise slowly, as the
statement allows.

**The exponent `1/8` is immaterial.** *Report, not derived here; a
second reader judged that the write-up stands.* Call `M_gamma` the
statement that the largest of the `U_h(d)` over `0 <= d <= 2^(gamma h)`
tends to 0. An outside work argues that `M_gamma` for one fixed
`0 < gamma < 1` implies `M_theta` for every fixed `0 < theta < 1`: it
shows that `M_gamma` gives `M_theta` at
`theta = gamma + gamma (1 - gamma)/200`, by comparing the first
passages of the two tracks below two nested thresholds, and it
iterates. So a proof of the first step in its uniform form, over all
the shifts up to `2^(gamma h)`, at any fixed positive exponent would
give it at `1/8`. The implication gives no exponent by
itself, and it does not start from the report above: the increment
vanishes at `gamma = 0`, and shifts `2^(o(h))` supply no fixed
exponent. It stops short of the shifts near `2^h`. Its proof uses
[[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|the stationary Syracuse density of L1159 (tier 0)]]
and the timed fixed-target theorem of an outside preprint on which
[[theory/g2_divergence/L13525_finite_horizon_converse/_index|L13525 (tier 0) is conditional]].

## The test on the mirror map

The *mirror map* sends a positive integer x to `x/2` if x is even and
to `(3x - 1)/2` if x is odd. It is T on the negative integers with the
sign removed. It has three known cycles, through 1, through 5 (5, 7,
10) and through 17 (eleven terms). Every start below `2^20` enters one
of them, and so did every start sampled below.

**What the test decides.** Two starts that end in different cycles of
the mirror map share no term at any time. For a bit length h and the
shift `d = 2^floor(h/8)`, let `sigma_h` be the share of the pairs
`(n, n + d)`, with n of exactly h bits and `n + d < 2^h`, that end in
different cycles. The analogue of `U_h(d)` for the mirror map is at
least `sigma_h (1/2 - d/2^h)`, whatever the number of steps allowed.

- If `sigma_h` stays above a positive level, the first step is false
  for the mirror map. Then a proof of it for T must use what
  distinguishes the two maps, and the step is a place where the sign
  enters.
- If `sigma_h` tends to 0, the first step may hold for both maps, and
  then it does not separate them.

The two maps treat parities alike: for both, the first k parities of
`2^k` consecutive integers are every word of length k once. An
argument for the first step that uses only facts of that kind proves
it for the mirror map as well.

**Exact counts.** At 16 bits, with shift 4, 17107 of the 32764 pairs
end in different cycles, a share of `0.5221`. At 20 bits, with shift
4, 255482 of 524284, a share of `0.4873`. Among the starts of exactly
20 bits the three basins have the shares `0.3278`, `0.3240` and
`0.3482`.

**The sampled census.** Starts are drawn uniformly among the integers
of exactly h bits with `n + d < 2^h`. The error is the standard error
of the share. The last column divides the share by `0.666`, the
probability that two independent starts end in different cycles when
the basins have the shares `0.33`, `0.32`, `0.35`.

| h | shift | pairs | in different cycles | `sigma_h` | error | `sigma_h / 0.666` |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | `2^8` | 20000 | 8826 | `0.4413` | `0.0035` | `0.66` |
| 128 | `2^16` | 20000 | 7961 | `0.3981` | `0.0035` | `0.60` |
| 256 | `2^32` | 20000 | 7174 | `0.3587` | `0.0034` | `0.54` |
| 512 | `2^64` | 20000 | 6251 | `0.3125` | `0.0033` | `0.47` |
| 1024 | `2^128` | 12000 | 3252 | `0.2710` | `0.0041` | `0.41` |
| 2048 | `2^256` | 8000 | 1955 | `0.2444` | `0.0048` | `0.37` |
| 4096 | `2^512` | 6000 | 1276 | `0.2127` | `0.0053` | `0.32` |
| 8192 | `2^1024` | 5000 | 953 | `0.1906` | `0.0056` | `0.29` |
| 16384 | `2^2048` | 4000 | 659 | `0.1648` | `0.0059` | `0.25` |
| 32768 | `2^4096` | 10000 | 1583 | `0.1583` | `0.0037` | `0.24` |
| 65536 | `2^8192` | 2500 | 408 | `0.1632` | `0.0074` | `0.25` |
| 131072 | `2^16384` | 2500 | 400 | `0.1600` | `0.0073` | `0.24` |

The row at 32768 bits adds two samples with different seeds: 410 of
2500 and 1173 of 7500.

**What the table shows.**

- **A steady fall to 8192 bits.** Each doubling of h multiplies
  `sigma_h` by a factor between `0.87` and `0.90`, at all seven steps;
  their mean is `0.887`.
- **No fall from 16384 to 131072 bits.** The four shares are `0.1648`,
  `0.1583`, `0.1632` and `0.1600`. Together they are 3050 of 19000
  pairs, a share `0.1605` with error `0.0027`, and each size is within
  one error of it. A fall at the mean factor of the earlier steps
  would give `0.118` at 131072 bits, and at the slowest of the seven
  factors `0.126`; the sampled share is 5.7 and 4.6 errors above these.
- **What the sample cannot show.** Four sizes do not tell a level
  near `0.16` from a fall much slower than the earlier one.
- **The basins.** The three basins hold `0.33`, `0.32` and `0.35` of
  the sampled starts at every size up to 65536 bits, and `0.34`,
  `0.32` and `0.34` at 131072 bits.
- **A second sample.** *Report: measurements of an outside work with
  the model `gpt-6.2-astra` on 2 December 2026, read once and not
  recomputed here; unrefereed.* With starts drawn among all
  `n < 2^h - d`, not only those of exactly h bits, it finds `16.5`,
  `13.7` and `15.0` percent of the pairs in different cycles at 131072,
  262144 and 524288 bits, on 1200, 600 and 320 pairs, with 95 percent
  intervals `[14.5, 18.7]`, `[11.1, 16.6]` and `[11.5, 19.3]`. These
  agree with the level and do not exclude a slow fall.

## What the test says about the route

This is a reading of the evidence above, not a proved statement.

- **The first step fails on the mirror map, as far as the sample
  goes.** From 16384 to 131072 bits about one pair in six at this
  shift ends in different cycles, and such a pair shares no term at
  any time. If that level persists, the analogue of the first step for
  the mirror map is false.
- **So a proof of the first step for T must use the sign.** An
  argument that uses only what the two maps share, such as the first k
  parities of `2^k` consecutive integers, would prove the step for the
  mirror map too. This says what a proof must be like. It is not
  evidence that the step holds for T.
- **Most pairs at this shift end together on the mirror map as
  well.** The share that end apart is a quarter of what independent
  starts give, at every size from 16384 bits on.
- **The target itself fails on the mirror map.** Its three basins
  each hold about a third of the starts, so the pairs at a typical
  large shift end apart with probability near `0.666`.
- **How far the evidence goes.** It is a sample, on the mirror map,
  at one family of shifts, with four sizes past the fall. It does not
  show that `sigma_h` has a positive limit.

**No step of the route is proved for T.** Up to 20 bits the target
holds for the trivial reason that every start reaches 1 within the
clock.

**What would close the route.** A fall of `sigma_h` at larger sizes.
The first step would then hold, or nearly hold, for both maps, and it
would not be a place where the sign enters.

**What stays.** Propositions 1 and 2, which place the target between
the count of L13538 (a) and the conjecture. Both are unrefereed.

## Where the pairs of T first share a value

For T every pair examined shares a term, because both starts reach 1.
What matters for the route is where they first do.

A *formal merger* of a pair is a clock t at which the two orbits have
the same value and the same number of odd steps behind them. The
orbits then agree from t on. This is the mechanism the route hopes to
use: the shift is cancelled in the low bits. The *first meeting* of a
pair is the pair of clocks `(i, j)` with `T^i(n) = T^j(n + d)` that is
least for `max(i, j)`, then for `i + j`; its *value* is that common
term.

**Exact counts.** All pairs `(n, n + d)` with `1 <= n < 2^h - d` and
`d = 2^floor(h/8)`. The last four columns are about the pairs with no
formal merger at any clock.

| h | pairs | formal by the clock h | formal later | never formal | first value at most 32 | at most 256 | at most `sqrt(n)` | largest first value |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 253 | 43 | 13 | 197 | 157 | 195 | 33 | 911 |
| 12 | 4093 | 900 | 212 | 2981 | 2280 | 2780 | 2163 | 3644 |
| 16 | 65531 | 11076 | 6507 | 47948 | 36040 | 44374 | 42297 | 4616 |

**Larger sizes.** *Report: measurements of an outside work with the
model `gpt-6.2-astra` on 2 December 2026, read once and not recomputed
here; unrefereed.* The same quantities on samples of starts below
`2^h`, in percent, with 95 percent intervals. The program of that work
gives the exact rows above at `h <= 16`, and the evidence of this page
recomputes those rows with a program of its own.

| h | pairs | never formal | of these, first value at most 32 | at most 256 | at most `sqrt(n)` | largest |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 2500 | 64.0 [62.1, 65.9] | 71.2 [69.0, 73.4] | 90.9 [89.4, 92.2] | 100.0 | 3077 |
| 512 | 1800 | 47.2 [44.9, 49.5] | 70.8 [67.7, 73.8] | 91.3 [89.2, 93.0] | 100.0 | 14762 |
| 4096 | 420 | 31.7 [27.4, 36.3] | 70.7 [62.4, 77.7] | 90.2 [84.0, 94.2] | 100.0 | 6500 |
| 16384 | 2592 | 27.6 [25.9, 29.4] | 70.8 [67.4, 74.0] | 90.8 [88.4, 92.7] | 100.0 | 41303 |
| 65536 | 1824 | 24.2 [22.3, 26.3] | 69.2 [64.8, 73.4] | 89.4 [86.1, 91.9] | 100.0 | 5840 |
| 131072 | 1200 | 20.2 [18.1, 22.6] | 65.8 [59.7, 71.5] | 91.4 [87.2, 94.3] | 100.0 | 4124 |
| 262144 | 600 | 23.7 [20.4, 27.2] | 65.5 [57.4, 72.8] | 90.1 [84.1, 94.0] | 100.0 | 5690 |
| 524288 | 320 | 20.6 [16.6, 25.4] | 72.7 [61.0, 82.0] | 89.4 [79.7, 94.8] | 100.0 | 3068 |

At the nine sizes it measured from 16384 to 524288 bits, between
`13.3` and `19.6` percent of all pairs never merge formally and first
share a value at most 32. The largest first value in any of its
samples is 54830, at 24576 bits.

**What this says about the route.** The share of pairs with no formal
merger falls with the size, but among them the first value stays
small: about seven in ten meet at 32 or below, nine in ten at 256 or
below, and from 48 bits on every sampled one at `sqrt(n)` or below.
Such a pair shares a term only because both of its starts come down to
the cycle of 1. For these pairs the first step of the route is the
statement that both starts reach 1. The pair adds no mechanism, and
nothing here is a step toward that statement. At every size measured
they are a share of all pairs that is bounded below.

## What is not known

- Whether `sigma_h` has a positive limit, and whether the basins of
  the mirror map keep their shares at larger sizes.
- Whether the share of the pairs of T with no formal merger tends to
  0. In the samples it falls from 64 percent at 64 bits to about 21
  percent at 524288 bits.
- Whether the mirror map has a fourth cycle or an orbit that tends to
  infinity. Every start examined enters one of the three cycles.
- Whether the target holds at any shift `2^(c h)` with `c > 0` fixed.
  For the shifts `2^(o(h))` the report under "A proof by shifts"
  argues that it does; that report is not derived here.

## Checks

[[research/g1_tower/shifted_pairs_meeting/evidence/_index|The evidence]]
checks the clock of the target up to 20 bits, the arithmetic of the
two propositions, the three cycles and the exact counts at 16 and 20
bits, and reruns the first three rows of the census with their seed.
The other rows are retained output of the same function; the evidence
page gives the command that recomputes them. It also recomputes the
exact counts of first meetings at 8, 12 and 16 bits.
