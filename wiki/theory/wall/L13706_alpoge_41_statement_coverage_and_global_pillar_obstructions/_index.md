---
name: theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions
desc: |
  Master capstone cataloguing all 41 provisional Alpoge statements
  L13636-L13676 across the 29 downstream conditional cards L13677-L13705
  (partitioning the 41 catalogued IDs into 12 primary, 19 specialized/replaceable,
  8 dominated/target-slice, and 2 unverified/incomplete specializations),
  unconditional L13533(a) (0.2) boundary witnesses and local 1-hop H1 stretch
  realizations, the five-wall L526 obstruction synthesis with the g0_cycles
  inventory, and the six-wall almost-all / L528 / L529 / (LF) and
  four-invariant-wall synthesis showing that the displayed applications leave
  L526-L529 and (LF) unresolved.
tags: []
sources: []
id: L13706
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13636, L13637, L13638,
  L13639, L13640, L13641, L13642, L13643, L13644, L13645, L13646, L13647,
  L13648, L13649, L13650, L13651, L13652, L13653, L13654, L13655, L13656,
  L13657, L13658, L13659, L13660, L13661, L13662, L13663, L13664, L13665,
  L13666, L13667, L13668, L13669, L13670, L13671, L13672, L13673, L13674,
  L13675, L13676).
  (a) 41-OF-41 CATALOGUED COVERAGE MATRIX (from L13636-L13676 and
  L13677-L13705):
  All 41 provisional Alpoge Diophantine statement IDs L13636-L13676 are
  catalogued against the 29 downstream conditional cards L13677-L13705,
  distinguishing load-bearing instantiations from comparison/audit citations
  and partitioning the 41 IDs into: 12 Tier-1 primary engines (L13637, L13639,
  L13649, L13653, L13655, L13656, L13666, L13667, L13671, L13673, L13675,
  L13676); 19 Tier-2 specialized or replaceable hooks (L13641, L13642, L13643,
  L13644, L13645 [genuinely specializes to the Kummer compositum in L13687,
  L13702, L13705, but replaceable there by L13639], L13646, L13648, L13650,
  L13651, L13654, L13657, L13658, L13659, L13660, L13663, L13665, L13669,
  L13670, L13674 [with L13680(c2)'s Vojta crossover conditional on treating
  exceptional hypersurfaces and deriving the run bound]); 8 Tier-3 dominated
  or non-dynamic target-slice statements (L13636, L13638, L13652, L13661,
  L13662, L13664, L13668, L13672); and 2 Tier-4 unverified/incomplete
  specializations (L13640, whose sole credited consumer L13700(d1) does not
  construct the stable nodal model or section frames required by
  BogomolovMiyaokaYau.lean; and L13647, whose sole credited consumer
  L13680(c2) does not handle the infinite-subgroup-translate branch or derive
  a run bound from EffectiveFaltingsCosets.lean). Thus 41/41 IDs are
  catalogued (39 verified conditional applications/comparisons, 2 unverified).
  (b) UNCONDITIONAL L13533(a) (0.2) BOUNDARY WITNESSES AND LOCAL 1-HOP H1
  STRETCH REALIZATION (unconditional algebraic/combinatorial results,
  referencing L13533, L13607, L13608, L13630, L13631, L13632, L13633, L13493,
  L13494, L13524, L13678, L13679, L13690, L13696):
  (b1) Both boundary regimes of L13533(a)'s separation criterion (0.2) admit
  explicit unconditional witnesses: Dirichlet pigeonhole produces a nonzero
  integer vector w in prod_j [-Y_j, Y_j] with
  ||sum (D'_j / 2^(q - s_j)) w_j|| < 2 / M whenever prod_j (floor(Y_j) + 1)
  > ceil(M / 2); and the exact modular annihilators 3^(e_1) e_1 (fitting the
  box when 3^(e_1) <= Y_1, with distance 2^(-(q - s_1)) <= 2 / M iff
  M <= 2^(q - s_1 + 1)), 2^(q - s_d) e_d (fitting when 2^(q - s_d) <= Y_d,
  distance 0), and 2^(s_(j+1) - s_j) e_j - 3^(e_(j+1) - e_j) e_(j+1) (fitting
  when both 2^(s_(j+1) - s_j) <= Y_j and 3^(e_(j+1) - e_j) <= Y_(j+1),
  distance 0) show where the displayed (0.2) separation argument itself can
  fail. Consequently, merely substituting L13653 for classical Subspace inside
  the L13533 -> L13632 / L13696 pipeline yields effectivity (L13678, L13679,
  L13696) without changing beta = 9219/10000, eta = 781/10000, or slope
  12.793541... (this does not certify global optimality of 0.9219 or
  12.793541... against methods outside L13533(a)).
  (b2) For every d_s, d_(s+1) >= 16 with d_s >= L + 1 (L := floor(sqrt(d_(s+1))),
  M := floor((3/2 d_(s+1) - 3/2 L - 1) / (L + 1)), G_s := M(L + 1) + 1,
  K_s := G_s + d_(s+1)), the 2-adically realizable finite parity word
  w = 1^(d_s) (0 1^L)^M 0 1^(d_(s+1)) 0 satisfies B_(c_s) > B_(c_(s+1)) and
  strict stretch score compatibility B_t < B_(c_(s+1)) for every t in
  [e_s, c_(s+1)) (while B_t > B_(c_(s+1)) can occur inside the initial odd run
  [c_s, e_s), e.g., B_(c_s + 1) - B_(c_(s+1)) = 59 > 0 at d_s = d_(s+1) = 16),
  and attains the three local 1-hop limits G_s / K_s -> 3/5,
  (log_2 A_s) / G_s -> alpha, and (h_(s+1) - h_s) / (d_s + G_s) -> alpha - 1
  as d_(s+1) -> infinity (note that arbitrarily large starting heights
  realizing w give h_(s+1) / h_s -> 1, so this local 1-hop word does not
  prove sharpness of the multi-anchor constants lambda_*, Lambda_*, or
  3 ln Lambda_* = 7.679237...).
  (c) FIVE-WALL ARBITRARY-CIRCUIT L526 OBSTRUCTION SYNTHESIS AND G0_CYCLES
  INVENTORY (referencing L328, L13572, L13578, L13627, L13628, L13680,
  L13681, L13687, L13703, L13704, L13705):
  Across the g0_cycles inventory (1,381 direct L-card directories with 43
  open; 1,644 recursive L-card directories with 45 open, counting directories
  with their own L.../_index.md), the displayed conditional applications
  L13677-L13705 leave arbitrary-circuit L526 unresolved, encountering five
  method-specific quantitatively witnessed barriers: (1) growing dimension
  r = Theta(m) where optimal block-splitting in L13653 (r_opt(m) ~ ln m /
  (3 ln ln m), L13680(c1)) gives ln K <= (6 ln Q + o(1)) m (ln ln m) / ln m
  (excluding only m << (ln K)(ln ln K) / ln ln ln K, losing by Theta(ln ln m)
  to unconditional L13627(c3)'s ln K < 5.4033 m / ln m), while direct 1-shot
  r = m excludes only m << (ln ln K) / ln ln ln K; (2) radical dilution and
  L328 beating L13637 on 2^n - 3^K by > 1200 bits at K = 10^6; (3) sign-twin
  (3x - 1), L13572 3x + 5 cofactor fence (c((32^r - 27^r)/5) = 10), L13578
  (V2) rational cycles, and L13704 sharpness at theta = 1; (4) unbounded
  algebraic degree and binom(n, K) = 2^((H_2(1/alpha) + o(1)) n) =
  2^((0.9499555... + o(1)) n) carry words; (5) THIN-ARTIN sparsity, L13687
  U(y) >= 1 character-sum orthogonality, and the threshold/constant chasm
  (while no single archive-wide input minimum applies to statements without
  input height cutoffs, explicit Diophantine output constants and input
  thresholds far exceed finite verification 2^71 and m <= 98: e.g.,
  L13649.Special.SmoothPlane's additive output upper-bound constant
  60^(4 * 10^15) ~= 2^(2^(54.39...)) at D = 1, N = 4 and L13651
  EffectiveRoth's input activation threshold 2^(2^(71.92...)) at d = 2, n = 0
  up to tower 9 / ack 26, as distinct from small output ceilings such as
  L13653's hyperplane height 144 at r = 2, h(L) = 0).
  (d) SIX-WALL ALMOST-ALL / L528 / L529 / (LF) SYNTHESIS (referencing L102,
  L437, L934, L939, L940, L1151, L1153, L1166, L13524, L13527, L13607,
  L13624, L13626, L13684, L13689, L13698, L13701, L13702):
  The displayed conditional applications L13677-L13705 leave L526-L529 and
  (LF) unresolved across six almost-all/divergence/stopping-time families,
  each meeting an explicit method-specific barrier under its stated hypotheses
  (L102 KL relabeling covariance; L1152 linear-dimension chasm + L437 + L1166;
  L13524(c) 3x - 1 finite cycles with 6,756/10,000 non-1 capture on [1, 10000]
  + L13527 EXC; L934/L939/L940 unbounded-depth stopping operator; L13662/
  L13673/L13675 non-dynamic and 2^N word-sum blowup; and L528/L529/(LF)
  including the ratio test on zero-entropy bounded-gap schedules
  I_k = floor(k/theta) giving m > (1 - 3/(2 log_2 3)) K - O_theta(1) =
  0.053605... K - O_theta(1), outside L13624(a)(ii)'s diverging-gap premise,
  plus L13626 adaptive words and L13701's sub-quadratic gap floor), grouped
  into four recurring structural obstacles (growing dimension, prime-conductor
  and twist blindness, fixed-locus/non-commuting locks, and explicit-constant /
  input-threshold size vs. finite verification; no impossibility theorem over arbitrary
  combinations of all 41 statements is claimed).
status: proved
tier: 0
depends_on: [L102, L328, L437, L934, L939, L940, L1151, L1153, L1166, L13493, L13494, L13524, L13527, L13533, L13572, L13578, L13607, L13608, L13624, L13626, L13627, L13628, L13630, L13631, L13632, L13633, L13636, L13637, L13638, L13639, L13640, L13641, L13642, L13643, L13644, L13645, L13646, L13647, L13648, L13649, L13650, L13651, L13652, L13653, L13654, L13655, L13656, L13657, L13658, L13659, L13660, L13661, L13662, L13663, L13664, L13665, L13666, L13667, L13668, L13669, L13670, L13671, L13672, L13673, L13674, L13675, L13676, L13677, L13678, L13679, L13680, L13681, L13682, L13683, L13684, L13685, L13686, L13687, L13688, L13689, L13690, L13691, L13692, L13693, L13694, L13695, L13696, L13697, L13698, L13699, L13700, L13701, L13702, L13703, L13704, L13705]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions

[[theory/wall/_index|..]]

[[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_proof|_proof]]: Proof of L13706: 41-of-41 catalogued coverage matrix mapping
L13636-L13676 onto L13677-L13705 (with L13640 and L13647 marked unverified),
unconditional L13533(a) (0.2) boundary witnesses and local 1-hop H1 stretch
realization, five-wall L526 obstruction synthesis with g0_cycles inventory,
and six-wall almost-all / L528 / L529 / (LF) synthesis.

[[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/evidence/_index|evidence/]]: Exact Fraction, annihilator, H1 stretch-realization, coverage-matrix, and
multi-pillar barrier verification suite for L13706: 41-of-41 catalogued tier
partition (12 + 19 + 8 + 2 = 41), L13533(a) exact modular annihilators (with
M <= 2^(q - s_1 + 1) boundary witness) and Dirichlet pigeonhole witness,
local 1-hop H1 stretch realization on [e_s, c_(s+1)) (and internal c_s + 1
counterexample), five-wall L526 witnesses (L328 vs L13637 > 1200 bits,
L13572 cofactor fence at r = 1, 2, SmoothPlane output constant 60^(4e15) ~=
2^(2^(54.39...)) and EffectiveRoth input threshold 2^(2^(71.92...))),
and six-wall witnesses (L102 bracket, L13607 ceiling, 3x - 1 finite census
6756/10000, ratio test 0.053605... with floor-error witness).

***

**This capstone card catalogues all 41 provisional Alpöge statement IDs `L13636`–`L13676` against the 29 downstream conditional cards `L13677`–`L13705` (12 primary, 19 specialized/replaceable, 8 dominated/target-slice, and 2 unverified specializations: `L13640`, `L13647`), establishes unconditional `L13533(a)` `(0.2)` boundary witnesses and local 1-hop `H1` stretch realizations, and synthesizes the method-specific barriers across `g0_cycles` and the almost-all / `L528` / `L529` / `(LF)` lanes showing that the displayed conditional applications leave `L526`–`L529` and `(LF)` unresolved.**

## Significance and scope

Across `L13677`–`L13705`, all 41 provisional Alpöge Diophantine statement IDs
`L13636`–`L13676` (`https://alpo.ge/statements_only.tar.gz`, SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, proofs
unreleased) have been catalogued against the major Collatz lanes. Clause (a)
records the 41-of-41 catalogued mapping onto the 29 downstream conditional
cards (`12` Tier-1 primary engines + `19` Tier-2 specialized/replaceable
hooks, with `L13645` downgraded from irreplaceable because `L13639` covers
the Kummer compositum + `8` Tier-3 dominated/target-slice + `2` Tier-4
unverified/incomplete specializations: `L13640` via `L13700(d1)` and
`L13647` via `L13680(c2)` = `41/41` IDs catalogued), distinguishing
load-bearing instantiations from comparison citations.

Clauses (b)–(d) separate genuine conditional advances from explicit
method-specific boundaries. Clause (b) proves **unconditionally** that
`L13533(a)`'s separation inequalities `(0.2)` admit exact Dirichlet pigeonhole
and box/threshold-qualified modular annihilator witnesses (showing where
`(0.2)` itself can fail without certifying global optimality of `0.9219` or
`12.793541...`), and constructs an explicit $2$-adically realizable finite
1-hop word satisfying $B_t < B_{c_{s+1}}$ on $[e_s, c_{s+1})$ and realizing
the three local limits $G_s/K_s \to 3/5$, $(\log_2 A_s)/G_s \to \alpha$, and
$(h_{s+1} - h_s)/(d_s + G_s) \to \alpha - 1$ (without claiming global
sharpness of $\lambda_*$, $\Lambda_*$, or $3\ln\Lambda_* = 7.679237...$).
Clause (c) documents the `g0_cycles` inventory (1,381 direct `L`-card
directories, 43 open; 1,644 recursive `L`-card directories, 45 open) and five
quantitatively witnessed barriers confronting the displayed `L526` routes.
Clause (d) synthesizes six method-specific barriers across the almost-all,
backward-tree, stopping-time, and divergence families (`L102`, `L437`,
`L1152`, `L1166`, `L13524(c)`, `L13527`, `L934`/`L939`/`L940`, `L13624`,
`L13626`), recording that the displayed applications `L13677`–`L13705` leave
`L526`–`L529` and `(LF)` unresolved behind four recurring structural
obstacles.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields/_index|L13636]]
  through
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/_index|L13676]]:
  all 41 provisional statements audited in Clause (a) and tested against the
  obstructions of Clauses (b)–(d).
