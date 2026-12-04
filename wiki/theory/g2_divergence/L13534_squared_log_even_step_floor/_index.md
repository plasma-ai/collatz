---
name: theory/g2_divergence/L13534_squared_log_even_step_floor
desc: |
  On every positive shortcut orbit the number of even steps before
  time t is at least about (log2 t)^2/400: for every start n and time
  t, E_t(n) >= (max(log2 t - 2, 0)^2 - (log2 U)^2)/400 with
  U = max(2^1000, 100 (2 + b(n))). It comes from a local floor: among
  N >= 2^1000 steps from a start of at most N/5 bits there are more
  than (log2 N)/100 even ones. The proof is elementary and effective,
  by rational approximants at two orders to a sparse polynomial at a
  power of 2/3; it uses positivity and integrality once each. L984
  stays open.
tags: []
sources: []
id: L13534
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and T(x) = (3x + 1)/2 for odd x. For n >= 1, b(n) = 1 + floor(log2 n)
  is the bit length of n, and for t >= 0, E_t(n) is the number of even
  terms among n, T(n), ..., T^(t-1)(n). Z_(2) is the ring of the
  rational numbers with odd denominator.
  (a) There are no integers m >= 100 divisible by 100, d >= 2, Z >= 1
  and beta >= 0 and no polynomial S of degree at most m with integer
  coefficients in [0, 2^beta] such that, with x = (2/3)^d and
  K = ceil(m (beta + log2(2m + 2)) + 1): Z + S(x) lies in
  2^(d m) Z_(2); log2 Z <= 0.2001 m d; and
  K + beta + log2(4 (m + 1)) + 2 <= m d / 10^4.
  (b) For every n >= 1 and every integer N >= 2^1000 with
  N >= 5 (1 + b(n)): E_N(n) > (log2 N)/100.
  (c) For every n >= 1 and every t >= 0, with
  U = max(2^1000, 100 (2 + b(n))) and L_t = log2(max(1, t)):
  E_t(n) >= (max(L_t - 2, 0)^2 - (log2 U)^2)/400.
  (d) For every n >= 1, liminf as t tends to infinity of
  E_t(n)/(log2 t)^2 is at least 1/400; and for every n >= 1 and
  t >= 0, E_t(n) >= L_t^2/800 - (1000 + log2(2 + b(n)))^2/400 - 1/100.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-02T00:13:26Z
updated: 2026-12-04T05:14:11Z
---

# theory/g2_divergence/L13534_squared_log_even_step_floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13534_squared_log_even_step_floor/_proof|_proof]]: Proof of the claim: the identity of a segment of an orbit in the
shifted coordinate; one coarse grid for few even positions; an
abstract statement on a polynomial with small coefficients at
(2/3)^d, proved with approximants at two orders; the local floor;
the sum over the intervals [s, 4s); the programs; what the argument
uses; and a remark on its reach, a sparse set of positions that no
grid fits.

[[theory/g2_divergence/L13534_squared_log_even_step_floor/evidence/_index|evidence/]]: Exact checks for the squared-logarithm floor: the identity of a
segment on real orbits, the grid, the pairs of approximants and
their sizes on pseudo-random polynomials by exact linear algebra,
every numerical inequality of the proof, two controls, counts at
computable sizes, and the deterministic steps of the remark on the
reach of the argument. The claim starts at 2^1000 steps and cannot
be tested.

***

## Statement

`T` is the shortcut map on the positive integers: `T(x) = x/2` for even
x and `(3x + 1)/2` for odd x. `b(n)` is the bit length of n, and
`E_t(n)` is the number of even terms among the first t terms of the
orbit of n.

**Claim.**

- **(a) A polynomial with small coefficients at a power of `2/3`.**
  There are no data as follows: an integer `m >= 100` divisible by
  100; integers `d >= 2`, `Z >= 1` and `beta >= 0`; and a polynomial S
  of degree at most m with integer coefficients in `[0, 2^beta]`; such
  that, with `x = (2/3)^d` and
  `K = ceil(m (beta + log2(2m + 2)) + 1)`,

      Z + S(x) lies in 2^(d m) Z_(2),        log2 Z <= 0.2001 m d,        K + beta + log2(4 (m + 1)) + 2 <= m d / 10^4.

  Here `Z_(2)` is the ring of the rationals with odd denominator. In
  words: when the coefficients of S have few bits against d, the
  number `S(x)` is not 2-adically close to minus a small positive
  integer.

