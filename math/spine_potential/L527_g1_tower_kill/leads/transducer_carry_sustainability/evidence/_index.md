---
name: spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence
desc: |
  Exact standard-library checker for the carry-growth identity, scale
  bounds, sound canonical top-window NFAs at k=3..8, their exact
  determinized/minimized languages and simple-cycle means, realized
  transition replay, schedule-conditioned calibration, and four
  subprocess-isolated named mutation controls; plus eight stdout-independent verifier legs (length classes, exact
  offset criterion, exact height-indexed relation, through-12
  forbidden factors, boundary-certified Sturmian comparison, realized
  gap census, k=9..14 probe, boundary-return census with
  conservation/occupancy predicates, exact-rational
  intercept-pinning/master-relation checks).
tags: []
sources: []
created: 2026-07-31T18:15:00Z
updated: 2026-07-31T19:21:34Z
---

# spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence

[[spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/main.py|main.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/python_version.txt|python_version.txt]]: ...

[[spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/requirements.txt|requirements.txt]]: ...

***

Run full mode from the repository root:

```
python3 math/spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/main.py
```

For a non-destructive verifier rerun:

```
python3 math/spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/main.py --out-dir /tmp/transducer-carry-sustainability
```

Quick smoke mode adds `--quick`. The driver uses exact integers and `Fraction` arithmetic except for reported logarithmic calibration values; it has no third-party dependency. Exit 0 means all named predicates Q1–Q6 passed and every subprocess mutation failed its intended predicate:

- `Q1_GROWTH_LAW`: append-1, terminal-offset, and telescoped length accounting;
- `Q2_SCALE_BOUNDS`: exact C1(10) bounds and their boundary cases;
- `Q3_HEIGHT_BAND`: finite consistency of the explicit logarithmic band, never a limit claim;
- `Q4_WINDOW_ACTION`: independent exact edge rebuild for k=3..8 plus realized-transition containment;
- `Q5_OFFSET_LANGUAGE`: exact determinization/minimization, adjacent-scale inclusion/equality witnesses, forbidden factors, exhaustive simple-cycle extrema, and independent edgewise rational-potential certificates for the k=8 mean bounds;
- `Q6_CENSUS`: schedule-conditioned calibration, explicitly marked `CALIBRATION_NOT_PROOF`.

The four isolated mutations are `drop_write_one -> Q1_GROWTH_LAW`, `tighten_scale -> Q2_SCALE_BOUNDS`, `delete_window_edge -> Q4_WINDOW_ACTION`, and `fake_forbidden -> Q5_OFFSET_LANGUAGE`. The parent process requires a nonzero child exit and the exact named failure before passing its mutation predicate.

Full default coverage: every orbit step until first return to 1 for seeds `1..20000` (1,225,991 rows), named seeds 27/703/26623 and deterministic banded odd seeds through 192 bits for 600 schedule-supplied steps, exact top-window scales k=3..8, 3,193,745 realized window transition checks, and all simple directed cycles of the rebuilt NFAs (1305 at k=8). The generated `window_automata.json` contains every NFA edge with an arriving-carry/raw-output/refill witness, every determinized/minimized transition, and per-scale `minimal_forbidden_through_12` fields.

## Independent verifier legs (`util/`)

Six stdout-only scripts, each a fresh implementation from the stated arithmetic sharing no code with `main.py` or each other's lineage; each prints named predicates and fails loudly. `compare_artifact.py` and `resolve_check.py` read the generated `output/window_automata.json` (run `main.py` first, or point them at a verifier rerun's copy); the rest are self-contained:

