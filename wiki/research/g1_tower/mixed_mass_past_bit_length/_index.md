---
name: research/g1_tower/mixed_mass_past_bit_length
desc: |
  The sum of z to the number of odd terms among the first L h terms,
  over 2^h consecutive starts, for horizons L past the bit length:
  exact tables at two tilts up to 36 bits on [0, 2^h) and on the mirror
  interval [-2^h, -1]; the lower bound that the start -1 gives on the
  mirror interval, which stops an argument that treats every interval
  alike at the horizon 1/log2(2z/(1+z)); the two limits of such
  arguments for the starts that do not descend, 3.995 at the tilt 8/5
  from the start -1 and 6.528 at every tilt from starts that merge;
  where the interval [0, 2^h) differs, in the endpoint after h steps;
  what a bound at the horizons 3 and 21 would give, and by L13538 at
  any horizon past 4.82 with a loss that no bound on every interval
  has; and the claims on
  file about the same sum, of which one bounds it on every interval at
  the horizons 133/100 and 181/100. No bound at the horizon 2 or
  beyond is proved.
tags: []
sources: []
created: 2026-12-01T19:08:23Z
updated: 2026-12-04T02:19:09Z
---

# research/g1_tower/mixed_mass_past_bit_length

[[research/g1_tower/_index|..]]

[[research/g1_tower/mixed_mass_past_bit_length/evidence/_index|evidence/]]: The program for the histograms of the odd count at the horizons 1 to
21, its retained histograms for the intervals [0, 2^h) and
[-2^h, -1] from 16 to 36 bits, a second program that splits the sum
at the horizon 3 by the size of the endpoint, with its outputs from
16 to 30 bits, and a checker that replays the definition at 16 bits,
reruns both programs at small sizes, and recomputes the tables and
the other figures of the page from exact integers.

***

These notes concern one sum and the claims around it.
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118 (tier 0), clause (A), gives the sum exactly at the horizon 1: the first h parities of `2^h` consecutive integers are every word once]].
[[theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer/_index|L7774 (tier 0) makes a bound for the same sum at the weight `3^(1/4)`, for each fixed interval and every time, equivalent to L529, subject to L6000]].
[[theory/models_computation/pair_trace/L7777_fixed_source_moment_supplier/_index|L7777 is the weakest open form of that bound]].
[[theory/spine_potential/L11962_fourier_absolute_norm_obstructions/_index|L11962 (tier 0) shows that a bound through absolute values of Fourier coefficients loses the factor `(2z/(1+z))^n`]].
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531 (tier 0) proves a saving past the bit length, at a horizon just above 1 and for words with four regular chunks]].
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0) bounds the sum on every set of `2^h` consecutive integers, at the tilt `8/5` and the horizons `133/100` and `181/100`]].
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529 is the open statement that no positive orbit tends to infinity]].
The cards own the statements. This page records the exact values of
the sum at computed sizes, one lower bound, and what an upper bound
would give. It proves no upper bound for the sum past the horizon 1;
the two that are proved are clause (e) of L13533.

**Standing of what is here.** The tables are data, computed for this
page by the programs under `evidence/`. The lower bound of "The mirror
interval", the remarks and the two consequences of "What a bound would
give", the two lower bounds of "Two limits for a bound on every
interval", the two facts of "Where the first interval differs" and the
remark of "Separation far past the bit length" are proved on this
page, in a few lines each; no review of them is filed. One statement
of "Two limits" is read once and marked so there.
The readings named under "Arguments that treat every interval alike"
are not filed reviews. The section "The typical path, with a
square-root tolerance" is a report of an outside work and is not
derived here. Nothing on this page has a tier.

## The sum

`T` is the shortcut map on all integers: `x/2` for even x and
`(3x + 1)/2` for odd x. For an integer n and `q >= 0`, `a_q(n)` is the
number of odd terms among `n, T(n), ..., T^(q-1)(n)`. Fix a real
`z > 1`, the *tilt*; a bit length h; and a *horizon* `L >= 1` with
`L h` an integer. For a set I of `2^h` consecutive integers the *mixed
mass* and the *free-letter value* are

    S(I) = sum over n in I of z^(a_(L h)(n)),        F = 2^h ((1 + z)/2)^(L h).

F is what `L h` independent fair letters would give for each start.
The tables below give `log2 (S/F)`. Write
`g(z) = log2(2z/(1 + z))`; `g(8/5) = 0.29956...` and
`g(3419/2000) = 0.33554...`.

- **The horizon 1: `S = F`, for every I.** By clause (A) of L118 the
  words of the first h parities of `2^h` consecutive integers are all
  the words of length h, once each.
- **The trivial bound.** A letter past the first h contributes a
  factor at most z, so `S <= F 2^((L - 1) g(z) h)`. At `z = 8/5` and
  `L = 3` it loses `0.599 h` bits.
- **The estimate.** For `eps >= 0`, call `M(z, L, eps)` the statement:
  there is a constant C with `S([0, 2^h)) <= C h^C 2^(eps h) F` for
  every h.
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0), clause (e), proves `M(8/5, 133/100, 0.009701)` and `M(8/5, 181/100, 0.069494)`, on every set of `2^h` consecutive integers]].
  No claim on file proves it at a horizon 2 or beyond with `eps`
  small; "The claims on file" lists the nearest.

**The two tilts of the tables.** Under the weight `z^a` the letters of
a typical word are odd with frequency `z/(1 + z)`. The tilt `8/5`
gives `8/13 = 0.615...`. The tilt `3419/2000` gives `0.63092...`, which
is to five decimals the frequency `theta = 1/log2 3 = 0.63092...` at
which a word neither gains nor loses size;
`theta/(1 - theta) = 1.70951...`.