- **(b) The local floor.** For every `n >= 1` and every integer
  `N >= 2^1000` with `N >= 5 (1 + b(n))`:

      E_N(n) > (log2 N)/100.

- **(c) The floor.** For every `n >= 1` and `t >= 0`, with
  `U = max(2^1000, 100 (2 + b(n)))` and `L_t = log2(max(1, t))`:

      E_t(n) >= (max(L_t - 2, 0)^2 - (log2 U)^2)/400.

- **(d)** For every start, `liminf E_t(n)/(log2 t)^2 >= 1/400`; and
  for every n and t,
  `E_t(n) >= L_t^2/800 - (1000 + log2(2 + b(n)))^2/400 - 1/100`.

Clauses (b) to (d) assume nothing about the orbit: it may be periodic,
and t may be past a repeat. Clause (a) does not mention the map: it is
the part that can be used again.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. The proof is elementary and
effective. It uses no published theorem and no other claim of the
corpus.

**It is the best floor proved for the even steps of an orbit.**

- [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0), clause (i), gives about `(ln t)(ln ln t)/530` runs]],
  and so even steps, on an orbit that is at least half odd steps. The
  floor here is a squared logarithm, and its threshold is far lower.
  For the number of runs, L13501 stays the best on file: this claim
  counts even steps, which can outnumber the runs.
- [[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 (tier 0), clause (b), gives `A ln t - C_A (1 + ln(n + 2))` for every A]],
  with constants that are not effective.
- [[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983 (tier 0) gives `E_t / log t -> infinity` with no rate]],
  and a law on clusters of runs that this claim does not give.

**The measure of it, in numbers.**

- **Nothing below `2^1000` steps.** Clause (b) starts there. For a
  start with `U = 2^1000`, the floor of (c) is positive only for
  `t > 2^1002`, and it passes the elementary floor, about
  `1.505 log2 t`, between `t = 2^1340` and `t = 2^1350`.
- **Far from linear.**
  [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984, which is open, asks for `E_t >= delta' t`]].
  By its construction the argument sees at most `(log2 N)/100` even
  steps among N, so it cannot give a power of t.
- **The order `(log t)^2` is the reach of the argument.** Section 7 of
  the proof page gives a set P of positions with at most
  `C ln^2(t + 2)` members below t that no grid fits: in every window
  `[s, s + N)` with `s <= 4N`, for every spacing d and every
  labelling, `4R + 2e >= min(d, N)`, where R is the largest residual
  and e the number of members. The local argument needs
  `4R + 2e < d/10^4`. On a start that follows P the height hypothesis
  fails in the windows with `s > 4N`. So, apart from finitely many
  windows, the hypotheses of clause (a) fail on every window of such a
  start, and no choice of windows, grids and labels, with whatever
  sum over windows, gives a floor of larger order by this argument.
  This limits the size hypotheses that the argument uses. It does not
  say that a start follows P for long, and it does not bound what the
  exact heights or valuations of the reduced pairs could give.
- **At the sizes that can be computed the claim says nothing.** There
  `(log2 N)/100 < 1`. On every start below `2^22` the first
  `5 (1 + b(n))` steps hold at least `0.257` of even ones.

**How the proof goes.** In the coordinate `x + 1` an odd step
multiplies by `3/2` and an even step by `1/2`, and adds `1/2`. Unfolding
N steps gives one identity:

    n + 1 + sum over the even positions s_j of 3^j (2/3)^(s_j) = 2^N 3^(-(N - e)) (T^N(n) + 1).

The right side is divisible by `2^N` in the 2-adic sense, and every
term on the left is positive.

- **One grid.** If there are at most `(log2 N)/100` even positions,
  simultaneous approximation puts them all within a small fraction of
  a common step d, with at most `100 N^(1/5)` grid points. The sum
  becomes `Z + S(x)` at `x = (2/3)^d`, with S a polynomial of degree at
  most m whose coefficients have few bits against d, and
  `Z = 6^R (n + 1)`.
