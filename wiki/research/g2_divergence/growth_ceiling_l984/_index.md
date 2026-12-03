---
name: research/g2_divergence/growth_ceiling_l984
desc: |
  Attack on L984 (no positive shortcut orbit has upper odd density one,
  the growth ceiling below log(3/2)): held links L982 and L983, the
  words the corpus excludes, the surviving density-one words with
  unboundedly many runs per bit-length window, seven methods with
  post-mortems, the base mismatch behind the log_2 3 and 0.9463...
  thresholds, which the unbalanced pairs of L3964 and L10444 pass on
  arithmetic ramps, and reformulations through Rozier's hypothesis, Mazur's
  predecessor theorem and the finite game of L13506. The best floor
  proved for the even steps is the squared logarithm of L13534, which
  is the reach of its argument. The uniform linear form has five
  equivalent open forms (L13535), and the starts with few even steps
  are counted, in an interval and at one endpoint (L13536). No link
  toward the target moved.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-12-03T10:37:02Z
---

# research/g2_divergence/growth_ceiling_l984

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/growth_ceiling_l984/class_proportion_criteria|class_proportion_criteria]]: Two restatements of the uniform linear floor of the even steps as
statements about one congruence class, summed over every positive
integer. With weights 4^(-E_j(n)) / (n + 1)^2 the total mass S_j is
the weight of the cheapest start to a square root, the floor holds
exactly when S_j decays exponentially, the share c_j of the class
n + 1 = 0 mod 3 is below 5/12 at every clock, and the saving
5/12 minus the mean share lies between two multiples of the decay
rate, up to a constant under 10^-6: a saving above that constant
gives the floor, and the floor gives a positive saving. With weights
(n + 1)^(-3/2), the exponential decay of one signed sum gives the
floor and is a continuation property of one power series. Three
further propositions say what a proof of the saving has to use: it
is a bound on the starts of at most beta j bits at the clock j; the
step alone has almost invariant weights of share 5/12 away from any
finite set; and no family of constraints on the masses of cells of
shell and residue gives a rate. All of it is proved here; none of
it proves the floor.

[[research/g2_divergence/growth_ceiling_l984/evidence/_index|evidence/]]: Exact finite checks of the growth-ceiling research page: the canonical
word's seed, its Tschakaloff form and a 2^2048 non-realization control,
the margins of L774's pair at q = 2/3, the shadow window identity,
the window-density survey with pinned witness rows, and the table of
the least starts of sparse words with the search that computes it;
the finite facts of the page on the class of n + 1 modulo 3; and
those of the page on the assignment of marks to binary digits, with
the two integers on which its statement (P) fails.

[[research/g2_divergence/growth_ceiling_l984/mark_assignment|mark_assignment]]: A closed route to the linear floor of the even steps. Each height of
a band of even counts puts a mark on one binary prefix of n, and the
route asked for an assignment of the marks to the binary digits of n
with bounded load. The assignment at density delta is equivalent to
the floor at that density; at every clock it lies between the floor
at 1/50 and that floor with a statement (P) on the marks below the
top digit; and (P) is false, by an integer of 60 bits with ten marks
on nine digits. The page derives the equivalences, checks the two
counterexamples by program, and reports the rest as read. It proves
nothing about an orbit.

[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|reported_obstructions]]: Eight reports on ways of proving the uniform linear floor for the
even steps that give nothing: ranks read from the binary digits of
n + 1 with matrix products bounded on both sides of a window or
unitary on the prefix, and one rank that scans every ternary scale;
a price charged between two congruent ends of an orbit; a price on
late digits that fails on rationals; phase scores invariant under
the move from 2m to 3m; and, for the weighted sum over the starts,
constraints on the masses of cells that carry a counter, and bounds
for each start by automaton weights. Each statement was
proved in a working text and read by a second reader; this page's
author read the statements and did not derive the proofs. Nothing
here has a tier, and nothing here bounds an orbit.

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

The **uniform form** asks for `c > 0` and C with
`E_t(n) >= c t - C (1 + b(n))` for every start n and every time t,
where `E_t(n)` is the number of even steps before t and `b(n)` the bit
length of n. It gives the explicit form with `delta' = c`.
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) proves that the uniform form is equivalent to four other open statements]]:

- a uniform saving in the height of a term, by a fixed factor in the
  exponent;
- the staircase inequality of "What would reopen the target", asked
  for the even steps of the orbit or for every increasing list of
  positions;
