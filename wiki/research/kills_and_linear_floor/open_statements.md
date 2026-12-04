---
name: research/kills_and_linear_floor/open_statements
title: Open statements near the kills that are not the linear floor
desc: |
  Open statements near the three kills that are not the linear floor,
  each with what is on file on each side: a growth exponent for one
  orbit; the floor for positive rationals at and below 1 - log_3 2;
  floors for the gaps of a window and the circuits of a cycle; what
  else is on file on cycles; the entry inequality of the log-depth
  family; shorter entries; a summable boundary for the starts that
  never reach 1. Proved parts cite claims; the rest is reported on
  the pages linked.
tags: []
sources: []
created: 2026-12-04T03:05:49Z
updated: 2026-12-04T07:11:29Z
---

# Open statements near the kills that are not the linear floor

[[research/kills_and_linear_floor/_index|..]]

***

**This page lists open statements that are not the linear floor (LF),
with what the corpus holds on each side of each. It derives nothing
and proves nothing about an orbit.** Notation and the standing words
are those of
[[research/kills_and_linear_floor/targets|the page of targets]]:
`y = x + 1`, `alpha = log2 3`, `c_0 = 1 - 1/alpha`, a gap is a maximal
block of even terms and a circuit a run with the gap after it. A
statement that an entry calls open has no proof in the corpus; the
entry names the page or the card that says so, and says how the
statement stands to (LF) and to the kills. Entries 4 and 6 list what
is proved beside what is open.

## 1. One orbit at the constant: the divergence kills as a growth exponent

**Statement.** Every `n >= 1` has a real `A < 20/19` and `C(n)` with

    max over t <= T of T^t(n) <= C(n) (T + 1)^A        for every T >= 0.

**On file.**

- [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0)]]:
  a divergent orbit has at most `C* V^(1 - eta*)` terms at most V,
  with `eta* = 0.0500...`, and its running maximum exceeds
  `((T + 1)/10)^(20/19)` for every T.
- *Reported, conditional.*
  [[research/g2_divergence/occupation_exponent_l980/_index|The research page on the occupation exponent has what an open claim would add to the first bound]]:
  [[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|L1162, the open claim of uniform twisted decay at odd integer cores]],
  would give a divergent orbit at most `D_eta V^(1 - eta)` terms at
  most V for every `eta < 0.0709208395...` A second reader judged the
  argument and repaired it. L1162 is open, and that page holds no
  exponent beyond `eta*`.
- *Reported.*
  [[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms reads that clause through one identity]]:
  the statement above holds if and only if L529 does, that is L527
  and L528 together; and for one start, a floor
  `E_t(n) >= c_0 t - gamma log2(t + 1) - F` for every t, with
  `gamma < 20/(19 alpha) = 0.6641...`, forces a bounded orbit. A
  second reader confirmed the report by a proof of its own.
- From above, for every orbit, the ceiling on file is exponential:
  [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|by clause (a) of L13535 (tier 0), `log2(T^t(n) + 1) <= log2(n + 1) + (alpha - 1) t - log2(9/4) E_t(n)`]],
  with `E_t` bounded below by the squared logarithm of L13534.
  [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984, the first improvement on the exponent of the trivial ceiling, is open]].
- [[theory/spine_potential/L683_garcia_tal_floor/_index|L683 (tier 0): on a divergent orbit the sum of the reciprocals converges]].

So a polynomial ceiling is asked of an orbit for which only an
exponential one is proved.

**Why it is not the linear floor.** It asks nothing uniform in the
start, and it sits at the constant `c_0`. The page of equivalent
forms says that its argument gives nothing from (LF_c) with
`c < c_0`.

**The orbits of L528.** L528 is the case of the orbits that have, for
some V, pd times of depth at most V beyond every index. On file for
this class:
[[theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_index|L1012 (tier 0), which relates shallow pd times with bounded gaps to depths that are bounded from some time on]];
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503]]
and
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1), which bound the residence of an orbit with distinct values in bands of width 4 and 5]];
and the block families of
[[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|L10297 (tier 0)]].