## What a bound would give

**Remark 1.** If `M(z, L, eps)` holds, then for every `0 < tau < 1` the
number of `0 <= n < 2^h` with `a_(L h)(n) >= tau L h` is at most
`C h^C 2^((1 + eps) h) [((1 + z)/2) z^(-tau)]^(L h)`.

*Proof.* Each such n contributes at least `z^(tau L h)` to S.

**Remark 2.** Let `n >= 2^(h-1)` and `q >= 0`, and suppose
`T^i(n) >= n` for `0 <= i <= q`. Then
`a_q(n) >= q / log2(3 + 2^(1-h))`.

*Proof.* An odd step multiplies a term `x >= n` by
`(3 + 1/x)/2 <= (3 + 1/n)/2`, and an even step by `1/2`. So
`n <= T^q(n) <= n (3 + 1/n)^a / 2^q` with `a = a_q(n)`.

**Consequence.** Put `theta = 1/log2 3` and `z* = theta/(1 - theta)`.
Then `((1 + z*)/2) z*^(-theta) = 2^(-eta*)`, where
`eta* = 1 - H_2(theta) = 0.0500444...` is the constant of
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0), which bounds the visits of a divergent orbit below a level]].
The threshold of Remark 2 is `theta - O(2^(-h))`. So `M(z*, L, eps)`
bounds the number of n of exactly h bits whose terms `T^i(n)`,
`0 <= i <= L h`, are all at least n by
`C' h^C 2^((1 + eps - L eta*) h)`. When `L eta* > 1 + eps` this is
below 1 for large h, and there is no such n. Since
`21 eta* = 1.0509...`, the horizon 21 is enough with `eps < 0.0509`,
and the horizon 20 only with `eps < 0.0008`. At the rational tilt
`3419/2000` the rate differs from `eta*` by less than `10^-10`, and
the same holds.

A positive orbit that tends to infinity has terms n of unbounded size
after which it never goes below n. So `M(z*, 21, eps)` with
`eps < 0.0509` would give L529.

**All three pillars, from a smaller horizon.**
[[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538 (tier 0) proves, on L13522, that `M(z, L, eps)` with a loss below an explicit allowance gives that every positive orbit reaches 1]].
One orbit that does not reach 1 puts a fixed share of the starts below
`2^h` on paths that never go below 7, and those paths have many odd
terms. The allowance is
`(kappa + (3/5)(L - 2 kappa)) log2 z - L D(z)` at a horizon
`L > 2 kappa = 4.818...`, with `kappa = 1/(2 - log2 3)` and
`D(z) = log2((1 + z)/2)`; without the descent of a typical path it is
`(3/5)(L - 1) log2 z - L D(z)`. So `M(3419/2000, 21, 1/20)` is enough,
and so is `M(17/16, 6, 1/256)`, at a horizon below `6.528...` and a
tilt next to 1. A count is enough as well: few starts below `2^h` with
at least `2.51 h` odd terms among their first `5h`.

**At the horizon 3.** A bound at a short horizon already moves a
filed count. `N(H)` is the number of odd starts of H bits whose first
16H odd terms are at least `2^(floor(H/2))`, as in L13531. The best
bound proved is `N(H) <= C H^3 2^(0.96446 H)`,
[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|by L13537 (tier 0)]],
from the estimate of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0)]]
at the horizon `171/100`, which holds on every interval; L13533 itself
has `0.9654`, from the horizon `5/3`.
Suppose `M(8/5, 3, eps)` holds and
put `p = 8/13`, `beta = log2 3`. By Remark 1 with `tau = p`, at most
`C h^C 2^((3 H_2(p) - 2 + eps) h)` of the `n < 2^h` have more than
`3 p h` odd terms among their first `3h`; here
`3 H_2(p) - 2 = 0.88370...`. Follow a start counted by `N(H)` through
tests. The head is first the start, then the least odd term met so
far. A head of h bits passes its test when at most `3 p h` of its
first `3h` terms are odd.

- **A passed test lowers the head.** The terms read are above the
  floor, so the exact product gives a new head of at most
  `(3 beta p - 2) h + O(1)` bits; `3 beta p - 2 = 0.92608...`.
- **The tests fit in the protected terms.** A passed test reads at
  most `p/(1 - beta p)` odd terms for each bit that the head loses.
  Before the last test the head has lost at most `H/2` bits, and the
  last test reads at most `3 p H` odd terms. The total is at most
  `(p/(2 (1 - beta p)) + 3 p) H + O(1) = 14.33... H`, below `16 H`,
  after at most ten tests.
- **Some test fails.** Otherwise a protected odd term would have at
  most `H/2` bits and lie below the floor.
- **The count.** The first failing head has `h >= H/2` bits and is one
  of at most `C h^C 2^((3 H_2(p) - 2 + eps) h)` integers. Every earlier
  odd term is at least the head, so by clause (a) of
  [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528 (tier 0)]]
  a head of h bits comes from `O(H^2 2^(H - h))` starts.

Summing over h, which is worst at `h = H/2`:
`N(H) <= C' H^c 2^(theta H)` with
`theta = 1 - (3 (1 - H_2(p)) - eps)/2`. At `eps = 1/100` this is
`theta = 0.94685...`, below the value `H_2(1/log2 3) = 0.94995...` that
one window of free parities cannot pass; it stays below it for every
`eps < 0.0162`. This bounds a number of starts and excludes none.

**Beside L7774.** That claim takes the weight `z = 3^(1/4)`, fixes the
interval `[0, 2^j)` and lets the time t run: a bound `C_j 2^j r_j^t`
for every t, with constants that may depend on j, is there equivalent
to L529, subject to L6000. The estimate above fixes instead the ratio
L of the time to the bit length and asks for constants uniform in h.
Neither statement is a case of the other. The consequence is the same.