- for some D and every large h, no positive start below `2^h` has at
  most `h/100` even steps among its first `D h`; this is also an
  estimate for a signed sum over the last ternary digits of the
  endpoints of the words of h parities;
- with L13522 for one direction, a bound for the sum of `z^(a)` over
  `[0, 2^h)`, with a the number of odd terms among the first
  `6.528... h`, at some tilt `z > 1` and with a loss below the
  critical saving.

No implication from L984, or from its explicit form, to the uniform
form is proved: L984 allows a density for each start, and its explicit
form a threshold in time for each start.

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
   [[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0), clause (b), raises the constant of that rate to `1/C` with `C < 48.96`, in the limit]].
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
improve it to linear; that order is the reach of the argument of
L13534, by the remark described under "Two-base digit methods". For
the runs the best floor is of order `log t log log t`: that of
L13501 (i), and that of L13550 (b), which has a larger constant in the
limit. L983 gives `omega(log t)` together with the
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
| a tail of runs of lengths `A j + D`, with `A >= 1`, and a constant number of even steps between them; or selected runs of lengths `d + r i` joined by one fixed word that starts and ends with an even letter | [[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index\|L3432]], [[theory/g1_tower/L3964_rectangular_single_component_certificates/_index\|L3964]], [[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index\|L10444]] | an unbalanced Tschakaloff–Padé pair, of precision above `log_2 3` times its height |
| runs of lengths `d + ceil(j/3)` with single even steps | [[theory/g1_tower/L3289_one_sided_three_phase_supplier/_index\|L3289]], [[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index\|L3335]] | determinants on a mixed grid, with a cubic margin of precision over height |
| a tail of runs of lengths `a + D t` and `b + D t` in turn, with single even steps | [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase\|the page on two-phase schedules]]; [[theory/g1_tower/L13539_alternating_ramp_exclusion/_index\|L13539]] for the run lengths `c j + d + (j mod 2)`, the cases `(a, b, D) = (d, c + d + 1, 2c)` | Theorem 1.1 of Rochev (2011) on two values of a q-series at the place 2, taken as a premise from outside; in L13539 a determinant on a mixed grid, with no outside premise |
| runs of lengths `4j + 5 + b_j` with single even steps, the bits `b_j` of period at most three; or `001` or `011` on each triple of indices, with `001` on `[3 * 128^j, 192 * 128^j)` for every j; or alternating on a window from run s to run `3.9 s` for infinitely many s, as when the alternating phase is reversed once in every scale `4^m` | [[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index\|L13541]] | the determinant of L13539 on the grid `i + hj`, with a larger common power of the variable |
| runs of lengths `4j + 5 + b_j` with single even steps, the bits `b_j` constant on infinitely many intervals `[p, p')` with `p'/p >= R`, for a fixed `R > 2.569...` | [[theory/g1_tower/L3433_sparse_bit_bank_irrationality/_index\|L3433]], [[theory/g1_tower/L3438_long_constant_run_banks/_index\|L3438]] | a Gaussian construction on a window inside one interval |

The row of L774 concerns words of odd density two thirds, not density
one; it is listed because its method is tested at density one below. The
last four rows hold words of density one with unboundedly many runs
per bit-length window: they are the explicit words of the class below
that are excluded.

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
effective. The ramp words below have about `(2t)^(1/2)` runs and
even steps before time t and are not touched by these two bounds.
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0), clause (b), lowers the 1100 of the first bound to 50, in the limit and without an explicit threshold in t]].

`S` contains explicit words. The simplest is the **linear ramp**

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
negative odd integer in `Z_2`.

**The arithmetic ramps are excluded.** Four claims of tier 0 cover
them, and `w_lin` with them.

- [[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|L3964 proves that the 2-adic seed of `1^(d0) 0^g 1^(d0+h) 0^g 1^(d0+2h) 0^g ...` is irrational for all positive integers `d0`, h and g]],
  also after any fixed complete prefix, with a certificate for every
  integer that has its first `3n + 2` blocks.
- [[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432 proves the irrationality for every word whose run lengths are eventually `A j + D`, with a constant number of even steps between the runs]].
- [[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444 proves it when selected runs of lengths `d + r i` are joined by one fixed word that starts and ends with an even letter]],
  and bounds from below the start of a finite prefix with single even
  steps.
- [[theory/g1_tower/L3484_triangular_tail_value/_index|L3484 treats `u w_lin` for every finite word u: its seed plus one is not a positive rational number]].