## 2. The floor for positive rationals, at and below the constant

**Statement.** (RF_c): there is B with
`E_t(x) >= c t - B (1 + log2 H(x))` for every positive rational x
with odd denominator and every t.

**On file.**

- It fails for every `c > c_0`
  ([[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (b), tier 0]]).
- [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (d) (tier 0): `E_t(p/s) >= ((log2 t - 2)^2 - (log2 U)^2)/400` with `U = max(2^1000, 100 (2 + log2(p + s)))`]].
- [[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (b) (tier 0): a floor of logarithmic order for every word]];
  [[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|L13558 (tier 0): a linear floor for the rationals that follow a plateau word with a balanced tape]].
- *Reported.*
  [[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls, under "At the constant c_0 and below"]]:
  on a cycle of positive rationals with points `P_j/s`, every window
  from the point j has
  `alpha (c_0 t - E_t) <= log2(P_max/P_j)`. So the floor at `c_0`
  holds on a family of cycles whose numerators are at most a fixed
  power of the least one. That is so on the cycles with one run and
  on the cycles built from two cells; for every cycle of positive
  rationals it is not proved. The inequality is from a second
  reader's text.
- *Reported, computed.* On the same page, a scan of the positive
  rationals with numerator below `2^10`, and a table of least
  numerators of positive rational followers of sparse words; the page
  calls both data.
  [[theory/g1_tower/L13560_word_follower_elementary_floors/_index|The Roadmap of L13560 has a further computation of least heights, not rerun]].

**Standing.** Open at every `c <= c_0`. The page of rational controls
says that the corpus has no proof of (RF_c) for any `c > 0`, and that
no control is known at or below `c_0`.

**Why it is not the linear floor.** It is the floor and more: its
case of the integers is (LF_c) with the same B. It is listed because
a family of positive rationals on which it fails at `c_0` would be a
barrier of the kind on
[[research/kills_and_linear_floor/barriers|the page of barriers]]:
a proof of the floor at `c_0` would then have to use a property that
those rationals lack.

## 3. Floors for the number of gaps

**Statements.**

- **The gap floor at the entrance C.** There are `c > 0` and `N_0`
  such that for every `n >= 1` and `N >= max(N_0, C (1 + b(n)))` the
  first N terms of n hold more than `c log2 N` gaps.
- **A squared logarithm on every orbit.** At least `c' (log2 t)^2`
  gaps among the first t terms, for large t; and on a cycle with K
  odd elements and m circuits, `m >= c' (log2 K)^2 - C'`.
- **Two long gaps, (G2).** The gap floor at the entrance 10 asked
  only of the windows that hold two long gaps, a long gap being a gap
  of at least `N^(4/5)` terms of the window.
  [[research/g2_divergence/growth_ceiling_l984/two_long_gaps|The page on windows with two long gaps states it and says that the corpus has no proof of it]].
- **Marked gaps, (MG_r).** For an integer `r >= 1`: there are `c > 0`
  and `N_0` such that, for every start n, every
  `N >= max(N_0, 10 (1 + b(n)))` and every choice of r gaps of its
  first N terms, if at most `N^(4/5)/10^7` of those terms are even
  and outside the chosen gaps, then the first N terms hold more than
  `c L/log2 L` gaps, with `L = log2(2N)`.
  [[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls states it and says that the corpus has no proof of it for an `r >= 2`]].
  The case of one chosen gap is reported below.

**On file.**
[[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on lower bounds for the number of gaps has the reports]].

- At the entrance 10 sizes give four gaps; see the page of barriers.
  [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|By L13499 (i) (tier 1) the first r runs of an orbit from an odd z hold at most `lam h(z) + C(r, lam)` odd terms, with a constant that is not effective]],
  and
  [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (i) (tier 0) bounds the growth of the bit height over M runs by the factor `exp(530 M/ln(2 + M))`]].
