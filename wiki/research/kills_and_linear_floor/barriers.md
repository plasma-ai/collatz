---
name: research/kills_and_linear_floor/barriers
title: What a proof of the linear floor or of a floor for gaps must use
desc: |
  Properties a proof of the linear floor, gap floors, or kills must use,
  plus proved ceilings and dead-end kill-gates: negative and Z[1/p] controls,
  (V2) sharpness (L13578), norm/grid/Pade/w_tm/adaptive ceilings
  (L13590-L13634), Alpoge obstructions (L13689, L13706), unconditional walls
  (L13711-L13741; L13739 tier 1), L13744-L13759 and L13763-L13771 barriers
  (Cheeger, CRT, upper-relaxation, Pade, Farkas, Syracuse, Dirichlet), and
  kill-gates. Derives nothing.
tags: []
sources: []
created: 2026-12-04T03:05:49Z
updated: 2026-12-10T20:15:39Z
---

# What a proof of the linear floor or of a floor for gaps must use

[[research/kills_and_linear_floor/_index|..]]

***

**This page lists what an argument for the linear floor, or for a
floor on the gaps of a window, has to use, by naming the objects on
which an argument that does not use it would prove a false statement.
It derives nothing and proves nothing about an orbit.** Notation is
that of
[[research/kills_and_linear_floor/targets|the page of targets]]:
`y = x + 1`, `alpha = log2 3`, `c_0 = 1 - 1/alpha`, (LF_c) the linear
floor with the constant c, words with 1 for odd and 0 for even.

**How to read a barrier.**
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls says what a control is]]:
a set X of starts with a size that agrees with the bit length on the
positive integers, up to a constant, on which the floor read with that
size fails. No argument that uses only properties that every member of
X has proves the floor. A barrier closes a class of arguments and says
nothing about the truth of the target.

**Standing.** A statement with a claim id is proved in the corpus at
the tier named. Every other statement below is a report on a research
page of the corpus, which is linked and holds the object and the
argument; the standing given here is that page's own. On the two
pages used most, each section says whether a second reader confirmed
it, and where a section says that an object was recomputed, that
page's author rebuilt it with exact integers by a program that is not
in the repository. Neither is a review, and no report has a tier.

## Summary

| A proof of | must use | or it also covers | Standing |
| --- | --- | --- | --- |
| (LF_c), any `c > 0` | that `y` is not 0 | the start `-1`, which has no even step | reported, page of rational controls |
| (LF_c), any `c > 0`, by height | the sign | `y = -2^(d-1)/(3^(d-1) - 2^d)`, of fixed height and even density `1/d` | reported, same page |
| (LF_c), `c > 1/3` | the sign, and that one is added at every halving | the cycle `-5, -7, -10`; the walk `4, 6, 9` | a remark on the card of L13553 |
| a floor beyond a logarithm | for each prime `p >= 5`, a property of the integers that fails in `Z[1/p]` | a start in `Z[1/p]` with the real size and the valuations of an integer | reported, same page |
| (LF_c), `c > c_0` | that the start is an integer | `(3^K - 2^K)/(2^N - 3^K)` | proved, L13553 (b), tier 0 |
| (LF_c), `c > 24/65` | something that fails for the map with `3x + 29` | the cycle through `3811/29` | reported, same page |
| (LF_c), any `c > 0` | the exact exponent of almost every correction `3^j` | walks with displaced or smaller corrections; sums of terms with no order | proved, L13566, L13563, L1457, tier 0 |
| a floor for gaps at ten times the bit length | more than the height | eleven periods of `1^41 0^24` | reported, same page |
| the same | more than the real size, the class modulo `2^N` and `Y >= 2^(v_2(Y))` | a rational with five gaps | reported, same page |
| a count over starts | that the interval is the first one | the mirror interval and the start `-1` | proved, L13538 (c), L13536 (e), tier 0 |
| step B on every word of 1s and 2s that the exclusions for L526 leave | that those exclusions leave no such word | an integral word of 1s and 2s other than `(2, ..., 2)`, which has no nonnegative dual vector of height strictly between 0 and 1 | proved, L13570 (d), (e), tier 0 |
| a tighter Simons–de Weger ceiling on cycles | more than `(V2)` (`Y >= 2^(v_2(Y))`) | primitive `(V2)` positive rational cycles attaining `K/(S_m log_2(x_min + 1)) >= 1 - 100/m -> 1` (`m >= 650`) | proved, L13578, L13579, tier 0 |
| `DEN(c, C)` via signed dual-lattice `l_1 <= 1` or generic `lambda_K(L_M)` | inhomogeneous word structure beyond homogeneous lattice covolume | `K = 10` witness (`Delta = 6487`, `min ||h_sig||_1 = 6867/6487 > 1`) and hyperplane kernel `H_X` | proved, L13577, tier 0 |
| occupation exponent `eta > 0.095318...` (or Base-2 `> 0.0771`) | coupled multi-group cancellation (or Base-3 beyond `0.0771`) | universal separated Fourier–Hölder barrier `beta >= h/(2 - h)` and infinite-`b` Base-2 ceiling `9229/10000` | proved, L13607, L13608, tier 0 |
| `H1` or width-8 residence exponent `< 1/2` at `a_0 = 2/5` | coupled past–future or multi-block cancellation | width-8 separate-moment `L^p` barrier `0.537610...`, `G = 2m` floor `0.555421...`, tilted Base-2 floor `0.556732...` (`a_tilt* = 0.432500...`) | proved, L13590, L13610, L13634, tier 0 |
| an even-step or gap floor past `Theta((log_2 t)^2)` | non-simultaneous or `d >= 2` ultrametric methods | all-good-octaves vanishing, simultaneous Dirichlet grid volume, gridless `d = 1` Padé `(3X - 2)` kernel flooding and `q_0 = 2` twins | proved, L13616, tier 0 |
| `w_tm` exclusion, `B >= 2` tame trapping, or `L528` from occupation bounds | global carry structure beyond finite-rank Mahler, `B = 1` trapping, or occupation decay | infinite-rank `{T_1, T_2}`-orbit of `w_tm`, `B = 2` word `w*`, and adaptive word `w^(beta)` for every `beta in (0, 1)` | proved, L13598, L13597, L13626, tier 0 |
| `L13495` section 8 small-`B_0` shortcut, or crossing `L13523`/`L13524` horizons | `B_0 > 1433`, and more than Terras typical-descent drift | disjoint-CRT counterexamples (`B_0 > 1433`) and `3x - 1` `> 67%` cycle hitting at `d = 3/ln(4/3)` / pole `L = kappa A / 2` | proved (L13589, tier 0); reported (terras_horizon_phase_transition) |
| `L13533(a)` `(0.2)` boundary witnesses and local 1-hop `H1` stretch realizations | non-separated cancellation beyond `(0.2)` or a mechanism outside `L13493`/`(P4)` | exact modular annihilators (`3^(e_1) e_1` under `M <= 2^(q - s_1 + 1)`, `2^(q - s_d) e_d`, `2^(s_(j+1) - s_j) e_j - 3^(e_(j+1) - e_j) e_(j+1)`) and local 1-hop `H1` stretch `1^(d_s)(0 1^L)^M 0 1^(d_(s+1)) 0` on `[e_s, c_(s+1))` (no global optimality/sharpness claimed) | proved, L13706, tier 0 (unconditional) |
| `L13565(c)` `(LF)`, `L13607`, or width-8 / `H1` residence via `L13654` sum-product | modular bilinear cancellation in `Z/3^K Z` or `Z/K Z` | `\|W * {2^a 3^b}\| >= (1/2) \|W\| \|C\|` on width-8 `[L, 8L)`, near-maximal finite Sturmian/sawtooth multiplication tables (`2056/2211`, `6528/6903`, `39305/40755`, `378/378 = 1`), and `tower 9` cap | proved, L13689, tier 0 |
| `L526`–`L529`, `(LF_c)`, `L1152`, or `DEN(c, C)` via displayed applications `L13677`–`L13705` of `L13636`–`L13676` | dimension-free signed carry-integrality or non-commuting `{2, 3}`-adic rigidity | growing dimension `(16r)^(3r)` (`L13653` block-split `r_opt(m)` loses to `L13627`, 1-shot `r = m` excludes only `m << (ln ln K)/ln ln ln K`, and `L13653` misses `L1152` `O(R)`), prime-conductor/twist blindness, `3x - 1` mod-`p` affine identity (nontrivial positive cycles), `THIN-ARTIN`/orthogonality, astronomical archive output constants and input thresholds (e.g. `SmoothPlane` output constant `60^(4 * 10^15)`, `EffectiveRoth` input threshold `2^(2^(71.92...))`) | proved, L13706, L13702, L13698, L13687, tier 0 |
| connectedness of `C_1(X)` via Cheeger conductance, or `L529` via TV/Mellin spectral gap | global arithmetic beyond graph expansion or linear operator spectrum | fixed bridge `13 -> 5` forcing `h(C_1(X)) = O(X^(-0.84))`, and `Theta(1/X)` relative to `L13709(c1)`'s `entropy_route` sections, plus `(11/2592) X` isolated vertices; Fredholm essential spectrum = entire closed unit disk on TV and identical Mellin essential norms across `3x + 1, 3x - 1, 3x + 5` | proved, L13758 (c2), tier 0; recorded obstruction (TV/Mellin) |
| finite-prime CRT panels, fixed-degree Thue–Morse Padé, or `G_Q` functional equations | global integrality beyond finite prime sets and low-ratio Padé | depth-`64` rational cycles (`m_i in (10, 256)`) avoiding any finite prime panel `m_*` (`q > 2^98` on `L13737`); forced `v_3(X/G) = J` defeating fixed-`m` and `m/R < 0.11737...` Padé and `K_l(w + 1) = o(i)` multi-rows; no scalar Mahler (`A_0 != 0`) or `Q`-difference equation for `G_Q` | proved, L13753 (a4), L13755 (b2), (b4), L13754 (a4), tier 0 |
| `L526` via `q > 1` / Bézout / nonbase / repeated-`h = +-1` / real-height crossing detectors | true `q = 1` integrality breaking on `3x - 1`, `3x + 5`, and `(V2)` rational cycles | nonbase stratum maxima (`44,835,377,399` on saturated `(V2)` at `(260, 164)`; `L13749(c)`) and `739` cycles in `(108, 68)`; `190.8B` degree-5/6 pairs; Inequality A packing/shifted-collision/shell-gate; blind Kummer LLL (`23,601`-bit norm vs `19,445`-bit conductor); `415`-step `(V2)` `h = +-1` cycle; `(H68)` crossing witness at `(114208327604, 72057431991)` | proved, L13749 (c), tier 0; recorded obstructions (kill-gates) |
| `L527`/`L528` via `L568` Korobov, moving-source `gcd`, 1-window `H1` entropy cap, or rank-only rates | all-rung lift selection, multi-window coupling, and non-rank progress scales | `36,788` ambiguous `L568` fibers + half-period sign swap; `gcd = 1` or `2^(d+1) - 1` arbitrarily long; `0.576850...` local `H1` integer counterfamily; `S_(e_k + 1) < f(k)` i.o. (`L13748(c)`); `s14` branch-`13` omission (`L13744(b3)`) | proved, L13748 (c), L13744 (b3), tier 0; recorded obstructions (kill-gates) |
| `L528`/`L529`/`L1150` via period-`6` determinants, 6-place `H^(-2)` Subspace, quinary LP, curved Syracuse decay, or finite Dirichlet duals | irregular/higher-period structure, linear-phase cancellation, and infinite-tower positivity | `K_v(6, 1, 0) < 0` & mod-`11` half-rung (`L13752`); `89/1377` symbolic radius & `H^(-2)` wall (`L13753`); quinary Haar `beta = 0.650918...` & retarded `< 3/4, < 1/2` (`L13757`); Gauss counterexample, `kappa_2..4`, `p = 139` 17-cycle, full-rank `Q - P_N(s)` (`L13759`) | proved, L13752, L13753, L13757, L13759, tier 0 |
| `L526` via upper-only profile relaxations, `e = 1` double-block reductions, growing-support dual vectors, or cell-level Padé divisors | lower product cut `Lambda >= 1/(3 x_min + 1)`, `e >= 3` cofactors, and word-dependent integrality | 278-phase countermodel `Lambda < 2^(-100)` optimal over unrestricted frozen height sum & flat `143/2` family (`L13764`); primitive `e >= 3` gaps up to `12` (`L13763`); support `sqrt(n/(256 ell))` (`3,426`) under `L13760` and `(27, 17)` Padé negative controls (`L13765`) | proved, L13763, L13764, L13765, tier 0 |
| single-hop `[0.46, 0.60]` Padé clearance, AP Cheeger/mod-`5`/auxiliary-Gauss `L529` shortcuts, or lifted deg-`1` Farkas / stage-Padé / scalar-envelope `L528` attacks | two-hop differencing, native growing `3^n` conductors, and non-single-phase or superlinear `L528` detectors | single-hop Place-3 Padé cap `0.4591` (a remark on `L13767`, bridged two-hop in `L13768`) & zero-height counterfamilies (`L13767`); AP Cheeger `13 -> 5`, mod-`5` `3x + 5` invariant, trace `13/15`, Gauss `1/sqrt(5)`, AP CRT escapes (`L13770`); lifted deg-1 Farkas `K_v <= -0.55594969...`, quadratic vs linear stage Padé, linear growth countermodel `H_i = H_0 + i`, sharp depth-`7` floor `(3/2)^6 < 16` (`L13771`) | proved, L13767, L13770, L13771, tier 0 |

