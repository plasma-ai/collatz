---
name: research/kills_and_linear_floor/open_statements
title: Open statements near the kills that are not the linear floor
desc: |
  Open statements near L526-L529 (outside linear floor) with standing:
  orbit growth (L13632) and L528 plateau/determinant/Hankel bounds
  (L13742, L13746, L13752-L13753, L13771); rational/gap/cone floors;
  cycles (L13739 tier 1, L13745, L13749-L13751, L13760-L13765); L527
  (L13743, L13747-L13748, L13754-L13755, L13766-L13768); width-8 (L13586
  tier 1), two-block, ramp; Alpoge items; and L529 gates (L13744,
  L13756-L13759, L13769-L13770).
tags: []
sources: []
created: 2026-12-04T03:05:49Z
updated: 2026-12-24T11:12:54Z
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

**Statement.** Every `n >= 1` has a real `A < 10000/9219` (or
effectively `A < 20/19`) and `C(n)` with

    max over t <= T of T^t(n) <= C(n) (T + 1)^A        for every T >= 0.

**On file.**

- [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0)]]:
  a divergent orbit has at most `C* V^(1 - eta*)` terms at most V,
  with `eta* = 0.050044...` and effective constants, and its running
  maximum exceeds `((T + 1)/10)^(20/19)` for every T.
- [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583 (tier 0)]]
  and
  [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632 (tier 0)]]:
  every finite pairwise-distinct positive shortcut orbit segment has
  at most `C V^(9219/10000)` terms `<= V` unconditionally (non-effective
  constants via `L13533`,
  [[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609]],
  [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]],
  and
  [[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|L13631]],
  all tier 0), raising the divergent occupation gain to
  `eta = 781/10000 = 0.0781` (improving `L13583`'s `727/10000`,
  surpassing
  [[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608 (tier 0)]]'s
  infinite-`b` Base-2 ceiling `771/10000` as well as the conditional
  `L1162` ceiling `0.070920...`), forcing running-maximum exponent
  `10000/9219 > 13/12`, reciprocal convergence at `s = 12/13`, and
  [[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950 (tier 0)]]
  excursion slope `> 1/12`.
  [[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_index|L13607 (tier 0)]]
  caps every separated Fourier–Hölder architecture at
  `eta_FH = 0.095318... < 1/10` (and separated Base-2 + Base-3
  moments cap near `0.0826`). For effective constants,
  [[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|L13584]]
  and
  [[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|L13585 (tier 0)]]
  supply tilt-free `Geom(log_2 3)` `L^2`-energy, phase-free two-copy
  collision excess `E_K(U)`, and exceptional-set Fourier bridges past
  `L980`; and
  [[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769 (a) (tier 0)]]
  sharpens `L980`'s single-window baseline elementarily to exact full-horizon
  ballot order `W_m asymp 2^(alpha m) m^(-3/2)` (`c_W^lo = 0.37895`,
  `C_W^up = 5448.31`, `C_V^up = 18627.87`, no single limit constant, exact AP
  dichotomy).
- *Conditional on provisional `L13653` (proofs unreleased):*
  [[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_index|L13678 (tier 0)]]
  and
  [[theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/_index|L13696 (tier 0)]]
  make `L13632` (`beta = 9219/10000`, `eta = 781/10000`), `L13635`,
  `L13626`, `L12950`, and a 36%-sharper `L13524(d)` polylogarithmic
  floor (`12.793541...(A + 2)`) 100% effective with explicit constants,
  and
  [[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_index|L13702 (tier 0)]]
  makes `L1151` and `L1153` effective with quantitative fixed-`R` excess
  and growing-`R(n)` uniform exponential decay on `{R_n <= R(n)}` (while isolating the linear-dimension chasm keeping
  `L1152` open). Unconditionally,
  [[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|L13706 (tier 0)]]
  exhibits unconditional modular-annihilator witnesses for `L13533(a)`
  `(0.2)` (under `M <= 2^(q - s_1 + 1)`), showing that substituting
  `L13653` inside `L13533(a)` yields effectivity without changing
  `781/10000` (without certifying global optimality outside `L13533(a)`).
- *Unconditional cross-pillar advances (`L13707`–`L13711`, zero Alpöge
  premises):*
  [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707 (tier 0)]]
  proves uniform four-density equivalence
  (`d_under(B) asymp e_log_under(B) asymp e_log_over(B) asymp d_over(B) asymp D(B) asymp S_c(B)`,
  where `S_c(B)` is the survivor-filtered tilted-head mass over
  `F(z) > B`, Vandehey-free via `s02`/`s04`/`s08`/`s14.1`–`14.3`), through
  it a zero-Subspace-Theorem elementary bound `D(B) <<_d B^(-0.056032)` from
  an effective shell count (strictly above `L980`'s `0.050044...`), and
  all-shell permanent-root escape `C < 9/2`;
  [[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708 (tier 0)]]
  combines `L13632` with Vandehey-free `L13707(a)` to prove
  unconditional log-free all-`X` natural density
  `E_d(X, B) <<_d X B^(-781/10000)` (`d in {-1, 1, 5}`), proves an
  unconditional freely-placed return-chord occupation bound `< 0.908253`
  (half-floor pullback `< 0.955` at `m = 1/175`), and supplies
  conditional/parametric multilevel-arch, 14-state guarded-clock, and
  two-window negative-variation transfers;
  [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709 (tier 0)]]
  and
  [[theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/_index|L13710 (tier 0)]]
  prove barrier-predecessor duality (`E(X, B) <= K X B^(-gamma)` for
  `gamma > 1` or `liminf B e_log(B) = 0 => L529`), tilted-shell
  thresholds, and uniform post-horizon parity-bias cancellation
  (`pi_L^((j)) < 0.521668064` for all `j` and `L >= 2^25`); and
  [[theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/_index|L13711 (tier 0)]]
  resolves corner `(2, kappa)` unconditionally with zero power saving.
  (See `L13707` and `L13708` for full attribution to Tao 2019 Remark
  1.16 and the four unrefereed 2026 natural-density preprints catalogued
  in `claims/`.)
- *Reported.*
  [[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms reads the running-maximum clause through one identity]]:
  an upper exponent `A` below the proved divergent lower exponent
  (`10000/9219` unconditionally, or `20/19` effectively) holds if and
  only if L529 does, that is L527 and L528 together; and for one
  start, a floor `E_t(n) >= c_0 t - gamma log2(t + 1) - F` with
  `gamma < A / alpha` forces a bounded orbit. A second reader
  confirmed the report by a proof of its own.