## The tables

Each entry is `log2 (S/F)`, from exact integers; only the logarithm is
rounded. The sizes are `h = 16, 20, 24, 28, 30, 32, 34, 36`.

`z = 8/5`, the interval `[0, 2^h)`:

| h | `L = 2` | `L = 3` | `L = 4` | `L = 5` | `L = 8` | `L = 12` | `L = 21` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | `-0.021` | `0.073` | `0.258` | `0.209` | `-1.409` | `-4.463` | `-10.333` |
| 20 | `-0.021` | `-0.053` | `-0.019` | `-0.128` | `-1.269` | `-4.286` | `-11.614` |
| 24 | `-0.017` | `-0.040` | `-0.051` | `-0.110` | `-0.960` | `-3.105` | `-11.128` |
| 28 | `-0.006` | `-0.018` | `-0.030` | `-0.090` | `-0.519` | `-1.585` | `-5.626` |
| 30 | `-0.003` | `-0.010` | `-0.022` | `-0.068` | `-0.379` | `-1.519` | `-7.635` |
| 32 | `-0.002` | `-0.006` | `-0.021` | `-0.050` | `-0.284` | `-1.295` | `-8.794` |
| 34 | `-0.001` | `-0.004` | `-0.018` | `-0.037` | `-0.259` | `-1.150` | `-5.252` |
| 36 | `-0.000` | `-0.003` | `-0.014` | `-0.028` | `-0.217` | `-1.043` | `-7.396` |

`z = 8/5`, the mirror interval `[-2^h, -1]`:

| h | `L = 2` | `L = 3` | `L = 4` | `L = 5` | `L = 8` | `L = 12` | `L = 21` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | `0.068` | `1.682` | `6.044` | `10.817` | `25.195` | `44.367` | `87.504` |
| 20 | `0.037` | `1.527` | `6.945` | `12.925` | `30.898` | `54.863` | `108.784` |
| 24 | `0.024` | `1.339` | `7.809` | `14.992` | `36.560` | `65.318` | `130.023` |
| 28 | `0.006` | `1.134` | `8.650` | `17.034` | `42.197` | `75.748` | `151.237` |
| 30 | `0.003` | `1.037` | `9.065` | `18.049` | `45.009` | `80.957` | `161.838` |
| 32 | `0.002` | `0.945` | `9.476` | `19.060` | `47.818` | `86.162` | `172.435` |
| 34 | `0.001` | `0.857` | `9.885` | `20.069` | `50.624` | `91.364` | `183.030` |
| 36 | `0.001` | `0.775` | `10.292` | `21.075` | `53.428` | `96.564` | `193.622` |

`z = 3419/2000`, the interval `[0, 2^h)`:

| h | `L = 2` | `L = 3` | `L = 4` | `L = 5` | `L = 8` | `L = 12` | `L = 21` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | `-0.030` | `0.043` | `0.169` | `0.042` | `-1.797` | `-5.628` | `-13.367` |
| 20 | `-0.020` | `-0.090` | `-0.120` | `-0.305` | `-1.635` | `-5.135` | `-14.587` |
| 24 | `-0.021` | `-0.057` | `-0.102` | `-0.186` | `-1.083` | `-3.466` | `-13.604` |
| 28 | `-0.006` | `-0.021` | `-0.045` | `-0.130` | `-0.386` | `-1.281` | `-6.670` |
| 30 | `-0.003` | `-0.006` | `-0.028` | `-0.084` | `-0.225` | `-1.539` | `-9.366` |
| 32 | `-0.002` | `-0.002` | `-0.029` | `-0.053` | `-0.106` | `-1.227` | `-10.950` |
| 34 | `-0.001` | `-0.002` | `-0.025` | `-0.035` | `-0.145` | `-1.105` | `-5.909` |
| 36 | `-0.000` | `-0.001` | `-0.019` | `-0.024` | `-0.133` | `-0.987` | `-9.122` |

`z = 3419/2000`, the mirror interval `[-2^h, -1]`:

| h | `L = 2` | `L = 3` | `L = 4` | `L = 5` | `L = 8` | `L = 12` | `L = 21` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | `0.112` | `2.613` | `7.783` | `13.146` | `29.252` | `50.727` | `99.046` |
| 20 | `0.070` | `2.701` | `9.186` | `15.895` | `36.027` | `62.871` | `123.270` |
| 24 | `0.043` | `2.751` | `10.572` | `18.624` | `42.783` | `74.996` | `147.474` |
| 28 | `0.013` | `2.779` | `11.949` | `21.344` | `49.530` | `87.111` | `171.669` |
| 30 | `0.007` | `2.793` | `12.635` | `22.702` | `52.901` | `93.167` | `183.765` |
| 32 | `0.005` | `2.806` | `13.321` | `24.059` | `56.271` | `99.222` | `195.859` |
| 34 | `0.003` | `2.819` | `14.007` | `25.416` | `59.641` | `105.276` | `207.954` |
| 36 | `0.002` | `2.831` | `14.692` | `26.772` | `63.011` | `111.330` | `220.047` |

## The interval `[0, 2^h)`

- **From 20 bits on every entry is negative.** The mass is below the
  free-letter value at every horizon of the table and at both tilts.
  At 16 bits the entries at the horizons 3, 4 and 5 are positive.