With `d0 = h = g = 1` the word of L3964 is `w_lin`. So
`T_(2/3)(4/3)` is irrational in `Q_2`, and no rational number with odd
denominator has the parity word `w_lin`. The same holds for every
arithmetic ramp `d_j = D + M j` with a constant number of even steps
between its runs. "Tschakaloff–Padé pairs" below says why these
arguments succeed where the pair of L774's shape fails. The evidence
here keeps a finite control: no positive integer below `2^2048` has
parity word `w_lin`.

**Other ramps.** A ramp whose run lengths are not eventually in
arithmetic progression is excluded in five cases on file: four by
claims of tier 0, and one on a published theorem.

- [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase|A research page excludes every schedule whose run lengths are eventually `a + D t` and `b + D t` in turn, with single even steps]].
  It applies Theorem 1.1 of Rochev (2011) to two values of one
  q-series; the theorem's statement was checked against the print and
  its proof is a premise from outside. The alternating ramp with run
  lengths `4j + 5 + (j mod 2)` is the case `(a, b, D) = (5, 10, 8)`.
  [[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539 (tier 0) proves that case with no outside premise, and shows that a start which follows k of its runs has more than `k^2/65536` bits]].
  Its clause (e) does the same for the run lengths `c j + d + (j mod 2)`
  at every slope and offset, the cases `(d, c + d + 1, 2c)`, with a
  bound in the limit of `0.0149...` bits of the start for each step.
  [[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|The threshold of Rochev's theorem passes `log_2 3` for two values and not for three]],
  so increments of period three or more are outside it.
- [[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335 excludes the ramps with run lengths `d + ceil(j/3)` and single even steps]],
  by determinants on a mixed grid whose precision exceeds their height
  by a cubic margin;
  [[theory/g1_tower/L3289_one_sided_three_phase_supplier/_index|L3289 is the case `d = 1`]].
- [[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|L13541 (tier 0) excludes the ramps with run lengths `4j + 5 + b_j` and single even steps when the bits `b_j` have period one, two or three, for every phase, and two families of words with long windows of periodic bits]],
  by the determinant of L13539 on the grid `i + hj`. In the limit a
  start that follows k runs has at least `0.2138 k^2`, `0.0977 k^2`
  and `0.01255 k^2` bits at the three periods. At period four the same
  bound is negative, and nothing is claimed there. One family has free
  choices on triples of indices. The other reverses the alternating
  phase once in every scale `4^m`: its bits are not eventually
  periodic and have linearly many factors, and a start that follows k
  runs has more than `k^2/2^29` bits. Its clause (e) is local: a
  window of alternating bits from run s to run `3.9 s` forces a height
  of at least `2^(s^2/50)`, whatever the bits before it.
- [[theory/g1_tower/L3438_long_constant_run_banks/_index|L3438 excludes the ramps with run lengths `4j + 5 + b_j`, bits `b_j` and single even steps, when the bits are constant on infinitely many intervals `[p, p')` with `p'/p >= R`]],
  for a fixed R above a threshold `R_0 = 2.569...`.
- [[theory/g1_tower/L3312_plateau_normal_degree_gaps/_index|L3312 excludes one explicit word with single even steps whose run lengths tend to infinity by increments 0 and 1]].

**Surviving words.** One explicit ramp is open on file. Its run
lengths have no periodic structure: it is the ramp perturbed by the
Thue–Morse sequence,

```text
w_tm:   d_i = c + i + t_i,   g_i = 1,   t_i = the parity of the number of ones of i,
```

which has the same density, cluster ratios and count of runs as
`w_lin`, and no three consecutive run lengths in arithmetic
progression.
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/irregular_sources|The page on irregular sources tests it at `c = 4`, with `4 + i + (i mod 2)` and `4 + i^2`]].
The Padé pair recomputed for `w_tm` loses its margin at the three
orders tested: at the degrees 24 and 15, a valuation of 928 against
1713 bits of height. So do the determinants on mixed grids and the
complete menus of minors that the page tries, whose best margin falls
from 7 to -8 as the size grows from 3 to 5. The alternating ramp
`4 + i + (i mod 2)` tested beside it is a two-phase schedule, the case
`(a, b, D) = (4, 6, 2)`, and is excluded as above; clause (e) of
L13539 covers it. At `c = 6`,
[[theory/models_computation/L10914_compressed_reset_source_height/_index|L10914, a uniform estimate for the finite prefixes of the same ramp, is open]];
its card records that
[[theory/models_computation/L10912_grouped_reset_prices/_index|L10912 (tier 0)]]
would turn it into a contradiction. None of this shows that the seed
of `w_tm` is rational, or that no approximant works.