- From above, for every orbit, the ceiling on file is exponential:
  [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|by clause (a) of L13535 (tier 0), `log2(T^t(n) + 1) <= log2(n + 1) + (alpha - 1) t - log2(9/4) E_t(n)`]],
  with `E_t` bounded below by the squared logarithm of L13534 (and
  `L13627`'s `liminf E_t / (ln t ln ln t) >= 1/C > 0.18507`).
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
[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595 (tier 0)]],
collapsing `L528 <=> kill(FaceCARRY) <=> PF-H2-minus` under `L683`;
[[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_index|L13596 (tier 0)]]
and
[[theory/g2_divergence/L13597_tame_depth_phase_transition/_index|L13597 (tier 0)]],
proving the sharp wait `floor((3B - 1)/2)` and the `B = 1` vs `B = 2`
tame-depth phase transition;
[[theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/_index|L13626 (tier 0)]],
upgrading
[[theory/spine_potential/L976_floor_no_cofinal_tameness/_index|L976 (tier 0)]]
to `#T_(r, W)(n) = O(2^(0.9273 W))` and proving via adaptive words
`w^(beta)` that occupation exponents alone do not close `L528`;
[[theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_index|L1012 (tier 0), which relates shallow pd times with bounded gaps to depths that are bounded from some time on]];
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503]]
and
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1), which bound the residence of an orbit with distinct values in bands of width 4 and 5]];
and the block families of
[[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|L10297 (tier 0)]].
Five further unconditional tier-0 claims sharpen the structured `PF-H2-minus`
and depth-2 boundary:
[[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_index|L13742 (tier 0)]]
(two-sided `2`-adic/`3`-adic exclusions of `T_*` with quadratic gain
`3.809018...`, stride determinants for periods `2, 3, 4` with full-support
positive linear forms, fast-growth `2^j`/`2^(2^j)`, a.e. and one computable
golden-rotation Sturmian phase, and exact closed-cone lattice optimum);
[[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_index|L13752 (tier 0)]]
(zero-import period-`5` exclusion `kappa_5 = (2599 - 3236 log_2(27/16))/594 > 1/5`
via coprime-to-6 cyclotomic divisor `C_(n, r)` and formal ternary history,
period-`6` pricing wall, arbitrary-jitter `c_B d^(3/2)` local bound and global
aperiodic depth-1 pd exclusion, general periodic affine theorem, and exact HNF
positive-cone threshold);
[[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_index|L13746 (tier 0)]]
(Finite Signed Recurrence Lemma, effective Dubickas gap above
`B_D = (9 - P(8/9))/144` on `[N, O(N (log N)^0.223)]`, maximal-complexity
`2^ell` two-word tiling exclusions evading `L9971`, and centered `3/2`
radius-`1/5` bound); and
[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753 (tier 0)]]
(master finite Hankel certificate, `89.27%...`-free-digit fixed-suffix `9/8`
exclusions, near-linear `[N, N exp(O(log* log N))]` Dubickas window, depth-2
global periodic-stretch ceiling `(2 - 3 log_3 2 + o(1)) N` (`10.72%...`) via
Evertse Theorem 2, sharp `70.95%...` perfect-macro floor, Väänänen–Wallisser
moving-window quadratic defect exclusions, aligned `L10265` depth-2
exhaustion, and direct 6-place Subspace `H^(-2)` wall); and
[[theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/_index|L13771 (tier 0)]]
(zero-import width-dependent plateau theorem `log_2 H >> d^2/(w + 1)`
beating `L13752(b1)`'s `d^(3/2)` for `w = o(sqrt(d))`, exhaustive `1,344`
period-6/7/8 positive-cone certificates forcing `max(u, q) >= 2^777`, lifted
degree-1 Farkas negative certificate `K_v <= -0.5559496957... < 0` plus
stage-intercept Padé and scalar growth-envelope obstructions, sharp `[1/4, 1)`
true-trough correction, global depth-7 separation floor `(3/2)^6 < 16`,
and three-carry zero-determinant controls).

## 2. The floor for positive rationals, at and below the constant

**Statement.** (RF_c): there is B with
`E_t(x) >= c t - B (1 + log2 H(x))` for every positive rational x
with odd denominator and every t.

**On file.**

- It fails for every `c > c_0`
  ([[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (b), tier 0]]).
- [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (d) (tier 0): `E_t(p/s) >= ((log2 t - 2)^2 - (log2 U)^2)/400` with `U = max(2^1000, 100 (2 + log2(p + s)))`]].
- [[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_index|L13580]],
  [[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|L13581]],
  and
  [[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582 (all tier 0)]]:
  unconditional `(GF+)` for all subexponential real values
  `log_2(P_0/q) <= N^(1 - eps)`, full-period `(GF+)` for all `(V2)`
  positive rational cycles under `L328`, rational extensions of
  `L13557 (a)` and `L13564 (a)`, and the certified `(RF_(c_0))`
  witness `y_0 = 32768/5921` (`1 + log_2 P_0 = 16`, `E_98 = 20`,
  `(98 c_0 - 20)/16 > 1.0105 > 1`, showing any `(RF_(c_0))` floor
  needs `B > 1.0105`).
- [[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (b) (tier 0): a floor of logarithmic order for every word]];
  [[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|L13558 (tier 0): a linear floor for the rationals that follow a plateau word with a balanced tape]].
- *Conditional on provisional `L13653` (proofs unreleased):*
  [[theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/_index|L13697 (tier 0)]]
  proves effective bounded-gap and bounded-even `(RF_(c_0))`
  (`<= 7 min(Pi(rho), Pi_even(e))(1 + log_2 P_0)`), the first
  non-`(V2)` all-rational growing gap floor
  `(1/7)(log_2 log_2 R)/(log_2 log_2 log_2 R)`, and an effective
  non-`(V2)` rational cycle period bound for all positive rationals
  with odd denominator. Unrestricted `(RF_c)` at `c <= c_0` remains
  open.
- *Unconditional global-floor, covering, Shmerkin, and substitution
  advances (`L13717`–`L13724`, zero Alpöge premises):*
  [[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|L13717 (tier 0)]]
  proves the opposite-sign-cone lattice equivalence for `(RF_c)` (random
  peak `2/alpha = 1.261859...`), the Følner-box Minkowski-optimal
  rational prefix floor `log_2(P q) > (1 - eps) N` for any fixed even
  count `e >= 0` (via Schlickewei 1977), the golden-ratio third-run
  prohibition `> 1.045967... m`, and a growing-`(m, D)` linear tube
  floor;
  [[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|L13718 (tier 0)]]
  proves zero-import unrestricted single-window slope `> 0.21921 N`,
  degree-16 `> 0.30005 N` outside `< 2^(-0.0003 h)` projective classes,
  and zero-exception `> 0.3025 N` for `v_3(q) >= floor(3 N / 25)`;
  [[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719 (tier 0)]]
  raises uniform covering to `c > 0.04824224714425` (`L13506`
  `A < 3.155816165081`, `B > 0.004179872198`, `B_pin > 0.005573162931`,
  exact `A^2 B <= (ln 2)^3/3`, exact `b = 1/2` renewal, quadratic-band wall
  `c < 4933/100000`, `sigma_*(phi) in (281723/62212, 225/49]`, exact
  `M_11 = 3,118,956,667,413,107,126,283`);
  [[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_index|L13720]]
  and
  [[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_index|L13721 (tier 0)]]
  pin `theta_*(mu_(2/3)) = 0.6285604205...` and
  `theta_*(1/4) in (1.668270..., 1.683993...)`, resolve the `4/3`
  transition of `L13565`, prove cubic-log `(log b)^3` individual square
  floors, and prove unrestricted `B_N >> (ln N ln ln N)^(1/eta)` runs;
  and
  [[theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/_index|L13724 (tier 0)]]
  proves universal two-state substitution slopes `>= 1/(2 log_2 3)` and
  knife-edge `theta = 1/2` stretched-exponential irrationality.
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
- [[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|L13599]],
  [[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_index|L13600]],
  and
  [[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_index|L13601 (all tier 0)]]:
  proves `(MG_1)` at fixed entrance `10` for `N >= 2^(2^80)`,
  elementary `k`-dependent `(MG_k(C_k))` for every `k >= 0` (hybrid
  bisection `C_2^hyb = 45`, `C_3^hyb = 79`), the explicit
  window-to-squared-log gap and cycle-circuit cascade, the multi-gap
  bad-octave dichotomy for `0 <= k <= 900`, the trivariate `(MG_2)`
  double-resonance resultant criterion and `15`-dimensional
  Kronecker-defect kernel, and the periodic rational barrier `C_k > k`.
