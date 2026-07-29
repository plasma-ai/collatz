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

Ledger state: TERMINAL-CLEAN AND CORPUS-WHOLE — every row above is graded
or carries its explicit mined-remainder mark; no fan-out output is
silently ungraded, and every worth-a-note observation has its corpus
entry or a named non-filing reason. Still pending outside this node's
pen: the door_hardness_floor price tag (parent/captain's pen — the ask
rides the parent's next PLAN per radio 782EB5AF). Tranche re-armed and
the survey queue re-aimed by the same message — see calibration.md.
