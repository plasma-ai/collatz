---
name: research/g2_divergence/growth_ceiling_l984
desc: |
  Attack on L984 (no positive shortcut orbit has upper odd density one,
  the growth ceiling below log(3/2)): held links L982 and L983, the
  words the corpus excludes, the surviving density-one words with
  unboundedly many runs per bit-length window, seven methods with
  post-mortems, the base mismatch behind the log_2 3 and 0.9463...
  thresholds, and reformulations through Rozier's hypothesis, Mazur's
  predecessor theorem and the finite game of L13506. The best floor
  proved for the even steps is the squared logarithm of L13534. No
  link toward the target moved.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-12-02T02:24:18Z
---

# research/g2_divergence/growth_ceiling_l984

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/growth_ceiling_l984/evidence/_index|evidence/]]: Exact finite checks of the growth-ceiling research page: the canonical
word's seed, its Tschakaloff form and a 2^2048 non-realization control,
the margins of L774's pair at q = 2/3, the shadow window identity, and
the window-density survey with pinned witness rows.

***

## Target

[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]], for
`T(n) = n/2` (`n` even) and `T(n) = (3n+1)/2` (`n` odd) on the positive
integers: every orbit `x_t = T^t(x_0)` has upper odd density
`limsup O_t/t < 1`, where `O_t` counts the odd steps before time `t`.
The **explicit form** asks for one `delta' > 0` with
`limsup O_t/t <= 1 - delta'` for every `x_0`. By
[[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982]] the
claim is the growth ceiling `limsup (log x_t)/t < log(3/2)`, an explicit
density ceiling `1 - delta'` gives the growth ceiling
`log(3/2) - delta' log(3/2)`, and a growth ceiling `log(3/2) - delta`
gives the density ceiling `1 - delta/log 3`. The target is open; no
published bound beyond the trivial ceiling `x_t + 1 <= (3/2)^t (x_0 + 1)`
was found in a literature search on 2026-11-03.

Notation. `y_t = x_t + 1`, in which an odd step is `y -> 3y/2` and an even
step is `y -> (y + 1)/2`. The parity word is `w_t = x_t mod 2`;
`E_t = t - O_t`. A run of `k` odd steps from `y = 2^k m` (`m` odd) ends at
`3^k m`. For the word of an odd starting point,
`w = 1^(d_0) 0^(g_0) 1^(d_1) 0^(g_1) ...` with run starts `r_k`, run
lengths `d_k` and gaps `g_k`, as in
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823]], whose
seed `nu(w) = -sum_t w_t 2^t/3^(O_(t+1))` in `Z_2` is the starting value
itself ([[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983]]'s
proof). In `y`-coordinates the same seed reads
`y_0 = -sum_(j : w_j = 0) 2^j 3^(-O_j)`.

## Sketch and standing

1. **Held** (L982, tier 0). L984 holds if and only if no positive orbit
   has growth exponent `log(3/2)`, with the explicit conversions above.
2. **Held** (L982(iv), tier 0). An orbit of upper odd density one is
   divergent, with pairwise distinct values.
3. **Held** (L983, tier 0, from L823 at tier 1). For every fixed `J` and
   `eta > 0`, eventually `r_(k+J) <= (log_2 3 + eta) r_k`: no cluster of `J`
   consecutive runs and gaps spans a window of end-to-start ratio above
   `log_2 3 + eta`. So `E_t / log t -> infinity` on every orbit.
   [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0), clause (i), gives the count of runs a rate: an orbit with at least half of its first t steps odd has at least about `(ln t)(ln ln t)/530` runs before time t, with explicit constants]].
   [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0) gives the even steps a squared logarithm: `E_t >= (log2 t)^2/400` up to a term in the seed, from `2^1000` steps on]].
4. **Held** ([[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824]],
   tier 1). For every fixed `J`, the `J + 1` runs starting at `r_k`, with
   the gaps between them, eventually span at most `1 + o(1)` times the bit
   length `B_k = log_2(1 + Xhat_(r_k))`; on a density-one stretch `B_k` is
   about `r_k log_2(3/2)`.