- [[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|L13602]],
  [[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_index|L13603]],
  [[theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/_index|L13604]],
  [[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_index|L13606]],
  [[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_index|L13614]],
  and
  [[theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/_index|L13615 (all tier 0)]]:
  proves cone-clause height floors down to `r >= 4` and overlap
  `r = 3` blocks via term-level carry-restart, piecewise-periodic
  blocks at all densities including `c_0`, carry-ratio independence
  (and mandatory `Z in Z` integrality), and all rank-1 automatic,
  characteristic and general Sturmian, `k`-bonacci, and Baum–Sweet
  words.
- [[theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/_index|L13616 (tier 0)]]:
  proves three sharp obstructions to passing `Theta((log_2 t)^2)` via
  all-good-octaves counting (plus a singleton-gap model), simultaneous
  Dirichlet grids, or gridless degree-1 Padé (`(3X - 2)` kernel
  flooding plus `q_0 = 2` double resonance and local rational twins).
- *Conditional on provisional `L13653` (proofs unreleased):*
  [[theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/_index|L13685 (tier 0)]]
  and its positive-summand `(rho + 1)`-term + adaptive upgrade
  [[theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/_index|L13701 (tier 0)]]
  prove an all-window gap floor `(1/3 - o(1))(log_2 log_2 N)/(log_2 log_2 log_2 N)`
  (`3/10` at entrance `C = 3` and `N_0 = 2^(2^(10^4))`, and sub-2
  non-contracting entrance `C = alpha + 2 eps`), an all-orbit (zero
  `H1`) gap floor `> (7/20)(log_2 t)(log_2 log_2 t)/(log_2 log_2 log_2 t)`
  (`0.3521880375...`), and a linear-slope `alpha + eps` bounded-gap
  stopping-time ceiling with sub-2 witness gap floors
  ([[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_index|L13702 (tier 0)]]);
  the `c log_2 N` gap floor, `(G2)`, fixed-entrance `(MG_r)` (`r >= 2`),
  and linear `(LF)` remain open (`L13706`).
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

**Standing.** `(MG_1)` at fixed entrance `10` (`L13600`) and
`k`-dependent `(MG_k(C_k))` (`L13599`) are proved (tier 0), and
cone-clause height floors are proved for overlap `r >= 3`,
piecewise-periodic, automatic, Sturmian, `k`-bonacci, and Baum–Sweet
words (`L13602`–`L13606`, `L13614`–`L13615`). The general gap floor
at any entrance, `(G2)`, fixed-entrance `(MG_r)` for `r >= 2`, and
the unrestricted cone clause remain open, while `L13616` closes
simultaneous Dirichlet grids, all-good-octaves counting, and gridless
degree-1 Padé against `Theta((log_2 t)^2)`. The page of barriers has
what each kind of input gives: sizes four gaps, the height alone no
more than eleven, and the real size with the inequality
`Y >= 2^(v_2(Y))` no more than five.

**Why it is not the linear floor.** (LF) counts even terms, and the
gap floor counts blocks of them, by a logarithm. The pages on gap
counts and on equivalent forms both say that it is another statement,
and the page on the cone clause says that the clause is not known to
give (LF).

## 4. Cycles: what is on file besides L526 itself

- **Circuits.**
  [[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627 (tier 0)]]
  slashes
  [[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0)]]'s
  constant by `9.06x` via two-profile `3`-adic conservation to
  `C in (5.40322, 5.40323)`, giving `m > (ln K)(ln ln K)/(C + delta)`
  for large `K`, forcing `ln K < m ln(log_2 3)` for all `ln m >= 45`
  (versus `ln m >= 159` in `L13550`), and yielding the universal orbit
  even-step floor `liminf E_t / (ln t ln ln t) >= 1/C > 0.18507`;
  [[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749 (a), (b) (tier 0)]]
  proves the effective circuit floor `m > (21/10) ln K` unconditionally for
  `m >= 92` (and for all nontrivial positive cycles conditional on Hercher
  Theorem 23), sharp arbitrary-subset concentration forcing
  `max_i a_i < 0.264 K` under bounded descents `b_i in {1, 2}`, entropy and
  variance floors, and `F_1 > (2n)^802`; and
  [[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|L13750 (a), (b) (tier 0)]]
  collapses `L13627`'s one-circuit profiles via exact LTE, survives arbitrary
  ternary carry cancellation to prove `F_(12/5)(2) <= 19,571,569,585,630`
  (`< 1.96 * 10^13`) via Evertse–Ferretti Theorem 8.1, and slashes the
  sub-exponential dominance threshold for `ln K < m ln(log_2 3)` from
  `ln m >= 45` down to `ln m >= 23` (`m >= 9,547,073,247`);
  [[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760 (tier 0)]]
  proves zero-import elementary four-trough `a_1`-canceling transport at rate
  `57/40 = 1.425` (exact certified-graph spectral rate `1.424623323407...`,
  restart `< 20018.78`)
  on every positive integer orbit down to `x_0 = 1` plus the scoped
  `62 -> 138 -> 62` alternating cut `< 1.39958`;
  [[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761 (c), (d), (e) (tier 0)]]
  certifies 40 rise rows and proves unconditionally from `L3`, `L328`, and
  `L13760` alone `m >= 60`, universal global dominance `m > 2.77 ln K` (giving
  `ln K < m ln(log_2 3)` for **every** nontrivial cycle), asymptotic
  `m > 2.82 ln K - O(1)`, and bounded-even-gap `< 0.261395`;
  [[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|L13762 (tier 0)]]
  certifies `m >= 138` conditional only on Barina `F_71` and Rhin `L328`
  (pinning the `m = 138` open relaxation at `(73, 74]` / `p41`);
  [[theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/_index|L13763 (tier 0)]]
  treats arbitrary-cofactor two-run competition (`e = 2` lossless, `e >= 3`
  gaps up to `12`, density-1 `M_1(N) >= N + d`, fixed `t = 5` competitor,
  `t = 1, e >= 3` Hensel family); and
  [[theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/_index|L13764 (tier 0)]]
  proves the upper-relaxation barrier and 278-phase unrestricted frozen-height
  optimality kill-gate (`Lambda < 2^(-100)`), separating upper-only numerical
  profiles from `L13578`'s lower product cut;
  conditionally on the shape of the gaps, Entry 3 has the squared
  logarithm.