- **Approximants.** Take the pair `(P, A)` of least degree with
  `P - S A` divisible by `X^M`. Its degree is at most `M/2`. The number
  `(P + Z A)(x)` is divisible by `2^(dM)`, has a power of 3 as
  denominator and is small, so it is 0. A second pair, which cannot
  vanish at x, bounds the least degree from above by about
  `(1 - 1/log2 3) M`.
- **The sign.** Because `Z + S(x) >= Z` in the real numbers, the
  denominator `A(x)` is very small and not 0, which bounds the least
  degree from below by the same quantity.
- **Two orders.** At `M = 99m/100` and `M = m` the two reduced pairs
  agree with S to an order above the sum of their degrees, so they are
  the same rational function. But their degrees differ. This is the
  contradiction.
- **The sum.** A start at time s has at most `b(n) + 0.585 s` bits, so
  the local floor applies to each interval `[s, 4s)` of the orbit from
  its true state. The sum of `(log2 s)/100` over the intervals
  `[4^j U, 4^(j+1) U)` is the squared logarithm.

**Where each hypothesis enters.**

- **Positivity**, once: `Z + S(x) >= Z`. The start `-3` goes to
  `-4, -2, -1` and stays there, with two even steps for ever; for it
  the sum of the identity is 0.
- **Integrality**, once: the value of a pair at x has a power of 3 as
  denominator because Z is an integer.
- **Few even steps**, once: for the grid.
- **A short start**, `N >= 5 (1 + b(n))`, in both size comparisons. The
  method needs N above `2 (1 + b(n))/(2 - log2 3) = 4.82... (1 + b(n))`.
  The start `2^N - 1` has no even step among its first N.

**Dependency roles.** None. The identity of the first step is proved
on the proof page;
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|the proof of L13500 has the same identity]],
and it is not used as a premise.

**Derived again for this card.** Every step: the identity; the grid
and its residuals; the integral bases; the least pair, its common
divisor and the second pair; the two size comparisons; the two orders;
every inequality at `N >= 2^1000`; and the sum. Clause (a) states the
core apart from the map, which shows that the orbit enters only
through the identity and the grid.

**Read once and not derived again.** Nothing in the claim. The source
also states a joint inequality for runs and even steps and a ternary
congruence at the incoming integer; they were read once, are not used
here, and are not filed.

**On record.** The statement and a first proof come from work by the
outside model `gpt-6.2-astra` on the open step of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]].
Two readings of that text agree that the floor stands. Neither is a
filed review, and they give no tier.

- **A full derivation** by a model of another family, Claude Fable
  5.2, which wrote none of that text. It is the proof page here, so it
  is the work of this card's author and no review of the card.
- **An adversarial reading** by `gpt-6.2-astra`, in a fresh session,
  on 2026-12-02. It is the model that wrote the text, so it is not an
  independent reading in the sense of the corpus. Its verdict was that
  the floor stands, with every step of the argument found correct. It
  takes the local floor with the multiplier 5 at the orders `99m/100`
  and `m`, as the proof page does. For the form
  `E_t(n) >= c ln^2(t + 2) - C (1 + ln^2(2 + b(n)))` it gives
  `c = 1/(800 (ln 2)^2)` and `C = 5001`; this card states the explicit
  form of clause (d) instead.
- **Its computations.** Every start below `2^32`, for the least
  numbers of even steps at three lengths; 2,304 small systems for the
  pairs, 579 of them with a positive shift; a positive orbit of
  1,048,600 steps with three even positions, on which the reduced
  degrees agree at the last two orders and the hypothesis on the size
  of the start fails, as it must; and the starts `-1` and `2^j - 1`.

The source states the form of clause (b) with the multiplier `10^5`
first and then with 5; this card states the second, which contains the
first. The source does not state clause (a) apart: it is the core of
its argument, isolated here. The two further statements of the source
that were read once are passed by the reading, with one qualification
on a remark that follows the second.

**The remark on the reach of the argument**, section 7 of the proof
page, is no part of the claim. It comes from a second text of the same
outside model, and it was derived again for the proof page, with other
constants; its set P exists by a count of probabilities and is not
computed. An adversarial reading of that text by `gpt-6.2-astra`, in a
fresh session, on 2026-12-02, which is not independent, found it
correct for the allowance that the argument uses, and noted that it is
no ceiling for the exact heights of the pairs on orbits. Its verdict
on that text as a whole was negative, for a part that is not used
here.