5. **Gap** (the hard link). No positive integer has its parity word in the
   surviving class `S` below. Given links 1-4 and the exclusions of the next
   section, this gap is L984 itself restricted to the words that no corpus
   method reaches; no reduction of it to an easier statement was found.

No link toward the target has moved. The best floor proved for the even
steps is that of L13534, about `(log2 t)^2/400`, and the target would
improve it to linear; for the runs it is that of L13501 (i), of order
`log t log log t`. L983 gives `omega(log t)` together with the
cluster law, and
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 gives every multiple of `log t` with one constant for every seed]];
the rest of the page is the
obstruction map below, with the reason each method stops, and two
reformulations.

## The words already excluded

A parity word belongs to no positive integer if it has any of the following
features. Each line names the mechanism; all are consistent with the
surviving class.

| Feature of the word | Excluded by | Mechanism |
| --- | --- | --- |
| an all-odd tail | positivity | `k` odd steps from `y` need `2^k` to divide `y` |
| a periodic tail of odd density above `log_3 2` | [[theory/wall/wallb/d1/L260_schedule_rigidity/_index\|L260]], [[theory/wall/wallb/d1/L261_cf_ladder/_index\|L261]] | the periodic core is a negative rational |
| a run of length above `log_2(x + 1)` at value `x` | run bound | `2^k` divides `x + 1` |
| a supercritical pattern repeated past the floor `2^(pR) <= D x + c` | L261 Theorem B | Liouville at the place 2 |
| infinitely many `J`-clusters of runs with start ratio above `log_2 3 + eta` | L823 | Subspace Theorem on a moving tail |
| on a divergent orbit, infinitely many `J`-clusters longer than `1 + eta` times the bit length at their start | L824 | normalized tail cancellation |
| at most `(ln t)(ln ln t)/1100` runs before time t, at infinitely many times t before which at least half of the steps are odd | [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index\|L13501]] (i) | a count of the fast crossings of the bit height, by a quantitative Subspace theorem |
| fewer than `(max(log2 t - 2, 0)^2 - (log2 U)^2)/400` even steps before some time t, with `U = max(2^1000, 100 (2 + b))` and b the bit length of the realizer | [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index\|L13534]] | approximants at two orders to a sparse polynomial at a power of `2/3`; positivity and integrality |
| bounded odd mantissas at the run starts of a divergent orbit | [[theory/g1_tower/L579_bounded_recycling_exclusion/_index\|L579]], [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index\|L580]] | S-unit finiteness of the hop equation |
| the 222/322 depth substitutions with quadratic positions | [[theory/g2_divergence/L774_weighted_tschakaloff_pade/_index\|L774]]–L776 | Tschakaloff–Padé irrationality |

The last row concerns words of odd density two thirds, not density one; it
is listed because its method is tested at density one below.

## The surviving class

Let `S` be the set of words `w = 1^(d_0) 0^(g_0) 1^(d_1) ...` (all
`d_j, g_j >= 1`) that have upper density of ones equal to one, are not
eventually periodic, and satisfy the conclusions of L823 and L824 for every
fixed `J`. By links 2-4, the word of the first odd point of any positive
orbit with upper odd density one lies in `S`. Along the density-one
stretches of a word of `S` the average run length tends to infinity,
while for every fixed `J` and `eta > 0` every window starting at a late
run start and longer than `1 + eta` times the bit length there contains at
least `J` runs. A single run may still be long, up to about `log_2(3/2)`
times its start time; what the held links forbid is a bounded number of
runs covering a window much longer than the bit length.

L13501 (i) and L13534 remove more words than this definition does: by
their rows in the table, a word of `S` with too few runs, at most
`(ln t)(ln ln t)/1100` before infinitely many times t, or with too few
even steps, belongs to no positive integer. Both bounds hold
for every number of runs at once, with explicit constants, where L823
and L824 hold for each fixed `J` from a threshold that is not
effective. The canonical word below has about `(2t)^(1/2)` runs and
even steps before time t and is not touched.