- **The margin and non-local phase floor.**
  [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|`n ln 2 - K ln 3 > 2^(-53) K^(-25/6)`, and so a least element below `(2^53/3) K^(31/6)` (L13505 (b), tier 0)]];
  [[theory/g0_cycles/L13496_collective_cycle_margin/_index|under the verification below `2^68`, the margins `n - K log2 3` of all nontrivial cycles sum to less than `1/4` (L13496, tier 1)]];
  [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (tier 0)]]
  removes the `2^68` verification hypothesis from `n = ceil(K log_2 3)`
  via a self-contained mod-`2^16` descent sieve (`1 <= x < 2^24`) and
  an 8-multiplier absorbing-barrier certificate (`sum eta_C < 0.99254 < 1`,
  `K >= 12276` unconditionally), sharpens `(H68)` to `< 4/25 < 1/6`
  and `(H71)` to `< 1/7`, and lifts `L13583` (`beta = 9273/10000`,
  further upgraded to `9219/10000` by `L13632`) to the union of all
  nontrivial cycles (flat-cycle decay exponent `> 1/176`, and
  `> 1/152` under `L13632`);
  [[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_index|L13745 (tier 0)]]
  couples uniform circle phase to rotated regular `k`-grids with exhaustive
  descent on `[1, 23 * 2^20]` (`3,145,728` odd seeds in `[17 * 2^20, 23 * 2^20]`),
  proving every odd cycle state exceeds `24,117,248`, raising the unconditional
  reduced-cell floor to `k >= 14,271` (`p >= 22,619`), and lifting linear
  `DEN` thresholds to `109.00` / `535.20`; and
  [[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749 (b4), (d) (tier 0)]]
  proves `F_1 > (2n)^802`, caps multiplicity at `g < 1250` on `(22619, 14271)`,
  lifts the unconditional linear `DEN` acceptance threshold to `> 850` (from
  `(d1)` and `L13628(1a)`, with `L328 (tier 1)` on the tail `k >= 190,537`),
  and identifies the cost-optimal two-band hole
  `H_* = [4Z/3, 53Z/36] U [3Z/2, 2Z]`; and
  [[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761 (a), (b) (tier 0)]]
  certifies self-contained mod-`2^15` descent through `1,450,000,000`, lifting
  the unconditional reduced-cell floor to `k >= 79,335` (`p >= 125,743`,
  `g <= 120,686` at that cell), linear `DEN > 3,611` (tail `> 9,408`), and
  base conductor `2^p - 3^k > (2N)^3610`.
  [[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms reports the margin as a number of even elements beyond the share `c_0`, and says that a lower bound for it that is uniform over the cycles is the finiteness of the set of cycles again, with no proof on file]];
  a second reader confirmed that the formula stands.
- **Circular factor complexity, denominators, and `L8138` excess clearance.**
  [[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_index|L13629 (tier 0)]]
  pairs circular factor-complexity ceilings with `L13628`'s
  unconditional `K >= 12276` floor to exclude Sturmian/Christoffel
  (`K <= 180`), `p_w^circ(m) <= (8/5) m + 1` (`K <= 2745`), and
  bounded-discrepancy cycles without external verification.
  [[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575 (tier 0)]]
  proves the master `g`-free repeat-discrepancy floor
  `q(w) > 2^(l_sep(w)) / H(w)` with linear floors for low-complexity
  and Hamming-`2r` balanced words;
  [[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576 (tier 0)]]
  closes all-levels (`j >= 3`) Christoffel unit-seam perturbations
  (`r in {1, 2, 3}`);
  [[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index|L13577 (tier 0)]],
  [[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|L13739 (tier 1)]],
  [[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_index|L13740 (tier 0)]],
  and
  [[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749 (c) (tier 0)]]
  establish the signed dual-lattice `l_1`, support-`<= 6`, inhomogeneous
  Kummer ideal, primitive Parseval, and nonbase-cancellation stratum maxima
  (through `d = 44,835,377,399` at `(260, 164)`) obstructions on `DEN(c, C)`;
  and
  [[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|L13751 (tier 0)]]
  proves non-circular `L8138` floor-word bounds `J_y(D) <= y(3y + 1) 2^D` and
  `O_D(y^1.9273)` (`L13583`; `1.949956` elementary), density-1 clearance
  through `c log_2 k` (`c < 1.0784`), uniform intermediate-window clearance
  (`C < 0.23527`), restricted-head pair count `O(M^0.081704...)` for
  `y <= M^(5/3)`, all-cycle pair count `O(M^(25 nu / 6))`, unconditional
  two-total equivalence
  (`y >= 2^319`), six `2^32` empty-strip horizons, and the first ordinary
  floor violation `(61, 34, 63)` and the deep witness `(5, 582, 3743559068799)`
  (`14.1062...` bits); and
  [[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_index|L13765 (tier 0)]]
  upgrades `L13751` to sharp `y >= 2^53` two-total equivalence and elementary
  ballot clearance `E_y(D) <<_y 2^(h D)/sqrt(1 + D)`, extends `L13739` to
  growing signed support `floor(sqrt(n / (256 ell)))` (`3,426` at
  `n = 114208327604`) with zero-import `log_2 q = n - (7/6 + o(1)) n^(2/3)`
  on cycles that obey the `1.46`/`L13760` envelopes, and upgrades `L13740`
  to `L13505`-free unit-valuation `DEN > 756.1656` at `(20511, 12941)` with
  matched-cell `(27, 17)` Padé negative controls.
- **Unconditional prime support.**
  [[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|L13703 (a) (tier 0)]]
  proves unconditionally (from `L3`, `L77`, `L328`, and `L13628`) that
  every nontrivial positive `T`-cycle obeys `omega(C) >= 3` and that
  `omega(C) = 3` forces `p in {5, 7, 11}`, `q <= 31`,
  `r <= 6,145,850`, and `R_C < 2.16 * 10^8` (giving unconditional
  finiteness for `omega(C) = 3`; the elementary barrier sits at
  `omega(C) = 4`).