## One word at one cut has one invariant

**Reported.**
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms has the statement and its argument, under "One window has one invariant"]].
Fix a word w of N letters; the integers y that follow it are one class
modulo `2^N`, with least positive member `r(w)`. Take the polynomial
congruences modulo powers of 2 that hold at every follower: an
integer fails one of them if and only if it lies outside that class.
And for a set I of consecutive integers, a pair of integers `(a, b)`
with `a + b y = 0 (mod 2^N)` at every follower and
`0 < |a + b y| < 2^N` on I exists if and only if I holds no follower;
then a pair with `b = 1` does it. *Standing:* a report; a second
reader confirmed both parts by a proof of its own.

**What that page says it means.** Congruences on one word, of any
degree and in any number, carry one number, the class of `r(w)`, and
there is no second small quantity on the same word among them. "Every
word with few even letters has a row that does not vanish at a small
follower" is (LF), in both directions. The statement puts no bound on
a and b: a row with small coefficients, or one that comes from
polynomials of bounded degree and height, asks for more, and that page
says nothing for or against the existence of such a row.

**On file in other words.**
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|Clause (f) of L13535 (tier 0): the 2-adic valuation of `y + sum of 3^(j-1) (2/3)^(p_j)` is the first time at which the orbit of `y - 1` leaves the word that is even exactly at the `p_j`]].
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|Clause (d) of L13560 (tier 0): if an integer n follows a word of L letters and a pair `(p, s)` of the word has `p != n s`, then `(|n| + 1) max(|p|, |s|) >= 2^L`]].
[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014 (tier 0): for a 2-adic integer, forms `A nu + B` in `2^M Z_2` of small height that are nonzero at every positive integer exist at unbounded M exactly when `nu` is not a positive integer]].

**Two reports of the same kind at a cut and at a junction.**
[[research/g2_divergence/growth_ceiling_l984/sparse_tilt_cut_forms_and_smaller_starts|A page reports the linear forms that the runs of a window give at its middle]]:
with Y the value of y after h of the 2h steps and `Q = 2^h 3^(O_h)`,
the integer combinations of the rows of all the runs and of `(0, Q)`
are exactly the forms `d Y + f` that vanish modulo Q. So the runs
give every form of one residue and no other. A second reader judged
that it stands.
[[research/g2_divergence/growth_ceiling_l984/junction_tests_and_meeting_histories|A page reports a limit of polynomial tests at the junction of two long gaps]].
A test there is a polynomial that is divisible as the class of the
junction asks and small on the starts below the entrance. On a family
of words with two long first gaps, `o(log N)` gaps and even density
tending to `c_0`, every test of low degree vanishes at one rational
`p/b` with `b > 1`, so two tests have a common zero. One test of
degree 1 exists, and it shows that no start below the entrance
follows those words. A second reader judged that the statements stand
as written. The same page reports rows at a cut inside a long gap. On
a second family of words, with k long gaps and many short ones, a
start a below the entrance follows all but the last letter, and
every small row at a cut inside a long gap is 0 at a; so no such row
shows that no start below the entrance follows the word, which is
true. A row divided by the common factor of its coefficients escapes.
A second reader judged that this stands for that family, those cuts
and rows divided by powers of 3 only. The page says that the question
is not decided for a word that a start below the entrance follows.

## The sign

[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls has these under "The sign"]].
*Standing:* a report; a second reader confirmed the statement by a
proof of its own, and the rational points were recomputed for that
page for `d <= 40`.

- **The start `-1`.** `x = -1`, that is `y = 0`, follows the word
  `1^N` for every N. An argument that never uses `y != 0` proves no
  floor.
- **A cycle of negative integers.** `-5, -7, -10` has the word
  `1 1 0`: one even step in three, and `1/3 < c_0`. So an argument
  that holds for every nonzero integer gives (LF_c) for no `c > 1/3`.
  [[theory/g0_cycles/L3_cycle_product_identity/_index|Clause (v) of L3 (tier 0) records that the cycles of negative integers have `2^n < 3^k`, and that the consequences of positivity do not transfer]].
- **The sign of the correction.**
  [[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|The card of L13553 has this as a remark beside its claim]]:
  if an odd y may go to `(y + 1)/2` or to `(y - 1)/2`, among positive
  integers, then `4 -> 6 -> 9 -> 4` is a cycle with one halving in
  three steps. So an argument for a constant above `1/3` has to use
  that one is added at every halving. The cycle is checked in that
  claim's evidence.
- **Height without sign.** For `d >= 3` the rational
  `y = -2^(d-1)/(3^(d-1) - 2^d)` is negative and follows
  `(1^(d-1) 0)^m` for every m; its even density is `1/d` and its
  height does not change with m. So the floor read by height fails for
  every `c > 0` on the nonzero rationals with odd denominator: an
  argument that uses the height and not the sign proves nothing.
- **A negative follower is a certificate, not a model.** If a negative
  rational `-P/s` follows a word of N letters, every positive integer
  y that follows it has `y >= (2^N - P)/s`.

**What is proved that does not use the sign.**
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|Clause (b) of L13555 (tier 0): the squared-logarithm floor holds, with the constant `1/400`, for every positive walk that may subtract one at an odd state]].
So the best floor on file does not use the sign of the correction.
[[research/g2_divergence/growth_ceiling_l984/finite_game_and_transform|The page on the game of L13506 notes that the game does not see the sign either: the maps `x -> (9x - 15)/8` and `x -> (9x - 21)/8`, which fix 15 and 21, are paid moves of the game]].

## Integrality at each prime from 5 on

[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls has this under "A start in Z[1/p]"]].
Fix a prime `p >= 5`. For a start `y_0` in `Z[1/p]` and a window of N
steps the page takes four properties: the orbit is that of the map
itself; every `y_i > 1`; every `y_i` is in `Z[1/p]`, so that it has a
residue modulo every integer prime to p; and
`y_i >= 2^(v_2(y_i)) 3^(v_3(y_i))` for every `i <= N`. A positive
integer has all four.

- **The floor that these give.** Let a positive rational `y_0` with
  odd denominator have `y_i >= 2^(v_2(y_i))` at every time before N,
  and E even letters among its first N. Then N is at most
  `E + log2(y_0) (alpha^(E+1) - 1)/(alpha - 1)`: a logarithmic floor
  for E.
- **The control.** For every prime `p >= 5` and all integers `b >= 4`
  and `E >= 0` there is `y_0` in `Z[1/p]` with `2^b <= y_0 < 2^b + 1`
  that has the four properties through N steps, with exactly E even
  letters among the first N, for an N that is at least
  `E + (b - 4)(alpha^(E+1) - 1)/(alpha - 1)`, close to that bound.