`S` contains explicit words. The **canonical surviving word** is

```text
w_lin = 1 0 11 0 111 0 1111 0 ...,   d_j = j + 1,  g_j = 1,
```

with run starts `r_j = j(j+3)/2`. Its odd density tends to one, every
fixed-cluster ratio `r_(k+J)/r_k` tends to one, and a `J`-cluster spans
about `(J+1)k` steps against a bit-length proxy of about
`k^2 log_2(3/2)/2`. Its runs, of length about `(2 r_j)^(1/2)`, and its other
repetitions are far shorter than the bit length, so the run bound and
L261's floors hold, and any hypothetical orbit with this word has odd
mantissas tending to infinity at its run starts. Summing its runs, its seed
is a value of the Tschakaloff function
`T_q(Y) = sum_(l>=0) q^(l(l-1)/2) Y^l`:

```text
nu(w_lin) = -(1 + T_q(4/3))/2   in Z_2,   q = 2/3,
```

so a positive integer realizes `w_lin` exactly when `T_(2/3)(4/3)` is a
negative odd integer in `Z_2`. Whether it is even rational is open; no
corpus method decides it. As a finite control, no positive integer below
`2^2048` has parity word `w_lin` (evidence below).

## Methods tried and why they stop

### Approximation at the place 2

**Lemma (Liouville at 2).** Let `x_0 >= 1` and let `p/r` be a rational
number with `r` odd and `p/r != x_0` whose parity word agrees with that of
`x_0` on the first `L` steps. Then `|p - r x_0| >= 2^L`. Indeed, by the
full-shift conjugacy of
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30(ii)]], the
2-adic form of Terras's parity-class bijection, agreement on `L` steps
means `x_0 = p/r` modulo `2^L` in `Z_2`, so `2^L` divides the nonzero
integer `p - r x_0`.

The rationals a parity word supplies are its truncations (the seed of
`u 1^infinity` for a prefix `u`, denominator `3^(O(u))`) and its periodic
completions (`u v^infinity`, denominator dividing
`3^(O(u)) (3^(O(v)) - 2^(|v|))`). For the truncation of the prefix of
length `L`, `p - r x_0 = -2^L (x_L + 1)` with `r = 3^(O_L)`, and the lemma
is the run bound `x_L + 1 >= 2^d` for the run of `d` odd steps starting at
time `L`. In a window
of odd density near one these heights grow like `3^L` while the precision
grows like `2^L`, so the lemma holds with room to spare and excludes
nothing. An approximant fixed by a prefix with `O` odd steps has height
about `3^O`, and the lemma bites only when the word agrees with it for more
than about `O log_2 3` steps. That happens for a run longer than about
`log_2(3/2)` times its start (the run bound), for a cluster of start ratio
above `log_2 3` (L823, where the Subspace Theorem lets a cluster of `J`
S-units count as one height), and for a repetition past L261's floor.

The stammering criterion of
[[../library/adamczewski_bugeaud_2007_digit_complexity/theorem_1b|Adamczewski–Bugeaud]]
does not help either. For a prefix `U V^w`, take the S-unit coordinates
`(3^(O(U)+O(V)), 3^(O(U)) 2^(|V|), Y)` with `Y` the completion's numerator.
The product of the linear forms over the places `infinity, 2, 3` is
`3^(O(U)+O(V)) 2^(-|U| - w|V|)` up to constants. This is small against the
height exactly when the Liouville inequality already fails, that is when
`(w - log_2 3)|V| > (log_2 3 - 1)|U|` at density one, which is L261's
regime. With these coordinates the Subspace Theorem gains nothing on a
rational seed.

**Post-mortem.** The obstruction is a mismatch of bases. Precision is
measured in powers of 2 per step, heights in powers of 3 per odd step, and
at odd density one the ratio is `log_3 2 = 0.6309...`, below what every
approximation scheme here needs. Retrying this angle needs approximants
whose heights are not governed by `3^(O)`; none is known.

### Tschakaloff–Padé pairs