- **Unconditional ternary-energy, correlated-spread, full-window, and
  Route 33 cycle breakthroughs (`L13712`–`L13716`, zero Alpöge
  premises).**
  [[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712 (tier 0)]]
  proves unrestricted binary cycle counting
  `N_bin(H) <<_eps H^(1.89524771751495 + eps)` (`< H^(1.90)`), sub-`1/2` raw
  CRT `S(k, k) << 3^(0.498447 k)`, all-alphabet odd-spread subcubic
  counts through `R = 78.9` and subquadratic through `R = 8.87`, and
  direct forward ternary caps `3/4/5/infinity` without `L13533`;
  [[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713 (tier 0)]]
  lifts large-period all-alphabet spread to `S > 2.8464` (Wu–Wang) and
  `S > 2.8419` (`L13505(b)`), individual-denominator moments to
  `d_2 >= 3503/2159`, `d_3 >= 237804/118745`, and zero-import explicit
  `d_2^fin >= 311/194`, and all-period `K >= 2` spread to `S > 2.68179`;
  [[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714 (tier 0)]]
  proves zero-import full-window all-alphabet `S > 3.83525` through
  `2^16777216` (`9,797,952`-digit CF, `C = 21`), ceiling-breaking
  `S > 3.836307` on `[2^16777215, 2^16777216]`, `z > 2^72`, binary
  eightfold `X > 8 z` on `2 <= K <= 2^83`, and binary sixfold
  `S > 6.38722` (`X > 6 z`) on `2^7873878 <= K <= 2^16777216`
  (`S > 6.38727` from `2^14746735`);
  [[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index|L13715 (tier 0)]]
  proves zero-import pointwise multi-cut equal-weight block denominator
  floors (with `q(w) > 2^l` in `(a1)` for two distinct blocks `b = 2`
  differing by one adjacent swap `01 <-> 10`), moving-modulus almost-all
  `log_2 q(w) >= log_2 Delta - eps n`,
  and explicit global exception counts for fixed-`r` motif runs; and
  [[theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/_index|L13716 (tier 0)]]
  drives arbitrary-spread `{110, 10}` cycles below `H^(9/10)`
  (`H^(0.899165686044 + eps)`), proves superlogarithmic comparable-flank
  Route 33 (`r = o(log n log log n / log log log n)`), and certifies
  exact 332-bit Route 33 valleys and `> 247` trillion disjoint adjacent
  swaps.
- **Provisional conditional Alpöge cycle frontier (proofs unreleased).**
  Conditionally on provisional imports `L13637`, `L13653`, `L13655`,
  `L13639`, and `L13645`:
  [[theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/_index|L13680 (tier 0)]]
  effectivizes `L13499` (where optimal block-splitting
  `r_opt(m) ~ (ln m)/(3 ln ln m)` gives `ln K <= (6 ln Q + o(1)) m (ln ln m)/ln m`,
  losing by `Theta(ln ln m)` to unconditional `L13627`'s `5.4033 m / ln m`,
  while direct 1-shot `r = m` excludes only `m << (ln ln K)/ln ln ln K`);
  [[theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/_index|L13681 (tier 0)]]
  discharges `L10347` and `L10321` at `n = 5` (leaving finite boxes
  open);
  [[theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/_index|L13693 (tier 0)]]
  and
  [[theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/_index|L13704 (tier 0)]]
  prove effective finiteness of few-circuit `3x + d` and bounded-`q` cycles
  and of all primitive `m`-circuit `3x + d` cycles over small-radical shifts `rad(d) <= d^theta` (`theta < 1`, unbounded
  primes; sharp at `theta = 1` via `d = 2^n - 3`);
  [[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|L13703 (b)–(c) (tier 0)]]
  proves arbitrary-circuit cycle radical, smoothness, geometric-mean
  radical, and peak-drop floors; and
  [[theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/_index|L13705 (tier 0)]]
  proves zero powerful `2^n - 3^K` for `n >= n_pow`, linear
  `P^+(2^n - 3^K)`, and exact rank-2 hit-lattice prime densities
  (`921/1456`, `71/208`, `0.282951...`). Both `DEN(c, C)` and
  arbitrary-circuit `L526` remain open behind five independent walls
  ([[theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/_index|L13698]],
  [[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|L13706]],
  tier 0).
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
- **Rational cycles with every quotient at least 1 (settled).**
  [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578 (tier 0)]]
  proves unconditionally that primitive `(V2)` positive rational
  cycles exist for every `m >= 1` with
  `K/(S_m log_2(x_min + 1)) > 0.28`, and under `L328` attain
  `>= 1 - 100/m -> 1` for every `m >= 650`;
  [[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_index|L13579 (tier 0)]]
  certifies the complete finite classification across all periods
  `n >= 1` for `m = 1, 2, 3, 4` under `L328` (`1, 5, 35, 1833`
  primitive cycles, max `(K, n) = (41, 65)`).
- **The cells on the card of L526.**
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|Its roadmap lists the corner cell at 92 circuits and the band above it]];
  [[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509]]
  and
  [[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0) treat 92 to 98 circuits, conditionally on two published statements]],
  beside
  [[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761 (tier 0)]]
  (`m >= 60` unconditionally from `L3`, `L328`, `L13760`) and
  [[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|L13762 (tier 0)]]
  (`m >= 138` conditional only on Barina `F_71` and Rhin `L328`), the second
  covering 92 to 98 circuits under another hypothesis.
- **Primes of the denominator (reported).** The page of rational
  controls reports that the denominator of a cycle with one run can
  be taken prime to any finite set of primes above 3, and has a
  report, not derived there, of cycles of positive rationals whose
  denominator is prime to every prime of a given finite set and for
  which `n - K alpha` is positive and tends to 0.

Route 3 on
[[research/kills_and_linear_floor/next_steps|the page of proposed next steps]]
proposes an inhomogeneous divided-power / twisted-Gram approach to
coprime `DEN(c, C)` alongside `L13627`–`L13629`.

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
- [[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]],
  [[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_index|L13620]],
  [[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621]],
  and
  [[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|L13622 (all tier 0, zero imports)]]:
  Hoeffding-sharpened two-sided divisibility shatters the `O(d^2)`
  plateau barrier to `Omega(d^3)` bits (`H >= (alpha^3/486 - o(1)) d^3`)
  on all but `exp(-Omega(d))` of plateau words, proves unconditional
  partial-tube exclusion for Theorem A up to linear spread
  `Delta/d <= 1016/10000` and `24.96%`–`34.62%` wild corruption
  (`C_chain = 2.507486...`), and certifies an 81-entry Lyapunov vector
  slashing clearance thin-set and uniform density error to
  `9764/10000` and `9769/10000`. Wildly oscillating non-tube plateau
  words form the open residual.
- *Unconditional `L527`, `log_depth_case`, ODE/hypertranscendence, and
  de Bruijn advances (`L13725`–`L13730`, zero Alpöge premises):*
  [[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725 (tier 0)]]
  upgrades `L580(b)` to unbounded wild-prime `W`-hop return finiteness
  (`c_0 < 2 - alpha`) and proves uniform-in-`k` two-sided `H1` rigidity
  `<= 49.8235426128...`;
  [[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|L13726 (tier 0)]]
  proves differential transcendence of `F(X)` on zero-lower-density
  orbits, formal algebraic independence of dilates `F(X^(K_j))` on not
  eventually periodic orbits with `R < 1` and exclusion of every explicit
  rational first-order ODE on all not eventually periodic positive-integer
  orbits, integer-tail `O(r^(d + 2))` (`P in Z[...]`, `R < 1`) /
  Mahler `U_d` ceilings, and a 250-run literal certificate
  `H > 2^3737852`;
  [[theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/_index|L13727 (tier 0)]]
  slashes `H1`-only occupation (standard `T`, `b = 1`) below `0.60` to
  `O_orbit(X^(147/250))`, cuts unrestricted critical `10/7` crossing
  (standard `T`, `b = 1`) to `< 186/125` (`< 0.794` two-run, `< 1`
  15-colored), and excludes all unbounded `k`-regular raw valuation
  tapes at slope `10/7` (`3x + b`, `b in {1, -1, 5}`);
  [[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_index|L13728 (tier 0)]]
  breaches the `50%` wild-corruption barrier (`42.03%` high phase,
  `46.96%` stabilizing, all arbitrary-cut two-piece tubes +
  random-halves no-go), establishes Blaschke–Hankel rigidity and moving
  piece exclusions (`53/52`, `25/23`, `74/73`), and proves the exact
  sharp `1/120` 10-cut threshold;
  [[theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/_index|L13729 (tier 0)]]
  constructs optimal `M/2 - O(M log m / m^(1/4))` low-discrepancy de
  Bruijn families, an all-order `m >= 1` local rule with `H_0 > 3 M`,
  unbounded Ford `g_m` bounds, birthday-scale TV laws, and live Ford 29
  and Canonical Split 26 certificates; and
  [[theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/_index|L13730 (tier 0)]]
  certifies depth-15 unrestricted `H_0 > 1350` (all `2^512` words, both
  signs), continuation-qualified (`>= 78`-step / full-word) 43-bit
  uniqueness (`< 2^(-204)`), `> 2^195` order-9 cycles (and locked-Ford
  onset on `3 <= q <= 9`), complexity-free poly-time additivity encoders,
  and general-depth `d >= 8` cyclotomic (`k >= 2`, no `M/2` half-turn
  period) and three-class feedback exclusion.