- [[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557 (a) (tier 0)]]:
  for `N >= 2^1000` and `N >= 5 (1 + b(n))`, more than `(log2 N)/100`
  gaps, or more than `2.25 * 10^(-7) N 2^(-20 rho)` even terms, with
  rho the number of gaps. So a window with few gaps has many even
  terms.
- [[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564 (tier 0)]]:
  the same with the last gap left out; and one long gap that ends at
  least a quarter of the way in, with few even terms before it, gives
  more than `(log2 N)/101` gaps.
- *Reported: one marked gap in any position.* For
  `N >= max(2^(2^200), 10 (1 + b(n)))`, a window with at most
  `N^(4/5)/10^7` even terms outside one marked gap has more than
  `L/(100 log2 L)` gaps. The card of L13564 records the statement as
  read; a second reader of the write-up found that it stands, with
  one repair. The page says that this is not the gap floor and that
  it gives nothing for two marked gaps.
- *Reported: (MG_r) on starts that are not integers.* On the page of
  rational controls, under "The same objects against a floor with
  marked gaps". Read for the positive rationals by their height,
  (MG_r) fails for every `r >= 10`, on cycles of `1^d 0^d`. Read by
  the real size, (MG_2) fails on starts in `Z[1/p]`, for every prime
  `p >= 5`, and on rationals with the class of an integer: each has
  five even terms, in five gaps of one term. So an argument for
  (MG_r) that uses of the start only its height, for ten chosen gaps
  or more, or only the properties that those starts have, for two,
  proves something false. A second reader judged that the first
  statement stands and repaired the second. The page says that this
  is nothing for or against (MG_r) on the integers.
- *Reported: any r gaps may be left out.* Let
  `U >= max(2^1000, 100 (2 + b(n)))`, `t >= 4U` and
  `J = floor(log_4(t/U))`. A gap meets at most two of the windows
  `[4^j U, 4^(j+1) U)`. If r gaps of the first t terms are given,
  with `2r < J`, the even terms among the first t outside those gaps
  number more than `(J - 2r)^2/100`. And for a cycle with
  `10^5 <= log2 K <= 2^980`: fewer than `(log2 K)^2/3700` circuits
  force more than `(log2 K)/10` gaps of length at least
  `K^(2/5)/(log2 K)^2`. A second reader confirmed this by a proof and
  a program of its own.
- *Reported: what is left.* Call such a window bad when it holds at
  most `(log2(3s))/100` gaps, s being its first position. A bad
  window holds a gap of more than
  `2.25 * 10^(-5) (3s)^(4/5)/log2(3s)` terms. If at most half of the
  windows below t are bad, the first t terms hold at least
  `(log2 t)^2/1600 - O(log t)` gaps, for `U = 2^1000`; otherwise more
  than `J/4` gaps are that long. So, in that page's words, what the
  reports leave is long gaps in more than half of those windows. A
  second reader confirmed this by a proof and a program of its own.
- *Reported, unchecked: the gap floor would give the squared
  logarithm.* From the gap floor at an entrance `C >= 10`, by windows
  `[s, lam s)` with `lam = 2 + C (alpha - 1)`. No second reader has
  read the argument, and the page lists what the source leaves
  unstated.
- *Reported: what (G2) would give.* On the page on windows with two
  long gaps: if (G2) holds with c and `N_0`, every `n >= 1` has more
  than `c log2 L - 2 - c log2(10/9)` gaps among its first L terms
  when `L >= max(100, ceil(10 N_0/9))` and
  `L >= 10 (1 + b(n)) + 50 L^(4/5)`. Two long gaps are put in front
  of the orbit. In the other direction the gap floor contains (G2).
  The report finds no implication between (LF) and (G2) on the
  positive integers. A second reader judged that its statements stand
  after two repairs.
  [[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms has the first statement with other constants, and says that a second reader of a text with the same construction judged it and repaired it]].