No claim and no research page on file decides whether a positive
integer has the word `w_tm`. That sentence rests on a search of the
ledger and of the research pages on 2 December 2026, for "Thue" and
for the run lengths as they are written in the corpus: `1 + j + t_j`,
`4 + i + t_i`, `6 + j + tau(j)`, `d + j + e_j`, and `c + i + t_i`
here. The pages found record finite tests, formal statements about the
series and open estimates.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/auxiliary_series|The page on the run series of this word gives an exact recursion in two variables for it, and states that no irrationality theorem for that system is imported or proved]].
The phase identity that L13539 and L13541 use belongs to periodic
bits, and the margin it gives is positive only up to period three. It
is not available here.
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|The page on barriers for certificates records the grids on which the determinant of this kind has a negative margin on the ramp of slope 4 with these bits, and a bound on the levels that any grid can separate there]].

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
at odd density one the ratio is `log_3 2 = 0.6309...`, below what the
approximants of this section need. Retrying this angle needs approximants
that agree with the word for L steps at a height below `3^(0.6309 L)`.
The unbalanced pair of L10444, in the next section, has them for
arithmetic ramps, at height about `3^(0.6181 L)`; none is known for a
word without arithmetic structure in its run lengths.

### Tschakaloff–Padé pairs

The corpus's strongest exclusion machinery for structured words, L774–L779
and L10444, evaluates Padé pairs of Tschakaloff functions at the place 2.
Take the arithmetic family `d_j = D + M j`, `g_j = 1`, all of odd density
one. Summing runs and using `T_q(Y) = 1 + Y T_q(qY)`, its seed is
`-(1 + T_q(a))/2` with `q = (2/3)^M` and `a = 2^(D+1)/3^D`; `w_lin` is
`D = M = 1`.

**The balanced pair fails at density one.** The pair of L774's shape at
`q`, with numerator and denominator of the same degree n, has a remainder
of 2-adic valuation `(3/2) v_2(q) n^2 + O(n)` against integral forms of
`n^2 log_2 den(q) + O(n)` bits, so it proves irrationality only when
`(3/2) v_2(q) > log_2 den(q)`. A `q` built from blocks of odd density
`delta` has `v_2(q)/log_2 den(q) = 1/(delta log_2 3)`, so a single-value
pair of that shape needs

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
So this pair can exclude realizers of `w_lin` only below about `2^24`,
which direct computation already exceeds.

**An unbalanced pair succeeds.** The pairs of
[[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|L3964]]
and
[[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444]]
(each of tier 0) have a numerator of degree m and a denominator of
degree `n < m`, built from Gaussian coefficients. In the form of L10444,
the remainder has 2-adic valuation
`v_2(q) [m^2/2 + m n] + O(m)`, and the integral forms have
`log_2 den(q) [m n + (m - n)^2/2] + O(m)` bits. With `n = rho m`, the
valuation per unit of `v_2(q)` is `(1 + 2 rho)/(1 + rho^2)` times the
height per unit of `log_2 den(q)`. That factor is `3/2` at `rho = 1`. It
is largest at `rho = 0.618...`, where it is the golden ratio `1.618...`.
L3964 takes `m = 2n`, where it is `8/5`, above `log_2 3 = 1.5849...`
because `2^8 > 3^5`; the exponents on the card of
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432 (tier 0)]]
have the same ratio. L10444 takes `m = 8t` and `n = 5t`, where it is
`144/89 = 1.6179...`. So a pair of this shape needs only

```text
delta < 1.618... / log_2 3 = 1.0208...,
```

which density one satisfies. This gives the irrationality of `T_q(a)` in
`Q_2` for the whole arithmetic family, and with it the exclusion of
every arithmetic ramp with single even steps.

**Post-mortem.** The balanced pair meets the base mismatch multiplied by
its order-to-degree factor `3/2`. The unbalanced pair passes it, by a
factor at most `1.0208`. So the mismatch is not absolute for words with
this q-series structure. The argument needs the exact cancellation of
the Gaussian coefficients, which an arithmetic progression of run
lengths supplies. Other constructions reach the ramps with increments
of period three and the ramps with long constant windows (L3335 and
L3438 in the table).
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/irregular_sources|On ramps that are not arithmetic the recomputed pairs lose the margin at every order tested]],
and nothing shows whether other approximants keep it. The route does
not decide L984, whose words need not have any q-series structure.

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