- *Unconditional `L527` headroom, complementary-pair, and irregular `H1`
  advances (`L13743`, `L13747`, `L13748`, `L13750(c)`, `L13754`, `L13755`,
  zero Alpöge premises):*
  [[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|L13743 (tier 0)]]
  proves effective weighted Matveev linear headroom `max(1, H, H') >= L > 2^(-48) Z`
  on positive-clearance stretches (`2 G <= 3 d'`) and all ordinary hops
  (`L > 2^(-104) Z`), Bugeaud–Laurent Theorem 3 source-only
  `ln max(2, m) > 2^(-48) d` on ordinary hops with `d' >= d/2`, the sharp
  `c < log_2 3` fixed-`W` ordinary-hop return finiteness threshold upgrading
  `L13725(b)`, and `W1`–`W4` exclusions;
  [[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_index|L13747 (tier 0)]]
  proves the uniform complementary-pair height floor
  `max(log_2 M, log_2 M_tilde) >= (3 n^2 + 61 n)/16 - C_*` for every binary
  sequence `b in {0, 1}^N` via Väänänen–Wallisser Satz;
  [[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|L13748 (tier 0)]]
  establishes fixed-denominator symbolic drift exclusion of a
  dimension-`0.576850...` `H1` family, expanding positive-cone certificates sharpened to `1,880` /
  `5,522` bits, adversarial slow-escape rank plateaus (`S_N -> infinity` yet
  `S_(e_k + 1) < f(k)` i.o.), and geometric irregular `H1` exclusion of every
  signed rational;
  [[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|L13750 (c) (tier 0)]]
  pins sharp double-spike valley rigidity (`alpha + beta > 1` for
  `2^b <= z^eta`, critical line `alpha + beta = 1` populated, `alpha > 1` for
  unrestricted `b`);
  [[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_index|L13754 (tier 0)]]
  proves zero-import two-prime determinant irrationality for pair periods
  `1..8` and perturbed-ramp periods `<= 17`, `5^k`-flipped nonperiodic
  exclusions, affine-block iff balance, and near-critical plateau exclusions;
  and
  [[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|L13755 (tier 0)]]
  proves full Hausdorff dimension `3/5` exponential-growth irregular `H1`
  exclusion (`d_(i+1)/d_i >= r > 1`), the zero-import raw-row threshold core,
  adapted Padé forced `v_3(X/G) = J` and diagonal-dominance real bounds,
  constructive Gauss 2-cut next-bit witnesses, and slow-growth linear/polynomial
  long-gap `H1` exclusion (`G_i = d_i, o_i <= d_i/4`); plus
  [[theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/_index|L13766 (tier 0)]]
  (zero-import `A <= 1/50` divergence kill, `A <= 1/4` + monotone depth kill,
  mixed `H1` clock-variation bands, `L13755(a3)` `> 23%` cofactor floor, local
  ramp floors, and Evertse-free `L13748(a)` for `B < 1.6622868846...`),
  [[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767 (tier 0)]]
  (hypergeometric Padé at `z = -8, 9` with defect-2 Kummer divisor `D_N`,
  `1.55478` prime-free / `1.4409` Chebyshev A arbitrary-orbit growth,
  simultaneous `W1`–`W4` headroom `0.065 d`–`0.668 d`, and `0.891 < 1`
  vanishing-cofactor limit at `v_i = 1`), and
  [[theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768 (tier 0)]]
  (two-hop differencing bridging `[0.46, 0.60]` through `L13743(a1)`: `0.56`
  divisibility / `0.58` prime-free Padé / `0.60` BKLNW Cor 2.1 + Sch 76 Thm 6*).
- *Conditional on provisional `L13653`, `L13675`, `L13676`, and `L13649`
  (proofs unreleased):*
  [[theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/_index|L13682]],
  [[theory/g1_tower/L13691_effective_t23_spacing_lemma/_index|L13691]],
  [[theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/_index|L13692]],
  and
  [[theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/_index|L13690 (all tier 0)]]
  make `L580`/`HEIGHT-CUTOFF` and the `T = {2, 3}` Spacing Lemma
  `d_sp(c)` (zero `rad(m)` dependence) effective, exclude constant-bank
  free-gap recycling on every divergent positive orbit, and establish
  sub-exponential `H1` tower growth `< 7.68 r ln ln r / ln r` together
  with a two-sided `L13633` running-orbit sandwich. Theorem A on
  `log_depth_case` still sits inside that sandwich and remains open
  (`L13706`).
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

