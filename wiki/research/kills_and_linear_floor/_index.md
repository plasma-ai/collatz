---
name: research/kills_and_linear_floor
desc: |
  Map of open kills L526-L529 and the even-step linear floor (reports,
  derives nothing): targets at 1 - log_3 2; proved ceilings and dead-end
  kill-gates across norm, multi-octave, dual-lattice, Pade, Cheeger, CRT,
  Syracuse, Dirichlet, upper-relaxation, and Farkas methods; forty routes
  tried; open statements; live open doors and six post-barrier routes;
  Alpoge sweep (L13677-L13706); unconditional suites L13707-L13771 (tier 0);
  L13586 and L13739 (tier 1).
tags: []
sources: []
created: 2026-12-04T03:05:49Z
updated: 2026-12-26T02:20:32Z
---

# research/kills_and_linear_floor

[[research/_index|..]]

[[research/kills_and_linear_floor/barriers|barriers]]: Properties a proof of the linear floor, gap floors, or kills must use,
plus proved ceilings and dead-end kill-gates: negative and Z[1/p] controls,
(V2) sharpness (L13578), norm/grid/Pade/w_tm/adaptive ceilings
(L13590-L13634), Alpoge obstructions (L13689, L13706), unconditional walls
(L13711-L13741; L13739 tier 1), L13744-L13759 and L13763-L13771 barriers
(Cheeger, CRT, upper-relaxation, Pade, Farkas, Syracuse, Dirichlet), and
kill-gates. Derives nothing.

[[research/kills_and_linear_floor/common_wall|common_wall]]: Every route tested to the open kills ends at one statement: for the
words a counterexample needs, the least positive integer start grows
with the length. Its forms, smallest first: the two-block problem
(L9960), no pure tower, the occupation estimate of L13772, the linear
floor, cycles. Twenty-six mechanisms, each with the statement that
stopped it and its argument, their standing, what is open and what
would reopen each. Reports; proves nothing about an orbit.

[[research/kills_and_linear_floor/critical_rate_tie|critical_rate_tie]]: An integer interval gives the rate log2(9/8). Packing attains it.
The first carry changes with the digit alphabet. Thinning ties from
the orbit of 8 at the prescribed integer start is equivalent to an
exponential bound for the least binary follower. That bound is open.

[[research/kills_and_linear_floor/next_steps|next_steps]]: Proposals, not results, older than the ranked list on the open-leads
page, which governs. Highest-leverage live open doors across
L526-L529, pillar priority ranking, six prioritized post-barrier routes
with milestones and falsification checks, proved structural ceilings and
dead-end kill-gates not to re-tune, seventeen argument rules, provisional
Alpoge conditional audit (L13677-L13706 on L13636-L13676), and
unconditional cross-pillar suites (L13707-L13771; L13586, L13739 tier 1).

[[research/kills_and_linear_floor/number_of_terms_in_formalized_statements|number_of_terms_in_formalized_statements]]: A table of 29 rows, reported and not derived: the statements on the
unit equation and on the Subspace theorem in an outside Lean library,
with the theorems in print beside them, each with what it bounds, how
its constant depends on the number of terms, its hypothesis on subsums
and its standing. Every row bounds a number of solutions or of
subspaces, or gives finiteness only; none bounds a height or the
length of a window. Nothing was built.

[[research/kills_and_linear_floor/open_leads|open_leads]]: The leads on file at the common wall and for the set of all orbits, each
with its statement, its standing, its first step and the test that stops
it, ranked by what is known about each.

[[research/kills_and_linear_floor/open_statements|open_statements]]: Open statements near L526-L529 (outside linear floor) with standing:
orbit growth (L13632) and L528 plateau/determinant/Hankel bounds
(L13742, L13746, L13752-L13753, L13771); rational/gap/cone floors;
cycles (L13739 tier 1, L13745, L13749-L13751, L13760-L13765); L527
(L13743, L13747-L13748, L13754-L13755, L13766-L13768); width-8 (L13586
tier 1), two-block, ramp; Alpoge items; and L529 gates (L13744,
L13756-L13759, L13769-L13770).

[[research/kills_and_linear_floor/routes_tried|routes_tried]]: One paragraph per recorded route on the linear floor and L526-L529:
idea, proved claims (multi-gap, cones, dual-spectral H1, plateaus,
determinants, Hankel/Dubickas, Matveev/Pade headroom, 57/40 transport,
universal circuit dominance, L8138, all-moduli UAC/LP/sinks/Dirichlet,
and ceilings), dead-end kill-gates, and stopping points. Forty routes in
five groups, with recurring failure modes. Reports and derives nothing.

[[research/kills_and_linear_floor/single_ray_counts|single_ray_counts]]: A proposed consequence of the paper's local estimates for lead 5.
A fixed cycle forces order K/(10^h sqrt(log K)) starts in every
class at each of a band of odd counts. The upper estimate fixes
the cycle and leaves the maximum over exits open.

[[research/kills_and_linear_floor/targets|targets]]: The open kills L526, L527, L528 and the uniform linear floor for the
even steps, with the implications between them on file. A floor
above 1 - log_3 2 leaves no divergent orbit and finitely many
cycles (L13553); at 2/5 a report says that it is the conjecture; at
1 - log_3 2 it leaves no divergent orbit (L15001); below it no kill
is known to follow. Then statements equivalent to the floor,
reported forms, and statements that imply it. Nothing is derived
here.

