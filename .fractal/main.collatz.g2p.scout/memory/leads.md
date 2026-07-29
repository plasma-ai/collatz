---
name: leads
desc: |
  The scout's graded-lead ledger: every lead this scout has issued, one
  row per lead, with its grade, lens-tag, death/refine conditions, and
  parent consumption. REVIEW grades into it; PREPARE reconciles it
  against merged state. Rows are never silently removed; marks beside a
  grade are additive, never rewrites.
tags: []
sources: []
created: 2026-07-29T14:07:12Z
updated: 2026-07-29T14:07:12Z
---

# leads

The graded-lead ledger of the G2′ scout (`main.collatz.g2p.scout`). One row
per lead ever issued. Tier-0 lead language throughout: these are leads,
never verified claims.

## Legend

Each row carries, in order:

- **name** — the lead's slug (matches its corpus filing under the target
  claim's `leads/` or `routes/` folder when filed).
- **idea** — one line: what the lead proposes.
- **grade** — `worth a node` / `worth a note` / `dead` (REVIEW's pen only;
  ungraded rows are debt the next REVIEW clears before new fan-out).
- **lens** — the approach-vetting tag: completion pair, transfer identity
  named by its carrying claim, sign-site.
- **opt-in** — when dead: the recorded condition under which the lead may
  re-enter (a dead lead stays dead unless this fires).
- **refine:** — when only a version died: the needed refinement (licensed
  re-entry).
- **consumed** — whether and how the parent acted on it (child spawned,
  citation, route adopted, reply), with what became of it.

## Rows

*(none yet — no fan-out has run; REVIEW files the first rows)*

### UNGRADED DEBT (REVIEW ran out of iteration budget; next REVIEW clears these before any new fan-out)