**Relation to the literature.**
[[research/g2_divergence/growth_ceiling_l984/_index|The research page on the growth ceiling]]
records that bounds of the kind of
[[../library/stewart_1980_two_bases/theorem_1|Stewart's theorem on two bases]]
grow like the logarithm of the number of bits. Clause (b) has that
strength: the integers of the identity have about N bits, and the
floor is a multiple of `log2 N`. What gives the squared logarithm is
the sum over the intervals `[s, 4s)` of one orbit. A web search on
2026-12-02, two queries on lower bounds for the even steps of a 3x+1
orbit, found no published floor of this kind; the search was short and
is no survey. The search of the reading named above found nothing that
gives the floor either. It names one published statement beside a step
of the proof: Theorem 4.1 of Beckermann and Labahn, *Recursiveness in
matrix rational interpolation problems*, for the control of the
degrees of the two pairs. That paper was not read for this card, and
the proof page proves what it uses.

**Relation to the corpus.**

- [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]]
  stays open. Its card has the uniform linear form that this floor is
  far from.
- [[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|L13536 (tier 0), clause (e), uses clauses (b) and (c) as the least number of even steps of a positive start below `2^h`]],
  with counts of the starts that have few even steps. It bounds the
  mixed moment on `[0, 2^h)` below the weight of the start `-1` in
  three cases; each bound fails on the mirror interval.
- [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) sets that uniform linear form beside four equivalent statements]],
  and reads this claim in their terms in its clause (g): a logarithmic
  budget of even steps at the clock `6h`, or the budget `h/100` at the
  clock `2^(3 sqrt(h))`, where the open statement asks for the budget
  `h/100` at a clock `D h`.
- [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 and L13512 bound a game of which the orbits are a thin part]].
  This claim says nothing about the game: its identity belongs to a
  true orbit, with the same integer at every junction. So
  `ln ln M_k = o(k)` stays the best bound for the game.
- [[research/g2_divergence/growth_ceiling_l984/_index|The research page]]
  lists the words that no positive integer has. This claim adds the
  words with too few even steps, and does not touch the ramp words
  of that page, which have about `(2t)^(1/2)` of them. That page
  records which ramps other claims exclude, by other arguments, and
  which are open.

**What must not be concluded.**

- **Not L984,** and no bound on the density of odd steps.
- **Nothing at any size that can be computed.**
- **Nothing for negative starts, for rational starts, or for walks of
  the game of L13506.**
  [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (tier 0) carries the argument to positive rationals with odd denominator and to walks that may subtract one before halving]].
- **No floor for the number of runs.**
  [[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|Clause (a) of L13557 (tier 0) gives one for a window with few even steps: more than `(log2 N)/100` blocks of even steps when there are at most `N^(4/5)/10^7` of them]].
  [[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564 (tier 0) gives one for a window with one long block: the even steps of the block in which the window ends are not counted]].

**How to verify.** Read the [proof page](_proof.md); it needs nothing
else. Then run the evidence:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13534_squared_log_even_step_floor/evidence/main.py
```

## Roadmap

To raise the standing: an independent review of the proof page under
the corpus's rules. To lower the threshold `2^1000` or raise the
constant `1/400`: other choices of the mesh and of the two orders; the
method cannot pass a multiple of `(log2 t)^2`. A floor that is a power
of t needs an argument that reads more than a logarithm of even steps
in a window.

*Computed in an earlier work, not rerun here: the constant of clause
(a) at small sizes.* The program is not in the repository. In fifteen
cases with d and m between 4 and 12 and coefficients at most 1, 2 or
3, it found the least `Z >= 1` with `Z + S(x)` in `2^(d m) Z_(2)`,
over every S of degree at most m with such coefficients. The least
`log2 Z / (d m)` runs from `0.62...`, at `d = m = 4` with `Z = 1007`
and `S = 1 + X + X^2 + X^3`, to `0.93...`. Each value is within 0.17
of what a count of the polynomials predicts, and far above the
`0.2001` of the clause. These sizes are outside the clause, which
asks for `m >= 100` and for its third condition, so the figures test
nothing in the claim. They say only that `0.2001` is what the proof
gives and not what small cases show.