- `independent_check.py` — `V1`–`V8`: length classes vs the `ceil(3x/2)` recursion, the growth telescope, exact scale bounds, the offset threshold criterion, realized `11`/`121`/`12121` occurrence hunts with height qualification, realized mean-offset census, window state sets and realized edges;
- `compare_artifact.py` — builds the exact height-indexed window relation (interval preimages, no transducer, no sampling) and diffs it edgewise against the generated automata (soundness with zero slack; ghost surplus counts);
- `block_density.py` — the `{122, 1222}` block characterisation (exhaustive both directions to length 16) and the forced block density against the pinned mean;
- `sturmian.py`, `sturmian_by_height.py` — the rotation-coding step laws checked exactly, factor complexity, and the measured per-height deviation (the `theta_k` exception census);
- `resolve_check.py` — `S1`–`S6`: a fourth implementation of the length-class/offset laws, the exact relation with complete minimal forbidden factors through length 12, verification of the artifact's `minimal_forbidden_through_12` fields by an independent subset construction, the boundary-certified Sturmian factor comparison through length 12 (certified rational bounds on `alpha`), and the realized gap-factor census (`CALIBRATION_NOT_PROOF`);
- `ek_probe.py` — the exact relation at `k = 9..14`: through-12 minimal forbidden factors and the convergence to the Sturmian set at `k = 13` (calibration for derivation N7);
- `boundary_return_check.py` — `A_*`/`B_*`/`C_*` + census: the exponentiated exact conservation identity on 1,608 orbit prefixes; the boundary climb/exit/entry laws with the unique doubling exception (`j <= 12000`); drift comparability and occupancy grouping; the `j <= 10000` boundary-return census (60,854 visits, 30,900 excursions, max seed stopping time 29,130; every boundary-seeded nonterminal thin re-entry descends, max index 12; `CALIBRATION_NOT_PROOF`); three subprocess-isolated mutations failing `A_CONSERVATION_EXACT`, `B_CLIMB_LAW`, `C_DRIFT_COMPARABILITY` by name. Run: `python3 .../evidence/util/boundary_return_check.py --out-dir /tmp/brc --j-max 10000 --step-cap 1000000` (definitive range; defaults are the quick range `--j-max 2000`).
- `intercept_pinning_check.py` — `E0`–`E5`, `N21_DEFICIT_IDENTITY`: exact `Fraction` `M`-sandwich at `K = 400`; exit/hit pinning strictness; the master relation as an exact rational identity with the power `n = sum delta - 2m` cross-checked against the offset word (561 exit-to-hit pairs over boundary seeds `j <= 260`, zero failures); the automatic norm guard `(9 M_hi/8)^2 < 3/2`; per-orbit distinctness of hit heights and exit classes; the deficit-equals-height-gain identity (13,870 prefixes, seeds `1..400` + 27/703/26623); three subprocess-isolated mutations failing `E3_MASTER_RELATION_EXACT`, `E1_EXIT_PHASE_PINNED`, `N21_DEFICIT_IDENTITY` by name. Run: `python3 .../evidence/util/intercept_pinning_check.py --out-dir /tmp/ipc`.
- `occupancy_pincer_check.py` — `P1`–`P11` (derivation N22/N22.C/N23): the exact `(197/100)^5 - 3125/108` comparison; the cleared (C1)–(C5) bases and step ratios at both parities; the sign-site slack `(1+u)^s <= 2`; the residue ceiling; exhaustive small-`s` entropy/residue enumerations; end-to-end base cross-checks at actual constants; the terminal-witness control; five subprocess-isolated mutations rebuilding the certificate and failing `P1_ENTROPY_BASE`, `P3_PARITY_FORCE`, `P6_DIP_CAPACITY`, `P7_SIGN_SITE_SLACK`, `P8_RESIDUE_CEILING` by name. Run: `python3 .../evidence/util/occupancy_pincer_check.py --out-dir /tmp/opc`.
- `occupancy_pincer_recheck.py` — `R1`–`R12`: an independently written second certificate for the same displays (memoized Newton 50th roots, different denominator clearings); the end-to-end display `q^s (s_k/2^s + 1) + s L_k < s_k/k^2` at the ACTUAL `n_k, s_k, L_k` for `k in {4000, 4001, 4500, 5000}`; the integer-certified `< 6001` drift head plus `3/3999` tail (N23\*\*); the exponent booleans `(200/199)^80 < 3/2 < (200/199)^81` (N24.1 sharpness); the N24 cover comparison at exact `L_k` and the four-piece closure at exact `n_j, s_j` for `k in {4078, 4100, 4127, 4158, 4200}`; five subprocess-isolated mutations firing by name. Run: `python3 .../evidence/util/occupancy_pincer_recheck.py`.
- `occupancy_bootstrap_check.py` — `B0`–`B5` (derivation N24/N24.1): the `k'` cover certificate `r^(50k') >= 4^50 r^(49(k-1))`; the least base `K2 = 4078` over the full 50-period; the `k'` period law (gains exactly 49 per 50); every piece's 50-step growth factor strictly below the budget's `(597/400)^50`; far spot checks to `2 K2`; the `eta > 1/100` exponent; three subprocess-isolated mutations rebuilding and failing `kprime_pad_zero`, `tiers_untruncated`, `lambda_nine_tenths` by name. Run: `python3 .../evidence/util/occupancy_bootstrap_check.py`.
- `occupancy_constants_crosscheck.py` — CROSS-CHECK ONLY (no mutation controls; never exit-determining): 17 checks — exact binomial tails to `s <= 200` against the `B^s` bound, (C1)–(C5) at `k = 4000..4011` and the 400 indices below `K = 4000` (locating the genuine failures below threshold), end-to-end closure through `k = 8000`.
- `occupancy_mechanism_probe.py` — CROSS-CHECK ONLY (no mutation controls; never exit-determining): the pincer's implications tested on real orbits — 493 no-dip windows all satisfy the forced-density display (tightest ratio `~2.84`), the paid `+1` product's observed maximum `~1.0458 < 2`, the serve-radius bound on 316 orbit-class pairs, and the terminal-witness control.
- `occupancy_uniform_constants.py` — CROSS-CHECK ONLY (no mutation controls; never exit-determining): the exact rational head of N23\*\*'s `sum_i d_i` bound (printed `~6000.919361` through `k = 2*10^5`, remaining tail `< 7.5*10^(-4)`), plus the `6118` alternative that motivates the filed composition order.
- `running_max_check.py` — the N24.2 leg: 10 predicates (sharp exponent certificate + `(200/199)^80 < 3/2` pair, the exact inversion grid, the class floor, a synthetic additive-constant positive control, the terminal-cycle rejection); mutations `exponent_80`, `wrong_reciprocal`, `drop_additive` firing by name. Run: `python3 .../evidence/util/running_max_check.py --out-dir /tmp/rmx`.
- `schedule_relaxation_wall.py` — the N27.0/N27.1 leg: 16 predicates (affine identities over 5460 (schedule, seed) pairs; three from-below convergent certificates; the ghost witness structure and its `(7/4)^178` excess); mutations `drop_affine_sign`, `bad_convergent`, `cap_H_at_two`, `shift_target_index` firing by name. Definitive run `--m0 1000` (~13 min).
- `n24_n27_recheck.py` — independently written second implementation, 26 predicates: part A (A1–A7) the assembled N24.2 inequality end-to-end at exact rationals; part B (B1–B5) N27.0's closed form vs a sign-site-rule simulation, every schedule in `{0..4}^m`, `m <= 5`; part C (C1–C8) N27.1's convergents, the rebuilt witness, the `beta` bracket, the `H = 8` crossover, the per-pass divisibility failure at `j = 139`.
- `integral_relaxation.py` — the N27.2 (R') leg: 11 predicates, integer-only (minimal realizer by 2-adic lifting; the jaw as the cleared test `2^(D+2) 3^o n <= 3^(D+1) x_m 2^o`; realizer verified by orbit replay; coverage per row); three subprocess-isolated mutations firing by name.
- `integral_sweep_recheck.py` — independently written (R') sweep: 6 predicates, exhaustive over every even integer below the exact per-(m,D) jaw cap at every `m in [3, 20]` (m=19 to its exact cap 14125929); mutations incl. the sign-site control `endpoint_sign_flipped` firing by name. Full range ~9 min; default `[3,12]` ~40 s.
- `lambda_push_check.py` — the N24.1 lambda-push leg: 12 predicates (the four-piece closure at `lambda in {497/500, 993/1000}`, computed least thresholds `4088`/`5209`, positive control `4078`, sharpness pairs as bare integer comparisons); mutations `lambda_99_100`, `eta_mid_67`, `radio_4087` firing by name (~6 min).