- **The horizon 3.** At `z = 8/5` the entry is `0.073` at 16 bits,
  then negative, and it rises towards 0:
  `-0.053, -0.040, -0.018, -0.010, -0.006, -0.004, -0.003` at 20, 24,
  28, 30, 32, 34 and 36 bits. The slack of `M(8/5, 3, 1/100)` is
  `h/100`, which is `0.16` at 16 bits and `0.36` at 36: at every size
  of the table the mass is below `2^(h/100) F`. At small sizes it is
  not. The entry is above `h/100` for every h from 7 to 14, and it is
  largest at `h = 9`, where it is `0.422`. The factor `C h^C` of the
  estimate allows this.
- **The horizons 8 and 12.** The entries are negative. At `z = 8/5`
  they rise with h from 20 bits on; at `z = 3419/2000` they rise
  overall, with small reversals. None crosses 0.
- **The horizon 21 is carried by a handful of starts.** Its entries
  are far below 0 and not monotone. At 28 bits the nine starts with
  356 odd terms in 588 steps carry 77% of the mass at `z = 8/5`; at 34
  bits one start, with 440 odd terms in 714 steps, carries 64% of it;
  at 36 bits the sixty starts with 453 to 457 odd terms in 756 steps
  carry 67% of it, none of them more than 4%.
  So an entry at this horizon is a statement about the few longest
  orbits of the size, not about a typical start, and no growth in h
  can be read from these sizes.

## The mirror interval

**The bound.** The integer `-1` is odd and `T(-1) = -1`. So
`a_q(-1) = q` for every q, and on the mirror interval
`S >= z^(L h)`, that is

    log2 (S/F) >= (L g(z) - 1) h.

When `L > 1/g(z)` the ratio grows at least exponentially in h, and
when `L > (1 + eps)/g(z)` the statement `M(z, L, eps)`, read on the
mirror interval, is false. The thresholds are `1/g(8/5) = 3.338...`
and `1/g(3419/2000) = 2.980...`.

**What it means for a proof.** At the horizon 1 the sum is the same on
every interval. An argument for `M(z, L, eps)` that uses of `[0, 2^h)`
only that it holds `2^h` consecutive integers proves the same bound on
the mirror interval. It therefore cannot reach a horizon above
`(1 + eps)/g(z)`: `3.37` at `z = 8/5` with `eps = 1/100`, and less
than 3 at `z = 3419/2000` with `eps < 0.0066`. The consequence of
"What a bound would give" needs the horizon 20 or more. So a proof of
it must use something that tells the two intervals apart. On
`[0, 2^h)` the class of `-1` modulo `2^h` is held by `2^h - 1`, whose
first h letters are odd and whose next term is `3^h - 1`; on the mirror
interval it is held by `-1` itself, whose letters are odd for ever.
"Two limits for a bound on every interval" gives the horizons at which
such an argument stops for the starts that do not descend, and "Where
the first interval differs" says what an argument can use.

**The same factor in L11962.** There a fixed atom of mass w forces the
sum of the absolute values of the Fourier coefficients to be at least
`w (2z/(1 + z))^n`, and the atom at `-1` is a translate that tests a
norm. Here the atom bounds the sum itself from below, on an interval
that holds `-1`.

**Measured.** Growth of the entry per bit of h between the last two
sizes, against the line `L g(z) - 1`:

| `L` | 3 | 4 | 5 | 8 | 12 | 21 |
|---|---:|---:|---:|---:|---:|---:|
| `z = 8/5`: growth per bit | `-0.0413` | `0.2034` | `0.5032` | `1.4019` | `2.6001` | `5.2961` |
| `L log2(2z/(1+z)) - 1` | `-0.1013` | `0.1982` | `0.4978` | `1.3965` | `2.5947` | `5.2908` |
| `z = 3419/2000`: growth per bit | `0.0062` | `0.3426` | `0.6782` | `1.6848` | `3.0270` | `6.0469` |
| `L log2(2z/(1+z)) - 1` | `0.0066` | `0.3422` | `0.6777` | `1.6844` | `3.0266` | `6.0465` |

From the horizon 4 on, the growth is above the line by less than
`0.007`, and the excess shrinks with h. At the horizon 3 the entry at
`z = 8/5` falls with h, so the statement `M(8/5, 3, eps)` is not
refuted on the mirror interval; at `z = 3419/2000` it rises slowly,
as the line `3 g - 1 = 0.0066` allows.

The mass over `z^(L h)` is, at each size, the same number at the
horizons 8, 12 and 21, to five decimals, and larger by less than
`0.002` at the horizon 5. Its `log2`:

| h | 16 | 20 | 24 | 28 | 30 | 32 | 34 | 36 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `z = 8/5` | `2.852` | `2.968` | `3.045` | `3.096` | `3.115` | `3.131` | `3.143` | `3.154` |
| `z = 3419/2000` | `2.302` | `2.340` | `2.358` | `2.367` | `2.369` | `2.371` | `2.372` | `2.373` |

So from the horizon 8 on the mass of the mirror interval is `z^(L h)`
times a factor that does not depend on L and grows slowly with h: a
start that reaches `-1` after e even steps contributes `z^(L h - e)`,
and these starts carry the sum. The other cycles on the negative
integers, through `-5` and `-17`, have 2 odd terms in 3 and 7 in 11. A
start in one of them gains `0.074` and `0.053` bits per step over the
free-letter value at `z = 8/5`, against `0.300` at `-1`, and does not
show.

## Two limits for a bound on every interval

Write `beta = log2 3`, `p* = 1/beta`, `D(z) = log2((1 + z)/2)` and
`kappa = 1/(2 - beta) = 2.40942...`. By Remark 1, the estimate
`M(z, L, eps)` bounds the starts with at least `p* L h` odd terms by
`C h^C 2^((1 + eps - L (p* log2 z - D(z))) h)`. So it says something
about the starts that do not descend only when its loss is below the
*critical saving*: `eps < L (p* log2 z - D(z))`. The saving per step,
`p* log2 z - D(z)`, is `0.0493...` at `z = 8/5` and largest at
`z = theta/(1 - theta)`, where it is `eta*`. Call a bound *uniform*
when it holds, with one constant, on every set of `2^h` consecutive
integers. Two families of starts limit the uniform bounds.