The corpus's strongest exclusion machinery for structured words, L774–L779,
evaluates Padé pairs of Tschakaloff functions at the place 2. Take the
arithmetic family `d_j = D + M j`, `g_j = 1`, all of odd density one.
Summing runs and using `T_q(Y) = 1 + Y T_q(qY)`, its seed is
`-(1 + T_q(a))/2` with `q = (2/3)^M` and `a = 2^(D+1)/3^D`; `w_lin` is
`D = M = 1`. The pair of L774's shape at `q` has a remainder of 2-adic
valuation `(3/2) v_2(q) n^2 + O(n)` against integral forms of
`n^2 log_2 den(q) + O(n)` bits, so it proves irrationality only when
`(3/2) v_2(q) > log_2 den(q)`. A `q` built from blocks of odd density
`delta` has `v_2(q)/log_2 den(q) = 1/(delta log_2 3)`, so a single-value
pair needs

```text
delta < 3 / (2 log_2 3) = 0.9463...
```

L774's own `x = 512/729` comes from blocks of density two thirds and
clears this with room; the family above has `delta = 1` and fails for
every `M` and `D`. On `w_lin` (`q = 2/3`, `Y = 4/3`) the remainder
valuation is exactly `n(3n+1)/2 + 2(2n+1)` for every `n <= 60`. The
Liouville margin, valuation minus the bit size of the integral form, peaks
between 24 and 25 at `n = 17` and is negative for `35 <= n <= 60`; its
leading term is `-(log_2 3 - 3/2) n^2`, with `log_2 3 - 3/2 = 0.0849...`.
So the pair can exclude realizers of `w_lin` only below about `2^24`,
which direct computation already exceeds.

**Post-mortem.** This is the same base mismatch, multiplied by the pair's
order-to-degree factor `3/2`. A Padé scheme with order-to-degree ratio
above `log_2 3` at comparable coefficient heights would reopen this route
on quadratic-position density-one words. Diagonal type II pairs reach
ratio 2 in order, but in the Tschakaloff pair the extra order is spent on
coefficient heights. Settling `T_(2/3)(4/3)` would be the first exclusion
of a word of `S`. It would not decide L984, whose words need not have any
q-series structure.

### The real shadow, Mahler's problem and Pisot's theorem

If `rho_0 = sum_(j : w_j = 0) 2^j 3^(-O_j)` converges in the reals, as it
does when `liminf O_t/t > log_3 2`, then with `Lambda = y_0 + rho_0` and
`rho_t` the same series for the shifted word,

```text
y_t + rho_t = Lambda 3^(O_t) / 2^t   for every t,
```

which is the window identity
`2^(L-t) y_L = 3^(O_L - O_t) y_t + sum_(t<=j<L, w_j=0) 2^(j-t) 3^(O_L - O_j)`
in the limit. The same formal series has 2-adic value `-y_0` and real value
`rho_0`: this is Mahler's decoupling of integer and fractional parts in
[[../library/mahler_1968_powers_three_halves/_index|Mahler (1968)]] and
[[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|Flatto–Lagarias–Pollington
(1995)]], whose spread theorem
[[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_4|bounds
the range of {xi (p/q)^n} below by 1/p for every xi > 0]]. The structural
parallel with
[[problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2
problem]] is exact: in both, a 2-adic digit series must be a positive
integer while its digits obey a constraint of measure zero. In Mahler's
problem the constraint is archimedean, a confinement of fractional parts,
which is what the spread argument uses. Here the constraint is combinatorial
and the shadow is a function of the word. Its fractional parts
`{Lambda 3^(O_t)/2^t} = {rho_t}` run through the geometric sequence
`rho_z (2/3)^j` before each even step `z`, from `rho_z >= 1` down to nearly
0, so they are confined to no short interval, and positivity of every
`y_t` already follows from `y_0 >= 1`.

**Post-mortem.** There is no archimedean confinement to import. Pisot's
theorem needs a fixed multiplier, while here `Lambda 3^(O_t)/2^t` is
multiplied by `3/2` or `1/2` as the word dictates. Inside a run the `y_t`
are exact multiples, so all the approximation content sits at the even
steps, where no fixed recurrence applies.