- **Bands of width eight and `H1` residence.** Proved at widths 4 and
  5
  ([[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503]],
  [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504]],
  tier 1); at width 8 and arbitrary fixed width `W > 1` under `H1`
  ([[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (tier 0)]],
  [[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|L13586 (tier 1)]]). On `H1` residence without width restriction,
  [[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]],
  [[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612]],
  and
  [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633 (all tier 0)]]
  prove unconditional residence `<= 5711/10000` (window maximum above
  `7/4`), sublinear-run residence `<= 557/1000` at `a_0 = 2/5`, and
  `<= 4999/10000 < 1/2` at `a_0 = 541/1250 = 0.4328`, while
  [[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|L13587]],
  [[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588]],
  and
  [[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|L13731 (all tier 0)]]
  pierce `1/2` down to `(5/7) s* = 0.412036...` on genuinely sublinear
  `K(B) -> infinity` sawtooth rows (removing the fixed-`K` height
  obstruction of
  [[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_index|L13613 (tier 0)]]
  for this structured start count — `L13613` holds only vacuously under
  `L13612`'s `forall eps > 0` height-flatness, while orbit-level
  residence requires a separate positive-share theorem — tightening
  `L13633`/`L13634` to `(0.432511..., 0.432713...)`, and locking all
  separated fixed-pattern architectures at `0.555421...`), while
  [[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/_index|L13736 (tier 0)]]
  pins the realizable hybrid `L13587` threshold to exact interval width
  `706187 / 10^15 = 7.06187 * 10^(-10)` (`0.113025579` versus
  `0.113025578293813`) and proves physical-bin merger rigidity for
  `q/B > 2` under prefix strip flatness `|alpha a_i - i| <= w = o(B)`.
  With no height hypothesis and no Subspace theorem,
  [[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_index|L15009 (tier 0)]]
  proves a residence exponent below `1/2` for every divergent `H1` orbit with
  `limsup G_r/b_(r+1) < mu* = 1.2141918...`. Here `b_r` is the depth at
  the r-th pd anchor, a present-dominated time that starts a run of odd
  values, and `G_r` is the stretch from the even exit of that run to the
  next pd anchor; `H1` alone gives only `limsup G_r/b_(r+1) <= 3/2`.
  On width-8 passes without `H1`,
  [[theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/_index|L13591 (tier 0)]]
  excludes shifted agreement (`< 0.499445... < 1/2` across
  `|t| <= floor(0.54 n)`), and
  [[theory/g2_divergence/L13617_parametric_fixed_lag_return/_index|L13617]],
  [[theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/_index|L13618]],
  and
  [[theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/_index|L13635 (all tier 0)]]
  upgrade fixed-lag returns to `omega = 10000/19219 > 13/25` and
  `tau = 14219/19219 < 37/50`. Separated norm schemes are closed by
  [[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|L13590]]
  (`> 0.537610...`),
  [[theory/spine_potential/L13610_g_group_joint_projection_floor/_index|L13610]]
  (`0.555421...`), and
  [[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634 (all tier 0)]]
  (`0.556732...`, `a_tilt* = 0.432500...`), and
  [[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_index|L13589 (tier 0)]]
  forces `B_0 > 1433` in `L13495` section 8. What remains open:
  a coupled sub-`1/2` bound on `count_of_centers` Statement 6 without
  `H1`, or on sublinear-run `H1` stretches down to `a_0 = 2/5`.
  Conditionally on provisional `L13653` (proofs unreleased),
  [[theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/_index|L13679]],
  [[theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/_index|L13683]],
  and
  [[theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/_index|L13690 (all tier 0)]]
  effectivize `H1`/width-8 residence and prove sub-exponential `H1`
  tower growth `< 7.68` (with local 1-hop `[e_s, c_(s+1))` realizations
  in `L13706(b2)`), while
  [[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_index|L13689 (tier 0)]]
  proves `L13654` cannot break `L13590`–`L13634`.
  [[research/g2_divergence/band_residence/_index|The folder on residence in bands keeps the remaining reports]].
- **The two-block classes.**
  [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]],
  [[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400]],
  and
  [[theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality/_index|L1206]],
  all open in general: no positive integer has its parity word in
  `{110, 101}^infinity`, in `{1101110, 1110110}^infinity`, or in the
  two-block language of `L1206`.
  [[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|By L10297 (tier 0) L528 would exclude both `L9960` and `L9400`]].
  Seven proved tier-0 claims
  ([[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_index|L13592]],
  [[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]],
  [[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|L13594]],
  [[theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/_index|L13605]],
  [[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|L13623]],
  [[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|L13624]],
  [[theory/g2_divergence/L13625_padic_order_one_mahler_two_block/_index|L13625]])
  exclude all quadratic, single-run, double-run, rank-1 `b`-Mahler,
  stammering, linear-complexity, multi-gap (`liminf I_(k+1)/I_k > 1`),
  and missing-digit Cantor-fractal words simultaneously across all
  three open targets, leaving arbitrary non-stammering bounded-run
  words behind the Mahler-`3/2` / Furstenberg barrier. Unconditionally
  (zero Alpöge premises),
  [[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722]]
  and
  [[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_index|L13723 (tier 0)]]
  push `L9960` counting to zero-import `N(X) << X^(31984/100000)` and
  tapered `N(X) << X^(277809/10^6)` (against architecture floor
  `2775/10000`), prove power-law centered exceedance above `B_D`
  (`n^(-C_*)`, `C_* < 1/11`), exclude joint-limit `d, e -> infinity`
  linear-complexity / exponentially growing morphic tapes (`(a)(1)`),
  exclude fixed-macro `8 h_(i+1) = 9 h_i + s_i` linear-complexity and
  exponentially growing morphic tapes via Schlickewei (`(b)(1)`),
  exclude `J = 100` block-Toeplitz morphic slopes, and tighten the
  uncountability bracket to `[36/145, 496309/10^6]`, while
  [[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_index|L13746 (tier 0)]]
  and
  [[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753 (tier 0)]]
  exclude maximal-complexity `2^ell` two-word tilings evading `L9971`,
  `89.27%...`-free-digit fixed-suffix `9/8` macro blocks, and aligned `L10265`
  depth-2 words, while tightening the effective `9/8` Dubickas exceedance
  window to `[N, N exp(O(log* log N))]`. Conditionally on
  provisional `L13653`, `L13650`, `L13651`, `L13666`, and `L13667`
  (proofs unreleased),
  [[theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/_index|L13684]]
  and
  [[theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/_index|L13694 (tier 0)]]
  add effective single-index rational and algebraic transcendence
  measures and effective Skolem template decidability, while zero-entropy
  bounded-gap switch words outside `L13624(a)(ii)` (`L13706(d)` item 6)
  and arbitrary positive-entropy words remain open.
  [[research/g2_divergence/growth_ceiling_l984/floor_by_constant|A page reports that the linear floor with a constant above `1/3` would exclude both, and with a constant above `2/7` the second]];
  a second reader confirmed that it stands.
  [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin|The research page of the second class poses, for each pair of blocks, an open statement that would exclude its infinite positive paths: infinitely many cuts are disjoint]].
  [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin_cut_tests|A page beside it reports three counts that are large at every large cut that is not disjoint]]:
  residues whose continued fractions have a convergent from below
  before a large digit, a cube of sums in a set of integers, and
  small gaps on circles. No upper bound for a count is known, so no
  cut is shown disjoint there.
- **A ramp with no structure.**
  [[research/g2_divergence/growth_ceiling_l984/surviving_class|The page on the surviving class records that the ramp perturbed by the Thue–Morse sequence is open]];
  [[theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/_index|L13598 (tier 0)]]
  proves that its auxiliary series has an infinite-dimensional
  `{T_1, T_2}`-orbit over `Q(Q, z)` and satisfies no nontrivial linear
  `Q^2`-difference equation, extended to a four-way quantitative
  obstruction across `L13650`, `L13651`, `L13653`, `L13674`, and
  `L13666`–`L13667` in
  [[theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/_index|L13694 (tier 0)]];
  unconditionally,
  [[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_index|L13747]],
  [[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_index|L13754]],
  and
  [[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|L13755 (all tier 0)]]
  prove the uniform complementary-pair height floor, zero-import pair periods
  `1..8` and perturbed-ramp periods `<= 17`, `5^k`-flips, nonexistence of
  scalar binary Mahler / linear `Q`-difference equations for `G_Q`, and the
  forced `v_3(X/G) = J` Padé and `K_l(w + 1) = o(i)` multi-row obstructions on
  Thue–Morse (leaving individual Thue–Morse irrationality open).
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
- [[research/consequences_of_joined_claims|A page that joins claims derives the same equivalence with a claim on file in place of the outside premise]]:
  [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133 (tier 0) gives a positive natural density to every nonempty set that holds x exactly when it holds `T(x)`]].
  That derivation is author-recorded.