**The start `-1`, at a fixed tilt.** On an interval that holds `-1`
the sum is at least `z^(L h)`. A uniform bound therefore has
`eps >= L g(z) - 1`, and its loss is not below the critical saving once

    L >= 1/((1 - p*) log2 z),

which is `3.995...` at `z = 8/5` and `3.502...` at `z = 3419/2000`.
This horizon grows without bound as z tends to 1.

**Starts that merge, at every tilt.** Fix `z > 1` and `L > 2 kappa`.
For every `eta > 0` and every large h there is a set of `2^h`
consecutive positive integers on which the sum is at least
`2^((1 - eta) h) z^((L - kappa) h)`.

*Proof.* Take the odd starts of h bits. By the typical path of the
proof of clause (c) of
[[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524]],
which is section 1 of the proof of L13523, all of them outside a set of
`O(2^((1 - delta) h))` reach their l-th odd term, for
`l = floor((kappa - eta') h)`, after `2 l + O(eps h)` steps of T, at a
value of at most `2 eta' h/kappa` bits. So at least
`2^((1 - 2 eta'/kappa) h)/h^2` of them share one time s, one value
`y = T^s(n)` and the number `a = l` of odd terms before it. Choose
`K >= 0` with `y + 3^a K = -1` modulo `2^(q - s)`, `q = floor(L h)`.
The starts `n + 2^s K` keep their first s letters, by the lift of
Lemma 1.2 of the proof of L13531, and reach `y + 3^a K` at the time s;
its next `q - s` letters are odd, like those of `-1`. So each of these
starts has `a + q - s >= (L - kappa) h` odd terms among its first q,
for `eps` small against `eta'`, and they lie in one set of `2^h`
consecutive integers. ∎

A uniform bound therefore has `eps >= L g(z) - kappa log2 z` for
`L > 2 kappa`, and its loss is not below the critical saving once
`L (1 - p*) >= kappa`:

    L >= kappa/(1 - p*) = 6.52835...,

whatever the tilt.

The same floor closes the consequence of L13538 to uniform bounds
earlier. Its clause (c) is the family above, and the floor
`L g(z) - kappa log2 z` exceeds the allowance of that claim by exactly
`(2/5)(L - 2 kappa) log2 z`, at every tilt and every `L > 2 kappa`. At
`z = 17/16` and `L = 6` the floor is `0.0476...` against an allowance
of `0.00635...`. So a bound that holds on every set of `2^h`
consecutive integers gives the conjecture through that claim at no
horizon. Between `2 kappa` and `6.528...` it can still say something
about the starts that do not descend, and nothing that reaches the
allowance.

**The two side by side.** The start `-1` gives the sum the exponent
`L log2 z`, and the merging starts give `1 + (L - kappa) log2 z`. The
second is the larger exactly when `kappa log2 z < 1`, that is for
tilts below `4/3`; at `z = 4/3` the two horizons coincide. For a tilt
above `4/3` the single start `-1` stops a uniform bound first, at
`3.995...` for `8/5`. For a tilt near 1 the start `-1` weighs little,
and what stops a uniform bound is the family, at `6.528...`. The
consequence for L529 in "What a bound would give" needs the horizon 20
or more. So no bound that holds on every set of `2^h` consecutive
integers gives it, at any tilt. The merging starts are positive: what
a proof must use is not the sign of the starts but that the interval
is the first one.

**Below `6.528...` there is a uniform bound with a loss below the
critical saving, at a tilt close to 1.** This half comes from work by
the outside model `gpt-6.2-astra` on the open step of L13523, with one
adversarial reading by that model on 2026-12-01, whose verdict was
that it stands; the reading is not independent in the sense of the
corpus. It rests on an estimate that is not on file: on every set of
`2^h` consecutive integers the letters up to `(2 kappa - eta) h` are
odd half the time, within a tolerance, outside a power saving. It was
read once and is not derived here. The limit `6.528...` itself, which
is the half derived above, is from the same work.

**Two uniform bounds at the tilt `8/5` are proved.**
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|Clause (e) of L13533 (tier 0)]]
gives `M(8/5, 133/100, 0.009701)` and `M(8/5, 181/100, 0.069494)` on
every set of `2^h` consecutive integers. Each loss is below its
critical saving, which is `0.0655...` at the first horizon and
`0.0892...` at the second. The second loss is also below
`L (1 - H_2(8/13)) = 0.0701...`, the saving of free letters at the
frequency `8/13` that the tilt favours. They come from one estimate,
clause (c) of that claim, which bounds the sum at every horizon and
every tilt by a rate that a finite program bounds from above; the
program was run at these two horizons. By the first limit above, at
the tilt `8/5` no estimate of that kind keeps a loss below the
critical saving from the horizon `3.995...` on.

## Where the first interval differs

**The endpoint.** Let `0 <= r < 2^h`, `a = a_h(r)` and `n = r + 2^h k`
with k an integer. Then

    k 3^a <= T^h(n) < (k + 1) 3^a.

*Proof.* By the lift, `T^h(r + 2^h k) = T^h(r) + 3^a k`. And
`T^h(r) >= 0`, while `T^h(r - 2^h) = T^h(r) - 3^a < 0`, because T
sends a negative integer to a negative integer. ∎