Nor is there a general comparison of the two values of one series to
fall back on. The series
`F = (1/3) sum_(j>=0) binom(2j, j) (2/9)^j`, with terms
`binom(2j, j) 2^j/3^(2j+1)`, converges in the reals and in `Q_2`, and it
is 1 in the reals and `-1` in `Q_2`. Indeed
`sum_j binom(2j, j) x^j` squares to `1/(1 - 4x)`, which is 9 at
`x = 2/9`, so `F^2 = 1` in both fields; the terms are positive; and in
`Z_2` every term past the first is divisible by 4, so `F = 1/3 = -1`
modulo 4. For the series of a parity word the two values are tied
through the word, by the identity above, and not by a property of
series of this shape.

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
- **A test for the floor.** The linear floor for two-sided walks
  holds exactly when there is an integer `D >= 2` such that, for
  every `h >= 1`, no walk from a start in `[2^h, 2^(h+1))` has
  exactly h paid steps among its first `D h`. A `D` that passes gives
  the floor with the constant `1/(D + 2)`. By the remark on the card
  of L13553 that constant is at most `1/3`.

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
give a power of t.
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|Clause (a) of L13557 (tier 0) gives the grid one coordinate for each block of even steps]]:
the even steps may then be many, and what is bounded below is the
number of blocks, again by `(log2 N)/100`. Nor does another choice of windows and grids take
it past the squared logarithm: a remark on the proof page of L13534
gives a set of positions with at most `C ln^2 t` members below t that
no grid fits in any window, so that the size hypotheses of the
argument fail on every start that follows it. That limits those
hypotheses, not what the exact heights of the approximants could
give. The argument says nothing about the ramp words of "The surviving
class", which have about `(2t)^(1/2)` even steps before time t.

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

### The share of one class modulo 3

[[research/g2_divergence/growth_ceiling_l984/class_proportion_criteria|A page restates the linear floor as a statement about the class of `n + 1` modulo 3, summed over every positive integer]].
With the weights `4^(-E_j(n)) / (n + 1)^2` the share of the class 0 is
below `5/12` at every clock. An upper mean of the shares below `5/12`
by more than a constant under `10^-6` gives the floor, and the floor
gives a positive saving: up to that constant the saving lies between
`0.2404` and `0.4757` times the rate at which the total mass decays,
and that mass is the weight of the cheapest start to a square root. The exponential decay of one
signed sum with the weights `(n + 1)^(-3/2)` would also give the
floor. So the share of a class is the floor under another name, not a
step toward it. The page also proves what a proof of the saving has
to use: it is a bound on the starts of at most `beta j` bits at the
clock j; the step of the weights alone has almost invariant weights
of share `5/12`; and constraints on the masses of cells of shell and
residue class give no rate.

### Ranks, prices and scores that give nothing

[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|A page of eight reports lists ways of proving the linear floor that give nothing]]:
ranks read from the binary digits of `n + 1` beyond those that
[[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_index|L13542 (tier 0)]]
excludes, a price charged in the game of L13506 between two congruent
ends of an orbit, a price on late digits that fails on rationals,
phase scores for (T) that are invariant under the move from `2m` to
`3m`, and, for the weighted sum over the starts, constraints on the
masses of cells that carry a counter and bounds for each start by
automaton weights. The statements were read there and their proofs
were not derived; none is a step toward the target.
[[theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/_index|L13554 (tier 0) proves one more exclusion of this kind: no maximum of finitely many signed edge sums of one automaton that reads the digits from the top is a rank]].

### A matching of marks to binary digits

[[research/g2_divergence/growth_ceiling_l984/mark_assignment|A page records a closed route that tried to prove the floor by assigning marks to the binary digits of n]].
Each height of a band of even counts puts a mark on one binary prefix
of n, and an integer with few even steps would carry more marks than
it has digits. The assignment at a density `delta` is equivalent to
the floor at that density, so at the route's own density `1/100` it
asks for more than the floor with an unspecified constant gives. At
every clock it lies between the floor at `1/50` and that floor with a
statement on the marks below the top digit, which carries no floor
and is false as posed: an integer of 60 bits has ten such marks on
nine digits. The page derives the equivalences and checks the
integer by program; the rest is read there and not derived.

### What the floor would give above the constant 1 - log_3 2