- *Unconditional `pair_kernel`, Krasikov–Lagarias, `moving_scale_hubs`,
  and `M(17/16)` advances (`L13732`–`L13735`, zero Alpöge premises):*
  [[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|L13734 (tier 0)]]
  extends pointwise `pair_kernel` cancellation on `c = +-1` to linear
  lags `lambda < (1/2) log_2 3` via Evertse–Schlickewei (2002,
  Theorem 3.1; implying Evertse Ch. 9 Thm 9.2), proves unconditional
  Vandehey-free (`s14.1`, no `L1150`) effective zero-Subspace-Theorem
  shift-RMS word-state TV cancellation across all `lambda < K_* - 1`
  with logarithmic defect sum `O_K(p log(2 k))`, pins exact postcritical
  high-component survival
  `2^(-k) U^high_(k, H(C))(k^D) asymp_C k^(-1/2 - C^2/(2 C_*^2))` on
  `c = +-1` (nonsummable through `C_*`), and establishes log-free
  `O((1 + ell)^(-1/4))` fair branch gradients and arbitrary-schedule
  fertile-head criteria for `L315`;
  [[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_index|L13732 (tier 0)]]
  proves superpolynomial KL deficit `1 - gamma_k << k^(-1) exp(-b (ln k)^2)`,
  zero-import KL ladder through level 22 (`gamma_21 in (0.92032, 0.92033)`,
  `gamma_22 > 0.92465`), and five uniform fast-clock floors;
  [[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_index|L13733 (tier 0)]]
  proves `L5975 => L529 <=> [exists dyadic R_j -> infinity : A(R_j) = o(R_j^(7/4))]`
  (noting literal `L5975`'s `o(R_j^(45/32))` is strictly stronger by
  `11/32`) and localizes an `Omega_w(R^(7/4))` post-handoff charge in
  blocks starting above `c_w R^(alpha_*)` and finishing after
  `tau log_2 R` shortcuts (`tau < tau_*`); and
  [[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_index|L13735 (tier 0)]]
  proves all-interval `M(17/16, 3.6419, < 1/256)` and zero-import
  `M(17/16, 2.9185, < 1/256)` alongside anchored `8/5` and critical-shell
  cutoffs.
- *Unconditional global `L529`, full-Collatz reductions, UAC, odd-class LP,
  sink-pair gates, and Syracuse/Dirichlet balance (`L13744`, `L13756`–`L13759`,
  zero Alpöge premises):*
  [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (tier 0)]]
  proves linear one-edge component mass per fertile root (`s_2(2^k, B(k)) = o(2^k) =>`
  full Collatz), simultaneous-time pair fusion `O(sqrt((1 + ln(1 + h))/k))` on
  `c = +-1`, full-family equivalence of block-coverage, `6 k`-hit, and
  pool-entrance gates, and the `s14` omitted-branch-`13` obstruction;
  [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (tier 0)]]
  proves zero-import Uniform Absolute Continuity of untimed physical
  first-entrance laws on `3x + 1`, `3x - 1`, `3x + 5` (all `D > 0`) and timed
  `5x + 1`, pointwise ceilings `k^2/M` and `k^2/[M(log k)^B]`, ternary
  `O_A(k^(-A))` descent, quinary `e^(-c_0 k)` nonentry, a 96-row four-map
  census, cofinal half-annulus equivalence via `L13709(c1)`, and timed converse
  via Tao Proposition 1.11;
  [[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|L13757 (tier 0)]]
  proves the corpus-only universal odd-residue-class full-Collatz reduction
  (untimed and clocked `c > (2 - log_2 3)^(-1)`), zero-import exact rational
  LP brackets `X^0.863` at 1-step `3^13` (all three ternary carries),
  `X^0.845` at 2-step `3^11`, and `(0.464, 0.465)` at `5^9`, ternary limit `1`
  via `(83)`, the quinary Haar ceiling `beta = 0.650918...`, and retarded
  `< 3/4, < 1/2` / anchored `O_k((1 + log X)^k)` barriers;
  [[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_index|L13758 (tier 0)]]
  proves floor-tiered no-divergence gates (`P_sink = o(X^1.68)` /
  `max W = o(X^0.84)` via KL or `L13757(b2)` without Lau, deep arrival
  `c < 2.979492...`, `21/32` via `L5432`, linear via `L13709(c1)`) and
  fixed-anchor equivalence `(5)`, zero-import small-boundary localization
  `O_eta(X^(1 - d_eta))` and shallow loads `< 5.897423... k`, clocked
  `0.087 k` / strict `0.14 k` `o(X^1.04)` square sums, Haar rate
  `0.633971...`, and the internal Cheeger wall via `13 -> 5`, sharp
  `h(C_1(X)) = Theta(1/X)` relative to `L13709(c1)`'s `entropy_route`
  sections; and
  [[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|L13759 (tier 0)]]
  proves zero-import elementary exponential decay `(2/3)^(r/2)` (`p = 3`) and
  `(8/9)^(r/2)` (`p = 5`) for quadratic and multiplicative Syracuse phases
  closing `L1166`, the Gauss counterexample, sharp single-row deficit
  `(4)`–`(5)`, positive ternary kernel ceilings `kappa_2 < 0.046522`,
  `kappa_3 < 0.051016`, `kappa_4 < 0.054488`, quinary `m^(-1/2)` barrier,
  `p = 139` full-group 17-cycle, exact Dirichlet transfer with finite
  positive-dual / full-rank `Q - P_N(s)` barriers, and unconditional
  zero-import Component Balance `(9)`–`(11)`; extended to arbitrary moduli by
  [[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769 (tier 0)]]
  (elementary full-horizon ballot counting `W_m asymp 2^(alpha m) m^(-3/2)` +
  quantitative all-moduli physical transport `O_(a,b)(ord_m(2) log(2 m))`,
  mirrors, and `5x + 1` transport) and
  [[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|L13770 (tier 0)]]
  (universal all-moduli `L13707`/`L13757` transfer without Mazur, ballot-saved
  bidirectional single-AP `L13756` UAC, `L13758` AP sink gates
  `P_A >> X^1.726` / `c < 3.0315417658...`, same-box `P_A = o(X^2)` equivalence
  & clocked `(log X)^(-3/2)` endpoints, odd-moduli `L13759` transfer/rank/balance/
  mixed `3^n` decay, and `L13741` AP moments & CRT escapes).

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
the lines read has a proof of the general gap floor at an entrance, of
`(G2)`, of fixed-entrance `(MG_r)` for `r >= 2`, of the unrestricted
cone clause for every candidate at a height, or of a deterministic
entry inequality for every wildly oscillating plateau word. Entry 7
was not searched for: its standing is that of the one page cited. The
library was not searched, and no search of the literature was run for
this page.