- **reset_chain_transience** — idea: exact pd reset law 3v(x_{s'}) = D3(x_{s+1}) + 2(gap-1) (agent-verified, 386 gaps) recasts H2 as reset-chain non-escape; DIV-face kill = chain transience under Div∧CT; missing object: liminf-form excursion inequality coupling banked funding to reset seeds. grade: UNGRADED (report on disk: tmp/survey/06_foreign_kill_shapes.md; not-probed per tmp/experiment/SUMMARY.md). Reformulation-shaped — implication direction + bridge price must be read from report at grading.
- **occupancy_capacity_squeeze** — idea: Div∧CT forces R_j >= 2^j/(j^2 log^{1+eps} j) i.o. (composition L393(b)+L330(a)+L343(c)/L547(c)) vs capacity 2^{j-1}; kill reduces to j^{2+eps} capacity shave in L568 coset coordinates; agent notes depth-only routes dead by 2^{-V} wall. grade: UNGRADED (report on disk: tmp/survey/02_entropy_value_complexity.md; not-probed). Reformulation-shaped — same grading debt.
- **angle_01_commitment_profile** — NOT-SURVEYED (agent killed at salvage pre-report; transcript mineable, path in tmp/survey/LEADS.md). Never a grade.
- **angle_03_tail_events_symbolic** — NOT-SURVEYED (killed pre-report; transcript mineable). Never a grade.
  [mark, PREPARE reconciliation: the root scout's tail_event_family row is
  DEAD with the gravestone "Ret_V is Haar-co-null: every measure-class
  argument certifies the WRONG side of G2'" — the measure-class tail shapes
  of this angle are covered dead terrain; what survives for any re-run is
  singular/integrality instruments only (their note keeps max-plus Martin
  boundary explicitly not killed).]
- **angle_04_diophantine_functionals** — NOT-SURVEYED (killed pre-report; transcript mineable). Never a grade.
  [mark, PREPARE reconciliation: the root scout's foreign_graveyard row
  kills 11 imports at named sites — Baker-at-mantissas (L544(d)),
  subspace/Ridout (q^{−δ} vs q^{−1−ε}, short an order), Pila–Wilkie
  (rename), ×2×3 rigidity (L66 wall, BLMV 2009 ceiling), return-times
  (L437 boundary) among them. Any re-run of this angle surveys only what
  those graves do not name.]
- **angle_05_nonfinitary_family_cut** — NOT-SURVEYED (killed pre-report; transcript mineable; its angle5_checks.py scratch exists). Never a grade.
- **invariant_measure_angle** — grade: dead (at plan time): sign-blind at invariant-measure level; cannot name where +1 enters without importing P_p>1, whereupon it merges into commitment/tail angles. opt-in: a formulation naming its sign-site survives the cut.
- **coset_minima_literature_angle** — grade: deferred-at-plan (NOT dead): ranked survey 2, separate question; re-enters as its own survey.
  [mark, PREPARE reconciliation: the root scout's center_gate_frontier row
  (its ledger, merged in) records a verified literature baseline — NO
  published windowed-coset-minimum bound at S-unit conductors; counting
  rich but position-blind; Zudilin diagonal-only; Stewart 1980 still
  frontier; watch arithmetic holonomy bounds. Survey 2 NARROWS to the
  mission's named source checks (Shparlinski 2014 prime-power at theorem
  level; the 1999 Konyagin–Shparlinski book attribution) plus the
  descend-to-base reshaping (repulsion = base-rung bad-offset avoidance);
  never re-walk the baseline.]
- **div_h2_nosplit_angle** — grade: dead (at plan time): map of record's shorten-question carries the standing answer (no CT/NT-free kill in corpus). opt-in: a reconciliation that moves the map.

REVIEW shortfall note: grading pass could not run ($4 step budget; verification call consumed it). The two UNGRADED rows above are the priority debt; post-mortem owed on plan 10.1.

### Graded rows (clearing the UNGRADED debt above; grades read the reports on disk)

Provenance defect on both surveyed rows, recorded once: the fan-out's six
agent() calls all requested model 'opus' (meta.json evidence in the run dir
recorded in tmp/survey/LEADS.md), but the recorded per-message rows show the
agents were SERVED on claude-fable-5 (uniform, 30/30 and 32/32 rows in the
two landed transcripts). The pin did not hold on the record. Graded on the
merits with the defect named — the served model is the documented
higher-capability tier (same model as this grading seat), so the quality
floor the pin law protects was not breached; the billing tier explains the
2.2x per-agent burn. Deviation from the strict wrong-model voiding rule is
deliberate and surfaced to the parent by radio; the parent may overrule.

- **reset_chain_transience** — grade: WORTH A NODE. Posed sub-problem: (a)
  mint the exact pd reset law 3v2(x_{s'}+1) = D3(x_{s+1}) + 2(gap−1) as a
  claim-grade lemma (one page, ~30-line exact evidence script, derives from
  L241 W2i/OL0); (b) attack the liminf-form excursion inequality coupling
  banked funding η̃ to reset seeds, first tested against the dictionary's
  transport-depletion clause, with the clock-coupling gap named as the
  first obstacle. Evidence: filed at
  math/spine_potential/L528_g2_prime_top_density_kill/routes/reset_chain_transience/
  (report: tmp/survey/06_foreign_kill_shapes.md while scratch survives).
  What landing buys: the DIV-face kill = reset-chain transience —
  canonical coordinates for the map's entry-3 bar object (shape lemma:
  every (iii)-satisfier factors through the budget cone). lens: R×Z_2 at
  aperiodic addresses; sign-site: funding stream η̃ increments positive iff
  c=+1 (L146 P2 read; L393 frame); twin vacuous (CT cell empty). Battery:
  creature PASS-in-form (forcing reads value funding), realizer kills all
  finite-window weakenings (liminf form is the open content), twin PASS.
  not-probed (EXPERIMENT stood down); refine: the liminf coupling IS the
  open math — linear/affine Lyapunov family already dead
  (response-identity kill, recorded on the route page). consumed: pending.
  [mark, PREPARE reconciliation: merged upstream by the parent (L528 route
  index regenerated after scout merge); adoption still pending. The root
  scout's pd_word_class_dictionary route now on L528's ladder stands on the
  same two-line seam identity (T(x)+1 = 3(x+1)/2 ⟹ depth = parity
  run-length); the reset law is that dictionary's pd-time-scale trace.
  Compose, never duplicate — a cross-cite between the two route pages is
  REVIEW filing debt this iteration.]
  [mark: CONSUMED — parent radio 782EB5AF: both worth-a-node routes are
  folded into the parent's frontier, to be graded at the parent's next
  PLAN against the new L581 ground.]
  [mark, PREPARE reconciliation: the parent's adoption pass has now run
  (shelf reranked on L528's routes/_index) — this route was NOT adopted
  in it; it stands survey-filed awaiting adoption, listed after the six
  ranked routes. Route page untouched upstream.]
- **occupancy_capacity_squeeze** — grade: WORTH A NODE. Posed sub-problem:
  the j^{2+ε} capacity shave — prove H2∧CT ⟹ R_j ≤ 2^j/j^{2+ε} eventually,
  against the forced R_j ≥ 2^j/(j² log^{1+ε} j) i.o. from the filed chain
  L393(b)+L330(a)+L343(c)/L547(c); first increment is the pre-registered
  null-model probe of return-affine reachable-set growth at toy conductors,
  then the door-facing repulsion pose in L568/L561(a) coset coordinates.
  Evidence: filed at
  math/spine_potential/L528_g2_prime_top_density_kill/routes/occupancy_capacity_squeeze/
  (report: tmp/survey/02_entropy_value_complexity.md while scratch
  survives). What landing buys: kill(FaceDIV) via a single quantitative
  capacity question with dead shave-routes fenced (the 2^{−V} wall;
  dwell-forcing; rent-free up-excursions). lens: R×Z_2, +Z_3 on the
  sub-lead via L568/L561(a); sign-site: chain link 1, ledger positivity
  P_p>1 (c=+1 exactly); twin vacuous. Battery: realizer no-false-fire
  (1.61 finite), creature PASS (values not word stats; eventually constant
  per period), twin PASS. not-probed; refine: n/a (the bar is the open
  math). FLAG: L393(b)-(c) is tier-0 load-bearing — verification task, not
  license. Dedupe at adoption: check root's omega_core/board_composition
  for prior staking. consumed: pending.
  [mark, PREPARE reconciliation: dedupe check resolved — the root scout's
  omega_core_reformulation and board_composition_path (now on disk) do not
  stake the capacity question; no prior staking. New bearing: L568's
  descend_to_base_sampling route (root scout) reshapes the coset-coordinates
  sub-lead — anchored windowed minima sample ONE base rung's coset value
  profile along a twist-dlog walk, so the j^{2+ε} shave's repulsion pose
  becomes finite per-block avoidance of the base rung's low-value offsets;
  re-aim the sub-lead there when next surveyed.]
  [mark: CONSUMED — parent radio 782EB5AF (see the reset row's mark).]
  [mark, PREPARE reconciliation: same adoption-pass outcome as the reset
  row — NOT adopted, stands survey-filed awaiting adoption; route page
  untouched upstream. New bearing: L565's roadmap now carries the price
  note that the FLOOR route and the H2-restricted door program both
  stand, neither retiring the other — this route composes with the
  former.]
- **sadic_bad_approximation_form** — grade: WORTH A NOTE. The face kill
  restated as an S-adic shrinking-target/BAD_p statement (equivalent
  modulo the face split; bridge nil beyond it); worth = exact docking spec
  into that literature plus its price (all known outputs are
  a.e./dimension-typed — ghost + almost-all/all bricks bar them). On the
  reset_chain_transience route page. lens: sign-site = target −1 is the
  +1-map's sign-repelled climb core; does not transport to twin. upgrade:
  an all-point shrinking-target theorem = clause (ii) itself.
  [mark, PREPARE reconciliation: the upgrade target is SUPERSEDED —
  clause (ii) is now L581's theorem (tier 0 proved, on the ledger). Any
  residual docking worth re-prices against the door's sole remaining
  obligation, clause (iii) SC_HIRC(V, W+1).]
- **sparse_clock_law** — grade: WORTH A NOTE (instrument, mintable).
  Along Div∧CT tame-time mantissa ≤ log2(time) + O(1) (rent increments
  ≤ 2^{−e}/3 price each banked bit); enemy's tame returns exponentially
  sparse. Not a Psi (H2 does not read the tame clock). sign-site: rent's
  side of zero (Q>0 iff +1). upgrade: one-page lemma + evidence leg.
  [mark, PREPARE reconciliation: no corpus entry behind this note at any
  rung — filing debt flagged for REVIEW; natural home the
  reset_chain_transience route page.]
  [mark: filing debt CLEARED — filed as a recorded funding-side instrument
  on the reset_chain_transience route page.]
- **depth_stratified_packing_cap** — grade: WORTH A NOTE (instrument).
  Distinct odd values with v ≥ D in [2^j,2^{j+1}) number ≤ 2^{j−D}+1 ⟹
  deep-stratum reciprocal mass finite for any D(j) with Σ2^{−D(j)}<∞ —
  funding is log-log-shallow on every orbit; kills sourcing clause-(ii)
  growth from deep visits. Sign-blind by construction (instrument, never a
  decider). upgrade: fold into any funded reset/occupancy pose.
  [mark, PREPARE reconciliation: no corpus entry behind this note — filing
  debt flagged for REVIEW; home either route page (reset page's funding
  clause is natural).]
  [mark: filing debt CLEARED — filed beside the sparse-clock law in the
  reset route page's recorded funding-side instruments block, with a
  cross-link to the occupancy route.]
- **block_filling_exhibit** — grade: WORTH A NOTE (mintable composition).
  "Div∧CT forces R_j ≥ 2^j/(j² log^{1+ε} j) i.o. while R_j ≤ 2^{j−1}
  always" as its own claim page — population theorem shaping any future
  repulsion statement at the L568 terrain. upgrade: compose + evidence
  script (occupancy counter skeleton exists in the report).
  [mark, PREPARE reconciliation: no corpus entry behind this note — filing
  debt flagged for REVIEW; home the occupancy_capacity_squeeze route page
  (it is that route's population theorem).]
  [mark: filing debt CLEARED — composed into the occupancy route page's
  first increment as the explicit two-sided mint spec (statement plus
  occupancy-counter evidence leg); the substance already lived in that
  page's capacity-squeeze section, so the filing sharpens in place rather
  than duplicating.]
- **door_hardness_floor** — grade: WORTH A NOTE (price tag). The windowed
  coset-minimum object contains Erdős-class ×2-mod-3^k smallness problems
  as a shadow; rigidity-flavored routes inherit a.e.-typed conclusions.
  Filing home is the door page = parent/captain's pen — radioed, not
  filed by this node.
  [mark, PREPARE reconciliation: L568's door page unchanged in the merge —
  the radioed price tag is not yet filed; consumed still pending.]
  [mark: parent radio 782EB5AF — the price-tag ask is noted and rides the
  parent's next PLAN; the L568 door page has since moved (bar fixed,
  program record, design fences F-A/F-B/F-C, L581 row) — re-read before
  the next fan-out.]
  [mark, PREPARE reconciliation: door page re-read after the 4.2 merge —
  the program record is filed but the Erdős-class price tag is still
  absent from it; consumed still pending, ask still the parent's pen.]
- **ek_escape_vs_entropy** — grade: DEAD (idea, in measure form). Brick:
  limit-joining blindness — empirical-measure limits forget the integer
  graph; the creature-center measure (exact T-periodic 2-adic point,
  depths ≤ 2) satisfies every measure-level H2/CT demand. Creature leg
  FAIL; no sign-site (negation-transportable). Salvage kept as
  instruments: depth_stratified_packing_cap + sharpened L63(ii) constants.
  opt-in: a formulation retaining the graph constraint (leading/trailing
  digit joint rigidity) — Furstenberg-hard side, priced as such.
- **furstenberg_oseledets_defect** — grade: DEAD (rename + ghost). ×2×3
  rigidity reads the mantissa rotation factor (uniquely ergodic —
  equidistribution free, ghost-satisfied; measure upgrade needs positive
  entropy the enemy need not have). Oseledets slow section IS the center
  family — rename of the mantissa_center_dictionary frame; the only
  non-covariant datum is already the dictionary's sign-repulsion clause.
  opt-in: none visible (the terrain it points to is already filed).
- **least_realizer_mantissa** — grade: DEAD (idea). Bricks: genericity
  (measured ratios 0.994 supercritical vs 0.991 subcritical vs 0.980
  creature — no signal; random residue classes sit at the same ≈1) and
  clause-(ii) circularity (smallness = convergent realization = the
  realizability fence; proving no small integer follows the word
  presupposes the conjecture at scale). Report carries the measurement.
- **conditional_complexity_functionals** — grade: DEAD (idea). Bricks:
  Terras exactness (the word IS the orbit's low bits; K(x_n|w_n)=O(1)
  eventually on every orbit); K-lower-bound barrier + constant-itinerary
  ghost; the 2^{−V} wall on budget-language entropy; the verifier/orbit
  category error on locating-cost (certificate length is not an orbit-side
  conserved cost). Creature FAIL; c-cancellation makes entropy/dimension
  data sign-blind.

Iteration-product summary for the parent: 2 worth-a-node (filed as routes
on L528's ladder), 5 worth-a-note (ledger-carried; two mintable), 4 dead
with bricks, 4 not-surveyed (transcripts mineable), 2 dead-at-plan +
1 deferred-at-plan. New named bricks now on route pages: response-identity
kill, infinite-excursion loophole, clock-coupling gap, one-center-thinness,
2^{−V} wall, limit-joining blindness.

### Salvage grades and probe folds (grade-only pass: mined transcripts + the two pre-registered probes; additive to the rows above)

Provenance: the four killed transcripts were mined from disk (digests +
manifest under tmp/survey/mined/ while scratch survives). Thinking blocks
are REDACTED in stored transcripts — narrative reasoning unrecoverable;
grades below read the surviving computational record only. Probe evidence:
tmp/experiment/SUMMARY.md and verdicts.md (this-iteration provenance);
the decisive artifacts are FILED in-repo under the two routes' evidence/
(durable citations below).

- **reset_chain_transience** [mark, additive] — probe SURVIVED: fresh
  independent exact script (pd/fd classification from scratch, certified
  D3 horizon, gap-consecutiveness checked directly) verified the reset law
  on 7,006 consecutive-pd gaps, 32 seeds, values past bit-length 118, zero
  failures. The coordinate identity only — the liminf coupling (the
  route's open content) is untouched by any finite run. Evidence FILED:
  routes/reset_chain_transience/evidence/ (main.py, committed profile
  2,657 gaps, exits 0). Seam cross-cite to pd_word_class_dictionary filed
  both ways (PREPARE's named filing debt — CLEARED).
- **occupancy_capacity_squeeze** [mark, additive] — probe
  FALSIFIED-AS-PROBED, crude local version only: the local null model
  (pooled first-returns, j ≤ 23, 4.7M edges, exact) is capacity-shaped;
  named brick: the return word (1,1,3) on e ≡ 55 (mod 64), conductor 5,
  carry +19, supplies (11/432)·2^{j−1}+O(1) injective targets — positive
  density from ONE word. The idea did NOT die: refine: the shave must be
  GLOBAL (one-orbit correlations, H2/CT tail data, or growing-conductor
  family structure); the local pose is fenced on the route page. Evidence
  FILED: routes/occupancy_capacity_squeeze/evidence/ (main.py, exact
  count-formula check through j = 80, exits 0). Route page sharpened with
  the brick + the two salvage instruments below.
- **backward_word_entry_injectivity** (salvaged from angle 05's record) —
  grade: WORTH A NOTE (instrument, mintable; folded into the occupancy
  route page — compose, never duplicate). Distinct entries into B_j with
  full backward m(j)-windows (3^{m(j)} > 2^{j+1}) carry distinct window
  words (three-line argument from L557's start-free congruence + scale),
  so R_j ≤ p_x(m(j)) + m(j); with the forcing chain, Div∧CT forces
  backward-window complexity at full 3-adic capacity i.o. — the capacity
  shave restates as a complexity ceiling, in the same word coordinates
  where pd_word_class_dictionary places H2. Salvage check: injectivity +
  start-free pinning exact on 4 seeds / 107 entries (angle5_checks.py
  CK1/CK2, copy in tmp/survey/mined/). lens: R×Z_2(+Z_3 via L557 carries);
  sign-site: the window carry c_w (the +1's accumulated ledger), same
  site as the sub-lead; creature consistent (eventually periodic word,
  bounded p_x). upgrade: mint as a lemma page with evidence leg (re-run
  owed at minting); the entries-only scope note (R_j counts entries, and
  divergent orbits have distinct values) is already exact.
- **coset_low_position_dictionary** (salvaged from angle 05's record) —
  grade: WORTH A NOTE (instrument; composition check owed). For the model
  walk M_n(k) = rep_{3^n}(2^{−1} 8^{−k}): low values s ≤ X are exactly the
  units s ≡ 4,5 (mod 9), each realized at exactly ONE k per period, pinned
  by 2^{3k+1} s ≡ 1 (mod 3^n) (2 primitive root mod 3^n; exact at
  n = 5,6,7, X = 200; angle5_checks.py CK4). Makes base-rung low-offset
  avoidance an explicit dlog-indexed congruence-avoidance question.
  Recorded on the occupancy route's sub-lead with its named obligation:
  identify the model walk with descend_to_base_sampling's twist-dlog walk
  before consuming. lens: Z_3 coset side; sign enters at the walk's
  defining carry (the 2^{−1} twist is the +1 map's).
- **angle_01_commitment_profile** [mined-remainder mark — never a grade]:
  transcript mined; computational record is orientation only (reads of
  mantissa_center_dictionary evidence, ledger rows L241/L321/L568; zero
  files written, zero scripts run); reasoning redacted. NOTHING
  RECOVERABLE. Returns to the survey queue unchanged — still the unique
  unsurveyed Ψ ground, top of the next armed fan-out.
  [mark, PREPARE reconciliation: re-entry now FENCED by the door program
  record's design fences F-A/F-B/F-C (non-value-comparable,
  non-linear-corridor, tame-skeleton-reading) and re-aimed at clause
  (iii) SC_HIRC(V, W+1) — clause (ii) is L581's theorem; the queue's
  items 1–2 (SC_HIRC literature; L581 prior-art) outrank this angle.]
- **angle_03_tail_events_symbolic** [mined-remainder mark]: record is
  orientation only (L146 sign-datum row, L34 ghost row, frontier reads;
  zero files written). NOTHING RECOVERABLE. Returns to queue as already
  narrowed by the tail_event_family gravestone fence (singular/integrality
  instruments + max-plus Martin boundary only).
- **angle_04_diophantine_functionals** [mined-remainder mark]: record is
  orientation only (L548 NPT/BTF and L557 closed-form rows; zero files
  written). NOTHING RECOVERABLE. Returns to queue as narrowed by the
  foreign_graveyard fence (survey only what the 11 graves do not name).
- **angle_05_nonfinitary_family_cut** [mined-remainder mark]: the two
  instruments above are the salvage; its CK3 (schedule-separation harness)
  FAILED on its own construction (Terras realizers measured outside the
  schedule window — harness bug, not a mathematical verdict). The angle's
  core question — the non-finitary family cut itself — was never reached:
  returns to the survey queue beside angle 01.
  [mark, PREPARE reconciliation: same fencing as angle 01's mark — any
  family-cut candidate must clear F-A/F-B/F-C, and the
  forced_window_reduction reopening condition is now three clauses (the
  cut's functional must be neither value-comparable nor
  linear-corridor-triggered).]

### SC_HIRC fan-out grades (width-4 launch; all leads not-probed — the
### plan's $56 contingency ladder fired and EXPERIMENT stood down; probe
### ordering recorded in the weave for the next probe pass)

Provenance: reports at tmp/survey/sc_hirc/ (01 literature, 02 direct
attack, 03 realizer mechanisms, 04 prior art) while scratch survives;
verdict sections read from disk at grading. Pin defect THIRD
reproduction: 'opus' requested x4 (meta.json), claude-fable-5 served
uniformly (transcript rows 80/45/88/185) — graded on merits per the
standing parent-acknowledged deviation; fable billing again explains the
fan-out landing at the top of its booking.

- **anchor_ladder_decomposition** — grade: WORTH A NODE (not-probed).
  Posed sub-problem: the 3-step pre-registered probe — (a) one-page exact
  block decomposition of S(N) at a tame endpoint over consecutive-pd
  segments using only the reset law + L325(c), plus an exact reassembly
  script on L581's evidence orbits and the capped (100)^inf stream; (b)
  per-block packing-vs-mass comparison on honest orbits (L326/L259/
  depth-stratified price vs observed block mass); (c) the mechanical-word
  control that MUST fail to be priced (else word-level, F-4-dead, kill).
  What landing buys: SC_HIRC reduced to ONE residual inequality — the
  clock-coupling gap (existing route brick, reset law corollary (ii) the
  foothold) — via the only literature-licensed all-points cap shape
  (Denjoy–Koksma/Ostrowski decomposition) with per-block distinct-integer
  packing as the named a.e./all crossing device. lens: R×Z_2 on the tame
  skeleton; sign-site: S positivity = the +1 transported carry (L146 P2);
  twin vacuous (CT cell empty, L581's scope note). Battery: pre-registered
  in the probe (realizer control is step (c)); creature: prices value
  packing, not word stats, by construction. Filed:
  routes/anchor_ladder_decomposition/ on L528's ladder. consumed: pending.
  [mark, additive — probe step (i) SURVIVED: exact block reassembly
  S(N) = Σ (A(N)/3)·Q_i^sc(N) over pd-cut blocks held byte-exactly with
  the L325(c) telescope, reset law, and registered packing envelopes
  checked per block — 271 records / 14,586 tame endpoints / 690,544
  blocks / zero failures at probe bounds; periodic control reassembled
  and was correctly denied a distinct-integer packing price. Evidence
  FILED: routes/anchor_ladder_decomposition/evidence/ (main.py bare run
  exits 0; committed profile 137 records / 6,807 endpoints / 354,023
  blocks). The probed sharpening kept honest on the page: L325(c)
  telescopes the UNFILTERED mass only — the supercritical filter across
  anchor/tame clocks IS the clock-coupling residual, not assumed. Steps
  (ii)/(iii) remain the gate (CUT-AT-PLAN this pass, gated on (i));
  route page's next increment updated. Not-probed mark CLEARED.]
- **least_realizer_stewart_floor** — grade: WORTH A NODE (not-probed).
  Posed sub-problem: the fixed-arity anchor-pair elimination lemma —
  couple the supercritical increment Δν banked between consecutive H2
  anchors to v2((3^o − 2^ℓ)x_s + 2^ℓΓ) at tame-constrained S-unit
  conductors — inside the least-realizer normal form (SC_HIRC(V,W+1) ⟺
  f_{V,W+1}(m) → ∞, any rate; equivalence sketched both ways in report
  03 §1). Pre-registered probe: exact tabulation of (Δν, v2 of the
  elimination form, conductor tame-defect) per anchor pair on
  long-pd-record orbits AND both word surrogates; PASS = coupling present
  on integers, absent word-level. What landing buys: the door's coset
  family entered from the H2 side with divergence consumed only through
  L581/L326(iii). lens: R×Z_2 with Z_3 entering exactly at the S-unit
  conductor dock; sign-site: the +1 carry Γ in the transport form's
  affine term; twin: Γ changes sign on T_-, form does not transport.
  Battery: word-surrogate falsification IS the probe's pass condition.
  Filed: routes/least_realizer_stewart_floor/ on L528's ladder.
  consumed: pending.
  [mark, additive — probe FALSIFIED-AS-PROBED, displayed form only; the
  realizer fence FIRED. Named brick: the interval-length degeneracy —
  E = (3^o−2^ℓ)x_s + 2^ℓΓ collapses identically to 2^ℓ(x_{s'}−x_s), so
  v2(E) = ℓ + v2(x_{s'}−x_s) ≥ ℓ ≥ o ≥ bank: the raw floor is a
  word-level length tautology (present on every word realizer, hence
  fence-killed by construction); the normalized floor v2(x_{s'}−x_s) ≥
  bank is FALSE on both classes (13,513 pairs, integer banks to 19,
  min excess 0 at every threshold, first breaks bank 1/excess 0 on
  integer-small AND capped word). WHAT DIED: the displayed fixed-arity
  consecutive-anchor elimination instantiation. WHAT LIVES: the
  least-realizer normal form (untested), nonconsecutive-anchor
  comparisons, value-bearing invariants not reducible to interval
  length + endpoint congruence. refine: re-posed on the route page —
  a dock that subtracts ALL interval-length valuation by construction
  with an integer-only floor absent word-level. Evidence FILED:
  routes/least_realizer_stewart_floor/evidence/ (main.py bare run exits
  0, identity + mutation controls fire). Not-probed mark CLEARED.]
- **sp2_same_type_anchor_recurrence** — grade: WORTH A NODE (not-probed;
  same open complex as the reset route's liminf coupling — AVL = SC_HIRC
  in chain coordinates; SP2 is the strictly smaller question). Posed
  sub-problem: same-type anchor recurrence growth over the finite anchor
  alphabet (σ,ρ) ∈ {0..3V+2} × Z/2^{V+1} (the constancy razor: any proof
  must consume V's constancy via this pigeonhole), kill battery
  pre-registered by the report: must fail on the creature's rational
  realizer, fail on the mechanical word's per-prefix tower, be
  liminf-form per the infinite-excursion brick. First obstacle named: the
  shallow-anchor blindness wall — no existing instrument converts "pd and
  shallow" into value data. lens: sign-site = the negative supercritical
  integer centers {-1,-5,-7,-10} (+1-side; Γ/S/R positivity, L146 P2);
  twin vacuous through the empty CT cell. Filed: sharpened INTO
  routes/reset_chain_transience/ (compose, never duplicate — it is that
  route's next posed increment). consumed: pending.
- **nu_cap_reduction** — grade: WORTH A NOTE (door-facing). SC_HIRC
  discharges at the COUNT level: nu(N) ≤ B eventually on T_{W+1} is
  strictly weaker than the S-cap the door text names (L581 proves escape
  for nu directly; report 02 §1). The door page is the parent's pen — the
  restatement ask rides the outbox digest. upgrade: parent folds the
  count-level bar into the door's clause-(iii) text. sign-site: same as S
  (counts the +1 supercritical carries).
- **cd1_cd5_dwell_density** — grade: WORTH A NOTE (instrument, mintable).
  From the reset law + prepayment: pd gaps ≤ 1 + (3/2)log2(X+1) and
  depths ≤ log2(X+1) inside any value-≤X dwell — log-shallow pd anchors
  are automatic in low-value terrain. Agent-run probe 4669 gaps clean
  (exploratory weight; re-run owed at minting). upgrade: one-page
  reset-route lemma (CD1–CD5) + 30-line deterministic evidence. Filed:
  recorded on the reset route page beside the sparse-clock law.
  sign-site: the −1 pole of the seam identity (prepayment; +1-side).
- **class_minimum_inversion** — grade: WORTH A NOTE (not-probed; stays
  ledger-only until probed per the filing law). Lagarias 1985 Theorem E —
  the only published carry-cap-at-tame-times — excepts exactly the class
  minimum, and a fixed germ is eventually the minimal representative of
  every own prefix class: every published per-class Diophantine cap
  self-excludes on escaping germs. Design law: an SC_HIRC proof must read
  the cofinal Θ(1)-bit H2 depth certificates against the Ostrowski clock
  of tame returns (Terras Thm 2.1 = the published half of the clock).
  Probe spec (pre-registered, report 04): measure whether depth-≤V resets
  occupy bounded-offset Ostrowski windows around (W+1)-tame returns and
  whether supercritical increments stall near resets, on the capped
  stream + H2-witness orbits. sign-site: the depth bits are bits of x+1
  (the +1 map's seam datum).
  [mark, additive — PROBED, NO-SIGNAL under the registered
  operationalization (one-lower-scale Ostrowski windows, causal reset
  distance, stall = Δν ≤ 0): integer-side association real (near stalls
  1460/3059 vs far 109/397, strict, persists at scales 5/12/41) but NOT
  a correlation-not-word-statistics signal — both mandatory word
  controls are all-near (offset ≤ 1) and stall often (1365/2047,
  755/2047), so bounded-offset occupancy fires maximally word-level.
  Depth audit closes the broader inference: every probed statistic is a
  complete-word functional; missing piece named = the realizer bridge
  (value-bearing coordinate — least-realizer stabilization defect,
  integer packing, congruence excess after subtracting interval length —
  or a proved asymptotic bridge to ladder stabilization); the design law
  itself is NOT refuted (integer-realizability is itself non-finitary).
  Note stands worth-a-note; now probed, FILED as
  leads/class_minimum_inversion/ on L528's ladder per the filing law
  (probe artifacts stay scratch per plan — no signal, exploratory
  grade). Upgrade re-specified on the lead page.]
- **no_published_cap_baseline** — grade: WORTH A NOTE (literature
  verdict, durable). NO published theorem-level cap mechanism at the
  SC_HIRC site; absence structured (measure/dimension lanes vacuous
  against a countable dense family; the all-points island refuted at this
  site by its own extremal word; stationary models refuted outright);
  10-row near-miss table + enemy-side fence in report 01 §§6–9 (60
  VERIFIED marks). Door-facing: the parent's door-hardness pricing gains
  the countable-family vacuity argument. upgrade: none needed — this is
  the baseline future surveys never re-walk.
- **l581_composition_unpublished** — grade: WORTH A NOTE (verify-pass
  protection). Composition published NO across all six docket sources +
  Wirsching + both annotated bibliographies ("supercritical" nowhere in
  ~10^4 entry lines); closest published per-germ divergent theorems are
  Lagarias (2.31)/(2.32), both coarser. CORRECTION for the front: the
  Everett 1977 title in the mission dispatch is wrong — actual title
  "Iteration of the number theoretic function f(2n)=n, f(2n+1)=3n+2",
  Adv. Math. 25 (1977) 42–45 (source itself UNVERIFIED; secondary via
  Crandall + bibliography). Rides the outbox digest to the parent.
- **lamperti_criticality_note** — grade: WORTH A NOTE (instrument
  guidance; sign-blind design note, never a decider). The reset route's
  affine forced-density constant 0.6257 sits inside Lamperti's critical
  window below 1/log2 3 ≈ 0.6309 — published lesson: NO affine functional
  decides at critical drift; deciding objects are log-corrected scales
  with excursion-second-moment inputs. Aim the route's liminf coupling at
  log-corrected functionals of the reset seed. Filed: recorded on the
  reset route page beside the coupling clause.
- **sadic_bad_approximation_form** [mark, additive — the standing
  re-price, done]: docking re-check against SC_HIRC came back NEGATIVE —
  the cofinal-digit (H2-shaped) weakening of the BAD-digit cap is FALSE
  in its home field (BHV/Kruse line, report 01 §§3,6). Residual worth is
  the docking-spec note only; no upgrade path via shrinking targets.
- **psi_commitment_profile_ground** — CUT-AT-PLAN (queue item 3 outranked
  by items 1–2 per parent re-aim; re-enters fenced by F-A/F-B/F-C).
- **nonfinitary_family_cut** — CUT-AT-PLAN (same reason and fencing).
- **min_gap_any_form** — CUT-AT-PLAN (parent directive: off the critical
  path; no fan-out).
- **measure_class_tail_shapes** — CUT-AT-PLAN (Ret_V Haar-co-null
  gravestone; report 01 independently reconfirms the lane's vacuity).
- **windowed_coset_minima_survey2** — CUT-AT-PLAN (deferred, separate
  question, narrowed per the coset_minima_literature_angle mark).
- **ergodic_dwell_time_caps_own_agent** — CUT-AT-PLAN (folded into the
  literature angle; width-4 pricing cut, not on the merits).

Convergence note (recorded at the weave, three independent agents): the
reset/anchor ladder as correlation skeleton + fixed-realizer integer
packing as the a.e./all crossing device arrived as three normal forms
(block decomposition / pigeonhole+AVL / least-realizer floor) — signal
the parent may read as one shape with three handles.

Ledger state: TERMINAL-CLEAN — every fan-out lead above is graded (all
not-probed: EXPERIMENT stood down by the plan's cost ladder; probe
ordering held in the weave while scratch survives). CORPUS FILING: the
three worth-a-node grades are filed (two new route pages on L528's
ladder + the reset-route sharpening carrying SP2/CD/Lamperti); remaining
filing debt: NONE — worth-a-note not-probed rows stay ledger-only by the
filing law. Still pending outside this node's pen: the
door_hardness_floor price tag AND the new count-level door restatement
ask (both the parent's pen; both ride the outbox digest). Tranche state:
see calibration.md.

### Probe-queue execution pass (pre-registered SC_HIRC probes run whole;
### marks above are this pass's product — no fan-out launched)

Provenance: the three pre-registered probes (anchor-ladder step (i),
Stewart-floor tabulation, Ostrowski-stall) ran to completion on the
detached exact-arithmetic seat — verdicts + scripts + tables under
tmp/experiment/probes/ while scratch survives; the DECISIVE artifacts
are FILED in-repo (two evidence legs, both bare-run exit 0, cited in
the marks above). All formulations were sharpened and recorded BEFORE
output was examined; identity and mutation controls fired where
registered. No probe output is ungraded.

Cut-at-plan this pass (pricing or gating, never merits — standing rows
unchanged): the Ψ commitment-profile + non-finitary family-cut fan-out
(next armed survey question, width 4, F-A/F-B/F-C fenced, re-aimed at
SC_HIRC(V, W+1)); windowed_coset_minima_survey2 (queue position 3,
narrowed spec stands); anchor-ladder battery steps (ii)/(iii) (gated on
step (i) by the route's own registration — (i) now passed, so the gate
is OPEN for the next probe pass); MIN-GAP (parent directive, off the
critical path).

Ledger state after this pass: TERMINAL-CLEAN AND PROBE-CURRENT — the
three worth-a-node routes carry no unexecuted first-probe marks
(anchor-ladder step (i) survived; stewart-floor displayed form
falsified with refine re-posed; reset-route liminf coupling remains the
recorded open content, its probe being the route's open math rather
than a pre-registered script). class_minimum_inversion is probed and
filed as a lead. The next probe queue, in value order: anchor-ladder
steps (ii)+(iii) (gate open), any re-posed stewart dock when a
candidate invariant exists. Still pending outside this node's pen:
unchanged (door price tag + count-level restatement, parent's pen).