So the h letters of a start fix its endpoint modulo `3^a`, and the
interval fixes which representative it is: on `[0, 2^h)` the least
nonnegative one, `0 <= T^h(n) < 3^(a_h(n))`; on the mirror interval,
that one minus `3^a`. A bound that reads the interval only through
phases on a circle keeps the class and forgets the representative,
and it then holds on every interval.

**The low endpoints are free.** Let `1 < z < 3`, `xi = log_3 z` and
`n >= 1`. Since `2^q T^q(n) >= 3^(a_q(n)) n`,

    z^(a_q(n)) <= (2^q T^q(n)/n)^xi,

and the sum of `n^(-xi)` over `1 <= n < 2^h` is at most
`2^((1 - xi) h)/(1 - xi)`. So the starts of `[0, 2^h)` whose value
after `3h` steps is at most `2^(v h)` contribute at most a constant
times `2^((1 + xi (2 + v)) h)`. At `z = 8/5` this is within the bound
of `M(8/5, 3, 1/100)` for

    v <= v_0 = (3 D(8/5) + 1/100)/xi - 2 = 0.67763....

What is left of that estimate is the sum over the starts that end
above `2^(v_0 h)`. They carry most of the sum at computed sizes:

| h | 16 | 20 | 22 | 24 | 26 | 28 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Share of the sum from starts that end above `2^(v_0 h)` | `0.606` | `0.672` | `0.704` | `0.737` | `0.755` | `0.777` | `0.791` |
| Number of those starts | 8,317 | 117,464 | 436,329 | 1,711,645 | 6,249,277 | 24,360,454 | 92,915,323 |

The figures are exact counts by a second program of the evidence; they
agree with those of the reading named above. They are data, and bound
nothing.

## Arguments that treat every interval alike

Two published tools were read against the estimate at the horizon 3,
in this form: under the weight `(8/5)^a`, every set of `2^h`
consecutive residues modulo `2^(3h)` has mass at most
`C h^C 2^(h/100)` times its share. Each reading was one session of the
model Claude Fable 5.2, on 2026-12-01, with exact checks at small
sizes. That is also the model that wrote this page, so the readings
are not independent of it in the sense of the corpus, and they are not
filed reviews. Each ends at a hypothesis that fails. Of what follows,
the ratios of the inverse branches, the law of a binary digit given
the lower ones and the bound from `-1` were derived again for this
page; the rest was read once.

- **The slicing theorem for sets invariant under two multiplications.**
  [[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin's theorem on the intersections of such sets]]
  needs closed subsets of the real circle, one invariant under
  `x -> 2x` and one under `x -> 3x`, and uses the invariance to enclose
  each in a self-similar set with a real ratio. The weighted law of the
  parities is self-similar in the 2-adic metric only. The inverse
  branches of T are `x -> 2x` and `x -> (2x - 1)/3`. Both contract by
  `1/2` in the 2-adic metric; on the real line their ratios are 2 and
  `2/3`. In the 2-adic metric the theorem would bound the mass of a
  residue class, which clause (A) of L118 gives exactly, and a set of
  consecutive integers is not a ball there.
  [[research/g2_divergence/b1/bad_set_structure_l9/leads/furstenberg_slicing_import/_index|The lead on importing the slicing theorem]]
  records the reading.
- **The inverse theorem for norms of convolutions**, of the same
  paper. Its model asks for one system of digits that are independent
  and of real sizes in geometric progression. The residue of a word
  has two systems with one property each. Its letters, once the odd
  counts of the pieces are fixed, give independent terms, but a term is
  a dilate by a 2-adic unit and has no small size on the circle. Its
  binary digits have sizes in geometric progression, but given the
  lower digits the digit j is 1 with probability `8/13` or `5/13`,
  according to the parity of `T^j(n mod 2^j)`. The inverse theorem
  itself applies to the pieces and gives no bound for an interval.
- **Both treat every interval alike.** The slicing theorem holds for
  every affine image, and the norms are sums over all dyadic
  intervals. So by "The mirror interval" neither could pass the horizon
  `1/g(z)`, whatever else held. Both readers derived that bound for
  themselves.

## Separation far past the bit length

The separation step of L13531, Lemma 4.1 of its proof, is where that
proof uses the Subspace theorem, and why its clauses (c) and (d) are
not effective. Far past the bit length the same step is elementary.

**Remark 3.** Let `P > 1` be a power of 2, `D > 1` an odd integer with
an inverse `D'` modulo P, and w an integer with
`0 < |w| < min(D, P/2)`. Then the distance from `D' w / P` to the
nearest integer is at least `1/(2D)`.

*Proof.* Let `u = D' w mod P` with `|u| <= P/2`. If `|u|/P < 1/(2D)`,
then `|D u| < P/2` and `|D u - w| < P`. Since `D u = w mod P`, this
gives `D u = w`. Here `u != 0`, because w is not 0 modulo P. So
`|w| >= D`, against the hypothesis.

In the layout of that proof a chunk ends after `a_t` odd letters,
`D = 3^(a_t)`, and the interval has relative length `1/M`. The step
shows that an integer w formed from the offsets of the words of the
chunk, with `D' w / P` within `4/M` of an integer, is 0. By the remark
this holds whenever `3^(a_t) < M/8` and `|w| < min(D, P/2)`, at every
size and with no use of the theorem. At the horizon L,
`M = 2^((L - 1) h)`. At the horizon 3 the condition `3^(a_t) < M/8`
reads `a_t < 1.26 h - 1.9`, which holds for every chunk among the
first h letters once `h >= 8`. So an argument at the horizon 3 in the
manner of L13531 would have an effective separation.

In L13531 itself `M = 2^(q - h)` with `q - h` about `(1 + d) h/m`, and
every chunk that the step treats has `3^(a_t) > M`. The remark does
not apply there and makes no part of its clauses effective. The remark
was noticed in the second reading named above and is derived again
here.

## The typical path, with a square-root tolerance

*Report, not derived here.* The statement and its argument are from an
outside work on a route through paired starts. A second reader proved
the count of its step 3 again in outline and found the estimate sound.
No review is filed.

**Statement.** Write `b(m)` for the bit length of m, and
`beta = log2 3`, `kappa = 1/(2 - beta)` as above. For a bit length h
put `K = ceil((log2(h + 2))^4)`. As h grows, for every `1 <= n < 2^h`
outside a set of `o(2^h)` starts there is a time `t = t(n)` with

    b(T^t(n)) < K,
    |t - 2 kappa h| <= C sqrt(h) log2 h,
    |a_i(n) - i/2| <= C sqrt(h) log2 h   for every 0 <= i <= t,

with an absolute constant C.

**Beside the path on file.** The typical path on file is section 1 of
the proof of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0)]],
which clause (c) of L13524 and "Starts that merge" above use. It
follows the odd terms, its tolerance is `O(eps h)` for a fixed small
`eps`, and its exceptional set has a power saving. The statement here
follows the steps of T, has a tolerance of the order of
`sqrt(h) log h`, and has an exceptional set that is only `o(2^h)`:
the starts below `2^h/h^2`, and `C h^C 2^h exp(-2 (log2 h)^2)` others.