- *Reported: the linear floor above `c_0` gives a linear number of
  gaps.*
  [[research/g2_divergence/growth_ceiling_l984/floor_by_constant|A page on the floor at named constants has the statement with its constants]]:
  under (LF_c) with `c > c_0`, every `n >= 1` and every
  `N >= C_1 (1 + b(n))` have at least `N/(4 lam) - 1/2` gaps, with
  numbers `C_1` and `lam` that depend on c and B. So that floor gives
  a gap floor at the entrance `C_1`, which is above 20, and not the
  gap floor at the entrance 10. A second reader judged the statement
  and repaired one step. The page says that clauses (a2) and (a3) of
  L13553 give the same without constants, that nothing follows at
  `c_0` or below, and that no converse is claimed.
- *Reported: a gap floor at some entrance is an additive bound.* On
  the same page: there are c, A and `N_0` with more than `c log2 N`
  gaps whenever `N >= max(N_0, A (1 + b(n)))` if and only if there
  are `A'`, C and `K > 1` with
  `N <= A' (1 + b(n)) + C K^(rho_N(n))` for every n and N, with
  `rho_N(n)` the number of gaps. Such a bound with `A' < 10` gives
  the gap floor at the entrance 10. A second reader judged that the
  equivalence stands. The corpus has no proof of either side.
- *Reported: a bound after a fixed number of runs is removed.* On the
  same page: for a window of N terms with at most `(log2 N)/100`
  gaps, and any choice of at most k of its runs and gaps,
  `N <= b(a) + alpha O_* + E_* + eps N`, with `O_*` and `E_*` the odd
  and even terms outside the chosen blocks, for every start a once
  `N >= N_*(k, eps)`. So the j-th gap that starts after a position v
  starts within `(1 + eta) b(T^v(a)) + C(j, eta)` terms. The
  constants come from a theorem of Evertse and are not computed. A
  second reader judged that the statements stand as written. The page
  says that this is for each fixed j and gives no number of gaps that
  grows with N.
- *Reported: tests at the junction, rows at a cut, and histories that
  meet.*
  [[research/g2_divergence/growth_ceiling_l984/junction_tests_and_meeting_histories|A page has three reports on ways to (G2)]].
  The first closes, on one family of words, a way that uses two
  polynomial tests at the junction of the two gaps. The second
  closes, on another family, a way that uses the small rows at a cut
  inside a long gap. The page of barriers has both. The third
  compares two positive histories that reach one value. A second
  reader judged that the first stands as written, the second in the
  form given there only, and the third after a repair of two
  hypotheses. None gives (G2).
- *Reported: the cone clause.*
  [[research/g2_divergence/growth_ceiling_l984/cone_clause|A statement on lattice points that would give the gap floor]];
  [[research/kills_and_linear_floor/routes_tried|route 2 on the page of routes says where it stands]].
  The page on the clause reports that a statement on rows, posed as
  a step toward the clause at `w = 2^(-40)` and the height
  `1001/10000`, is equivalent to the clause there: every candidate
  has a row of every allowed order. So it is no step toward the
  clause. A second reader judged the equivalence and repaired two
  steps; the argument proves neither the statement nor the clause.

**Standing.** The page on gap counts says that the corpus has no
proof of the gap floor at any entrance, and that its report for one
marked gap gives nothing for two. The page on windows with two long
gaps says that the corpus has no proof of (G2), and that its reports
do not give it. The page of barriers has what each kind
of input gives: sizes four gaps, the height alone no more than eleven,
and the real size with the inequality `Y >= 2^(v_2(Y))` no more than
five.

**Why it is not the linear floor.** (LF) counts even terms, and the
gap floor counts blocks of them, by a logarithm. The pages on gap
counts and on equivalent forms both say that it is another statement,
and the page on the cone clause says that the clause is not known to
give (LF).

## 4. Cycles: what is on file besides L526 itself

- **Circuits.**
  [[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|`m > (ln K)(ln ln K)/(C + delta)` for large K (L13550, tier 0)]];
  conditionally on the shape of the gaps, the squared logarithm of
  entry 3. The page on gap counts says that its reports give no bound
  for m beyond the order `log K` without a condition on the gaps.