[[research/kills_and_linear_floor/tower_and_cycle_ties|tower_and_cycle_ties]]: A count of tower sums measures the least entrance. A proper window
detects a nonintegral cycle word, and acyclicity on one sequence of
rows is equivalent to L526. Repetitions, carries and quadratic sums
at 9/8 still leave the prescribed integer entrance to be tested.

***

**This folder is a map of the work on the three open kills and on the
linear floor for the even steps. It states the targets, says what a
proof must use, lists what was tried and where it stopped, and names
what is open and where one could begin. It reports and derives
nothing, it proves nothing about an orbit, and no target has moved.**

[[research/frontiers|The page of frontiers]] is the map of the whole
corpus by kill, with its reductions and obstructions. This folder is
narrower: it follows one question, a floor for the number of even
steps and the three kills seen through it, and it is meant to be read
before the collections of
[[research/spine_potential/no_nontrivial_t_cycles_l526/_index|L526]],
[[research/spine_potential/g1_tower_kill_l527/_index|L527]] and
[[research/spine_potential/g2_prime_top_density_kill_l528/_index|L528]]
and before
[[research/g2_divergence/growth_ceiling_l984/_index|the folder on the growth ceiling]],
which holds most of the reports that the pages here cite.

## How to read it

**Order.** The five pages are meant to be read in this order:
[[research/kills_and_linear_floor/targets|targets]],
[[research/kills_and_linear_floor/barriers|what a proof must use]],
[[research/kills_and_linear_floor/routes_tried|routes tried]],
[[research/kills_and_linear_floor/open_statements|open statements]],
[[research/kills_and_linear_floor/next_steps|proposed next steps]].
The sections below give the content of each in a few lines. A sixth
page is a table that the last of the next steps points to:
[[research/kills_and_linear_floor/number_of_terms_in_formalized_statements|what the formalized theorems on unit equations and subspaces bound, with their constants in the number of terms]].

**Before choosing a route.** A seventh page,
[[research/kills_and_linear_floor/common_wall|the page on the common wall]],
is to be read before a route to a kill or to the floor is chosen. It
records that the routes tested end at one statement: for a word of
the kind a counterexample needs, the least positive integer start
grows with the length. It gives that statement in its smallest forms
and, for twenty-six mechanisms, the statement at which each stopped,
with the argument and with what would reopen it. It is a page of
reports that holds its arguments, and each entry says what stands
behind it.

[[research/kills_and_linear_floor/critical_rate_tie|The critical rate for sums of states at 9/8]]
continues the two-block case of the common wall. It explains why packing
reaches `log2(9/8)` per site on the orbit from 8, where the binary digit
bound first changes a carry, and which comparisons still stop at that
rate. It gives an exact count of the ties from 8 that survive on a binary
word at its prescribed integer start. Exponential thinning of those ties
is equivalent to exponential growth of the least integer follower. The
Fourier and compact-certificate dichotomy measures the least rational
follower outside a fixed interval.

[[research/kills_and_linear_floor/tower_and_cycle_ties|Counting tower entrances and testing cycles on a proper window]]
gives the exact critical mean for tower sums and the entrance bound for
86 free-ramp runs. For cycles it gives a proper-window test and a sequence
of overlap graphs whose acyclicity is equivalent to L526. At 9/8 it
describes which arcs force repetitions and why quadratic sums can separate
ties even on the orbit from 8, where every scalar entrance tie survives.

[[research/kills_and_linear_floor/open_leads|Open leads at the common wall]]
is the ranked list of the leads on file for three forms of the common
wall (the two-block problem at 9/8, no pure tower and no second cycle)
and for the set of all orbits. It gives each lead's statement, standing, first step and
the test that stops it, and ranks the leads by what is known about
each. Where the next steps or another page rank routes differently,
that list governs.

**Standing.** Every statement in the folder has one of four
standings.

- *Proved*: a claim of the corpus, cited with its id and tier. The
  card has the statement and its proof, and nothing is cited for more
  than its statement says.
- *Reported*: a statement on a research page of the corpus, which is
  linked and holds the argument. The pages here do not repeat the
  argument. They give the standing that the research page gives: a
  second reader confirmed, judged or repaired it, or no second reader
  has read it. No report has a review record or a tier, and a report
  must be derived or reviewed before anything is built on it.
- *Open*: with the card or the page that says so, and at the end of
  each page the search that was run again.
- *Proposal*: on the last page only.

**What is not here.** Further judgments on why routes stopped, and
questions that the readings left unsettled, are kept in working notes
outside the corpus. They were checked by no one and are not part of
it.

**Leads from notes of October.** Three leads record what working notes
of October 2026 prove, by their closing text:
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/face_freeze_residual_scope/_index|on the two faces of L528 and the readings of their checkpoints]],
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/pf_h2_minus_two_block_words/_index|on PF-H2-minus, the residual of L528, through the two-block words of L1206]],
and
[[research/spine_potential/g1_tower_kill_l527/leads/linear_contact_pole_conjecture/_index|on a pole conjecture for staircases of binary ratios, an input to the log-depth family of L527]].
No second reader has read any of them.

**Notation.** `T(x) = x/2` for even x and `(3x + 1)/2` for odd x;
`E_t(n)` is the number of even terms among the first t terms of the
orbit of n, `b(n)` the bit length, `alpha = log2 3` and
`c_0 = 1 - 1/alpha = 1 - log_3 2 = 0.36907...` In `y = x + 1` an odd
step is `y -> 3y/2` and an even step `y -> (y + 1)/2`.