[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (tier 0) is an implication from the floor with a constant `c` above `1 - log_3 2 = 0.369...`]]:
no positive orbit would diverge, at most `1/(3 (2^gamma - 1))` cycles
would exist with `gamma = 1/(1 - c) - log2 3`, and every start would
be in a cycle within `C (1 + b(n))` steps. A divergent orbit has even
steps of density at most that constant and a cycle has them of
density above it. The same floor for positive rationals with odd
denominator fails for every constant above it. So the floor with an
unspecified constant settles neither half of the divergence question,
and a floor that would settle both has to use that the start is an
integer. It has to use the sign of the correction as well. In
`y = n + 1` a step sends an even y to `3y/2` and an odd y to
`(y + 1)/2`; if an odd y may also go to `(y - 1)/2`, then 4, 6, 9 is
a cycle with one halving in three steps, the mirror image of the
cycle -5, -7, -10 on the negative integers, and `1/3` is below
`1 - log_3 2`. The card of L13553 has this as a remark.
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (tier 0) shows that the floor that is proved, the squared logarithm of L13534, uses neither]]:
it holds with the same constant `1/400` for walks that may subtract
one, and for every positive rational with odd denominator by the size
of its numerator plus its denominator.

## What would reopen the target

- An approximation scheme for rational 2-adic seeds whose precision per bit
  of height exceeds `log_2 3` on windows with more even steps than a
  multiple of the logarithm of their length, and with no arithmetic
  structure in those steps. The approximants by truncation and the
  balanced pair above stop at the base mismatch. Two schemes pass it.
  The approximants of L13534, with order twice their degree, pass it on
  windows of N steps with at most `(log2 N)/100` even steps; the remark
  on its proof page shows that its size estimates allow no more. The
  unbalanced pair of L10444 passes it on arithmetic ramps, which have
  of the order of `N^(1/2)` even steps in N steps, and on no other word
  so far.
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
- Any other form of the uniform floor on the card of L13535: for some
  D and every large h, no positive start below `2^h` with at most
  `h/100` even steps among its first `D h`; or, with L13522, the bound
  for the mixed moment over `[0, 2^h)` at the horizon `6.528...`. Each
  is the uniform form, not a step toward it.
  [[research/g1_tower/mixed_mass_past_bit_length/_index|The page on the mixed mass records why such a bound must use that the interval is the first one]].
- A bound `M_k <= A^(k+1)` for the game of L13506, or the power decay of
  its transform at the integers. Either gives the explicit form. A bound
  `ln M_k <= C (k + 1)^D` gives `E_t > t^delta` for every
  `delta < 1/D`, which would already move the proved floor.
- A density-zero theorem for `B`, through the zero-one law.
- An archimedean confinement of the shadow `rho_t`, which would let the
  Flatto–Lagarias–Pollington spread argument in.

## Next attacks

- Exclude the word `w_tm` of "The surviving class". L3432, L3964 and
  L10444 settle the arithmetic ramps, `w_lin` among them, with pairs
  whose precision is at most `1.0208` times what the base mismatch
  demands. The two-phase schedules are settled too, as "Other ramps"
  records. The pairs recomputed for `w_tm` lose that margin at every
  order tested. This needs approximants for a series whose consecutive
  terms are not in geometric ratio, with heights within that factor of
  their precision, or a different transcendence input at the place 2.
  [[theory/g1_tower/L3430_primitive_coset_rational_obstruction/_index|L3430 (tier 0) reduces the exclusion, for every ramp `4j + 5 + b_j` with bits `b_j`, to short members of one explicit lattice of polynomials that are nonzero modulo 3 at each residue]]:
  such members with unbounded margin exist exactly when the seed is
  not a rational number with denominator prime to 6. For alternating
  bits they exist, by L13539.
- Rebuild the Siegel-lemma pairs of L777–L779, which handle arbitrary
  sources at density two thirds, for blocks of growing length. The
  balanced pair fails at density one and the unbalanced pair of L10444
  passes with a margin of two percent; the outcome decides whether any
  Padé-type route remains for words of `S` without q-series structure.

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
orbits; the window-density survey for `4 <= b <= 20`, with witness
rows pinned; and the table of the least starts of sparse words: each
pinned start with its word by replay, the search itself on the rows
that take seconds, the chains on each list, and the search against a
run through all starts at clocks up to 10. It takes under a minute,
and `--quick` a few seconds on reduced ranges. The evidence page gives
the commands for the rows that take longer.