So, in that page's words, on such starts the best floor is a
logarithm: no argument that uses only the map, positivity, the real
size of the start, residues modulo integers prime to p and the fourth
property proves the squared logarithm of
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0)]],
or (LF_c) for any `c > 0`, or more than `log_alpha(N/b) + O(1)` gaps
in a window. For each prime `p >= 5`, a proof of a floor beyond the
logarithm has to use a property of the integers that fails in
`Z[1/p]`. The page notes where the start differs from an integer: in
its instances the denominator in lowest terms is above `2^(N+1)`.
*Standing:* a report; a second reader confirmed it by a program of
its own, which rebuilt five starts, and read the two lemmas line by
line; seven starts were recomputed for that page, the largest with
`p = 5`, `b = 6`, `E = 13` and `N = 4382`.

[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|Clause (b) of L13560 (tier 0) is the logarithmic floor for positive rationals, with the height in the place of the real size]].
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/wild_primes/_index|A door of the research on L526 records the same absence for cycles: at every prime `p >= 5` the word map is a p-adic isometry, and no instrument in the corpus reads it]].

## The denominator, above the constant

A start may be a positive rational of small height, with `log2 H(x)`
in the place of the bit length.

- **One run (proved).**
  [[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (b), tier 0]]:
  for `2^N > 3^K` the point `x = (3^K - 2^K)/(2^N - 3^K)` is positive
  and periodic with the word `1^K 0^(N-K)`. So the floor by height
  fails for every `c > c_0` and every B. The card says that an
  argument that is to reach a constant above `c_0` has to use that the
  start is an integer, and has to fail on these rationals.
- **Two facts added by the page of rational controls (reported).**
  The denominator of such a point can be taken prime to any finite
  set of primes above 3. And at `c_0` itself these points are no
  control: from the first term x of such a cycle,
  `E_t(x) >= c_0 t - (1 + log2 H(x))` for every t.
- **Long periods, small heights, no repeated value (reported).** The
  same page builds cycles of positive rationals from two cells of
  `n_0` letters with one multiplier, placed along several
  progressions. Its corollary: for every `c > c_0` and every B there
  are a positive rational x with odd denominator and a t such that
  `x, T(x), ..., T^t(x)` are pairwise distinct and
  `E_t(x) < c t - B (1 + log2 H(x))`. So an argument that uses the
  height of the start and the absence of a repeated value, and not
  that the denominator is 1, proves (LF_c) for no `c > c_0`.
  *Standing:* a report; the statement is proved there for one pair of
  cells only; a second reader checked that argument and confirmed the
  cycles of the page's table by a program of its own.
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/large_gcd_controls|A page of controls for L526 has words of the same kind, with two progressions and even density `2/5`]].
- **Small denominators (reported, recomputed for that page).** The
  cycle through `3811/29` has period 65 with 41 odd terms, so even
  density `24/65 = 0.36923...`; the cycle through `187/5` has period
  27 with 17 odd terms, so even density `10/27 = 0.37037...` So an
  argument for (LF_c) with `c > 24/65` has to fail for the map with
  `3x + 29` in the place of `3x + 1`, and with `c > 10/27` for the
  map with `3x + 5`.

**At the constant and below, no control is known.** The page of
rational controls records three things there. A periodic word of even
density below `c_0` has a negative fixed point, which by the last item
of "The sign" forces the positive integer followers up;
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|clauses (a) and (d) of L13560 (tier 0) have statements of this kind, and (d) has one for positive rational followers: if the least positive rational height `h_+(w)` is below the least integer follower `n_w`, then `n_w h_+(w) > 2^L`]].
On a cycle of positive rationals the floor at `c_0` holds with a
constant that is bounded when the numerators of the cycle are at most
a fixed power of the least one, which is so on the two families above
and is not proved for every cycle. And over the positive rationals
with numerator below `2^10`, followed for 400 steps, the defect
`c_0 t - E_t` stays below `1 + log2` of the numerator; the page calls
this data on small starts and no more. Under "The sign" the same page
has a table of least numerators of positive rational followers of
sparse words, computed and in part recomputed there: the least height
is about the square root of `2^N/C`, with C the number of the words
counted. The page calls it data that proves nothing.
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|Clause (d) of L13555 (tier 0) is what is proved for every positive rational `p/s` with odd s: the squared-logarithm floor, with `log2(p + s)` in the place of the bit length]].
So the best floor on file holds on this class too. At `c_0` itself,
[[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582 (3) (tier 0)]]
certifies the positive rational witness `y_0 = 32768/5921`
(`1 + log_2 P_0 = 16`, violating `(V2)` at `t = 0`), which reaches
`E_98 = 20` and `(98 c_0 - 20)/16 > 1.0105 > 1`, so any floor
`(RF_(c_0))` requires `B > 1.0105`; meanwhile
[[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_index|L13580]],
[[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|L13581]],
and
[[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582 (1)–(2) (tier 0)]]
prove `(GF+)` for subexponential real values
`log_2(P_0/q) <= N^(1 - eps)` and all full-period `(V2)` rational
cycles under `L328`, and extend `L13557 (a)` and `L13564 (a)` to
positive rationals.

## The corrections of the walk

[[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|Clause (a) of L13563 (tier 0)]]:
the sequence `W_s = 3^(E_s) (T^s(n) + 1)` satisfies
`2 W_(s+1) = 3 W_s + a_(s+1)`, with `a = 0` at an odd step, and at the
j-th even step the correction `a = 3^j`. Each feature of that
correction is needed.

- **Its exponent (proved).**
  [[theory/g2_divergence/L13566_slowly_displaced_correction_exponents/_index|L13566 (tier 0)]]:
  for every nondecreasing unbounded g there is a permutation `pi` of
  the indices with `|pi(j) - j| <= g(j)` such that the walk from 2
  whose j-th correction has the exponent `pi(j)` has a share of
  payments tending to 0; and `pi(j) = j` outside a set of density 0.
  The page on the growth ceiling reads it so: a proof has to use the
  exact exponent of almost every correction.
- **Its size and sign (proved).**
  [[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|L13563 (b), (c), (d)]]:
  from `3^k` there is a walk with k paid edges whose j-th correction
  is an odd integer of absolute value at most `3^j`, of length above
  `log2(3) k (k + 1)/2`; one whose j-th correction is `3^c` or `-3^c`
  with `c <= j`, of length at least about `k log2 k`; and from 5 one
  correction `3^c` can be followed by any number of free edges.
- **The unit coefficient (reported).**
  [[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls, under "The list", has walks on the positive integers from `y = 2` with steps `y -> (y + u)/2` for integers `1 <= u <= 2^g` in the place of `u = 1`: g steps with a correction among `g^2`]].
  *Standing:* from a working text that no second reader has read;
  checked when that page was written, and recomputed there for g up
  to 64.
- **The order of the terms (proved).**
  [[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457 (tier 0)]]:
  for sums of positive integers `2^a 3^b` with no order, a bound for
  the 2-adic valuation of the sum that is linear in the number of
  terms cannot hold. Its statement adds that the examples are not
  asserted to satisfy the identities of an orbit.

## For floors on gaps and circuits

The **gap floor at the entrance C** asks for `c > 0` and `N_0` such
that every `n >= 1` and every `N >= max(N_0, C (1 + b(n)))` have more
than `c log2 N` gaps among the first N terms.
[[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on lower bounds for the number of gaps states it and says that the corpus has no proof of it at any entrance]].

**What each input gives at the entrance 10 (reported).**
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls has three statements, under "What each input gives for the gaps of a window"]].

- **Sizes give four.** If the first N terms of an integer `n >= 1`
  hold s gaps, then
  `N <= log2(n + 1) (1 + alpha + ... + alpha^s) + s`, so
  `N >= 10 (1 + b(n))` forces `s >= 4`.
- **The real size, the class modulo `2^N` and `Y >= 2^(v_2(Y))` give
  no more than five.** For every `b >= 10` there is a positive
  rational Y with `2^(b-1) <= Y < 2^b + 1` that has the inequality at
  each point of a window of `N >= 10 (1 + b)` letters with exactly
  five gaps. Its denominator is above `2^N`.
- **A small height alone gives no more than eleven.** The cycle of
  `1^41 0^24` has a numerator of 65 bits, and its first 715 terms are
  eleven periods with eleven gaps. This cycle fails
  `Y >= 2^(v_2(Y))` at the first term of its run. The page adds that
  cycles of `1^d 0^d` with 4 dividing d bring this down to ten.
- **Both together, at one size.** Eleven periods of a cycle of 149
  letters, from a start with a numerator of 150 bits, are 1639 terms
  with 66 gaps and the inequality at every point. The page says that
  this is no control for the gap floor, which asks for `c log2 N` with
  some `c > 0`.
- **Integers.** Over all integers of b bits, the least number of gaps
  among the first `10 (1 + b)` terms is 26, 34 and 42 at b equal to
  10, 15 and 20.

*Standing:* a report; a second reader confirmed the second statement
by a proof or a program of its own; the first was derived in two
working texts and no further reader checked either; the instances and
the counts for integers were recomputed for that page.

**What two long gaps leave free (reported).**
[[research/g2_divergence/growth_ceiling_l984/two_long_gaps|The page on windows with two long gaps states the floor (G2), the gap floor asked only of the windows that hold two gaps of at least `N^(4/5)` terms]].
For each word of at least `floor(N/10) - 1` letters, at most one
start below the entrance follows it. After two runs of prescribed
lengths `h_1` and `h_2`, each with a long gap after it, the value can
be any odd integer below `3^(h_1 + h_2)` that 3 does not divide. So,
in that page's words, the two long gaps fix nothing about the value
at their end beyond its size, its parity and its class modulo 3. And
read on positive rationals with odd denominator, some periodic orbits
have a linear floor at `c_0` and windows with `o(log N)` gaps, all of
them long. *Standing:* a report; a second reader judged that the
statements stand after two repairs.

**A floor with marked gaps (reported).**
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls tests the same objects against (MG_r), a floor for a window with few even terms outside r chosen gaps]].
Read by the height, it fails on positive rationals from ten chosen
gaps on. Read by the real size, it fails for two chosen gaps on
starts in `Z[1/p]` and on rationals with the class of an integer,
which have the properties named above. So an argument for such a
floor has to use more than the height, for ten gaps or more, and more
than those properties, for two. *Standing:* a report; a second reader
judged that the first statement stands and repaired the second. Entry
3 of the page of open statements has (MG_r) and the statements.