## 1. The targets

The three kills are
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
(no cycle but `{1, 2}`),
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
(no divergent orbit, in two shapes), all open, and
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315 (tier 2) proves that together they are the conjecture]].
The **linear floor** (LF_c) asks for B with
`E_t(n) >= c t - B (1 + b(n))` for every n and t. It is not proved
for any `c > 0`; the best floor proved is the squared logarithm of
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0)]].

The scale of constants has one mark, at `c_0`.
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (tier 0): a floor with `c > c_0` leaves no divergent orbit and finitely many cycles, and the same floor for positive rationals fails for every `c > c_0`]].
With `c = 2/5` a report says that the floor is the whole conjecture.
At `c = c_0`
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 (tier 0) proves that the floor still leaves no divergent orbit and is equivalent to a polynomial bound for every orbit]].
Below `c_0` no implication to a kill is on file; a report says that a
floor above `1/3` would exclude two classes of words, which are cases
of L528. For one orbit, by the report on
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|the page of equivalent forms]],
"bounded" is the same as a floor at `c_0` with a bounded defect, so the
divergence kills are a floor at the constant `c_0` with nothing uniform
in the start.
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535]]
and
[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565 (tier 0)]]
prove statements equivalent to the floor, in heights, valuations,
counts, moments and subset sums; six more are reported to be the
floor again.
[[research/kills_and_linear_floor/targets|The page of targets has them]].
It also points to two surveys of outside mathematics, which found
nothing that helps finish the conjecture or a kill once a count of
exceptional starts is granted.

## 2. What a proof must use