- **The margin.**
  [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|`n ln 2 - K ln 3 > 2^(-53) K^(-25/6)`, and so a least element below `(2^53/3) K^(31/6)` (L13505 (b), tier 0)]];
  [[theory/g0_cycles/L13496_collective_cycle_margin/_index|under the verification below `2^68`, the margins `n - K log2 3` of all nontrivial cycles sum to less than `1/4` (L13496, tier 1)]].
  [[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms reports the margin as a number of even elements beyond the share `c_0`, and says that a lower bound for it that is uniform over the cycles is the finiteness of the set of cycles again, with no proof on file]];
  a second reader judged that the formula stands.
- **Spread.** Proved: an odd element above `5z/2`, with z the least
  element
  ([[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (a)]]);
  for large z a cycle with all its odd elements in `[z, 4z)` has at
  most `(4z)^0.499` of them
  ([[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503 (c), tier 1, with a threshold that is not effective]]).
  The Roadmap of L13505 says that such a cycle is not excluded, and
  has reports that are no part of the claim. On the verification
  below `2^68`, a cycle other than `{1, 2}` with all its K odd
  elements in `[z, 4z)` has more than `K/20` of them in `[z, 2z)` and
  more than `K/20` in `[2z, 4z)`; a second reader repaired the
  statement, which fails for `{1, 2}`, and supplied the proof. The
  uniform inequality `n ln 2 - K ln 3 >= (4/3) K^(-501/499)`, which
  with L13503 (c) would exclude those cycles, is false at one
  convergent of `log2 3`, by figures that a second reader confirmed.
  And the conclusion once drawn from a search, that no reweighting in
  clause (b) gives an exponent better than `25/6`, is refuted: a
  second reader reports the exponents `179/43` and `833/200`; neither
  is derived or filed, and clause (b) stands as stated. A later
  second reader judged that the search stands as a narrower
  statement, on one family of 2,156 integrands with one clearing
  factor and one circle.
- **Words on two circuits, and denominators.** Routes 33 and 34 of
  the page of routes have the reports on the cycle words made of the
  circuits `110` and `10`, where one irregular excursion remains, and
  on a floor for the reduced denominator of the words in the window
  `0 < n - K log2 3 < 1/4`, which with small enough constants would
  give L526 under the verification below `2^68`, and is not proved.
- **Rational cycles with every quotient at least 1.** The page of
  rational controls has four cycles of positive rationals, with 2, 3,
  4 and 6 runs, that have the inequality `Y >= 2^(v_2(Y))` at every
  point; on them the ratio of the number K of odd elements to
  `S_m log2(x_min + 1)` is `0.46...`, `0.66...`, `0.68...` and
  `0.52...` That page says that the corpus does not decide whether
  cycles of this kind exist for every m with that ratio bounded
  below. It is a question about rational cycles and says nothing
  about integer ones. A fourth part of that section says that, with
  the bound of L328 (tier 1) for `n ln 2 - K ln 3`, such cycles are
  finitely many for each number m of runs; it is not uniform in m.
  Another second reader judged that it stands, as a conditional
  statement.
- **The cells on the card of L526.**
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|Its roadmap lists the corner cell at 92 circuits and the band above it]];
  [[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509]]
  and
  [[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0) treat 92 to 98 circuits, conditionally on two published statements]].
- **Primes of the denominator (reported).** The page of rational
  controls reports that the denominator of a cycle with one run can
  be taken prime to any finite set of primes above 3, and has a
  report, not derived there, of cycles of positive rationals whose
  denominator is prime to every prime of a given finite set and for
  which `n - K alpha` is positive and tends to 0.

No route to L526 itself is proposed on these pages.

## 5. The entry inequality of a plateau of the log-depth family