- [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]
  through
  [[theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/_index|L13705]]:
  all 29 downstream conditional theorem cards (including
  [[theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/_index|L13701]],
  [[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_index|L13702]],
  [[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|L13703]],
  [[theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/_index|L13704]],
  and
  [[theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/_index|L13705]])
  achieving 41-of-41 coverage in Clause (a).
- [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]],
  [[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_index|L13607]],
  [[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608]],
  [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]],
  [[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|L13631]],
  [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]],
  [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]],
  [[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493]],
  and [[theory/g1_tower/L13494_pd_depth_lnln_rate/_index|L13494]]:
  unconditional occupation and `H1` benchmarks whose `L13533(a)` `(0.2)`
  separation failures and local 1-hop stretch limits are established in
  Clause (b) (without claiming global sharpness of `0.9219`, `12.793541...`,
  $\lambda_*$, $\Lambda_*$, or $3\ln\Lambda_*$).
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
  [[theory/g0_cycles/L13572_cofactor_fence/_index|L13572]],
  [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]],
  [[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627]],
  and [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]]:
  unconditional cycle benchmarks and fence witnesses in Clause (c).
- [[theory/g2_divergence/kl/L102_kl_profile_transport/_index|L102]],
  [[theory/g2_divergence/b2/L437_tao_grade_boundary/_index|L437]],
  [[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_index|L934]],
  [[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/_index|L939]],
  [[theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/_index|L940]],
  [[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_index|L1151]],
  [[theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_index|L1153]],
  [[theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound/_index|L1166]],
  [[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524]],
  [[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527]],
  [[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|L13624]],
  and [[theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/_index|L13626]]:
  unconditional almost-all, stopping-time, and divergence benchmarks in
  Clause (d).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O wiki/theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/evidence/main.py
```

Both the default run and `--quick` complete in under 1 second.

## Current standing

Proved, tier 0 (mixed unconditional witnesses and conditional coverage
audit). The exact annihilator and pigeonhole witnesses for `L13533(a)`
`(0.2)`, the local 1-hop `H1` stretch realization on $[e_s, c_{s+1})$,
the control witnesses (`3x - 1`, `L13572` cofactor fence, `L102` bracket,
`L13607` ceiling, `L328` vs. `L13637` margin), and all dimension-scaling
comparisons in Clauses (b)–(d) hold **unconditionally**. Clause (a)'s
41-of-41 catalogued audit references the provisional statements-only archive
`L13636`–`L13676` (proofs unreleased) and downstream conditional cards
`L13677`–`L13705` (with `L13640` and `L13647` flagged as unverified
specializations).

## Roadmap

- [ ] Re-evaluate conditional coverage entries in Clause (a) once proofs for
      `L13636`–`L13676` are publicly released and audited.
- [ ] Focus future global pillar attacks on mechanisms outside all four
      invariant walls: dimension-free signed carry-bit / Padé integrality
      detectors (`L526`) and non-commuting $\{2, 3\}$-adic measure rigidity
      (`L528`/`L529`).