### abc and conjectures on sums of S-units

Assume the abc conjecture. A hop with gap one,
`3^d m + 1 = 2^(d'+1) m'` with `m, m'` odd, has radical at most `6 m m'`,
which gives `d' + 1 <= (1 + 2 eps) log_2 m + eps d log_2 3 + C_eps` and so
`d + d' <= (1 + 2 eps) log_2(2^d m) + C_eps`: two consecutive runs span at
most `1 + 2 eps` times the bit length at their start. This is L824's bound
for one cluster, made effective but conditional.
[[../library/rozier_2023_abc/_index|Rozier (2023), Theorem 2.1]] proves the
same one-even-step phenomenon under abc, as a lower bound for starts whose
first `j` steps contain exactly one even step. For two or more even steps
the window equation `3^(O) y_s + D = 2^L y_(s+L)` has two terms that are
not S-units. The abc-type conjectures for three or more terms bound the
largest term by a power at least one of the radical, so they say nothing.

**Post-mortem.** Even strong conjectures applied window by window give at
most the fixed-cluster laws, and every word of `S` satisfies those.

### Counting, the zero-one law, and Rozier's hypothesis

By Terras's bijection, exactly `sum_(i <= e) binomial(L, i)` residues mod
`2^L` have at most `e` even steps among their first `L`. This controls
prefixes of length about `log_2 x_0` and gives density statements, never
emptiness. In numbers: at odd density 0.99 at most `2^(0.0808 t)`
residues modulo `2^t` qualify, so the starts below x with such a prefix
of some length t between `t_0` and `12 log_2 x` number
`O(x 2^(-0.9 t_0) + x^0.97)`. For `t > 12.4 log_2 x` the count exceeds
x and says nothing.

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

### Two-base digit methods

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
order twice their degree, above the `log_2 3` that the post-mortem on
Padé pairs asks for, at negligible heights; that is possible only
because at most `(log2 N)/100` positions fit one coarse grid, so the
argument reads no more even steps than that in a window and cannot
give a power of t. Nor does another choice of windows and grids take
it past the squared logarithm: a remark on the proof page of L13534
gives a set of positions with at most `C ln^2 t` members below t that
no grid fits in any window, so that the size hypotheses of the
argument fail on every start that follows it. That limits those
hypotheses, not what the exact heights of the approximants could
give. The argument says nothing about the canonical word.

### A finite game, and the Fourier transform of a self-similar measure

[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]]
(tier 0) takes the orbit out of the problem. Three odd steps multiply
`y` by `27/8` exactly, and three steps with an even one among them
multiply it by `9/8`, `3/8` or `1/8` and add at most `9/8`. Read as
moves on the positive integers, the first is a free move
`x -> 27x/8` and the others, after rescaling by a power of 3 and rounding,
are paid moves to a `y` with `|8y - 9x| <= 26`. L13506 allows more: a
paid move to any `y` with `|8y - 3^b x| <= 44`, `b` in `{2, 3, 4}`. With
`M_k` the largest state reachable from 1 with k paid moves, it proves
three things.

- Every shifted endpoint `x_T + 1`, `T = 3N`, is reachable with at most
  `E_T + ceil(log10(n + 1))` paid moves, so it is at most `M_k` for that
  k.
- A bound `M_k <= A^(k+1)` therefore gives
  `E_t >= c t - C (1 + ln n)` with `c = ln(3/2) / (ln 3 + ln A)`: the
  explicit form of L984.
- That bound holds exactly when `phi(m) <= C m^(-gamma)` at every
  positive integer m, where `phi` is the Fourier transform of the
  self-similar measure with the nine maps `x -> (8/3^b) x + d`,
  `d` in `{-1, 0, 1}`, and weights `1/4, 1/2, 1/4` on b and
  `1/8, 3/4, 1/8` on d.