**Setting.**
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The log-depth family]]
holds the depth d for `M = 2^(d-6)` blocks: block i of the plateau
has d odd steps and then `a - d + b_i` even steps, with
`a = floor(d alpha) - 2` and `b_i` in `{0, 1}`. Theorem A, that no
positive integer has such a word, is open, and it is a case of L527.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/entry_price|The page on the entry inequality has the route]].
For a plateau word it puts `Lambda = d alpha M - S`, with S the
number of steps of the plateau: `2^Lambda` is the plateau's own
multiplier. A positive integer y **enters** the word when its parity
word begins with the M blocks and its term after the last block has
depth exactly `d + 1`; its entry height is `H = log2(y + 1)`.

**Statement (the entry inequality with surplus sigma).**
`H >= Lambda + sigma`, for every large d, every plateau word of depth
d and every positive integer that enters it.

**Why it would give Theorem A (reported).** That page reports a
reduction: if a positive integer has a word of the family, then
beyond every depth there is a depth d at which its entry height is
below `Lambda + 32 M/(d (d + 1))`. So the entry inequality with that
surplus, at every large depth, would prove Theorem A; it is enough to
have it at the entering terms of each positive integer with a word of
the family. *Standing:* a second reader judged that this stands. The
same reader checked other derivations, which give larger constants,
and nothing shows that the constant is best. A form with a divergent
sum of surpluses was judged correct as written.

**On file.**

- [[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514 (a) (tier 0): a lower bound of about `a^2` bits for every word that is long enough]];
  [[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (tier 0): a bound above the plateau's multiplier for words made of the pairs 01 and 10 and for words of locally bounded spread]].
- *Reported: at most one cheap cut.* Fix `d >= 9` and read a plateau
  word cyclically; its cut at i is the plateau word that starts at
  the letter i. A cut is cheap when the least positive integer that
  enters it has entry height at most `3M + M/d`. Then at most one cut
  is cheap, and there may be none. And if n is a positive integer
  whose parity word begins with the blocks of the family through the
  plateau of depth d, with the term after it of depth exactly
  `d + 1`, and `M/d >= log2(n + 2) - 3`, then the term of n that
  enters depth d is the least positive integer that enters its
  plateau word, the cut at 0 is cheap and no other cut is. So for a
  positive integer with a word of the family this holds at every
  large depth. *Standing:* a second reader judged the write-up, and
  the statements are given there as that reader repaired them, with
  their conditions written out. The page notes that the statement is
  false for rationals with odd denominator.
- *Reported limits.* The recurrence and the bounds on the weights
  alone are consistent with any fixed surplus; and with `alpha`
  replaced by `sqrt 2` there are real solutions with surplus above
  `M/(3 d^2)` at every depth from 18 on. So, in that page's words, a
  proof of an entry inequality must use that the entering terms are
  integers, and an argument from irrationality alone cannot give the
  reduction with a surplus of smaller order than `M/d^2`. The second
  reader of the reduction checked both examples.
- *Reported: a control.*
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/boundary_sequence_control|A page has a sequence of positive integers, one at each change of depth, for any plateau words]].
  It starts on a true orbit of one positive integer, has true blocks
  on both sides of every later change of depth and grows as the
  plateaus ask, while no plateau takes one integer to the next; with
  the weights of the entry inequality its entry height is below
  `Lambda + 32 M/(d (d + 1))` at every large depth. So no argument
  from those facts gives the entry inequality with that surplus. It
  is not an orbit and no counterexample to the inequality. A second
  reader judged that the statement stands.
- *Reported data.* Computations that were not rerun: the entry
  inequality with surplus `M/d` for every word at every depth from 6
  to 14, and no cheap cut at the depths 7 to 14.
- *Reported counts.*
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|The page on amplification and a count reports that all but exponentially few plateau words have a certificate for a surplus]];
  no second reader has read those counts, and the page says that a
  count of exceptional words does not decide the family.

**Where it stops.** The page on the entry inequality: the reduction
lowers the surplus that is needed and proves no entry inequality, and
nothing shows that a fixed positive starting integer forces a larger
entering term, or a failure of the test that the page states, at the
one cheap cut.