**The inequality `Y >= 2^(v_2(Y))` is not integrality (reported).**
At the first term x of a run of k odd terms, `x + 1 = 2^k a` with
`v_2(a) = 0`, and the same page calls a the quotient there; along an
orbit, the inequality at every point says `a >= 1` at the first term
of every run.
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|Clause (A) of L116 (tier 0) records that the run condition `2^(k_i) | z_i + 1` is the sole integrality input of the estimates of Simons and de Weger]].
The page of rational controls adds that those estimates use the
condition only as `z_i + 1 >= 2^(k_i)`; that on a cycle of positive
rationals with m runs and every quotient at least 1,
`K <= S_m log2(x_min + 1)` with `S_m = (alpha^m - 1)/(alpha - 1)`;
and that four cycles of positive rationals, with 2, 3, 4 and 6 runs,
have the inequality at every point and are not cycles of integers.
The first is `23/5, 37/5, 58/5, 29/5, 46/5`. So an argument whose only
arithmetic input is `a >= 1` excludes none of them. *Standing:* a
report; a second reader confirmed it by a proof or a program of its
own, and its program rebuilt the four cycles. A fourth part of that
section is conditional on a lower bound for
`Lambda = n ln 2 - K ln 3`: a cycle with m runs, every quotient at
least 1 and `Lambda >= K^(-mu)` has `K < S_m log2(1 + m K^mu)`, so
with such a bound these cycles are finitely many for each m. With the
bound of L328 (tier 1) it leaves `K <= 96, 310, 693, 1356` for
`m = 1, 2, 3, 4`. It excludes no cycle and is not uniform in m.
Another second reader judged that it stands, as a conditional
statement. Two proved claims establish this barrier sharply:
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578 (tier 0)]]
proves unconditionally that primitive `(V2)` positive rational cycles
exist for every `m >= 1` with `K/(S_m log_2(x_min + 1)) > 0.28`, and
under `L328` attain `K/(S_m log_2(x_min + 1)) >= 1 - 100/m -> 1` for
all `m >= 650`, proving that Simons–de Weger's constant `1` is
asymptotically exact under `(V2)` alone;
[[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_index|L13579 (tier 0)]]
certifies the complete finite classification across all periods
`n >= 1` under `L328` for `m = 1, 2, 3, 4` (`1, 5, 35, 1833`
primitive cycles, maximum `(K, n) = (41, 65)`).
[[theory/g0_cycles/L1056_small_raw_cycle_norm/_index|L1056, which is refuted, is a statement about rational periodic orbits with every such quotient at least 1]].

**What a law for consecutive circuits is worth (reported).**
[[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on lower bounds for the number of gaps has a lemma on consecutive circuits]]:
if at every circuit the next k runs fit in the bits of the cofactor,
up to s bits, then on a cycle with K odd elements and m circuits
`m >= (k + 1)(log2 K)(1/log2(alpha))(1 - o(1))`, with
`1/log2(alpha) = 1.5050...`; with `k = 0` there is no law, and this is
the elementary bound. The page proves no such law for any `k >= 1`.
*Standing:* a report; a second reader confirmed the lemma by a proof
of its own.
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|Clause (i) of L13499 (tier 1) bounds the odd terms of any fixed number r of runs by `lam h(z) + C(r, lam)`, with a constant that is not effective]];
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0)]]
and
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0) bound the growth of the bit height over M runs, and give on cycles `ln K < 1070 m/ln(2 + m)` and, for large K, `m > (ln K)(ln ln K)/(C + delta)`]].

**A second grid for the even counts (reported).**
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has four reports on a second grid in the argument of L13534]]:
pairs of complementary degrees that lie on one line, sparse words
that no two grids fit, solutions of the congruence when the second
exponents have no order, and integer constants that are large on
rational cycles of even density tending to `c_0`.
[[research/g2_divergence/growth_ceiling_l984/cone_clause|The page on the cone clause has the statement that such a grid would need]];
[[research/kills_and_linear_floor/routes_tried|the page of routes says where it stands]].

## The first interval, and dilates by units

- [[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|Clause (c) of L13538 (tier 0)]]:
  for every tilt `z > 1`, every horizon `L > 2 kappa` with
  `kappa = 1/(2 - alpha)`, and every large h, some set of `2^h`
  consecutive positive integers has mixed mass at least
  `2^((1 - eta) h) z^((L - kappa) h)`. So a bound that holds on every
  such set has a loss above what the criterion of the same claim
  allows, by `(2/5)(L - 2 kappa) log2 z`.
- [[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|Clause (e) of L13536 (tier 0)]]:
  each of its sums over `0 <= n < 2^h` is at least 1 when it is taken
  over the integers `-2^h <= n <= -1` instead. The Roadmap of that
  claim names the count that is missing at the clock `7h`: a bound for
  the number of short intervals of endpoints that the starts of
  `[0, 2^h)` with few even steps reach, which with clause (e) would
  bound the whole sum at the tilt `8/5`.
  [[research/g2_divergence/growth_ceiling_l984/counting_methods|The page on counting methods reports a count at that clock, by the two orders of the proof of L13534]]:
  at most `(2^136 (s + 1)^2)^s` starts below `2^h` have s even steps
  among their first `7h`, and their values of
  `n + floor(S_(7h)(n))` are at most as many; and for every
  `sigma > 2/7` the sum of `h^(-sigma E_(7h)(n))` over those starts
  is at most `exp(-c (ln h)^2)` for large h. A second reader judged
  that both stand. The page says that this gives no bound `C^s` with
  a fixed base and no bound for the sum at a fixed tilt such as
  `8/5`; the Roadmap of L13536 keeps its item.
- [[research/g1_tower/mixed_mass_past_bit_length/_index|The page on the mixed mass has the two limits of arguments that treat every interval alike, and why a bound must use that the interval is the first one]].
- [[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|The page on amplification and a count in the log-depth family has a proved obstruction of the same kind for dilates: by a remark in the proof of L13507 the set of followers has unit dilates with many small elements, so a bound that is unchanged under multiplication by units gives nothing]].

## One integer that a count leaves

A count bounds how many words or starts pass a test. A positive
integer with a given word is one start, and a count does not exclude
it. The pages say this where their routes stop.
[[research/g2_divergence/growth_ceiling_l984/counting_methods|The page on counting methods]]:
counting the starts with a given prefix gives densities and never
emptiness.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family]]:
[[theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502 (tier 0)]]
excludes in frequency only, and at a change of depth every attempt
ended at one candidate integer that no count excludes. The page on
amplification and a count: a count of exceptional plateau words does
not decide the family, since a positive integer with the word needs
only one exceptional plateau word at each late depth.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/rational_followers|The page on rational followers of that family reports five mechanisms that act on one integer, with where each stops]]:
the first four gain from a first failure of the integer, or from a
second object beside it, and give nothing for an integer that never
fails; the fifth is an open target. No second reader has read those
arguments.

## The number of terms

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family says it for its own target]].
It names three things that a proof there must use at once: that the
multiplier is 1, that the denominator is 1, and that one constant is
the same at every block. The tools on file that use all three are the
Subspace theorem, linear forms in logarithms and rows of bounded
degree; each is limited by the number of terms, and no tool on file
uses all three with a number of terms that grows with the depth. A
report on that page adds a fourth thing, that the exponents of 2 rise
by a or `a + 1` from one block to the next; no second reader has read
it. On
file, each at a fixed number of terms or with a rate far below
linear:
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (i)]],
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]],
[[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/_index|L13521]],
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512]],
[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493]]
and
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500]].
The argument of L13534 reads a number of positions that grows, and the
page on the growth ceiling records where it stops: its hypotheses fail
on a sparse set of positions that no grid fits. A count of solutions
does not bound a height either:
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611 (tier 1) imports the uniform bound `exp((6n)^(3n) (r + 1))` for the number of nondegenerate solutions of an equation in n terms from a group of rank r, and records that it bounds no coordinate height and no location of a solution]].
[[research/g2_divergence/growth_ceiling_l984/outside_counts|A page reports what that count gives for a window of an orbit]]:
for two fixed ends `u, v > 1` and a fixed number `rho` of gaps, at
most `exp((6d)^(3d) (d + 1))` words, with `d = 2 rho + 1`, are
followed by u with the value v at their end, over all lengths. For
one start that says nothing, since at most two lengths can occur; and
the count bounds no length and excludes no single window. *Standing:*
a report; a second reader judged the statement and repaired it, by
fixing the two ends and supplying two steps.

## Readers of fixed size

Several classes of ranks and certificates read from the digits by a
structure of fixed size are closed, each by its own proof:
[[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_index|digit readers with values in a lattice (L13542)]],
[[theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/_index|maxima of signed edge sums of one automaton that reads from the top (L13554)]],
[[theory/g2_divergence/L13556_three_state_usage_record_pair/_index|functions of the usage of automata with at most three states, on one record pair (L13556)]],
[[theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/_index|weak signed assignments for the rewriting system, in every dimension (L13517)]],
[[theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/_index|squared norms of affine readers in dimension at most 3 (L13518)]],
and the automaton weights of
[[theory/models_computation/weak_proper_interpretations/L5301_natural_weak_properness_obstruction/_index|L5301]],
[[theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction/_index|L5336]],
[[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_index|L5342]]
and
[[theory/models_computation/non_well_founded_loop_exclusion/L5358_prefix_monotone_potential_obstruction/_index|L5358]],
all of tier 0; the statement of L5301 names the results it assumes.
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has four reports on ranks beyond these, and says which classes stay outside]].
[[research/g2_divergence/growth_ceiling_l984/orbit_rank_readers_and_path_costs|A page reports that no rank is a real matrix reader of the digits of `n + 1` whose least dimension is at most four]]:
the matrices may be singular and need not commute, and the values
need not lie in a lattice. A second reader judged that it stands. The
page claims nothing in dimension five or more.
[[research/g2_divergence/growth_ceiling_l984/deletion_scores_and_digit_sums|A page has four reports on scores read from the digits with no machine of fixed size]].
The score that counts the binary ones that can be deleted has gains
at even steps that its value at the start does not bound, and with
any fixed weights its gain at one even step is unbounded. The binary
digit sums of fixed multiples of `n + 1` rise by a bounded amount at
even steps and by unbounded amounts at odd steps. A second reader
judged each statement, two of them after a repair. The page says that
it has no statement about every score read from the digits.
These say what a certificate cannot be. They do not say that the floor
needs one.