In the game, the bound says one thing about walks. A paid move
multiplies the state by a factor between `9/52` and `125/8`, and a free
move by `27/8`, so `M_k <= A^(k+1)` for some A exactly when the number
of free moves on a walk is at most a constant times its number of paid
moves, plus a constant. A free move spends three units of the 2-adic
valuation, and only paid moves supply it. So the bound says: over k
paid moves the valuation gained is `O(k + 1)`. A paid landing is an
ordered sum of terms `2^a 3^b` with coefficients at most 44, one for
each paid move so far. This is the second item of "What would reopen
the target" below, with the orbit removed and the sum given an order
and bounded coefficients.

**Data.** `M_0, ..., M_7` are 1, 27, 1458, 531441, 18160335, 704848230,
80517031587 and 9286060974642, by exhaustive search, and walks give
lower bounds through `k = 14`, where `ln M_k / (k + 1)` is at least
4.22. Along those values the ratio rises from 1.65 to about 4.2 and is
not yet flat. At the values with `k >= 1`, `-ln phi(m) / ln m` is at
least 0.15.

**Forms of the estimate.**
[[theory/g2_divergence/L13515_game_bound_digit_forms/_index|L13515 (tier 0)]]
removes the choices from the game. The bound `M_k <= A^(k+1)` holds
exactly when one explicit integer recursion, which rounds `8n/3^b` to
the nearest integer, is at least `c ln n - C`; and exactly when sparse
sums of terms `a 3^h (8/27)^e` have 2-adic valuation linear in a cost.
The weaker bound `ln M_k <= C (k+1)^d` holds exactly when an integer
with D non-zero digits in the division by `27/8` has at most
`C' (1 + D)^s` bits; and exactly when a polynomial with k terms and
coefficients within 13 has valuation at most `C (1 + k)^s` at `8/27`,
with no bound on its degree. A bound for polynomials whose partial
sums have strictly increasing valuations would suffice for the weaker
one.

**One ratio.**
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516 (tier 0)]]
isolates the hypothesis (T): for every integer m, the phases
`m (2/3)^j` are at distance at least `eps` from the integers for at
least `c ln m` indices j. It is equivalent to a bound on the length of
a sequence `x -> (3x + a)/2` from 1 with few non-zero a, and to power
Fourier decay of the Bernoulli convolution of ratio `2/3` with a
biased coin. It follows from the bound `M_k <= A^(k+1)`, and it gives
`E_t >= c' sqrt(t) - C' sqrt(1 + ln(n + 2))`: a floor below the linear
one of L984 and far above the proved one. The same claim bounds `phi`
at the shifted endpoint of an orbit directly, so that decay
`exp(-a (ln m)^beta)` of `phi` at the integers gives a floor
`t^beta / ln t`. What is proved towards (T) is
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511 (c)]]:
`A ln ln m` far phases, for every A. (T) is not known to give the bound
for the game.

**Post-mortem.** The route replaces the link and does not shorten it.
The estimate is at least as strong as the explicit form of L984: it
bounds every walk of the game, and orbits give only a thin set of
walks; no converse is known. It carries the same arithmetic as the
staircase inequality. The elementary bound for `M_k` is doubly
exponential (a free run after a landing y has at most `log_8 y` moves)
and returns the logarithmic floor of the run bound. The Subspace
theorem at a fixed number of terms does better:
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 proves ln ln M_k = o(k), and from it E_t >= A ln t - C_A (1 + ln(n + 2)) for every A]],
the floor of L983 with a constant that is uniform in the seed. Its
constants are not effective, and it stops at every multiple of `ln t`:
the argument takes R paid moves at a time, for any fixed R, and has no
control of its constant as R grows. For orbits, though not for the
game,
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (i) passes every multiple of `ln t` and reaches `ln t ln ln t`]]:
it counts the fast crossings of the bit height over any number of
runs, with a quantitative Subspace theorem; and L13534 reaches the
squared logarithm, by the argument described under "Two-base digit
methods" above. For general sums of terms
`2^a 3^b`,
[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457 shows that no constant linear in the number of terms can hold]],
so a proof must use the order of the terms and the bound on the
coefficients. The same kind of estimate, exponential decay of a mean of
positive products over a random sequence of powers of 2 and 3, is the
open step of
[[research/models_computation/tao_power_rate/_index|the line on a power rate for the Syracuse offsets]],
where a model obeying that line's recursion decays faster than every
power of the depth but not exponentially
([[theory/models_computation/tao_power_rate/L1164_height_transfer_countermodel/_index|L1164]]).
Retrying this angle needs a bound for ordered sums with bounded
coefficients whose constant is linear in the number of terms, and by
L1457 its proof must fail for general sums. For a fixed number of terms
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|the chain lemma of L13511]]
gives the bound. With a linear constant, none is known.