The objects are on the pages of the growth-ceiling folder and in the
cited barrier claims; the page here says which property each one
lacks and where separated architectures cap. A proof of the floor at
any `c > 0` has to use that the start is not `-1`, and, if it reads
the start by its height, the sign. Beyond a logarithm it has to use,
for each prime p from 5 on, a property of the integers that fails in
`Z[1/p]`. It has to use the exact exponent of almost every correction
`3^j`. Above `c = 1/3` it has to use that one is added at every
halving. Above `c_0` it has to use that the start is an integer, and
above `24/65` it has to fail for the map with `3x + 29`. A test on one
word at one cut, of any degree, is the floor again. For floors on gaps
and circuits, sizes give four gaps at entrance ten, the height alone
allows eleven, and
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578 (tier 0)]]
proves that `(V2)` positive rational cycles attain Simons–de Weger's
ceiling up to `1 - 100/m -> 1`. Proved structural ceilings and
obstructions further close separated Fourier–Hölder and Base-2 moment
bounds (`L13607`, `L13608`), separated width-8 and `H1` moment bounds
(`L13590`, `L13610`, `L13634`), simultaneous Dirichlet grids and
gridless degree-1 Padé past `Theta((log_2 t)^2)` (`L13616`),
finite-rank Mahler and `Q^2`-difference equations on `w_tm`
(`L13598`), signed dual-lattice `l_1` relaxations (`L13577`),
unconditioned `B >= 2` tame trapping (`L13597`), occupation-only
arguments for `L528` (`L13626`), small-`B_0` shortcuts in `L13495`
section 8 (`L13589`), sharper typical-descent constants across the
Terras phase transitions of `L13523` and `L13524`, characteristic-0
sum-product bounds on `L13565(c)` and width-8/`H1` bands (`L13689`),
`L13533(a)` `(0.2)` boundary witnesses and local 1-hop `H1` stretch
realizations plus the `L1152` linear-dimension chasm (`L13706`,
`L13702`), and method-specific walls leaving `L526`–`L529`, `(LF_c)`,
and `DEN(c, C)` open under the displayed conditional applications
`L13677`–`L13705` of the provisional 41-statement Alpöge archive
`L13636`–`L13676` (`L13706`, `L13698`, `L13687`), unconditional walls across
`L13711`–`L13741` (including
[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|L13739 (tier 1)]]),
and twelve dead-end kill-gates plus carded obstructions in `L13744`–`L13759`:
internal Cheeger conductance `h(C_1(X)) = Theta(1/X)` via `13 -> 5`
(`L13758`, relative to `L13709(c1)`'s `entropy_route` sections), pure
finite-prime CRT panels (`L13753`), unqualified fixed-degree
2-adic Padé and multi-row combinations on Thue–Morse (`L13755`, `L13754`),
nonbase cyclotomic absorption (`L13749` and `739` cycles in `(108, 68)`),
`s14` branch-`13` omission (`L13744`), rank-only `H1` slow-escape plateaus
(`L13748`), period-`6` / half-rung / `H^(-2)` / quinary Haar / Gauss /
positive-kernel / `p = 139` / Dirichlet full-rank walls (`L13752`, `L13753`,
`L13757`, `L13759`), and recorded kill-gates closing `L568` Korobov,
Inequality A packing/shifted-collision/shell-gate, blind Kummer LLL,
coupled TV/Mellin spectral gaps, moving-source `gcd` on `L527`, repeated
`h = +-1` returns, real-height crossing dips on `L526`, and pure 1-window
local `H1` entropy caps; plus proved barriers and kill-gates across
`L13763`–`L13771`: arbitrary-cofactor `e >= 3` obstructions (`L13763`), the
upper-relaxation barrier and 278-phase unrestricted frozen-height optimality
kill-gate (`L13764`), growing signed dual-vector support `sqrt(n / (256 ell))`
under `L13760` and matched-cell `(27, 17)` Padé negative controls (`L13765`),
the zero-height counterfamilies `H = 0` and `H' = 0` (`L13767`),
persistent AP Cheeger / sterile-exit / auxiliary-modulus barriers (`L13770`),
and the lifted degree-1 Farkas negative certificate `K_v <= -0.55594969...`,
stage-intercept Padé wall, scalar growth-envelope linear countermodel, and
global depth-7 separation floor (`L13771`).
[[research/kills_and_linear_floor/barriers|The page of barriers has each with its source and its standing]].

## 3. The routes tried

Forty routes in five groups, by idea. On the floor: approximants on one grid
and multi-gap bisection (`L13534`, `L13599`–`L13601`), closed for
simultaneous grids and degree-1 Padé by `L13616`; a second grid and
the cone clause, proved down to `r = 3` overlaps and across automatic,
Sturmian, `k`-bonacci, and Baum–Sweet words (`L13602`–`L13606`,
`L13614`–`L13615`) and open for unrestricted candidates; rows on one
word, counts of starts (with the Terras phase transitions diagnosed
for `L13523` and `L13524`), a finite game, machines of fixed size,
weights on the starts, marks on digits, least violations, histories
that meet, and ramps (`w_tm` closed for finite-rank Mahler, `Q^2`-difference,
and unqualified fixed-degree 2-adic Padé by `L13598`, `L13754`, and `L13755`,
while `L13747`, `L13748`, and `L13754` prove uniform complementary-pair
floors, `1,880`/`5,522`-bit cone certificates, pair periods `1..8`,
`5^k`-flips, and period-`<= 17` perturbed ramps). On L527: the log-depth
family (`L13619`–`L13621` and `L13728`–`L13730` breaching `50%` corruption
and de Bruijn barriers); the clearance inequality and `H1` anchor stream
(`L13622`, `L13743` effective linear headroom `> 2^(-48) Z` and sharp
`c < log_2 3` returns, `L13748` dim-`0.576850...` drift and slow-escape
plateaus, `L13755` full-dim `3/5` exponential-growth irregular `H1`,
`L13750` double-spike rigidity, plus finite-prime CRT and moving-source `gcd`
kill-gates; extended by `L13766` zero-import `A <= 1/50` and monotone `A <= 1/4`
divergence kills, `L13755(a3)` `> 23%` floor, and Evertse-free `L13748(a)`
`B < 1.6622868846...`, `L13767` hypergeometric Padé `1.55478`/`1.4409` growth,
simultaneous `W1`–`W4` headroom `0.065 d`–`0.668 d`, and `0.891 < 1`
vanishing-cofactor limit at `v_i = 1`, and `L13768` two-hop differencing
bridging
`[0.46, 0.60]` through `L13743(a1)`); a slope between odd steps and runs; and `H1` residence
(`L13633`, `L13588`, `L13731`, separated schemes capped by `L13610` and
`L13634`, and local 1-window `H1` entropy cap closed). On L528: bands
(`L13586` (tier 1), `L13590`–`L13591`, `L13617`–`L13618`, `L13635`), sharp
returns, blocks at the pole `-5`, face collapse (`L13595`–`L13597`,
`L13626`), two-sided `2`-adic/`3`-adic and cyclotomic determinants (`L13742`,
`L13752`, and `L13771`: `T_*`, periods `2..5`, `2^j`/`2^(2^j)`,
arbitrary-jitter `c_B d^(3/2)`, width-dependent plateau `log_2 H >> d^2/(w + 1)`,
exhaustive `1,344` period-6/7/8 `2^777` cone certificates, lifted deg-1 Farkas
`K_v <= -0.55594969...`, sharp `[1/4, 1)` trough correction & depth-7 floor,
Sturmian), finite-Hankel / near-linear `9/8` Dubickas /
depth-2 periodic-stretch ceilings (`L13746`, `L13753`), the two-block classes
(`L13592`–`L13594`, `L13605`, `L13623`–`L13625`, `L13722`–`L13723`), and the
`L568` Korobov kill-gate. On L526: circuits (`L13627`, `L13749` effective
`m > (21/10) ln K`, `L13750` `ln m >= 23` / `F_(12/5)(2) <= 1.96 * 10^13`,
`L13578`–`L13579`, plus `L13760` elementary four-trough `57/40` / `1.424623...`
arbitrary-orbit transport & `62 -> 138 -> 62` cut `< 1.39958`, `L13761`
unconditional `m >= 60` and universal `m > 2.77 ln K` giving
`ln K < m ln(log_2 3)` for all cycles, `L13762` `m >= 138` under Barina `F_71`
and Rhin `L328` alone, `L13763` arbitrary-cofactor `e = 2` lossless / density-1
competition, and `L13764` upper-relaxation 278-phase frozen-height kill-gate),
spread, unconditional margins and phase coupling (`L13628`, `L13745`, `L13749`,
and `L13761` pushing `x > 1.45 * 10^9`, `k >= 79,335`, `p >= 125,743`,
`DEN > 3,611`, `2^p - 3^k > (2N)^3610`), `L8138` clearance and two-total gaps
(`L13751` upgraded to sharp `y >= 2^53` and elementary ballot clearance by
`L13765`), circular factor complexity (`L13629`), words on two circuits,
denominators (`L13575`–`L13577`, `L13739` (tier 1), `L13740`, `L13749`,
`L13761`, `L13765` growing signed support `floor(sqrt(n / (256 ell)))` and
unit-valuation `DEN > 756.1656`, plus four `q > 1` / nonbase / `h = +-1` /
real-height kill-gates), and the signed phase of closing words
([[theory/g0_cycles/L13571_phase_bound_equivalences/_index|L13571 (tier 0)]]).
On L529 and global convergence: one-edge components, sink-pair moments, and
internal Cheeger wall (`L13744`, `L13758`), physical entrance-law UAC,
pair fusion, single odd-class reductions, exact rational LP, and TV/Mellin
spectral-gap wall (`L13744`, `L13756`, `L13757`), curved Syracuse phase decay
closing `L1166` plus exact Dirichlet Component Balance (`L13759`), and
elementary full-horizon ballot counting `W_m asymp 2^(alpha m) m^(-3/2)` with
quantitative all-moduli physical transport lifting `L13707`/`L13741`/
`L13756`–`L13759` to arbitrary moduli (`L13769`, `L13770`).
[[research/kills_and_linear_floor/routes_tried|The page of routes gives one paragraph to each, with the reasons that recur]].

## 4. What is open and is not the linear floor

- A growth exponent for one orbit: an upper ceiling
  `C(n) (T + 1)^A` with `A < 10000/9219` (`> 13/12`, matching
  [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632 (tier 0)]]'s
  unconditional dual-spectral occupation exponent `eta = 781/10000`,
  or `A < 20/19` effectively from `L980`) is equivalent to L529.