**Argument.**

1. *Small starts.* Discard the starts below `2^h/h^2`. The others have
   `log2 n = h + O(log h)`.
2. *Bad words.* Call an integer m of `b >= K` bits *bad* when
   `|a_i(m) - i/2| > sqrt(b) log2 h` for some `i <= b`. By clause (A)
   of L118 the first b letters of the integers of `[0, 2^b)` are every
   word once. A binomial tail, from Markov's inequality for the
   exponential of the centred count with `cosh(v/2) <= exp(v^2/8)`,
   and a union over `i <= b` give at most
   `2^b 2b exp(-2 (log2 h)^2)` bad integers of b bits.
3. *Few starts have a bad running minimum.* Let `m = T^s(n)` be a
   running minimum of the orbit of n, that is, at most every earlier
   term, with `s <= 20h`, and put `d = a_s(n)`. The exact product of
   the steps is `m = n (3^d/2^s) Z`, where Z is the product of
   `1 + 1/(3x)` over the d odd terms x before the time s. Each such x
   is at least m, so `1 <= Z <= exp(s/(3m))`, and n lies in
   `[A exp(-s/(3m)), A]` with `A = 2^s m/3^d`. If `b(m) >= K` and this
   interval meets `[1, 2^h)`, then `A <= 2^(h+1)` for large h and the
   interval holds `O(1 + h 2^(h - b(m)))` integers. Sum over the bad m
   of each bit length up to h, over `s <= 20h` and over `d <= s`. At
   most `C h^C 2^h exp(-2 (log2 h)^2)` starts below `2^h` have a bad
   running minimum of at least K bits within `20h` steps. This is the
   count of clause (a) of
   [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528 (tier 0)]],
   made at a clock of T and with the odd count recorded.
4. *Stages.* Take a start n that is left. From a running minimum m of
   `b >= K` bits, which is not bad, follow the orbit to its first
   term at most `2^(0.9 b)`. This takes at most b steps. Otherwise
   the product and the test of step 2 at `i = b` give
   `log2 T^b(m) <= beta b/2 + O(sqrt(b) log h + b 2^(-0.9 b))`, which
   is below `0.9 b` for large h, because `sqrt(b) >= (log2 h)^2`. The
   term reached is again a running minimum of the orbit of n, of at
   most `0.91 b` bits. Repeat from it, until a running minimum has
   fewer than K bits; let t be its time. The bit lengths of the
   stages fall geometrically from at most h. So the stages take fewer
   than `20h` steps in all, as step 3 needs, and the square roots of
   their bit lengths sum to `O(sqrt(h))`.
5. *The three properties.* Inside a stage from m the count of odd
   letters is within `sqrt(b(m)) log2 h` of half the number of steps.
   Adding over the earlier stages gives
   `|a_i(n) - i/2| = O(sqrt(h) log h)` for every `i <= t`. In a stage
   every term before the cut exceeds `2^(0.9 b)`, so the factors
   `1 + 1/(3x)` change `log2` by `O(b 2^(-0.9 b))`, and by `O(1)` in
   all. So `log2 T^t(n)` is
   `log2 n - (1 - beta/2) t + O(sqrt(h) log h)`, by the product and
   the count of odd letters. Since `0 <= log2 T^t(n) < K`,
   `K = o(sqrt(h) log h)` and `log2 n = h + O(log h)`, this gives that
   t is `2 kappa h + O(sqrt(h) log h)`. ∎

**What it is not.** It is a statement about `[1, 2^h)` and it has no
power saving. So it is not the estimate that "Two limits for a bound
on every interval" calls not on file, which is asked on every set of
`2^h` consecutive integers and outside a power saving. It bounds no
mixed mass.

**The route it comes from.** *Report, not derived here.* The same work
proposes a route through paired starts at this clock. For
`h <= j < h + w`, with w even and about `h^(2/3)`, it pairs each
`r < 2^j` with `r + 2^j`, takes the difference of their counts of odd
minus even letters in the w steps after the time `floor(2 kappa h)`,
sums it over the r with a given `a_j(r)`, and asks that the positive
parts of these sums, divided by `w 2^(j+1)` and summed, tend to 0;
with L13522 that would give the conjecture. Its first step, the same
for the row `a_j(r) = floor(j/2)` alone, is not proved. What the work
has is an exact cancellation among the three places `i`, `i + 2`,
`i + 4` of one odd letter in a block of five letters, which covers a
share `3/80` of the pairs of a word and a ternary digit level of that
row. The square-root tolerance above is what lets a window of
`h^(2/3)` steps be placed at the clock.