**Four limits of the route, each with the object that shows it.**

- *One paid move at a time is exhausted.* Remark 4.3 of L13506's proof
  gives `ln M_(k+1) <= log2(3) ln((81 M_k + 44)/8)`: after a landing y,
  at most `log_8 y` free moves follow. That exponent is attained. For
  `L >= 1` let d be the residue of `8^(L+1)` modulo 27 of least
  absolute value, so `|d| <= 13`, and put `x = (8^(L+1) - d)/27`. The
  paid move with `b = 3` takes x to `8^L`, because
  `8 * 8^L - 27 x = d`, and L free moves then reach `27^L`, which is
  about `(27x/8)^(log2 3)`. So no inequality on one paid move and the
  free run after it improves the recursion. A better bound must act on
  two consecutive paid moves, or use how x was reached. L13512 acts on
  any fixed number of them and reaches `ln ln M_k = o(k)`.
- *abc lowers the base of the double exponential and no more.* Assume
  the abc conjecture, and put `alpha = log2 3`. Write a state after its
  free moves as `2^e 3^beta u`, with u prime to 6 and `e <= 2`, and the
  next paid landing as `8y = 3^b x + d = 2^N 3^gamma u'`. Here d is not
  0, and `gamma <= 3` once `beta >= 2`. The conjecture, applied after
  the common factor
  is removed, gives
  `N <= (1 + 2 eps) log2 u + eps alpha beta + C_eps`: the valuation
  gained is at most about the bits of the cofactor u. After the free
  run, `beta' = N + O(1)` and
  `log2 u' = alpha beta + log2 u - N + O(1)`. For
  `Psi = sqrt(alpha) beta + log2 u` this gives
  `Psi' <= sqrt(alpha) Psi + O(1)` when `N <= log2 u`, with equality at
  `N = log2 u`. So abc gives `ln M_k <= C (sqrt(alpha) + eps)^k`: the
  base drops from 1.585 to 1.259. The inequality at each paid move
  allows no more, because the choice `N = log2 u` at every move is
  consistent with it and multiplies both `beta` and `log2 u` by `alpha`
  every two moves.
- *The floor reaches only words with few even steps.* The floor that
  the game would give has slope `c = ln(3/2)/(ln 3 + ln A)`, and clause
  (e) of L13506 shows `A > 70`. So `c < 0.076`, whatever is proved
  later about `M_k`. A word whose even steps have density above 0.076
  satisfies the floor trivially. The blocks of
  [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]]
  have even density `1/3`, those of
  [[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400]]
  have `2/7`, and the plateau blocks of
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|the log-depth family]]
  have between `1/5` and 0.37. The game says nothing about those
  classes.
- *The game does not see the sign.* The blocks of L9960 in the native
  coordinate, `x -> (9x + 5)/8` and `x -> (9x + 7)/8`, are paid moves
  with `b = 2`. So are `x -> (9x - 15)/8` and `x -> (9x - 21)/8`, which
  fix 15 and 21. A run of either pair is a walk with no free move, and
  the bound on `M_k` constrains only free moves. So no statement about
  `M_k` separates the blocks of L9960 from a pair of maps with positive
  integer fixed points.

*Report,* not checked here: the reduction of a statement on orbits to
the decay of a transform does not extend to a class of words of
positive entropy. For entropy h and growth `lam` a step, the reduction
needs a decay exponent `gamma` with `gamma lam > h`, while the
dimension of the matching measure is at most `h/lam` and a decay
exponent is at most half the dimension. It works for L984 because the
words near `1^t` have entropy 0.