- The floor `(RF_c)` for positive rationals at and below `c_0`
  (with `B > 1.0105` required at `c_0` by `L13582 (3)` and
  subexponential / full-period `(GF+)` proved in `L13580`–`L13581`).
- The general gap floor `c log2 N`, `(G2)`, fixed-entrance `(MG_r)`
  for `r >= 2` (`(MG_1)` and `k`-dependent `(MG_k(C_k))` are proved
  in `L13599`–`L13600`), and the unrestricted cone clause at heights
  up to `1/(1 + alpha)` (overlap `r >= 3`, automatic, Sturmian,
  `k`-bonacci, and Baum–Sweet words are proved in `L13602`–`L13606`
  and `L13614`–`L13615`).
- On cycles: the coprime denominator floor `DEN(c, C)` on general primitive
  window words, and unbounded two-total floor gaps for `y >= 2^53`. On file
  beside them:
  [[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761 (tier 0)]]
  proves, from `L3`, `L328` and `L13760` alone, universal global circuit
  dominance `m > 2.77 ln K` (giving `ln K < m ln(log_2 3)` for **every**
  nontrivial cycle), `m >= 60`, `2^p - 3^k > (2N)^3610`, `k >= 79,335`,
  `p >= 125,743` and `x > 1,450,000,000`, so that a proved `DEN(c, C)` with
  `C/c <= 3,611` would suffice unconditionally;
  [[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|L13762 (tier 0)]]
  proves `m >= 138` conditional only on Barina `F_71` and Rhin `L328`;
  [[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|L13750 (tier 0)]]
  proves the sub-exponential crossing threshold `ln m >= 23` (via
  Evertse–Ferretti Theorem 8.1); and
  [[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_index|L13765 (tier 0)]]
  proves unit-valuation `DEN > 756.1656` and, in `L13765(a1)`, the sharp
  two-total threshold `y >= 2^53` (down from `L13751`'s `2^319`). `(V2)`
  rational cycles for `m <= 4` and asymptotic sharpness are settled by
  `L13578`–`L13579`, while `L13764` separates pure upper-relaxation profiles
  from `L13578`'s lower product cut.
- The entry inequality of a plateau of the log-depth family on wildly
  oscillating non-tube words (`L13619`–`L13621` already prove
  `Omega(d^3)` bits on all but `exp(-Omega(d))` words and exclude
  partial tubes up to `24.96%`–`34.62%` corruption).
- A coupled sub-`1/2` bound on width-8 band residence without `H1`
  (`count_of_centers` Statement 6) or on sublinear-run `H1` stretches
  at `a_0 = 2/5` (closing the `0.0325` gap from `L13634`'s
  `a_tilt* = 0.432500...` and `L13633`'s `0.4328`).
- A summable boundary for the starts that never reach 1: with one
  outside premise it is equivalent to the conjecture, and neither it
  nor a stronger condition that would give it is proved.
- Conditional on the provisional statements-only Alpöge archive
  ([[../library/alpoge_2026_diophantine_statements/_index|L13636–L13676]],
  proofs unreleased), thirty tier-0 cards (`L13677`–`L13706`) catalogue
  all 41 statements (39 verified across Tiers 1–3 and 2 Tier-4
  unverified specializations, `L13640` and `L13647`, recorded in
  `L13706`), yielding conditional
  effective constants for `L13632`/`L13633`/`L13499`/`L1151`/`L13524(d)`
  (`L13678`–`L13680`, `L13696`, `L13702`), sub-exponential `H1` growth
  `< 7.68` (`L13690`), an all-orbit gap floor `> 7/20` of
  `(log_2 t)(log_2 log_2 t)/log_2 log_2 log_2 t` (`L13701`), effective
  bounded-gap `(RF_(c_0))` and a non-`(V2)` all-rational gap floor
  (`L13697`), effective arbitrary-circuit cycle radical floors and
  small-radical `3x + d` finiteness (`L13703`–`L13704`), and rank-2
  hit-lattice densities (`L13705`), alongside unconditional
  `omega(C) >= 3` and `omega(C) = 3` finiteness (`L13703`). The
  displayed applications `L13677`–`L13705` leave every open target
  (`L526`–`L529`, `(LF_c)`, `L1152`, `DEN(c, C)`, Theorem A) unresolved
  (`L13706`).
- **Unconditional cross-pillar advances (`L13707`–`L13736`, zero Alpöge
  premises, strictly separated from `L13636`–`L13706`).** Thirty tier-0
  unconditional claims advance all five fronts without provisional
  imports:
  - *Density, occupation, guarded counts, and barriers:*
    [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]],
    [[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708]],
    [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709]],
    [[theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/_index|L13710]],
    and
    [[theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/_index|L13711]]
    establish uniform four-density equivalence (with survivor-filtered
    tilted-head mass) and elementary natural density `B^(-0.056032)`, both
    relative to the entropy-route sections `s02`/`s04`/`s08`/`s14.1`–`14.3`,
    all-shell escape `< 9/2`, `L13632`-backed log-free natural density
    `B^(-781/10000)` via Vandehey-free `L13707(a)` (relative to the same
    sections), unconditional freely-placed return-chord
    bound `< 0.908253` (pullback `< 0.955`) and conditional/parametric
    multilevel-arch transfers, barrier-predecessor duality to `L529`,
    zero-import post-horizon parity-bias cancellation, and exact
    resolution of corner `(2, kappa)`.
  - *Cycles (`L526`):*
    [[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712]],
    [[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713]],
    [[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714]],
    [[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index|L13715]],
    and
    [[theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/_index|L13716]]
    cut unrestricted binary cycles below `H^(1.895248)`, prove raw CRT
    `< 3^(k/2)`, all-alphabet subcubic spread through `R = 78.9` and
    subquadratic through `R = 8.87`, large-period spread `S > 2.8464`,
    all-period `S > 2.68179`, full-window `S > 3.83525` and
    ceiling-breaking `S > 3.836307` through `2^16777216`, binary
    eightfold `X > 8 z` on `2 <= K <= 2^83` and sixfold `S > 6.38722`
    on `2^7873878 <= K <= 2^16777216` (`> 6.38727` from `2^14746735`),
    pointwise multi-cut and
    moving-modulus denominator floors, six-copy `{110, 10}` cycles below
    `H^(0.899166)`, superlogarithmic Route 33, and 332-bit valley CRT.
  - *Global floors, covering, `L13506`, Shmerkin, `L9960`, and
    substitutions:*
    [[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|L13717]],
    [[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|L13718]],
    [[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719]],
    [[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_index|L13720]],
    [[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_index|L13721]],
    [[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722]],
    [[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_index|L13723]],
    and
    [[theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/_index|L13724]]
    prove Følner-box Minkowski-optimal rational prefix floors, zero-import
    slopes `> 0.21921 N` and degree-16 `> 0.30005 N`, covering record
    `c > 0.04824224714425`, `L13506` `A < 3.155816` and exact `M_11`,
    exact `b = 1/2` renewal, `theta_*(mu_(2/3)) = 0.628560...`, biased
    Bernoulli `theta_*(1/4)` in `(1.668270..., 1.683993...)`, cubic-log
    squares, unrestricted `(ln N ln ln N)^(1/eta)` runs, zero-import
    `L9960` `0.31984` and tapered `0.277809`, joint-limit
    `d, e -> infinity` linear-complexity, fixed-macro
    `8 h_(i+1) = 9 h_i + s_i` morphic, and `J = 100` block-Toeplitz
    exclusions, and universal two-state substitution
    slopes `>= 1/(2 log_2 3)`.
  - *Tower horn (`L527`), `log_depth_case`, ODE/hypertranscendence, and
    de Bruijn:*
    [[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725]],
    [[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|L13726]],
    [[theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/_index|L13727]],
    [[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_index|L13728]],
    [[theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/_index|L13729]],
    [[theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/_index|L13730]],
    and
    [[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|L13731]]
    prove wild-prime `W`-hop return finiteness, differential
    transcendence, dilate independence on not eventually periodic orbits
    with `R < 1` and all-orbit explicit first-order ODE exclusion,
    two-sided `H1` occupation `O_orbit(X^(147/250))`, unbounded
    `k`-regular exclusion at slope `10/7`, `42.03%` prefix-truncated
    `log_depth_case` exclusion (`46.96%` stabilizing, breaching the `50%`
    barrier), Blaschke–Hankel rigidity, sharp `1/120` 10-cut threshold,
    `M/2`-entropy de Bruijn families and Ford order-29 certificates,
    depth-15 unrestricted `1350` and continuation-qualified 43-bit
    uniqueness, and sublinear-`K(B)` sawtooth start counts removing
    `L13613`'s fixed-`K` height obstruction for this structured start
    count.
  - *Krasikov–Lagarias, fast clocks, `pair_kernel`, `M(17/16)`, and
    `L13587`:*
    [[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_index|L13732]],
    [[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_index|L13733]],
    [[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|L13734]],
    [[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_index|L13735]],
    and
    [[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/_index|L13736]]
    prove superpolynomial KL deficit `1 - gamma_k << k^(-1) exp(-b (ln k)^2)`,
    zero-import KL ladder through level 22 (`gamma_21 in (0.92032, 0.92033)`,
    `gamma_22 > 0.92465`), five uniform fast-clock floors, exact
    `A(R) = o(R^(7/4)) <=> L529` equivalence (with literal `L5975`'s
    `o(R^(45/32))` implying `L529`, strictly stronger by `11/32`),
    full-range shift-RMS cancellation through `K_* - 1` and sharp
    postcritical high-component survival on `c = +-1`, all-interval
    `M(17/16, 3.6419, < 1/256)`, and the exact realizable `L13587`
    threshold `0.113025579` versus `0.113025578293813`.