## For L526: a nonnegative dual vector on words of 1s and 2s

This barrier is for a route to L526, not for the floor.
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_proof_map|Section B of the map of candidate proofs for L526 has step B: for a cycle word, a nonnegative vector of the dual lattice of height strictly between 0 and 1, which shows that the word is not integral]].
[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_index|L13570 (tier 0): on a word of 1s and 2s with positive conductor such vectors are one for each position with the letters (1, 2) and state below 3, and an integral word of 1s and 2s other than `(2, ..., 2)` has every state at least 3]].
So a proof that step B holds on every word of 1s and 2s that the
exclusions on file leave would have to prove that they leave none:
step B covers that residual only if it is empty. This closes one use
of the lattice and not the lattice. The second reader of the claim's
argument notes that the lattice as a whole detects integrality: every
vector of it has an integer height exactly when every state is an
integer. *Standing:* proved, tier 0; the argument is from the closing
text of working notes, a second reader read it line by line and
repaired its count of classes, and a further reader found that the
repair stands.

[[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index|L13577 (tier 0)]]
extends this obstruction to signed linear combinations: relaxing step
B to the signed cross-polytope `||lambda||_1 <= 1` fails at `K = 10`
on `w = (1, 1, 2, 1, 2, 2, 1, 2, 2, 2)` (`Delta = q(w) = 6487`,
`min_(t != 0) ||h_sig(t)||_1 = 6867/6487 > 1`), and an exact covolume
and kernel identity on `L_M = {c in Z^K : 2^M | c . X}` shows that
generic `lambda_K(L_M)` bounds collapse tautologically onto the
cycle-relation hyperplane `H_X` without an external inhomogeneous or
word-structure input.

## Separated moment, Fourier, and Terras-horizon ceilings

Six proved claims and one phase-transition analysis establish exact
ceilings on separated single-group norm and typical-descent methods:

- **Universal separated Fourier–Hölder occupation barrier.**
  [[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_index|L13607 (tier 0)]]:
  every `G >= 2` separated Fourier–Hölder projection (`p_i >= 2`,
  `sum 1/p_i = 1`, `L > 1`) is capped at
  `beta_FH = h/(2 - h) = 0.904681...`
  (`eta_FH = 2 eta*/(1 + eta*) = 0.095318... < 1/10`), alongside
  Hausdorff–Young and `L^p`–`L^4` anti-flatness floors for
  `1 <= p < 2`.
- **Global infinite-`b` Base-2 ceiling of `L13533`.**
  [[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608 (tier 0)]]:
  every Base-2-only parameter tuple in `L13533` (`b >= 1`, any orders,
  tilts, horizon `L > 1`, and `p_0 <= theta`) obeys
  `beta >= 9229/10000` (`eta <= 771/10000`). Incorporating Base-3
  spectral transfer operators in
  [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632 (tier 0)]]
  surpasses this ceiling (`eta = 781/10000`), while separated Base-2
  plus Base-3 moments cap near `0.0826`.
- **Width-8 separate-moment `L^p` barrier.**
  [[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|L13590 (tier 0)]]:
  every separated `m`-group `L^(p_j)` (`m >= 2`, `p_j >= 2`) bound on
  width-8 band residence is bounded below by
  `2^(-133(2m + 1)) Y^(delta_8/(2 - delta_8))`, with
  `delta_8/(2 - delta_8) > 0.537610... > 1/2`.
- **Universal `G = 2m` joint-projection and tilted Base-2 `H1` floors.**
  [[theory/spine_potential/L13610_g_group_joint_projection_floor/_index|L13610 (tier 0)]]
  recovers the four-piece limit `Floor_4(2/5) = 0.569134...`, proves
  `G = 2` optimal at `Floor_2(2/5) = 0.555421... > 1/2`, and fixes the
  infinite-block sub-`1/2` depth root `a_inf* = 0.430910...`.
  [[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634 (tier 0)]]
  proves the sharper exponentially tilted `b -> infinity` Base-2
  obstruction `Floor_2^(tilt)(2/5) = 0.556732...`,
  `Floor_2^(tilt)(173/400) > 1/2`, and `a_tilt* = 0.432500...`, which
  [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633 (tier 0)]]
  already approaches to `557/1000` and `0.4328`.
- **Disjoint-CRT lower bound in `L13495` section 8.**
  [[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_index|L13589 (tier 0)]]
  gives exact integer disjoint-CRT counterexamples forcing
  `B_0 > 1433`, blocking small-`B_0` shortcuts in `L13495` section 8.
- **Terras-horizon phase transitions (reported).**
  [[research/g1_tower/power_saving_count_l13523/terras_horizon_phase_transition|The page on Terras-horizon phase transitions]]
  diagnoses `d = 3/ln(4/3) = 10.428178...` versus `10.46` in
  `L13524` (verified by exact `3x - 1` cycle-hitting distributions
  exceeding `67%`) and the pole `L = kappa A / 2` and corner
  `(2, kappa)` in `L13523` as exact phase transitions separating
  typical Terras descent statistics from the full conjecture and
  uniform linear floor; no sharpening of drift or predecessor-clock
  constants crosses either boundary.

## Multi-octave Padé, difference-equation, and adaptive-word obstructions

Four proved claims close further concrete mechanisms on global floors,
ramps, and `L528`:

- **Three `Theta((log_2 t)^2)` multi-octave, grid, and Padé obstructions.**
  [[theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/_index|L13616 (tier 0)]]
  proves: (1) automatic vanishing of all-good-octaves bounds above
  `(10^7 B)^(5/4)` together with an explicit singleton-gap model;
  (2) the exact simultaneous-Dirichlet-grid volume barrier
  `|S_m(N, w)| = g (1 + 2 floor(w N / g))`; and (3) gridless degree-1
  Padé `(3X - 2)` kernel flooding
  `(3X - 2) K_(D-1)(M_0) subseteq K_0(D)` plus `q_0 = 2` double
  resonance and local rational twins.
- **`w_tm` infinite-rank Mahler and `Q^2`-difference obstruction.**
  [[theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/_index|L13598 (tier 0)]]
  proves exact decoupling `S = S o T_1 - Q z (S o T_2)`, infinite
  dimension of the `{T_1, T_2}`-orbit over `Q(Q, z)`, and
  nonexistence of any nontrivial linear `Q^2`-difference equation for
  the Thue–Morse perturbed ramp auxiliary series `S` and `F`.
- **Tame-depth `B = 2` phase transition.**
  [[theory/g2_divergence/L13597_tame_depth_phase_transition/_index|L13597 (tier 0)]]
  proves that depth `<= 1` on late tame times traps orbits to `1`
  without `L683`, while at depth `<= 2` an explicit infinite parity
  word `w*` satisfies `CT` and `H2_1` yet has only finitely many pd
  times in `T_(0, W)` for every `W`, falsifying `ACT_C`.
- **Greedy adaptive-word obstruction.**
  [[theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/_index|L13626 (tier 0)]]
  constructs, for every `beta in (0, 1)`, an explicit word `w^(beta)`
  satisfying `NT`, `H2_1`, and `sum 2^(-beta H(t)) < infinity`,
  showing that occupation-exponent or tame-word-count bounds alone
  cannot close `PF-H2-minus` or `L528`.

## Provisional 41-statement Alpöge archive obstructions

Five proved tier-0 claims delimit what the provisional statements-only
Alpöge archive
([[../library/alpoge_2026_diophantine_statements/_index|L13636–L13676]],
proofs unreleased) can and cannot move across the global kills. The
structural obstructions and control witnesses below hold
unconditionally (for any theorem matching those interfaces), while the
positive coverage audit refers to the provisional conditional suite
`L13677`–`L13705`:

- **Characteristic-0 sum-product barriers on `L13565(c)`, `L13607`, and
  width-8 / `H1` bands.**
  [[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_index|L13689 (tier 0)]]
  proves unconditionally that on every width-8 odd band `[L, 8L)`,
  every nonempty odd subset `W` and finite `C subset {2^a 3^b}` satisfy
  `|W * C| >= (1/2) |W| |C|` (rendering `L13654` `ThreeSets` vacuous),
  that `L13533` piece sets and tested Sturmian/sawtooth carry sets
  exhibit near-maximal finite multiplication tables (`2056/2211`,
  `6528/6903`, `39305/40755`, and `378/378 = 1`), and that `L13654`
  operates in characteristic 0 (`tower 9` cap) with zero traction on
  modular collisions in `Z/3^K Z` or `Z/K Z`.