*Report,* with proofs that have had no independent reading: the
polynomial form of the bound has a statement with no choices in it. Put
`S(n) = floor((8n + 13)/27)`, the nearest integer to `8n/27`. For
`m >= 1` divide repeatedly, `q_0 = m` and `q_(j+1) = S(q_j)`, until 0,
and let `D(m)` be the number of non-zero digits `8 q_j - 27 q_(j+1)`,
which lie between -13 and 13. Then `ln M_k <= C (k + 1)^d` for some C
and d exactly when `ln(1 + m) <= C' (1 + D(m))^s` for some `C'` and s.
Equivalently, the 2-adic valuation of `P(8/27)` is bounded by a
polynomial in the number of non-zero coefficients of P, for every
integer polynomial P with non-zero constant term and coefficients at
most 13 in absolute value, whatever its exponents. This is a statement
about every positive integer and one division. It is open, and it is a
restatement of the polynomial bound, not a step toward it.

## What would reopen the target

- An approximation scheme for rational 2-adic seeds whose precision per bit
  of height exceeds `log_2 3` on windows with unboundedly many even steps.
  Both approximation routes above stop at the base mismatch.
- A 2-adic inequality for the staircase sums
  `D_N = sum_(n<=N) 2^(p_n) 3^(e_N - e_n)`, with `p_n` the `n`-th even
  step and `e_n = p_n - n + 1`, of the form
  `v_2(3^(e_N) y + D_N) <= C (N + log_2 y)` uniformly in the number of
  terms. On the orbit of `y - 1` that valuation is the position of the
  next even step, so such an inequality gives the explicit form of L984
  with `delta' = 1/C`; it restates the target in Diophantine form rather
  than reducing it. The missing ingredient is uniformity in the number
  of terms, which Subspace-type results do not give.
  [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0), clause (f), proves that the inequality is equivalent to the uniform form of L984's card, whether it is asked for the even steps of the orbit or for every increasing list of positions]]:
  for any list, the valuation is the first position at which the orbit
  of `y - 1` leaves the word that is even exactly at the listed
  positions.
- A bound `M_k <= A^(k+1)` for the game of L13506, or the power decay of
  its transform at the integers. Either gives the explicit form. A bound
  `ln M_k <= C (k + 1)^D` gives `E_t > t^delta` for every
  `delta < 1/D`, which would already move the proved floor.
- A density-zero theorem for `B`, through the zero-one law.
- An archimedean confinement of the shadow `rho_t`, which would let the
  Flatto–Lagarias–Pollington spread argument in.

## Next attacks

- Decide the rationality of `T_(2/3)(4/3)` in `Q_2`, the seed of `w_lin`.
  This needs a Padé or Siegel-lemma scheme beating the threshold
  `0.9463...` above, or a different transcendence input for theta-type
  values at the place 2. A positive answer would show that the base
  mismatch is not absolute, and would give the first exclusion of a
  density-one word with superlogarithmically many runs.
- Rebuild the Siegel-lemma pairs of L777–L779, which handle arbitrary
  sources at density two thirds, for blocks of growing length. The base
  mismatch predicts failure at density one; the outcome decides whether
  any Padé-type route remains for words of `S` without q-series
  structure.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/g2_divergence/growth_ceiling_l984/evidence/main.py
```

The driver checks, with exact arithmetic: that the seed of `w_lin` modulo
`2^2048` follows `w_lin` and equals `-(1 + T_q(4/3))/2`, and that no
positive integer below `2^2048` has this word; the exact order, remainder
valuation and Liouville margin of L774's pair at `q = 2/3`, `Y = 4/3` for
`n <= 60`, including the bound that makes every later remainder term
2-adically deeper; the window identity of the shadow on five sample
orbits; and the window-density survey for `4 <= b <= 20`, with witness
rows pinned. It takes under half a minute, and `--quick` a few seconds
on reduced ranges.