- **Unconditional cross-pillar expansion suite (`L13737`–`L13759`, zero Alpöge
  premises).** Five structural obstruction cards (`L13737`–`L13741`, with
  [[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|L13739 (tier 1)]])
  and eighteen tier-0 advances across all four open kills:
  - *`L526` cycles:*
    [[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_index|L13745 (tier 0)]]
    (`x > 24,117,248`, `k >= 14,271`, `p >= 22,619`, linear `DEN`
    `109.00` / `535.20`),
    [[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749 (tier 0)]]
    (effective `m > (21/10) ln K`, `< 26.4%` bounded-descent,
    `F_1 > (2n)^802`, nonbase stratum maxima through `(260, 164)`,
    `g < 1250` at `(22619, 14271)`, linear `DEN > 850` via `L13745`,
    `L13628(1a)` and `L328`, cost-optimal hole `H_*`),
    [[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|L13750 (tier 0)]]
    (`ln m >= 23` / `m >= 9,547,073,247`, `F_(12/5)(2) <= 1.96 * 10^13`,
    sharp double-spike valley rigidity `alpha + beta > 1`), and
    [[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|L13751 (tier 0)]]
    (non-circular `J_y(D)`, `O_D(y^1.9273)`, density-1 `c < 1.0784`,
    bounded-head `O(M^0.081704...)` for `y <= M^(5/3)`, two-total
    `y >= 2^319` equivalence, and
    first floor violations `(61, 34, 63)` and `(5, 582, 3743559068799)`).
  - *`L527` (`G1` tower):*
    [[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|L13743 (tier 0)]]
    (weighted Matveev headroom `> 2^(-48) Z`, source-only `> 2^(-48) d` on
    ordinary hops `d' >= d/2`, sharp `c < log_2 3` fixed-`W` returns,
    `W1`–`W4`),
    [[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_index|L13747 (tier 0)]]
    (uniform complementary-pair height floor for every `b in {0, 1}^N` via
    Väänänen–Wallisser Satz),
    [[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|L13748 (tier 0)]]
    (dim-`0.576850...` symbolic drift, `1,880`/`5,522`-bit cone certificates,
    adversarial slow-escape plateaus, irregular geometric `H1`),
    [[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_index|L13754 (tier 0)]]
    (zero-import pair periods `1..8`, `5^k`-flips, affine-block iff balance,
    period-`<= 17` perturbed ramp), and
    [[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|L13755 (tier 0)]]
    (full-dim `3/5` exponential-growth irregular `H1`, Padé `v_3(X/G) = J` /
    diagonal-dominance / multi-row obstructions, slow-growth long-gap `H1`).
  - *`L528` (`PF-H2-minus` / bounded depth):*
    [[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_index|L13742 (tier 0)]]
    (`T_*` gain `3.809018...`, periods `2, 3, 4`, `2^j`/`2^(2^j)`,
    a.e./computable Sturmian),
    [[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_index|L13746 (tier 0)]]
    (Finite Signed Recurrence, Dubickas `[N, O(N(log N)^0.223)]`,
    maximal-complexity `2^ell` two-word exclusion evading `L9971`),
    [[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_index|L13752 (tier 0)]]
    (period `5` `kappa_5 > 1/5` via `C_(n, r)`, arbitrary-jitter `c_B d^(3/2)`,
    global aperiodic pd family, HNF positive-cone threshold), and
    [[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753 (tier 0)]]
    (near-linear `[N, N exp(O(log* log N))]` Dubickas window, `89.27%...`
    free-digit suffix Hankel, depth-2 `10.72%...` periodic-stretch ceiling,
    finite-prime CRT counterexamples).
  - *`L529`, full Collatz, and Syracuse phases:*
    [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (tier 0)]]
    (one-edge `s_2 = o(2^k)` full-Collatz reduction, simultaneous pair fusion,
    `s14` branch-`13` obstruction),
    [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (tier 0)]]
    (zero-import Uniform Absolute Continuity of untimed physical entrance laws
    on `3x + 1, 3x - 1, 3x + 5`, pointwise ceilings, ternary/quinary
    separation, cofinal band equivalence),
    [[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|L13757 (tier 0)]]
    (corpus-only universal odd-residue-class full-Collatz reduction, exact
    rational LP `X^0.863` at `3^13` and 2-step `X^0.845` at `3^11`, quinary
    Haar ceiling `beta`),
    [[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_index|L13758 (tier 0)]]
    (`P_sink = o(X^1.68)` implies `L529` without Lau, zero-import
    small-boundary localization & shallow loads `< 5.897423... k`, internal
    Cheeger `Theta(1/X)` via `13 -> 5`), and
    [[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|L13759 (tier 0)]]
    (elementary exponential decay of quadratic and multiplicative Syracuse
    phases closing `L1166`, positive-kernel ceilings `kappa_2..4`, exact
    Dirichlet transfer / full-rank barrier, unconditional Component Balance
    `(9)`–`(11)`).