- **Unconditional `L13533(a)` `(0.2)` boundary witnesses, local 1-hop
  `H1` stretch realizations, and the `L1152` linear-dimension chasm.**
  [[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|L13706 (tier 0)]]
  exhibits unconditional boundary witnesses for `L13533(a)` `(0.2)` via
  Dirichlet pigeonhole and exact modular annihilators (`3^(e_1) e_1`
  under `M <= 2^(q - s_1 + 1)`, `2^(q - s_d) e_d`, and
  `2^(s_(j+1) - s_j) e_j - 3^(e_(j+1) - e_j) e_(j+1)`), showing that
  merely substituting `L13653` inside `L13533(a)` yields effectivity
  without changing `L13632`'s `9219/10000`, `L13524(d)`'s
  `12.793541...`, or `L13633` (without certifying global optimality
  outside `L13533(a)`), and constructs a 2-adically realizable finite
  stretch `1^(d_s)(0 1^L)^M 0 1^(d_(s+1)) 0` satisfying
  `B_t < B_(c_(s+1))` on `[e_s, c_(s+1))` and attaining the three local
  1-hop limits (without proving sharpness of `lambda_*`, `Lambda_*`, or
  `L13690`'s `7.679237...`). On the Tao power-rate lane,
  [[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_index|L13702 (tier 0)]]
  shows that beating Tao's `O_A(n^(-A))` requires `n_0(R) = e^(o(R))`
  and closing `L1152` requires linear `n_0(R) = O(R)`, whereas `L13653`
  is double-exponential `2^((48 R)^(3 R + 70))`, while the `3x - 1`
  sign-twin shares the identical mod-`p` affine group
  `F_p rtimes <2, 3>` for every `p >= 5`.
- **Prime-conductor, quadratic-twist, and thin-sequence Artin barriers.**
  [[theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/_index|L13698 (tier 0)]]
  proves a four-part `DEN(c, C)` obstruction showing that Szpiro,
  Serre uniformity, torsion, canonical/Faltings heights, and class-group
  `l`-torsion invariants are blind to `q(w) = 1` versus `q(w) > 1` at
  prime conductors (`-139`, `5`, `13`) and under quadratic twists,
  while
  [[theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/_index|L13687 (tier 0)]]
  proves that Kummer-field ERH + Artin + Dedekind (`L13655`, `L13639`,
  `L13645`) cannot cross the `L73(vi)` unimodular parity fence,
  exponentially sparse `THIN-ARTIN` sequences `2^n - 3^K`, or the
  universal short-window orthogonality wall `U(y) >= 1`.
- **Displayed-application multi-pillar synthesis across all 41 statements.**
  [[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|L13706 (tier 0)]]
  consolidates the 41-of-41 catalogued coverage matrix (39 verified
  across Tiers 1–3 and 2 Tier-4 unverified specializations: `L13640`
  via `L13700(d1)` and `L13647` via `L13680(c2)`) across
  `L13677`–`L13705` with the five-wall arbitrary-circuit `L526`
  obstruction (including `L13653` block-splitting `r_opt(m) ~ (ln m)/(3 ln ln m)`
  giving `ln K <= (6 ln Q + o(1)) m (ln ln m)/ln m`, losing by
  `Theta(ln ln m)` to unconditional `L13627`'s `5.4033 m / ln m`, while
  direct 1-shot `r = m` excludes only `m << (ln ln K)/ln ln ln K`, and
  explicit archive output constants and input activation thresholds such as
  `SmoothPlane`'s additive output constant `60^(4 * 10^15)` and
  `EffectiveRoth`'s input threshold `2^(2^(71.92...))` far exceed `2^71` as
  distinct from small hyperplane output ceilings) and the six-wall almost-all /
  `L528` / `L529` / `(LF)` synthesis, showing that the displayed
  applications `L13677`–`L13705` leave all four global kills unresolved
  (no impossibility theorem over arbitrary combinations is claimed).

## Unconditional structural ceilings and barriers (`L13707`–`L13741`)

Eleven additional proved unconditional barriers (zero Alpöge premises)
pin exact architectural limits across all five pillars:

- **Exact corner `(2, kappa)` resolution and mirror `-1` `(LF)` wall.**
  [[theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/_index|L13711 (tier 0)]]
  proves unconditionally that `lim H^(-1) log_2 E_(A, L)^((d))(H) = 1`
  for `A <= 2`, `0 < L <= kappa`, and `d in {1, -1, 5}` (zero power
  saving at the corner `(2, kappa)`), and proves that on `3x + 1`,
  excess pressure `P_L^+(t) - L D(2^t) < L g(2^t) - 1` (equivalently
  `P_L^+(t) < L t - 1`) for some `L >= 1` and `t > 0` implies `(LF)`
  unconditionally.
- **Exact-integer fixed-pattern `H1` floor and variable-placement
  closure.**
  [[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|L13731 (tier 0)]]
  proves that even unreduced integer difference multiplicities lock the
  entire separated fixed-pattern architecture at
  `Floor_Z(2/5) = 0.5554213003...` (`a_Z* in (0.43091091, 0.43091092)`),
  closes unconditioned hard-slice and aligned-cell tilted transfer
  operators at the same floor, and proves that `L13613`'s fixed-`K` macroscopic-run
  orbit hypothesis is vacuous under `L13612`'s
  `forall eps > 0` height-flatness (while `L13731` removes the
  fixed-`K` height obstruction for the sublinear `K(B) -> infinity` sawtooth start
  count; orbit-level residence requires a separate positive-share
  theorem).
- **Saturated quadratic-band covering ceiling (`< 1/20`) and
  exponential minorant obstruction.**
  [[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719 (tier 0)]]
  proves via Jensen variational duality that every profile in the
  saturated full-quadratic-band covering family obeys
  `c < 4933/100000 < 1/20`, while
  [[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_index|L13720 (tier 0)]]
  proves via a 384-bit exact supersolution an exponential obstruction
  to all positive-Fourier block minorants for `p = 1/4` at every
  `s >= 331/200`.
- **Disjoint tapered-terminal `L9960` architecture floor.**
  [[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722 (tier 0)]]
  proves zero-import that no disjoint tapered-terminal
  folded-majorant/Hölder scheme (any finite `L`, arbitrary weights and
  chunks) can cross `2775/10000` (with `0.277809` achieved directly
  above it).
- **Single-congruence `{1, 2}`-valuation floor and correlated-pair
  cycle-kernel floor.**
  [[theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/_index|L13716 (tier 0)]]
  proves the sharp single-congruence `p_i >= 2` Hölder obstruction
  `>= d/(2 - d) = 0.446889479201...` on `{1, 2}`-valuations (surviving
  first-piece height cutoffs), while
  [[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713 (tier 0)]]
  proves the arbitrary-kernel obstruction `c_(h, r) > 0.806516 > 25/31`
  and the `S = 2.70` scalar-mark barrier (where the `S = 2.70` benchmark
  is conditional on `L13505(b)`'s `3.55` ceiling).
- **Affine-line `W`-hop obstruction and random-halves `L13619` no-go.**
  [[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725 (tier 0)]]
  proves that unconstrained fixed-`W` chains contain an affine line
  `A^1_t` (collapsing any algebraic morphism into a target admitting no
  nonconstant algebraic map from `A^1`, such as smooth proper curves of
  genus `g >= 1`, abelian varieties, Brody-hyperbolic varieties, or
  neat/torsion-free Shimura varieties), and
  [[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_index|L13728 (tier 0)]]
  proves both the random-halves no-go for lag-by-lag `L13619` and the
  exact sharp `1/120` oscillation threshold for 10 equal moving cuts.
- **Exact clock-2 `< 4/5` impossibility and collective stationary KL
  lower bound.**
  [[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_index|L13732 (tier 0)]]
  proves `theta_max(2) = 0.798762652857... < 4/5` (ruling out uniform
  `R^(4/5)` at clock `2`), the collective stationary lower bounds
  `||Delta V_k||_1 >> k^(-5/2) e^(-I(sigma) k) / ln k` and
  `1 - gamma_k >> k^(-7/2) e^(-I(sigma) k) / ln k` with base
  `e^(-I(sigma)) = 0.946504576832...`, and Vandehey-free (`s14.1`–`14.3`)
  high-clock floors.
- **Complete climber equivalence `A(R) = o(R^(7/4)) <=> L529`.**
  [[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_index|L13733 (tier 0)]]
  proves `A(R) = R^(3/4) u(R) + o(R^(7/4))`, establishing
  `L5975 => L529 <=> [exists dyadic R_j -> infinity : A(R_j) = o(R_j^(7/4))]`
  (whereas literal `L5975`'s cofinal `o(R_j^(45/32))` rate implies
  `L529` and is strictly stronger by `11/32` in the exponent).
- **Postcritical `pair_kernel` high-component survival through `C_*` and
  local `TV = 1` wall.**
  [[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|L13734 (tier 0)]]
  proves on `c = +-1` that
  `2^(-k) U^high_(k, H(C))(k^D) asymp_C k^(-1/2 - C^2/(2 C_*^2))`
  at `H(C) = floor(K_* k + C sqrt(k ln k))` (`C_* = 8.383067881709...`,
  so full survival inherits the lower bound and is nonsummable through
  `C = C_*`; for `3x + 5`, full survival is `>= 2/5 - O(2^(-k))`), and
  zero-import `TV = 1` between `(j - 1)`-step conditional state laws for
  `d >= 2 j` (`j >= 1`).
- **`M(17/16)` horizon ceiling and exact realizable `L13587` freezing
  wall.**
  [[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_index|L13735 (tier 0)]]
  proves actual-interval exclusion at `17/16` for every
  `K > 4.532794355834...`, while
  [[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/_index|L13736 (tier 0)]]
  pins the realizable whole-interval freezing threshold of `L13587`
  to exact interval width `706187 / 10^15 = 7.06187 * 10^(-10)`
  (`0.113025578293813` lower obstruction versus `0.113025579` box
  certificate, obstructing `d <= 0.112`).
- **Positive-headroom `L13622` rational cycle, `(HS)` refutation,
  `L526` `DEN` mechanism obstructions, and physical-shell moment walls
  (`L13737`–`L13741`).**
  [[theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/_index|L13737 (tier 0)]]
  constructs an explicit positive-headroom (`4 < m_i < 256`)
  clearance-`116` rational `(V2)` cycle (`J = 2^70`) to whose lattice
  `q^(-1) N` the depth-weighted `L13622(b)(ii)` bound transfers
  verbatim, bounds `P1-B` negative-mass cancellation at `<= 0.00016%`
  (`min C_1(64) = 34,098,946,047`), and places small starts inside
  `L13718(b)`'s exceptional set via `V^15 (U - (x + 1) V)`.
  [[theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/_index|L13738 (tier 0)]]
  unconditionally refutes `(HS)` at `log_2 S_h = (1/4) h^2 + O(h)` and
  decouples variable-depth `wall/wallb` (`L332`/`L334`/`L336`) from
  `L13725(c)`.
  [[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|L13739 (tier 1)]]
  constructs unbounded-period primitive `(V2)` words (`q >= sqrt(D)`)
  for every `g >= 1` defeating all support-`<= 6` signed dual vectors
  and proves that no upper convergent or semiconvergent coprime word
  admits an `h >= 2` positive-conductor split.
  [[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_index|L13740 (tier 0)]]
  establishes inhomogeneous Kummer ideal collapse `I = (d, beta)`,
  primitive `L13571` deep-cell vacuity with unsigned Parseval floor
  `2^((0.05004... - o(1)) n)`, binomial germ rank-`1` collapse, and
  the `29,318x` `DEN` spine upgrade (`semi(21+1)`).
  [[theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/_index|L13741 (tier 0)]]
  proves physical-shell obstructions `>= 0.149576...` against `L13709`'s
  uncut `20`-window moment on the `3x + 5` cycle through `19` and any
  nontrivial `3x + 1` cycle and exhibits the singleton concentration witness
  `v = 2^(h+1) - 1` for `L13733`.

## Dead-end kill-gates and proved barriers (`L13742`–`L13759`)

Twelve concrete dead-end kill-gates — four backed directly by proved tier-0
claims (`L13749`, `L13753`, `L13754`, `L13755`, `L13758`) and eight recorded as
obstruction controls without separate claim cards — together with further
proved barriers across `L13742`–`L13759`, close specific candidate mechanisms
across all four open kills (`L526`–`L529`):

### Twelve dead-end kill-gates

1. **`L568` Korobov route to `L528`/`L529` (recorded obstruction).**
   At the certified `D = 13` rung, first hits of residue `1` occur at offsets
   `9` (`3x + 1`) and `3` (`3x - 1`), and shifting the four-step window anchor
   by half the period swaps the sign outcomes identically. The lift audit finds
   `36,788` ambiguous joint fibers at `v_2(x + 1) >= 2` (vanishing only when
   depth is fixed to `2` at that prefix), while `L13595` supplies no all-rung
   rule selecting the lift and anchor.
2. **Off-cycle predecessor spacing (Inequality A packing/multiplier,
   shifted-collision, and all-anchor shell gate) on `L526` (recorded
   obstruction).**
   Packing and multiplier-cancellation arguments operate only as `q > 1`
   detectors: the capped-exponent forest has zero asymptotic density for every
   fixed cycle, `x_min < 3` already explains `3,670` of `3,885` short-word
   successes, and across all `140,409` siblings and one-step descendants of the
   `15,601`-state hostile word no differently colored pair wins by appending
   the same inverse path. Shifted-collision with fixed `e = 2`, `f = 1`,
   `v_3(2 y - z) = 21` yields the identical residual `-3^21/29` on both
   `3x + 1` and `3x - 1` `q = 29` cycles and fails when transplanted onto a
   primitive positive cycle above `2^68` (`|2 y - z| > 3^21`). The all-anchor
   shell gate (seam modulus `3^h 2^(S + 1)`) detects nonintegrality only when
   adjacent shells force their integer lifts to agree (`23/5` jumps by `6`
   across valid lifts; explicit `101`-descent high-minimum words with
   `q >= sqrt(2^n - 3^K)` admit valid mixed integer windows across a full
   consecutive third of their period).
3. **Blind Kummer LLL for `DEN(c, C)` (recorded obstruction; beside
   `L13740 (tier 0)`).**
   Blind Kummer LLL acts as a `q > 1` Bézout detector: the index `d = D/q`
   already encodes the denominator gain, and at `q = 1` every regular element
   has odd norm `>= D` (on `-17`, exact minimum `139` versus LLL basis norm
   `417`). The word-only selector `f = (alpha - 1) F` fails at `(19457, 12276)`
   on a primitive `(V2)` word with `49` legal displacements, yielding a
   `23,601`-bit norm against a `19,445`-bit conductor.
4. **Coupled integer transfer operator TV / Mellin mean-square spectral gap
   (recorded obstruction).**
   Even restricted to the known basin of `1`, disjoint integer predecessor
   paths force the Fredholm essential spectrum of the coupled transfer operator
   on total variation to equal the entire closed unit disk. On bounded
   polynomially weighted Mellin mean-square spaces, the essential norms of
   every power coincide identically across `3x + 1`, `3x - 1`, and `3x + 5`.
5. **Internal Cheeger conductance inside `C_1(X)` (proved,
   [[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_index|L13758 (c2) (tier 0)]]).**
   On the strict `3x + 1` compressed run graph, arithmetic progressions give
   `(11/2592) X + O(1)` isolated vertices (`z = 39 mod 96` in `(16 X/27, X)`)
   and `(11/7776) X + O(1)` zero-conductance sink components
   (`r = 103 mod 288`). Inside the component `C_1(X)` of `1`, deleting the
   fixed bridge `13 -> 5` separates directed boxed predecessors of `13` from
   those of `85`, giving `h(C_1(X)) = O(X^(-21/32))` (`L5432`),
   `O(X^(-0.84))` (`L83`/`L13757(b2)`), and sharp `h(C_1(X)) = Theta(1/X)`
   (`L13709(c1)`, relative to its author-recorded `entropy_route` sections).
6. **Fixed-degree boundary products and nonbase cyclotomic absorption on
   `L526` (proved in
   [[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749 (c) (tier 0)]];
   fixed-degree and `(108, 68)` census recorded obstructions).**
   For every fixed degree, unbounded-period constructions defeat the full
   mixed-place boundary-product score on growing local intervals (exhaustively
   across `190,805,553,836` degree-5/6 raw clock pairs, zero disjoint pairs
   with `>= 7` surviving vertices score `< 1`, and on `347/5` the minimum
   across all degrees is `2423/125`). Meanwhile primitive saturated `(V2)`
   words absorb all nonbase cyclotomic factors: `739` saturated primitive
   cycles in `(108, 68)` absorb `Phi_2 Phi_4`, and `L13749(c)` proves exact
   nonbase-cancellation stratum maxima of `d = F_1 gcd(q, g)/q` on five
   cells through `(260, 164)` (`44,835,377,399` on saturated `(V2)` at
   `(260, 164)`, at `952033685/9378571`).
7. **Moving-source `gcd` on `L527` (recorded obstruction; beside
   `L13743 (a3) (tier 0)`).**
   Arbitrarily long windows on positive integer trajectories with high
   clearance and arbitrarily expensive reduced corrections can keep every
   pairwise bank `gcd` equal to `1`, and a second construction keeps every
   pairwise bank `gcd` equal to `2^(d + 1) - 1`. Bank `1` already realizes two
   consecutive arbitrarily deep integer hops (`g_0 = d_1 = g_1 = d_2 = 8` at
   starting depth `d_0 = 1,380,932,288`, forcing `d_0 >= 2^(t - 2)`).
8. **Repeated `h = +-1` returns as a cycle denominator detector (recorded
   obstruction).**
   A primitive `415`-odd-step `(V2)` rational cycle with `q = 2^659 - 3^415`
   and `x_min > 66.152867` satisfies `(V2)` at every shortcut phase while both
   `h = +-1` displacements agree forever at all `415` cuts, and an infinite
   family achieves `x_min > 100` with unbounded reduced denominators.
9. **Real-height crossing dip on `L526` (recorded obstruction).**
   At the first reduced cell surviving `(H68)`, `(114208327604, 72057431991)`
   (and at every sufficiently large length), an explicit positive `(V2)`
   rational cycle stays above `2^68`, dips four digits, and first crosses
   strictly before closure with
   `2 < H - x_(-j) = 3^9 2^(n - 12)/(2^n + 3^j) < 3`, defeating real-height
   crossing arguments.
10. **Pure 1-window local `H1` entropy cap `0.4231` and separated marginals on
    Statement 6 (recorded obstruction).**
    An explicit positive, repeat-free, locally height-flat integer trajectory
    family gives every prescribed past `2^((0.5768506779... + o(1)) m)`
    occupied first futures while obeying the 1-window height, one-count, and
    depth constraints, disproving the `0.4231493` cap from local 1-window
    hypotheses alone. On width-8 Statement 6, separate dyadic and ternary
    marginal bounds allow variance exponent `> 1.18`, while finite width-8
    branching reaches `15` futures (`0.5581` bits/label) at `n = 14`.
11. **Pure finite-prime CRT tests (proved,
    [[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753 (a4) (tier 0)]]).**
    For every integer `m_* > 1` coprime to `6`, there exist arbitrarily long
    primitive positive rational `T`-cycles with all anchors of depth `64`,
    banks `m_i in (10, 256)` (`3^64 m_i = 1 mod 2^37`), clearances
    `{116, 118}`, every `p^a || m_*` dividing `2^n - 3^K`, and every
    `p | m_*` regular (absent from `q`), while `q > 2^37 (J_prim - 1)/246`
    (`q > 2^98` on `L13737`, whose primitive anchor count is exactly `2^69`).
12. **Unqualified fixed-degree 2-adic Padé and bounded-span multi-row
    combinations on Thue–Morse (proved,
    [[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|L13755 (b2), (b4) (tier 0)]]
    and
    [[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_index|L13754 (a4) (tier 0)]]).**
    On the paired Thue–Morse series, every cleared Padé cofactor `(X, Y)` for
    `R >= m >= 1` forces `v_3(X/G) = 131(R - m) + 2(R - m)^2 + 65 + t_(R - m) = J`,
    driving `V - log_2 H_prim <= V - alpha J -> -infinity` quadratically for
    every fixed `m` and whenever `limsup m/R < (alpha + 1 - sqrt(3 alpha + 1))/alpha = 0.11737049...`
    (strictly negative for all `1 <= m <= 4, R >= m`), with cubic real lower
    bound `(2/3) alpha m^3 - O(R^2)` whenever `m > R/10` and `t_R = 1` or
    `t_(R+1) = 1`; multi-row combinations with `K_l(w + 1) = o(i)` have
    primitive surplus `<= -(alpha - 1) i^2/2 + o(i^2)`; and `G_Q` satisfies no
    nontrivial scalar binary Mahler equation with `A_0 != 0` or linear
    `Q`-difference equation over `Q(z)`.

### Further proved barriers in `L13742`–`L13759`

- **`s14` omitted-branch-`13` obstruction (`L13744 (b3)`).**
  [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (tier 0)]]
  proves that every selected word of `entropy_route` `s14` `(85)`–`(91)` fixes
  its last-two-gap sum to `1 + 2 * 3^327501 != 7`, omitting the entire fertile
  predecessor basin `A(13)` and forcing a strictly positive liminf fraction of
  deficient blocks (`d_k` cannot tend to `0` cofinally).
- **Adversarial slow-escape `H1` plateaus (`L13748 (c)`).**
  [[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|L13748 (tier 0)]]
  constructs, for any nondecreasing unbounded `f`, a formal `H1` tape with
  `S_N -> +infinity` yet `S_(e_k + 1) < f(k)` infinitely often in
  selected-anchor rank `k`,
  obstructing universal eventual rank-only lower rates on `H1`.
- **Double-spike critical line and `L8138` multiplicity / ordinary floor
  violations (`L13750 (c3)–(c4)`, `L13751 (c1), (d), (e4)`).**
  [[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|L13750 (tier 0)]]
  proves that the critical line `alpha + beta = 1` is populated by infinitely
  many genuine one-circuit positive integer valleys with `2^b <= z^eta` (and
  unrestricted gaps require `alpha > 1`);
  [[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|L13751 (tier 0)]]
  proves suffix congruence collapse (`R_r = 2^(a_r) R_(r+1)`), a sparse
  upper-convergent formal multiplicity obstruction (`> P^0.10555` minima at
  one period), and exact ordinary two-total floor violations uniquely first at
  `(61, 34, 63)` and by `14.1062...` bits at `(5, 582, 3743559068799)`.
- **Period-`6`/`9`/`18` determinant walls, half-rung mod-`11` counterexample,
  and shifted `6`-column Padé collapse (`L13752 (a2), (a4)`, `L13754 (a3), (b1), (b2)`).**
  [[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_index|L13752 (tier 0)]]
  proves strict negativity of the single-phase determinant cubic margin at
  period `p >= 6` (`K_v(6, 1, 0) = -0.555949... < 0`), refutes `C_(4, 5)`
  divisibility on centered half-rungs modulo `11`, and proves rank `<= 5`
  collapse of the shifted `6`-column Padé matrix;
  [[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_index|L13754 (tier 0)]]
  pins exact determinant cutoffs at `p = 9` (paired family) and `p = 18`
  (perturbed ramp) plus raw stride cutoff `p = 5`.
- **Symbolic `89/1377` fixed-radius obstruction, direct `H^(-2)` Subspace wall,
  and rational deficit ceiling (`L13753 (a3), (b1), (b3)`).**
  [[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753 (tier 0)]]
  shows that `{+-, -+}^infinity` lies inside symbolic radius `89/1377 < 7/100`
  (every `B > B_D` admits free dyadic Thue–Morse sign choices), proves the
  direct 6-place Subspace product hits an exact `H^(-2)` wall against
  `H^(-2 - eps)`, and shows positive rational cycles attain depth-`D` deficit
  up to `p_D - log_3 2`.
- **Quinary KL Haar ceiling, retarded backward-tree walls, and anchored
  `O_k((1 + log X)^k)` barrier (`L13757 (c2), (c3)`).**
  [[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|L13757 (tier 0)]]
  proves `sup_(k, b) alpha_5(k, b) <= beta = 0.650918639897975... < 651/1000`,
  rules out retarded backward-tree subsolutions at `theta >= 3/4` (`p = 3`)
  and `theta >= 1/2` (`p = 5`), and proves fixed-depth anchored predecessors
  number `O_k((1 + log X)^k)`.
- **Curved-to-linear Gauss counterexample, positive-kernel ceilings, `p = 139`
  full-group 17-cycle, and Dirichlet dual/full-rank barrier (`L13759 (a1)–(a4), (b1)`).**
  [[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|L13759 (tier 0)]]
  constructs unit-supported laws with `O_p(N^(-1/2))` quadratic and
  multiplicative decay yet `Theta(1)` linear Fourier mode, pins the sharp
  single-row deficit `(4)`–`(5)` and pathwise obstruction, certifies positive
  ternary kernel ceilings `kappa_2 < 0.046522`, `kappa_3 < 0.051016`,
  `kappa_4 < 0.054488` and quinary `Mbar_(m, L) >>_L m^(-1/2)`, exhibits the
  `3x - 1` `17`-cycle (`Delta = -139`, `ord_139(2) = ord_139(3) = 138`)
  closing in the full multiplicative group, and proves both nonexistence of
  finite positive duals `Q^T w >= P_N(s)^T w` and full row rank of
  `Q - P_N(s)` (lifting every coherent signed forcing across the tower).

### Further proved barriers and kill-gates in `L13763`–`L13771`

- **Upper-relaxation cycle barrier and 278-phase unrestricted frozen-height
  optimality kill-gate (`L13764`).**
  [[theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/_index|L13764 (tier 0)]]
  proves that no fixed-length integer-period upper-relaxation profile can
  realize arbitrarily small positive gap `Lambda = P ln 2 - K ln 3 > 0`,
  establishes sharp geometric-ramp thresholds (`125 / 138` and `188 / 196`),
  constructs a flat height-`143/2` family achieving arbitrary tolerance as
  `m -> infinity` in exact contrast to the lower product cut
  `Lambda >= 1/(3 x_min + 1)` obeyed by every genuine rational cycle of
  `L13578`, and certifies the 278-phase countermodel (`Lambda < 2^(-100)`,
  violating `1/(3 x_0 + 1)` by `> 5.531 * 10^12 x` while passing all `17,330`
  clock, `1,284` matrix, and `525` pair checks) as determinant-1 uniquely
  optimal over the **entire** unrestricted frozen height capacity
  `sum_(j=0)^(277) floor(H_j)`. Upper-only numerical envelopes cannot exclude
  `x_min in (2^71, 2^72)` without retaining lower product cuts or valuation
  coupling.
- **Arbitrary-cofactor `e >= 3` two-run obstructions (`L13763`).**
  [[theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/_index|L13763 (tier 0)]]
  proves that while `e = 2` reduces losslessly to `e' = 1` (`M_2(N) <= M_1(N)`),
  primitive coprime non-gap-divisible `e >= 3` blocks beat `M_1(N)` across
  `30/93` cutoffs in `[2, 94]` (and `e >= 3` blocks at `>= 855/4095` in
  `[2, 4096]`), reaching exact
  all-`e` separation `11` at `N = 2795` and `12` at `N = 5055` and `N = 7567`
  (`e = 3`), blocking any reduction of two-run rise-row maximization to `e = 1`.
- **Growing-support dual-vector obstruction under `L13760` and matched-cell
  `(27, 17)` Padé negative controls (`L13765 (b), (c3)`).**
  [[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_index|L13765 (tier 0)]]
  lifts `L13739 (tier 1)`'s signed dual-vector obstruction from support `6` to
  growing support `s = floor(sqrt(n / (256 ell)))` (`3,426` at
  `n = 114208327604`) with zero-import `log_2 q(w) = n - (7/6 + o(1)) n^(2/3)`
  while obeying both the `1.46` and `L13760` (`57/40`) height envelopes, and
  certifies matched-cell `(27, 17)` Padé negative controls showing that
  cell-level Padé prime divisors and single-degree Kummer defect-`2` do not
  yield a word-dependent `DEN` floor (and that unnormalized full floor words
  obey `(log_2 C)/n >= theta/3 = 0.528320... > 1/2 > 0.4591`).
- **Single-hop hypergeometric Padé `[0.46, 0.60]` clearance wall and zero-height
  counterfamilies (`L13767`).**
  [[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767 (tier 0)]]
  records both zero-height single-hop counterfamilies (`H = 0` and `H' = 0`)
  and notes that single-hop defect-`2` Kummer Padé at `z = -8, 9` stalls near
  `g/L <= 0.4591` (Place 3) and `0.4352` (Place 2), requiring two-hop
  differencing (`L13768`) to cross `[0.46, 0.60]` on consecutive hops.
- **Persistent AP Cheeger, sterile-exit, strict-graph, auxiliary-modulus, and
  CRT own-length escape obstructions (`L13770 (c4), (d3), (e2)`).**
  [[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|L13770 (tier 0)]]
  shows that sterile exit labels stay load `<= 1`, the strict graph retains
  `Theta(X)` active exits (blocking the clocked `k^(-3/2)` ballot saving),
  the internal Cheeger bridge persists in every eligible AP, with `>>_A X`
  sources on each side relative to `L13709(c1)`'s entropy-route sections
  (`13 -> 5` vs
  `85 -> 1` on `3x + 1`; mirrors on `3x - 1`, `3x + 5`), mod-`5` balance fails
  on `3x + 5` via `M = 5(2 N - 1)`, the auxiliary mod-`5` kernel has trace
  `13/15 != 1` and Gauss floor `1/sqrt(5)` without a growing native `3^n`
  conductor, and every AP admits an unconditional CRT own-length escaping
  singleton carrying quarter-power residual charge in `L13741(b)`.
- **Lifted degree-1 Farkas negative certificate, stage-intercept Padé wall,
  scalar growth-envelope obstruction, and depth-7 separation floor
  (`L13771 (c), (d)`).**
  [[theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/_index|L13771 (tier 0)]]
  proves an exact opposite-sign lifted degree-`1` Farkas identity showing
  `K_v(r, s, x) <= K_v(6, 1, 0) = (399 - 586 alpha_0)/78 = -0.5559496957409303... < 0`
  throughout `r >= 6, s >= 1, x >= 0` (ruling out bilinear lifting and
  sequential degree-1 Farkas LP compression of `L13752(a2)`'s objective),
  proves `I_e > 3^(3 e + 1) > 2^(4 e + 3)` leaving quadratic cofactor
  log-heights against linear Padé exponents on periodic ramps, notes that any
  scalar upper envelope `H_(i+j) <= C mu^j H_i` (`mu > 1`) admits the linear
  countermodel `H_i = H_0 + i` and leaves `L13753`'s `89.27%...` Hankel gate
  unchanged, and proves exact `[1/4, 1)` sharpness of the normalized
  true-trough correction plus the global depth-`7` separation floor
  `(3/2)^6 = 729/64 < 16` with three-carry
  zero-determinant controls (`195 -> 55 -> 47`, `975 -> 275 -> 235`,
  `5 -> 5 -> 5`).

## The list of controls

[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls ends with one list: each start or family, what it has and what it lacks]].
It is the list against which an argument for a floor should be read.
The same page says what the list does not give: no bound on any orbit,
no control at or below `c_0` for the floor on rationals, and no
statement that the properties named are all that a proof needs.

One computation on other multipliers is not on that list.
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions records it as an earlier computation, not rerun there]]:
for the maps that send an odd x to `(a x + 1)/2` with a = 5, 7 and 9,
the least start whose first T letters have s even ones has about as
many binary digits as for a = 3, at the three clocks tested. So that
computation finds no sign that the multiplier 3 matters to (LF).

## The search behind "no control is known"

That sentence is the page of rational controls' own.
[[research/kills_and_linear_floor/targets|The page of targets records the search that was run again for it]]:
none of the lines read has a family of positive rationals on which the
floor by height fails at a constant `c <= c_0`. No search of the
literature was run for this page.