## The claims on file

- **What a bound on the first interval would give.**
  [[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538 (tier 0): a loss below an explicit allowance at a horizon past `2 kappa` gives the conjecture, on L13522, and no bound on every interval has so small a loss]].
- **A weaker target on pairs of starts.**
  [[research/g1_tower/shifted_pairs_meeting/_index|The count of L13538 (a) at the horizon 21 implies that few pairs of starts at any fixed distance fail to merge within `21h + 5` steps, and that implies the conjecture; a census of the mirror map shows, as far as a sample goes, that the first step of a proof by shifts would have to use the sign, and no step is proved]].
- **The same sum, another question.** L7774, as above; L7777 asks only
  that the sum of L7774 stays bounded along some sequence of times,
  for each interval.
- **One bit length.**
  [[theory/spine_potential/L11956_uniform_band_moment_consumer/_index|L11956 (tier 0) turns a uniform bound for the sum over the starts of one bit length, at every time, into L529]];
  [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959 (tier 0) is the equality up to the bit length there, and a finite comparison up to 12 steps past it]];
  [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|L11958 is the open comparison past the bit length]].
- **On the first interval, at the horizon `6.528...`.**
  [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) proves that the estimate on `[0, 2^h)` at the horizon `kappa/(1 - p*)`, for some tilt above 1 and a loss below the critical saving, is equivalent to a uniform linear floor for the even steps of every orbit, with L13522 for one direction]].
  Neither is proved. The statement is about the first interval: by
  the second limit of "Two limits for a bound on every interval", no
  bound on every interval has a loss below the critical saving at
  this horizon.
- **On the first interval, past that horizon, below the mass of
  `-1`.**
  [[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|L13536 (tier 0), clause (e), on L13534, bounds the sum on `[0, 2^h)` by `z^(L h)` times a factor that tends to 0, in three cases: the horizon 7 with the tilt `sqrt(h)`; the horizon 7 with the tilt `8/5`, for the starts that end in one set of `2^(17h/10)` consecutive integers; and the tilt `8/5` from the clock `h^64` on]].
  The factor is `exp(-c (ln h)^2)` or `h^(-c)`. On the mirror
  interval the start `-1` alone gives `z^(L h)`, so each of these
  bounds fails there. They are far above the free value, so they are
  not the estimate `M(z, L, eps)`; the whole sum at a fixed tilt and a
  fixed horizon is not bounded by them.
- **One endpoint at a time gives no saving.** The starts of
  `[0, 2^h)` with s even steps among q, `s <= h`, end at no more than
  `2^(h+1) 3^(q-s)/2^q + 1` integers, by the identity of a segment,
  and clause (c) of L13536 bounds the starts that reach one of them by
  `C_v v^s`. With `beta = log2 3`, the product is below `2^h` only
  when `s/q > (beta - 1)/(beta - log2 v)`. That is `0.633...` at the
  base `2^gamma = 1.5814` of that clause, and it cannot go below
  `beta - 1 = 0.585...`, because the base is at least `3/2`. The
  typical share of even steps is `1/2`, which a base `4/3` would
  reach. So a count by single endpoints says nothing about the starts
  with at most half of their steps even. The starts that do not
  descend are among them: they have fewer than
  `1 - 1/beta = 0.369...` of their steps even.
- **On every interval, a little past the bit length.**
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0), clause (c), bounds the sum on every set of `2^h` consecutive integers, at every horizon and tilt, by a rate that a finite program bounds; clause (e) is the result at the tilt `8/5` and the horizons `133/100` and `181/100`]].
- **With a loss.**
  [[theory/spine_potential/L8959_labelled_second_window_bounds/_index|L8959 (tier 0) bounds a weighted form of the sum over the times from h to 2h - 1, with a loss]];
  [[theory/models_computation/moving_scale_hubs/L5441_doubled_parity_horizon/_index|L5441 (tier 0) counts through all the words of the longer time]].
- **What cannot prove it.** L11962, as above;
  [[theory/spine_potential/L11977_residue_green_moment_limits/_index|L11977 (tier 0) shows that the second moment of the law of the residue at the horizon grows, so second moments do not reach far past the bit length]].
- **In the library.**
  [[../library/rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Rozier's Lower Bound Hypothesis, a conjecture, bounds each start from below by the entropy of its odd count]].
  It gives the consequence above directly, since
  `1 - H_2(theta) > 1/21`, and the paper proves it for a frequency of
  odd terms up to `0.609` on stretches with distinct terms.

No claim on file proves `M(z, L, eps)` at a horizon 2 or beyond, and
none states the lower bound from `-1` for the sum itself. What such a
bound would give is L13538.

## What is not known

- Whether `M(z, L, eps)` holds for any `L >= 2` and a small `eps`.
  Clause (e) of L13533 has it at `L = 133/100` with `eps = 0.0097...`
  and at `L = 181/100` with `eps = 0.0694...`.
- Whether the entries of the tables on `[0, 2^h)` tend to 0 at a fixed
  horizon. They rise towards 0 at the horizons 2 to 12.
- Whether the factor of the mirror interval stays bounded.

## Checks

[[research/g1_tower/mixed_mass_past_bit_length/evidence/_index|The evidence]]
holds two programs, their retained outputs, and a checker. The
checker replays the definition one step at a time at 16 bits, reruns
the first program at 16, 20 and 24 bits and the second at 16, 20 and
22 bits against the retained outputs, and recomputes every figure of
this page. The outputs at larger sizes are retained output of the
same programs.