**Why it is not the linear floor.** It is a statement on one family
of words, and a case of L527. The family page records that no
implication from Theorem A to L527 is known.

## 6. Shorter entries

- **Bands of width eight.** Proved at widths 4 and 5
  ([[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503]],
  [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504]],
  tier 1); at width 8 only for stretches longer than `X^(0.6204...)`
  values, and on an orbit whose pd depths tend to infinity, which the
  cards call H1.
  [[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (tier 0) has the second]].
  Its clause (a): on any orbit, N consecutive odd values of which
  `D_0` lie outside a system of bands `[L, 8L)` below X have
  `2N <= 35 D_0 + 3 log2(X + 1) + 5K + 27`, with K the number of them
  that are pd of depth at most 6. So under H1, `D_0 <= N/20` gives
  `N <= 12 log2(X + 1) + 20 K_0 + 108`, with `K_0` the number of odd
  pd times of depth at most 6 of the orbit. Clauses (b1) and (b2): on
  any orbit, a stretch of `N >= c sqrt(X)` distinct values with
  `D_0 <= delta N` has more than `lambda N` pd values of depth one,
  for each `lambda < 0.0585...`, and at least `N/20` values in the
  bands that are pd of depth one and disagree at every offset, in the
  sense of its statement. Clause (c) counts the integers at the
  middle of a path, and its last part shows that the counts fail for
  rationals. Clauses (b2), (c1) and (c2), and (c3) from a stated size
  on, use
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1), the measure `|log2 3 - p/q| > 1/(360 q^(14.3))`]],
  which is derived from a published proposition; the card of L13569
  says that those uses are conditional on that proposition as
  published. Clause (b1) uses an exact finite computation, and no
  threshold is computed. What is open: a stretch of about `sqrt(X)`
  distinct values almost wholly in bands of width eight, on an orbit
  without H1.
  [[research/g2_divergence/band_residence/_index|The folder on residence in bands keeps the rest as reports, and says where each count stops]].
  [[research/g2_divergence/band_residence/h1_and_depth_one_visits|One of its pages states the count of midpoints that would exclude such a stretch, and reports that an average over translations does not settle the translation 0, which the orbit uses]].
  The count is not proved. Both second readers of the working text
  judged the reduction to it correct, and the first judged the
  average correct as written.
- **The two-block classes.**
  [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]]
  and
  [[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400]],
  both open: no positive integer has its parity word in
  `{110, 101}^infinity`, or in `{1101110, 1110110}^infinity`.
  [[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|By L10297 (tier 0) L528 would exclude both]].
  [[research/g2_divergence/growth_ceiling_l984/floor_by_constant|A page reports that the linear floor with a constant above `1/3` would exclude both, and with a constant above `2/7` the second]];
  a second reader judged that it stands. Both constants are below
  `c_0`, and no floor is proved at any constant.
  [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin|The research page of the second class poses, for each pair of blocks, an open statement that would exclude its infinite positive paths: infinitely many cuts are disjoint]].
  [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin_cut_tests|A page beside it reports three counts that are large at every large cut that is not disjoint]]:
  residues whose continued fractions have a convergent from below
  before a large digit, a cube of sums in a set of integers, and
  small gaps on circles. A second reader judged that each implication
  stands. No upper bound for a count is known, so no cut is shown
  disjoint there.
- **A ramp with no structure.**
  [[research/g2_divergence/growth_ceiling_l984/surviving_class|The page on the surviving class records that the ramp perturbed by the Thue–Morse sequence is open]].
- **Floors between the logarithm and the linear floor.** Clause (g)
  of L13535 has the budget `h/100` of (EC) only at the clock
  `2^(ceil(3 sqrt(h)))`, far past a multiple of h.
  [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|By clause (c) of L13506 (tier 0) a polynomial bound `ln M_k <= C (k + 1)^D` for its game would give `E_t(n) > t^delta` for every `delta < 1/D`]],
  and
  [[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|by clause (e) of L13516 (tier 0) the hypothesis (T) would give a floor of the order of `sqrt(t)`]].
  Neither hypothesis is proved.