- **Elementary transport, universal cycle dominance, hypergeometric Padé,
  all-moduli `L529` lifting, and bounded-depth plateau suite
  (`L13760`–`L13771`, zero Alpöge premises).** Twelve tier-0 cards advance all
  four open kills:
  - *`L526` cycles:*
    [[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760 (tier 0)]]
    (elementary four-trough `57/40` arbitrary-orbit transport, exact
    certified-graph spectral rate `1.424623323407...` + scoped
    `62 -> 138 -> 62` cut `< 1.39958`),
    [[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761 (tier 0)]]
    (unconditional `x > 1.45 * 10^9`, `k >= 79,335`, `p >= 125,743`,
    `DEN > 3,611`, `2^p - 3^k > (2N)^3610`, 40 rise rows, `m >= 60`, universal
    `m > 2.77 ln K` giving `ln K < m ln(log_2 3)` for all cycles),
    [[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|L13762 (tier 0)]]
    (certified `m >= 138` under Barina `F_71` + Rhin `L328` alone),
    [[theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/_index|L13763 (tier 0)]]
    (arbitrary-cofactor two-run competition: `e = 2` lossless, `e >= 3` gaps up
    to `12`, density-1 `M_1(N) >= N + d`),
    [[theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/_index|L13764 (tier 0)]]
    (upper-relaxation barrier and 278-phase unrestricted frozen-height
    optimality kill-gate), and
    [[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_index|L13765 (tier 0)]]
    (`L13751` sharp `y >= 2^53` & ballot clearance, `L13739` growing signed
    support `floor(sqrt(n / (256 ell)))` under `L13760`, `L13740` unit-valuation
    `DEN > 756.1656` & `(27, 17)` Padé controls).
  - *`L527` (`G1` tower):*
    [[theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/_index|L13766 (tier 0)]]
    (zero-import `A <= 1/50` divergence kill, `A <= 1/4` + monotone depth kill,
    `L13755(a3)` `> 23%` floor, Evertse-free `L13748(a)` `B < 1.6622868846...`),
    [[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767 (tier 0)]]
    (hypergeometric Padé at `z = -8, 9` + defect-2 Kummer divisor `D_N`,
    `1.55478` prime-free / `1.4409` Chebyshev A arbitrary-orbit growth,
    simultaneous `W1`–`W4` headroom `0.065 d`–`0.668 d`, `0.891 < 1`
    vanishing-cofactor limit at `v_i = 1`), and
    [[theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768 (tier 0)]]
    (two-hop differencing bridging `[0.46, 0.60]` through `L13743(a1)`: `0.56`
    divisibility / `0.58` prime-free Padé / `0.60` BKLNW Cor 2.1 + Sch 76 Thm 6*).
  - *`L528` (`PF-H2-minus` / bounded depth):*
    [[theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/_index|L13771 (tier 0)]]
    (`log_2 H >> d^2/(w + 1)` plateau beating `d^(3/2)` for `w = o(sqrt(d))`,
    exhaustive `1,344` period-6/7/8 `2^777` cone certificates, lifted deg-1 Farkas
    `K_v <= -0.55594969...`, sharp `[1/4, 1)` trough correction & depth-7 floor).
  - *`L529`, full Collatz, and all-moduli transfer:*
    [[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769 (tier 0)]]
    (elementary full-horizon ballot `W_m asymp 2^(alpha m) m^(-3/2)` +
    quantitative all-moduli physical transport `O_(a,b)(ord_m(2) log(2 m))`)
    and
    [[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|L13770 (tier 0)]]
    (all-moduli `L13757`/`L13707`/`L13756` ballot-saved UAC, `L13758`
    `P_A >> X^1.726` / `c < 3.0315417658...` & clocked `(log X)^(-3/2)`,
    `L13759` odd-moduli transfer/balance/mixed `3^n` decay, and `L13741` AP
    moments & CRT escapes).

[[research/kills_and_linear_floor/open_statements|The page of open statements has each with what is on file on each side]].

## 5. Where one could begin

[[research/kills_and_linear_floor/next_steps|The last page]] opens with the
six highest-leverage live open doors across all four kills (`L526`–`L529` and
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315 (tier 2)]]),
lists the open kills in a proposed order (`L527` first, `L526` second,
`L528` / global `L529` reductions and `(LF_c)` third) and says where
[[research/kills_and_linear_floor/common_wall|the page on the common wall]]
found that the order does not stand, proposes six concrete post-barrier routes
with verifiable milestones and fast falsification checks, tabulates proved
structural ceilings and the dead-end kill-gates not to re-tune, and
records seventeen rules for an argument. Negative scans of two outside
formalized Lean libraries on Roth lemmas, toric zero estimates, and S-unit
counts, together with the complete 41-statement provisional Alpöge archive
audit (`L13636`–`L13676` into `L13677`–`L13706`, leaving the pillar priority
order unchanged), are summarized there and in
[[research/kills_and_linear_floor/number_of_terms_in_formalized_statements|the 29-row table of formalized statements]].
