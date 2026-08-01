---
name: leads
desc: The graded-lead ledger — one row per lead this scout has issued; REVIEW grades into it, PREPARE reconciles it against merged state every iteration.
created: 2026-07-31T23:57:12Z
updated: 2026-07-31T23:57:12Z
---

# leads

The ledger of every lead this scout issues, one row per lead. Grades land
here at REVIEW; PREPARE reconciles consumed/moot/refine marks against the
merged parent state. Ledger language is tier-0 throughout: these are leads,
never verified claims.

## Legend

- **name** — the lead's slug (matches its corpus filing under the target's
  `leads/` or `routes/` folder when filed).
- **idea** — one line: what the lead proposes.
- **grade** — `worth a node` / `worth a note` / `dead` (REVIEW's pen only).
- **lens** — the lens tag per `wiki/approach_vetting.md` (twin answer +
  mechanism; the wild-card lane is doctrine).
- **opt-in** — when dead: the recorded condition under which it may
  re-enter. A dead lead stays dead unless this condition is met.
- **refine** — when only a crude version died: the needed refinement (a
  licensed re-entry, distinct from opt-in resurrection).
- **consumed** — whether and how the parent acted on it (child spawned,
  citation, reply, route adopted), marked at PREPARE reconciliation.

## Rows

Survey provenance: 7-agent fan-out wf_081287d8-535 (reports
`tmp/survey/01..07_*.md`, weave `tmp/survey/LEADS.md`) + 4-probe EXPERIMENT
(`tmp/experiment/SUMMARY.md`, subdirs lead_01..04) — tmp paths are
this-iteration provenance only; decisive evidence is inlined per row.
Filed corpus entries live under
`math/spine_potential/L526_no_nontrivial_t_cycles/leads/`.

### alpha_survivor_cylinder_floor [EXPERIMENT product, from 02-B/06-F probe]
- idea: exact survivor-cylinder lower bound for L620's alpha-only crossing
  filter: the cylinder g=5, all delta_i=1, all h_i=2 has
  alpha_n = (64/81)(1-(8/9)^n) < 1 exactly and Haar probability 2^(-3n-4),
  so sigma_n >= (1/16)·8^(-n) for every n — NO alpha-only exponential kill
  with base < 1/8 exists; in particular the census-close criterion
  rho < 1/9 posed by the survey's perpetuity lead is ruled out by exact
  obstruction, not measurement. Periodic generalization verified: every
  fixed delta=1 run pattern with 2^(n+H) < 3^H survives with census factor
  outgrowing probability cost (witness (n,H)=(7,12), P=524288/531441,
  g=14, alpha_inf = 30767939584/34212577257); survivor cylinders approach
  the critical slope H/n = log_{3/2} 2.
- grade: **worth a node** — posed sub-problem: harden the floor into a
  claim-shaped lemma (mutation-controlled engines exist: g=4 dies at
  depth 16; (7,12)->H=11 goes noncontractive), characterize the
  contractive periodic family, and derive the matching upper-bound rate
  (L620 roadmap item 1 becomes a sandwich). Landing buys: the door's
  crossing-filter genre re-priced BY THEOREM — alpha-only instruments can
  never meet the theta < 1/46 bar, so MCLD's conductor-divisibility layer
  is provably the only lever on that flank. Parent prices the node; claim
  id (if minted) is the parent's block.
- lens: sign-site = the crossing phase x+1 (g, delta, h arise from it,
  L620(C)); twin: sign-blind BY DESIGN and correctly so — a lower-bound
  obstruction must survive at the twin, and does.
- evidence (read from artifacts): depths 1..200 exact
  (cylinder_certificate.py, exit 0, g=4 death mutation included);
  periodic_cylinder.py --max-period 128 exit 0; L620 engine re-run ALL
  CHECKS PASSED. Filed with probe code at leads/alpha_survivor_cylinder_floor/.
- filing note: filed under leads/ not routes/ — obstruction-instrument
  shape, not an end-to-end route (anatomy's ladder grammar wins over the
  mechanical worth-a-node->routes/ mapping; recorded as a deviation).
- consumed:

### mcld_start_moment_stratification [folds 04-A + 04-F + 05-A + 05-B + 06-D; probed P1+P5]
- idea: the four-way convergent start-side program (CDG/Eberhard–Varjú
  mixing of the affine 2-3 walk mod p + N1/N2 short-range determinism +
  Mertens bookkeeping) survives ONLY in quenched/stratified form: P1
  (exhaustive to 2^22, r <= 14, certified dyadic brackets) shows the
  annealed and quenched exponents separate by exact cross-multiplication
  (upper-half cohort r=14: annealed/crossing in [4813/1792, 9627/3584]
  bits vs quenched [11474541/917504, 11540077/917504] bits), and the
  certified annealed mean exceeds 46^(-r) from r=7 — the plain moment
  target y > 5.52 bits/crossing (04-A/04-F) fails at toys as posed. P5
  (all 262,144 odd starts in [2^19, 2^20), 12 primes, lags 1-4):
  survivor-conditioned lag-1 recycling is ZERO at 9/12 primes (strong
  suppression, not independence) and 11/12 unconditional frequencies sit
  nearer 1/p than the proposed 1/(p-1) — survivor conditioning and the
  1/p null are mandatory ingredients. 05-A's claimed corner-scale Dickman
  refutation of MCLD does NOT survive: two fatal gaps (no hard conductor
  cap — 5^100 is 5-smooth and exceeds (2^71)^3; an upper multiplicity
  constant cannot convert a principal-moment floor into survivors —
  exact fiber control (0,11,...,11) mod 11).
- grade: worth a note. refine: re-pose stratified/quenched with survivor
  conditioning and the 1/p null; the named gap remains the
  survivor-cone-conditioned spectral gap uniform in p outside a
  Mertens-thin set; any refutation-of-MCLD filing needs the three missing
  hypotheses named in tmp/experiment/lead_01_dickman_floor/dickman_audit.md.
- lens: sign-site = conductor source (x_nu + 1 = 2^{s_nu} u_nu; N(U) =
  image of -1 under the block map, twin flips to S(U) - 2^n + 3^f); twin:
  density statements only, no exclusion claimed — safe by construction.
- evidence: moment_probe.py / mixing_probe.py / dickman_audit.py all
  exit 0, exact integer decisions. Filed at leads/mcld_start_moment_stratification/.
- consumed:

### consecutive_chain_conductor_recycling [07-CORE + 07-b; probed]
- idea: the (x, x+1) carrier-pair transport of L645's pair law lands
  exactly on filed corner objects, and its one forward product survives
  exhaustive toys: N1, the composition N(UV) = 3^{f_V} N(U) + 2^{n_U} N(V),
  consecutive-chain generation of ALL prime-recycling pairs, and
  v_3(L) = max_nu (b_nu - f_nu)^+ pass over 1,033,354 crossing pairs and
  1,403,254 triples at cells (5,8)/(7,12)/(12,20); at (12,20), 71,362
  recycling pairs compress to 64,304 consecutive edges. Twin control
  closes exactly on the inhabited (7,11) cycle from 17.
- grade: worth a note. The stronger survey phrase ("the lcm moment IS a
  hitting-time second moment") is NOT established: exact counterexamples
  show prime powers ((5,5) vs (25,25): same radical chain, means 1/5 vs
  1/25) and cross-prime coupling ({(5,1),(1,7)} vs {(35,1),(1,1)}: same
  first-hit marginals, means 6/35 vs 18/35) are independent data. refine:
  chains at every p^e + first-hit laws + joint-prime divisor-sum assembly
  under survivor conditioning. The reduction genuinely closes the
  within-prime nonconsecutive-repeat layer.
- lens: sign-site = the +1 as conductor source; on the twin the natural
  carrier is x-1 with drift -N(U), verified. Twin answer: algebra holds
  both signs (no exclusion content by itself) — correct for a reduction.
- evidence: chain_probe.py exit 0; note the literal "closing words"
  populations are EMPTY at all three plus-cells — the probe used the
  finite 2-adic signature population (recorded distinction). Filed at
  leads/consecutive_chain_conductor_recycling/.
- consumed:

### completion_fiber_escape_bound [06-B; probed, falsified-as-probed]
- idea: elementary completion-side fiber bound via (4/3)-orbit escape.
  The literal boundary-free estimate is DEAD by exact witness: at
  (L,j,s) = (29,1,1) the left side 1/841 < 1/770 <= 1/(154 log2 29).
  The endpoint-corrected block form sum >= floor(s/B_L)/64 survived all
  42,666,624 exact rows (odd 3-free L <= 2000, j < L, s <= 64). Two named
  gaps stand: the fixed-weight k-section decomposition (never filled),
  and an uncovered large-modulus regime — triangle summation needs
  32b(b-1) >= s, i.e. bit-length b >= 1,938,807,116 at the corner's
  s = H; at ~7 lcm bits/crossing the uncovered regime begins near
  crossing 2.77e8.
- grade: worth a note (the crude version died; the corrected mechanism
  survived a large exact battery). refine: fill the k-section bridge AND
  a large-modulus replacement; the "few-hundred-bit moduli" pricing
  applies only to early crossings. opt-in for the dead literal form:
  none (superseded by the corrected form).
- lens: sign-site: downstream only (the realized evaluation
  modulus/target carries the +1; the magnitude sublemma is
  sign-independent — an upper multiplicity estimate, so twin-safe).
- evidence: escape_probe.py + scale_audit.py exit 0. Filed at
  leads/completion_fiber_escape_bound/.
- consumed:

### three_gap_rotation_port [01-5 anti-lead]
- idea: the naive three-distance port ("the ladder near the window is
  locally an {n·alpha}-ruler; zero-avoidance is Slater-decidable").
- grade: **dead** (exact data): rank increments 233 -> 1 across the
  (8,13) window — no single rotation; the ladder's gap alphabet doubles
  per octave (9, 23, 49, 102, 192, 385, 711 at h = 9) — no finite IET at
  any fixed scale. opt-in: a published S-adic three-gap/Slater theorem
  for expanding alphabets.
- lens: n/a (killed before instrument stage). Filed at
  leads/three_gap_rotation_port/ (dead, obstruction non-obvious — this
  port WILL be re-proposed without the record).
- consumed:

### crossing_perpetuity_pricing [02-B; probed]
- idea: L620's crossing expansion = greedy odometer of the monotone
  (3/2)-spectrum; the survival process is a stochastic perpetuity
  (Kesten/Goldie/Biggins frame); criticality g(1) = 1 verified EXACTLY;
  863/1000 < g(1/2) < 865/1000 encloses the variational factor —
  resolving the apparent 0.42-vs-0.863744 conflict (0.42 is the depth-3
  transient ratio; sampled ratios rise to 395/496 by depth 20).
- grade: worth a note. The lead's census-close criterion (rho < 1/9) is
  DEAD — ruled out exactly by alpha_survivor_cylinder_floor (base >= 1/8).
  What survives: the perpetuity frame as the right language for the rate
  lemma (calibration value, not a close).
- lens: sign-site = crossing phase x+1; sign-blind density law — prices,
  never excludes (twin-safe as a pricing statement).
- evidence: perpetuity_probe.py exit 0 (2M paths, fixed seed 20260731,
  integer sign tests; measurement, not proof). Ledger-only (content
  folded into the cylinder-floor filing's pricing section).
- consumed:

### sigma_rate_sandwich [06-F; probed adjacently]
- idea: rigorous exponential rate for sigma_nu as a self-contained
  Cramér/perpetuity problem, Dolgopyat-free ("no Dolgopyat input needed
  anywhere in MCLD" — the survey's pricing pass). The cylinder floor now
  supplies the exact LOWER side; the rate theorem completes a sandwich.
- grade: worth a note. refine: the probe exposed that unconditional
  E[h] = 2 is wrong after survivor conditioning (periodic survivor
  cylinders approach the critical slope) — the rate statement must be
  posed against the conditioned law.
- lens: as crossing_perpetuity_pricing. Ledger-only (folded into the
  cylinder filing).
- consumed:

### ostrowski_ceiling_survivor_counting [01-1; not probed directly]
- idea: count L620's crossing-survivor language exactly via
  Banderier–Wallner kernel method below the irrational slope
  log2(3/2) — the SAME continued fraction as the corner's address — plus
  Slater return words.
- grade: worth a note. refine (from the cylinder floor): alpha-only
  counting can never reach theta < 1/46 (floor base 1/8) — the counting
  technology re-aims at the rate/pricing lemma and at counting WITH the
  conductor-divisibility layer attached, never at closing alone.
- lens: sign-site = crossing phase; twin-controlled per report 01.
- evidence: survey report only (tmp/survey/01, section Lead 1);
  not-probed. Ledger-only until probed.
- consumed:

### flp_forbidden_carry_pattern [03-1; not probed]
- idea: finite-depth FLP — a forbidden-carry-pattern disjointness theorem
  between the below-cap ladder language (AFS/path-set automata in
  base-3/2 odometer coordinates) and the corner window progression, the
  forbidden factor built from INDEPENDENT structure (t_0's leading
  base-3/2 digits, step 4·Delta, x = 3 mod 4) — exactly what the
  displacement-tautology fence demands. "The sole x2x3 genus surviving
  the sum-vs-orbit and count-ceiling obstructions."
- grade: worth a note, not-probed — TOP PROBE CANDIDATE next iteration
  (build the AFS-normalized ladder automaton at A <= 18; Nerode-index
  growth decides the crude version fast). Conditionality: rides the
  tier-0 universal-ladder lemma for the ladder's universality (pool10
  ANCHOR audit pending); the displacement demand survives either way.
- lens: sign-site = carry monomials of S(w) via the ladder's digits;
  twin: verified exhibit 19 = Phi((1,1,1)) at (7,11) sits below cap — a
  mechanism must consume corner arithmetic (T ~ 1.12e22 vs twin
  T' ~ 15.7) or it proves a falsehood; the exhibit is the lead's own
  control.
- evidence: survey report tmp/survey/03 (twin exhibit verified exactly
  in-report). Ledger-only until probed.
- consumed:

### moving_evaluation_point_one_sum [06-A; not probed]
- idea: completion side as ONE fixed exponential sum f_cyl bounded once
  on minor arcs (Bourgain–Kontorovich grammar; concatenation identity as
  continuant multiplicativity); per-candidate fibers = evaluations at
  rationals of height L_r(x).
- grade: worth a note, not-probed. refine inherited from
  completion_fiber_escape_bound: any instantiation must state its
  large-modulus regime coverage.
- lens: sign-site = the +1 through the realized target x·Delta.
  Ledger-only until probed.
- consumed:

### deficit_class_peel_gap_production [02-A; not probed]
- idea: produce near-target upper gaps as bottom-ladder gaps of the
  nu-times-peeled coordinate (exact self-similarity
  Phi -> (Phi - 8((3/2)^L - 1))/2 within deficit classes; targets with
  v_2(x+1) = s collide only with rungs of support exactly K - s) — a
  formula in (s, crossing jumps), not an enumeration; attacks the
  route's first checkpoint (A <= 11 gap tables non-enumeratively).
- grade: worth a note, not-probed (second-ranked probe candidate).
- lens: sign-site = carry monomials; deficit class indexed by v_2(x+1).
  Ledger-only until probed.
- consumed:

### seed_margin_reciprocity [01-2; not probed]
- idea: port exact inhomogeneous-minimum machinery
  (Descombes/CRS/Komatsu, positions from Ostrowski digits) at the ONE
  seed number (2^K - r) rather than the fenced per-candidate phase; hunt
  dist(seed + 4Delta·j, 2^{K-3}·U) as a function of (CF data of log2 3,
  cell address, window edges, j) only.
- grade: worth a note, not-probed. Note: check against the existing
  ostrowski_interleaving_law lead at filing time if probed up (possible
  overlap; not folded now — different object: positions vs interleaving).
- lens: sign-site = carry monomials via the seed identity.
  Ledger-only until probed.
- consumed:

### skew_congruence_operator [06-C; not probed]
- idea: the finite transfer operator on Z/ord_L(3) x Z/L (the exact
  operator the collision page's N9 names); demand = uniform-in-odd-L
  bounded fiber constant with polynomial-in-L loss (carry-chain
  Magee–Oh–Winter analogue); corner scales make the demand generous
  (symbol budget / log2 L >= 3e17); Bourgain–Varjú multi-scale as
  template.
- grade: worth a note, not-probed. Named published void it must fill
  (from 06's Q1, quotable): "no published twist reads its modulus off
  the orbit point" — the prescribed-modulus wall.
- lens: sign-site = realized modulus from x+1. Ledger-only until probed.
- consumed:

### thin_block_recycling_caps [04-B; not probed]
- idea: at thin intervening blocks N(U) collapses to 2-3 monomials where
  effective p-adic tools bite (Stewart 2013, Bang–Zsygmondy,
  Bugeaud–Laurent two-log): unconditional per-prime multiplicity caps on
  the thin-gap stratum of the divisor-sum.
- grade: worth a note, not-probed.
- lens: sign-site = N(U) (image of -1). Ledger-only until probed.
- consumed:

### smooth_moduli_multiplicity [05-C; not probed]
- idea: price the carry-fibre multiplicity constant at SMOOTH moduli
  above the saturation wall's bar — "the one conductor-side direction
  where an omission-shaped result is not fenced"; a
  large-sieve-across-CRT-components question. If fibres at the actual
  target are provably small at smooth L, the smooth stratum dies and
  stratified MCLD is repaired.
- grade: worth a note, not-probed — elevated by P1/P5: the smooth
  stratum is exactly where the annealed floor lives, so this is the
  named hole of the stratified program.
- lens: sign-site = the actual signed completion target (the audit's
  point: an upper constant alone does not decide; the two-sided read at
  the target is the work). Ledger-only until probed.
- consumed:

### adjacent_crossing_padic_lfl [03-3; not probed]
- idea: p-adic linear forms in logarithms (Yu) on the adjacent-crossing
  two-term form N = 2^s(2^d - 1): effective caps on v_p growth = lower
  bounds on new prime mass entering the lcm. Agent-flagged as
  from-memory citation.
- grade: worth a note, not-probed (overlaps thin_block_recycling_caps —
  same stratum, different toolbox; fold at filing time if both probe up).
- lens: sign-site = N(U). Ledger-only until probed.
- consumed:

### prime_support_union_bound [04-D; not probed]
- idea: union bound over prime SUPPORTS is constant-cost (<= 74m bits
  once, ~39 bits/crossing entropy deficit) — kills the
  "small-lcm-by-few-primes" stratum without mixing.
- grade: worth a note, not-probed. refine: the Dickman audit's control
  (5^100 exceeds (2^71)^3) warns that the conductor-size accounting must
  use hard bounds, not typical scales — re-derive the 39-bit deficit
  under that constraint before trusting it.
- lens: sign-site = conductor source. Ledger-only until probed.
- consumed:

### ladder_riesz_phase_sums [02-D; not probed]
- idea: the ladder DECOUPLES rank from position — partition-product
  generating structure (Riesz-product-like, frequencies 3^j 2^{K-1-j});
  import SIGNED phase estimates (Zygmund school, Katznelson,
  agent-flagged from-memory) on the eighth amendment's surviving arg
  surface.
- grade: worth a note, not-probed.
- lens: sign-site = arg reads at the actual phase (fences 2/5 met by
  construction). Ledger-only until probed.
- consumed:

### backward_itinerary_carry_ratio_pin [07-c + 07-R1; probed adjacently]
- idea: a cycle read backward IS a legal L645 itinerary (verified: no
  clause uses steering minimality); with companion 4^l x the window
  demand becomes EXACTLY "the cycle word's backward carry ratio
  zeta_K = x/T lies in (1, X*/T ~ 1.534]" — zero-bridge equivalent
  restatement in the pair law's native coordinate. Named gap: no event
  is FORCED.
- grade: worth a note (the restatement is exact and navigational; the
  forcing lemma is the open work).
- lens: sign-site = the +1 through the (x, x+1) carrier pair (odd steps
  transport Y = 2^i(x_i+1)/3^{f_i} invariantly — the +1 makes x+1
  exactly 3/2-homogeneous). Twin: carrier flips to x-1, drift -N(U),
  verified on the inhabited cycle. Ledger-only (its exact-algebra core
  is filed with consecutive_chain_conductor_recycling).
- consumed:

### afs_nonperiodicity_import [02-C; not probed]
- idea: AFS "no p/q-expansion is eventually periodic" as a kill at
  deficit-class bottoms (where the digit stream is maximally periodic).
- grade: worth a note, not-probed (folds naturally into
  flp_forbidden_carry_pattern's automaton frame if both probe up).
- lens: sign-site = carry digits. Ledger-only until probed.
- consumed:

### pade_two_scale_pinch [03-2; not probed]
- idea: Padé/hypergeometric (Beukers–Zudilin) effective nonvanishing on
  leading-rung differences after the leading-digit peel (window ratio
  1.534 < 2 gives <= 1 admissible leading exponent per tail); > 0
  suffices, >= 1 not needed.
- grade: worth a note, not-probed. Named difficulty: the tail
  compression step.
- lens: sign-site = carry monomials of the reduced form; fence 8 (L5)
  duty: the bound targets an exact integer difference (integrality
  consumed by construction).
- consumed:

### orbit_group_floor_effectivization [04-C; not probed]
- idea: MCLD's completion half needs only a weak effective version of
  |<2,3> mod Q| >> (log Q)^2 (Varjú; ineffective) for the ACTUAL moduli;
  trivial floor ord_L(2) >= log2 L already vacates the corner-scale
  threat.
- grade: worth a note, not-probed.
- lens: sign-site = realized moduli. Ledger-only until probed.
- consumed:

### budget_walk_flp_forcing [01-4; not probed]
- idea (reformulation quarry): FLP-style digit forcing at L619's budget
  walk — closure funnel forces Ostrowski-word tracking that collides
  with L46 block-additivity (tier 1). Direction: STRONGER than the
  corner demand, weaker than L526. Bridge: a new forcing lemma
  (carry-perturbed orbits, not exact (3/2)-orbits).
- grade: worth a note, not-probed.
- lens: sign-site = budget pair (f, b) from x+1 (L619's mechanism).
  Ledger-only until probed.
- consumed:

### below_cap_saturation_check [02-E; not probed]
- idea (agent's own kill-test): does padic_depth_wall saturation persist
  restricted to below-cap ladder ∩ deficit class? Expectation: yes;
  value = cheap decisive test; a failure would expose a genuinely new
  congruence obstruction below the cap.
- grade: worth a note, not-probed (cheap; queue behind the top probes).
- lens: n/a (a test, not an instrument). Ledger-only.
- consumed:

### one_rung_window_threshold [03-4]
- idea: X*/t_0 = 1.53391 = (3/2)·1.02261 (exact, in-report); a floor
  raise past (2/3)·X* = 11489039430369299171574 (2.5404e20 integers,
  ~window/23.6) buys the strict one-rung property — one fewer free
  coordinate in the FLP machine. The raise is operator-owned and
  door-priced; this entry only names the threshold.
- grade: worth a note (exact structural note; no further probe needed).
- lens: inherits flp_forbidden_carry_pattern's. Ledger-only (door-adjacent
  pricing is the parent's pen; threshold radioed in digest).
- consumed:

### mcld_function_field_model [04-E; reformulation]
- idea: in char-0 function fields the Ailon–Rudnick line makes model-MCLD's
  start half a THEOREM (absolute recycling caps); Silverman's char-p
  counterexample bounds the analogy. Direction: weaker-but-informative;
  "no bridge to Z is claimed or believed cheap."
- grade: worth a note (calibration entry; the model names what a Z-proof
  must add).
- lens: n/a (model world). Ledger-only.
- consumed:

### no_smooth_conductor_cycle_pose [05-R2; reformulation]
- idea: "no corner cycle has all conductors 2^62-smooth" — stronger than
  the stratified count needs; bridge currently unpayable (S-unit counting
  is |S|-exponential; needs subspace-strength uniform in |S|, which does
  not exist). Recorded because it NAMES the missing uniformity.
- grade: worth a note (bridge priced honestly: unpayable today).
- lens: sign-site = conductor source. Ledger-only.
- consumed:

### uomce_uniform_carry_equidistribution [06-E1; reformulation]
- idea: single uniform odd-modulus fiber bound (stronger than MCLD's
  completion side); bridge = escape k-section or skew operator.
- grade: worth a note, not-probed; refine inherited from
  completion_fiber_escape_bound (large-modulus regime + k-section).
- lens: sign-site = realized target. Ledger-only.
- consumed:

### hitting_time_second_moment_pose [07-R2; probed]
- idea: MCLD start side as chain hitting-time second moments of one
  affine 2-3 walk mod p. The probe SHARPENED the bridge price with exact
  counterexamples: prime-power maxima and cross-prime coupling are
  independent data beyond the chain law — the pose covers the
  within-prime repeat layer only.
- grade: worth a note (bridge re-priced by exact evidence; foreign-tool
  surface = divisor-sum bounds on double 2-3 progressions mod p,
  Heath-Brown–Konyagin/Bourgain–Konyagin).
- lens: sign-site = conductor source; twin verified on the inhabited
  cycle. Ledger-only (folded into consecutive_chain filing's scope
  clause).
- consumed:

### corner_as_rigidity_gadget [03-5; export]
- idea: the corner cell as extremal object FOR the effective x2x3
  community (2^138 orbit points vs 2^{2.26e20} residues) — export/recruit
  value only, "no bite on L526."
- grade: worth a note (export entry; parent decides whether to surface
  externally).
- lens: n/a. Ledger-only.
- consumed:

### brs_variance_pin [01-3; not probed]
- idea: bounded-remainder-set rigidity (Kesten, Grepstad–Lev) to pin the
  O(1) in L620's band counts — "never decides; it tightens"
  (double-fenced by the agent for any deciding use: fences 2, 5).
- grade: worth a note, not-probed (supporting lemma only).
- lens: n/a (support). Ledger-only.
- consumed:

### effective_orbit_theory_vacuity [03 obstruction, quotable]
- idea (named obstruction, not a lead): effective x2x3 orbit theory is
  provably vacuous at the cell — budgeted orbit reach 2^138 points vs
  2^{2.26e20} residues; BLMV/KL-2025 rates are (logloglog Delta)^{-c} =
  3.85^{-c}. Sharp, quotable, saves future spend.
- grade: worth a note (obstruction record; carried in the survey report
  and this row).
- consumed:

### crossing_pair_l620_coordinates [07-a]
- idea: pair structure on L620's crossing coordinates (band neighbors /
  nearest-spectrum-element).
- grade: **dead** — killed by fences BY NAME: band-neighbor joint data is
  exactly the 2-adic cylinder (padic_depth_wall); nearest-element pairing
  is a magnitude instrument (relative_phase_wall, tier 1); the defect
  cocycle D -> 3D/2^a has no affine carrier site. Obstruction is
  fence-obvious: ledger-only, no corpus filing needed.
- opt-in: none (fence-level kill).
- consumed:

### n1_novelty_verdict [04 chartered pass; filing datum]
- verdict: adjacent case ADJACENT (Simons–de Weger 2005 §2.1 carries the
  chain equation verbatim; gcd corollary unstated); general N1 NOT-FOUND;
  N2 NOT-FOUND (extremal ingredients adjacent to Halbeisen–Hungerbühler
  1997); N4/N6/N7/N8 NOT-FOUND in Collatz literature; N7(iii) Mertens law
  PUBLISHED-SAME-SHAPE in the random-integer world (CRSZ 2014,
  Fernández–Fernández, Hilberdink–Luca–Tóth). Recommended citation
  repricings (novelty prose only) radioed to parent — door pages are the
  parent's pen, never the scout's.
- grade: worth a note (datum discharged; chartered charge 4 complete).
- consumed: radioed in digest.

### map_leads_status [01-MAP / 05-MAP / 06-MAP / 07-none]
- status: NO genuinely distinct second end-to-end map cleared the filing
  bar this iteration. 01-MAP (displacement-layer chain) lost its closing
  step to the cylinder floor (alpha-only counting cannot close); 05-MAP
  and 06-MAP are MCLD-program maps that converge onto the door's own
  charted route (07's explicit finding: "every path out of the pair law
  converges to MCLD or return-time mathematics, both already on the
  chart"). The commission's map prize stands open; the displacement
  layer's map candidate now waits on the FLP-automaton probe.
- grade: worth a note (status row so the hunt's state is on the record).
- consumed:

### CUT-AT-PLAN rows (dead at plan time, plan's recorded reasons)
- baker_sharpening: dead — L5 tier 1 (no family of true Archimedean
  lower bounds closes cells uniformly; angle consumes no
  integrality/position).
- spectral_jsr_norms: dead — covariance kill test, conjugation form
  (diag(1/c,1) conjugates across signs; quantity cannot place the +1).
- tape_automaton_reencodings: dead — L684 adjudicated a re-encoding;
  routes index closing prose bars tape-side entries absent new content.
- small_modulus_residue_sieves: dead — seventh amendment covers every
  invertible modulus below ~1.2e20 (padic_depth_wall).