## 7. A summable boundary for the starts that never reach 1

**Statements.** Let B be the set of the starts whose orbits never
reach 1, and b its indicator. A start n is a boundary when `b(n)` and
`b(n + 1)` differ, and `V_b(X)` is the number of boundaries below X.

- **SB, the summable-boundary condition.** The sum over `j >= 1` of
  `2^(-j) V_b(2^j)` is finite.
- **LC.** Let `U_(k,H)` count the pairs of adjacent starts in
  `[2^k, 2^(k+1))` that are not yet certified at the horizon H, by a
  meeting of the two orbits or by a visit of each to 1. For horizons
  `H(k)`, LC asks that the sum over k of `U_(k,H(k))/2^k` be finite.

[[research/spine_potential/adjacent_pair_trace/pair_kernel|The page on the pair kernel states both in its opening]].

**On file.**

- [[research/spine_potential/adjacent_pair_trace/pair_kernel|LC is sufficient for SB, by the opening of that page]]:
  every boundary is a pair that is not certified, whatever the
  horizons.
- *Reported.*
  [[research/spine_potential/adjacent_pair_trace/pair_kernel|The section "From the summable boundary to convergence" of that page derives that under SB the set B has a natural density, which is 0 or 1]].
  The argument uses the identities `b(2m) = b(m)` and
  `b(2m + 1) = b(3m + 2)`, SB and the irrationality of `log2 3`. A
  second reader judged that it stands.
- [[research/spine_potential/adjacent_pair_trace/pair_kernel|The same section composes it with a claim: under SB the set B has density 0]],
  because
  [[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715 (tier 2) gives the starts that reach 1 a positive lower density]].
- [[research/spine_potential/adjacent_pair_trace/pair_kernel|With one outside premise more, that section has SB if and only if every start reaches 1]].
  The premise is that B is empty or has positive lower density:
  [[../library/mazur_2026_positive_lower_density_predecessors/corollary_1_2|Corollary 1.2 of Mazur's note on predecessors, which the library holds as a card]].
  The page says that the note is unrefereed and that the corollary is
  not a premise of the corpus.

**Standing.** Neither SB nor LC is proved.
[[research/spine_potential/adjacent_pair_trace/pair_kernel|The page's own attempt at LC fails at two inferences, and the page states both with exact counterexamples]].
The first is that the averaged error improves monotonically in time,
with the summation at short horizons that rests on it. The second is
that absorption at the boundary always pays for the signed defect. A
second reader confirmed that both fail.

**Why it is not the linear floor.** With the outside premise SB is
the whole conjecture, and the page says that it is not a weaker
statement. It asks nothing about the even steps of one orbit.

## The searches behind "open"

Each "open" above is the statement of the card or of the research
page cited beside it, read when this page was written. For the
statements that are not claims, a search of the research pages and
the theory pages was run again, by fixed strings, without regard to
case: `gap floor`, `marked gap`, `two long gaps`, `cone clause`,
`entry inequality` and `cheap cut`. The matching lines were read on
the pages cited above: the pages on gap counts, on the cone clause,
on repeated columns, on windows with two long gaps, on tests at the
junction, on equivalent forms, on the floor at named constants, on
rational controls, on reported obstructions and on the entry
inequality, the main page of the growth-ceiling folder, the family
page of the log-depth case, and the card of L13564. The other pages
with the words `gap floor` or `entry inequality` were not read; the
search for the floor on rationals is on the page of targets. None of
the lines read has a proof of the gap floor at an entrance, of a
floor for the windows with two long gaps, of (MG_r) for an `r >= 2`,
of the cone clause for every candidate at a height, or of an entry
inequality for every word. Entry 7 was not searched for: its standing
is that of the one page cited. The library was not searched, and no
search of the literature was run for this page.
