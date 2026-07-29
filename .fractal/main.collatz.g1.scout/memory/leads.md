---
name: leads
desc: |
  The graded-lead ledger of the G1 scout: every lead this scout has
  issued, one row per lead, graded at REVIEW and reconciled at
  PREPARE. Tier-0 lead language throughout — leads, never verified
  claims.
tags: []
sources: []
created: 2026-07-29T14:48:12Z
updated: 2026-07-29T17:10:00Z
---

# leads

The ledger of every lead this scout has issued. One row per lead. Columns:

- **name** — the lead's slug (matches its corpus filing where one exists).
- **idea** — the one-line idea.
- **grade** — worth a node / worth a note / dead (REVIEW's call, never
  PREPARE's).
- **lens** — the lens-tag per `wiki/approach_vetting.md`: the completion pair
  priced and where the `+1` enters, or the kill that fired
  (falsified-by-twin-cycles / ghost-admitting).
- **opt-in** — when dead: the recorded condition that would justify reopening.
  A dead lead stays dead unless this condition is met.
- **refine** — when only a rough version died: the needed refinement (a
  licensed re-entry, distinct from a dead lead's opt-in).
- **consumed** — whether and how the parent acted on it (child spawned,
  citation, reply, route adopted into a door).

Marks are additive beside the original grade, never rewrites; a graded row
never silently disappears.

## Ledger

All 11.1 rows carry the survey-wide PIN-DEVIATION flag (opus pinned,
fable-5 served, 8/8 systemic, upgrade-direction; parent radioed P7
6028A734, ruling pending) — grades below stand on the artifacts, which are
model-independent exact arithmetic and fetched sources.

| name | idea | grade | lens | opt-in | refine | consumed |
| ---- | ---- | ----- | ---- | ------ | ------ | -------- |
| burned_seed_word_oracle | on every divergent tail the mantissa eventually equals the explicit word functional R_N = [2^{-A_N}C_N mod 3^{D_N}]; H1 realizability becomes a seed-free word problem with an effective seed floor per mismatch | worth a node | R x Z_2/Z_3; +1 at the Mersenne carries building C_N and at the v_2(x+1) oracle site; ghost input: THEOREM U arithmetic + integrality | | rep convention: residue 0 mod 3^{D_N} occurs pre-collapse (85 cases) — define R_N in [0,3^{D_N}) or post-horizon only; drop the unsound 3^{D_N-1} mutation control (weaker congruence is implied) | filed L428/routes/burned_seed_word_oracle; digest 11.1 |
| depth_dlog_ruler | depth IS the truncated 2-adic dlog of the mantissa-carry phase (mod-8 gate; ord(3 mod 2^K)=2^{K-2}; equality at deep arrivals); H1-tending = self-referential phase tracking window by window; first leg: the phase-transport recursion | worth a node | Z_2 depth vs R height; +1 at the carry 1-2^g in the phase and v_2(x+1) as the tracked address; ghost: the law's objects (mantissa, carry, coset phase) do not exist on L34's ghost | | | filed L428/routes/depth_dlog_ruler (merges 06-M1 + 07-E1 dictionary); digest 11.1 |
| bounded_type_hop_ceiling | Tijdeman 1973 S-unit gap theorem per hop gives an effective fence-free sparse-immune depth ceiling d <= B*(G,M); with L29(i) a divergent orbit performs finitely many bounded-type hops EVER (L579-B); requires the Matveev/Yu import row; NEW-1 type-ladder rigidity is the elementary co-mint | worth a node | R vs Z_3 at the type equation; +1 at the carry c = 2^g-1 (the subtracted term; LTE site); ghost: integer hop identity per occurrence | | Toy A's skeleton control was false (2^N-1 enters the pure-3-power family at N=1,2,4 — EXPERIMENT breadth.json); the mint's evidence must not carry that control; referee gcd-reduction/smoothness bookkeeping | filed L427/routes/bounded_type_hop_ceiling (merges 02-NEW-1/2/3 + 04-L579-B); digest 11.1 |
| dlog_linear_forms_trichotomy | published 2-adic Baker cap v_2(3^d m + (2^g-1)) <= C(1+log m)(1+g)(1+log d)^k composed with L579(vi): per hop pay bank churn ~L3 d, or even steps ~5g, or certify bank level >= c d/polylog d; Fragment A cumulative (H2-FLAGGED, shared credit), Target B per-block ratchet (H2-clean); residual = the burst gap | worth a node | R height vs Z_2 demand (Baker IS the two-completion pinch); +1 = the carry in 3^d m + (2^g-1), nonvanishing = carry positivity; ghost: coset representatives with heights + cross-hop conditioning | | probe checked only an integer proxy (max ratio 0.61 on 163,540+34,650 hops), NOT the transcribed C — the import row (gap A) gates any mint | filed L428/routes/dlog_linear_forms_trichotomy; digest 11.1 |
| least_representative_floors | T-FREE (no obstructed finite-modulus window at any k — proved, EXPERIMENT-regressed 40/40+12/12) + R2/R3 least-residue floor pair with one-way equality (m' < 3^d implies m' = R3; iff-form FALSE at m' = 3^d, 257 cases); any bounded-window bounded-modulus instrument is dead by theorem; the demand rate law = a least-representative growth law = L568's MISSING windowed coset-minimum floor | worth a note | two-prime pinch (Z_2 and Z_3 floors vs R budget); +1 = R3's numerator is the carry 2^g-1, R2 reads the v_2(x+1) coset | | | filed L428/leads/least_representative_floors; upgrade = parent mints the transport lemma + floor pair as vocabulary rows; 11.2 mark: merged L568 route descend_to_base_sampling attacks the same missing windowed coset-minimum floor from the G2 side (transport descent) — survey adjacency |
| word_block_pigeonhole | (01 §3.2) past the seed-burn horizon, word-block recurrences at depth budget j force pin-congruences mod 3^j feeding L579(i)'s LTE step at UNBOUNDED bank; named risk: subtraction step needs exact type equality — error control vs heights 2^A is the claim-sized work | worth a note | same sites as burned_seed_word_oracle | | toy-scale first: j <= 12 block enumeration on long orbits — not probed this iteration | ledger-only (not-probed placeholder) |
| mod8_gate_chain | deep demands force m in {5,7} mod 8 permanently on H1 tails; chain of 1-bit gates read from digit windows of word functionals; cheapest anti-correlation harness | worth a note | +1 at v_2(3^d m + 1); gate content EXPERIMENT-corroborated (formal control rejected exactly 3456/6912) | | | absorbed into depth_dlog_ruler's entry (same gate) |
| graded_pair_dichotomy | (02 §6) same-class mod-3^K gap-1 pairs: either Delta-a >= 2·3^{K-1} or Delta-a = 0 with bank agreement at FULL depth modulus; bank-free, reset-immune; in vivo Delta-a = 0 dominates (300,530 pairs) | worth a note | +1 at 3^d m + 1; cross-hop covariance shape the adaptive-coset lane needs | | probe on real orbits at K = 3,4 with merged-orbit dedup — not probed | ledger-only (not-probed placeholder) |
| novelty_pass_2603_2605 | FACTS: arXiv 2603.25753 (Chang) and 2605.13886 (Niu, WITHDRAWN May 2026) are both ORTHOGONAL to L577 — no record predicate, no clearance, no carry/reset recursion, no H1 iff; exposure remaining: Chang companion 2603.11066 (unread, 233pp), Rozier-Terracol 2502.00948 v5 | worth a note | report of facts (sources fetched, byte-identical mirrors) | | | filed L577/leads/novelty_pass_2603_2605; parent consumes for L577's flag |
| conditional_residue_trees | (03 Lead A) Chang-style exact residue-tree recursions computing next-demand distribution CONDITIONAL on finite-horizon positional-pd truncations vs the balanced marginals; locates the conditional bias or kills the finite-horizon adaptive-coset lane with exact counts | worth a note | computes the coset demand v_2(3^d m + 1) itself; bridges priced in report §1.5 | | experiment-sized; H = 1..4, moduli to 2^24 — not probed | ledger-only (not-probed placeholder) |
| diophantine_window_repulsion | (03 Lead B) Niu Thm 4(ii) height cutoff R_w = r_w 2^k/(2^k - 3^q) + Rhin-grade bounds: cheap refinancing windows are convergent-skeleton-rare and effectively height-capped; candidate near-critical floor for phi(Q) | worth a note | +1 via r_w/E_j = accumulated +1 mass (L521(e) site); killed-lane-(ii) adjacency FLAGGED — distinguisher must be stated at adoption | | six bridge obligations (report §2.4); first: transcribe 2502.00948 v5 Thm 2.4/Cor 4.3-4.4 with Rhin constants | ledger-only pending transcription |
| pillai_source_pass | FACTS: Tijdeman/Pillai/Herschfeld/Stroeker-Tijdeman/Bennett/Scott-Styer exact statements transcribed (de Weger CWI 65, Bennett 2001, Waldschmidt survey); L579(i) is published technique (orbit ASSEMBLY is the novel part); (iii) keeps constants crown; (vi) corpus-own; no published Baker application to divergent-orbit anchor structure found | worth a note | report of facts | | | filed L579/leads/pillai_source_pass; parent consumes for L579's card flag |
| envelope_extension | (04 Toy D shape) sub-envelope banks ln m = o(d/(G ln d)) force depth contraction vs L29(i) growth — extends L579(iv) to exp(o(d/log d)) banks | worth a note | Yu 2-adic cap site (+1 in the demand) | | consecutive-tail bookkeeping is the named gap; Toy D not probed | ledger-only (not-probed placeholder) |
| qdifference_window_correction | killed lane (v)'s fence reason is stale: B/A < 3/2 is the beta=0 Szasz slice; the construction's own window is GOLDEN (omega < phi, Tschakaloff 1919/Bundschuh 1974/Zudilin math/0506086) and (3,2) sits INSIDE 2-adically (L3 < 144/89; 3^89 < 2^144; 30/30 exact checks); lane stays shut on ladder-exactness + absent +1 site; AMV (D2) still owed (paywalled) | worth a note | lens honesty: the machinery reads NO +1 site (q-factorial carries are 2-adic units) — ghost-blind, direct horn use pre-killed | | | filed L527/leads/qdifference_window_correction; fence-text repair radioed to parent (their pen) |
| ruler_tracking_exclusion_M2 | the designed missing record theorem: per-window cost floor PLUS cross-window phase-tracking incompatibility at positive rate; no published record-process statement has this dependence structure (C6/C7/C13 closest, all fail) | worth a note | as depth_dlog_ruler; the incompatibility half is the new mathematics | | first fundable piece = phase-transport recursion (H2 probe not run); hardness L568-grade if phase residuals show no structure | inside depth_dlog_ruler's filed route |
| records_identification_table | pd = suffix record; L577(C) = reversed-time Lindley; L578(e) = regenerative splitting; L579(v)/(vi) = drawdown floor; L578(a) = deterministic Gumbel bound — the Wiener-Hopf package is EXHAUSTED by filed rows; burn-guard against re-buying records vocabulary | worth a note | n/a (identification, not an instrument) | | | inside depth_dlog_ruler's filed route (context section) |
| truncated_coset_spectral_H4 | (06 C13 residue) exact functional graph on (d mod 2^{j-2}, m mod 2^j) with tilted spectral trend gamma(j) — the adaptive-coset lane's quantitative go/no-go, computation not model | worth a note | consumes coset representatives (genuine-only) | | j = 8..20 computation — not probed | ledger-only (not-probed placeholder) |
| digit_ledger_E2 | E1 in L568's zero-run vocabulary at prime-power conductors; finding: Baker's cap IS a proper-segment coset-minimum floor, degenerate exactly at full-period scale (L561's realizers) — the two_completion_pin lead's missing floor is partially published; one-purchase-both-horns weave point (L548 f=1 stratum only) | worth a note | zero-runs closed by the hop's +1 carry; conductor honesty carried | | | ledger-only; weave point named for parent; 11.2 mark: merged L568 descend_to_base_sampling gives the weave point a concrete G2-side partner (windowed minima as base-profile samples along a twist-dlog walk) |
| sorting_law | foreign statements sort by conclusion type: (a) per-instance valuation caps with height slots survive; (b) counts die on geometric sparsity; (c) measure/a.e. dies on the ghost; (d) all-of-Z_2 dies on density; fund only class (a); no single-constant reformulation can carry g1 | worth a note | meta-lens (kill taxonomy) | | | ledger-only; PLAN input for future surveys |
| certified_bank_floor_mechanism | 08's auxiliary-prime completeness certificate: finite modular filters are PERIODIC — cannot empty the residual lattice when a genuine solution exists; (7,1,1) witness, translations (5760, 2160) pass all 17 primes + both pins | dead | n/a (mechanism kill, EXPERIMENT periodicity_obstruction.{md,py,json}) | a genuinely nonperiodic ingredient: effective height bound, descent, or a correctly imported Pillai/Baker theorem — exactly bounded_type_hop_ceiling's route | the (1,9) scan-bounded ceiling observation survives as data inside bounded_type_hop_ceiling | |
| K1_shrinking_targets_Z2 | dynamical Borel-Cantelli / shrinking targets in Z_2 | dead | ghost-admitting (a.e.-only; integers null; L437 boundary) | a published height-restricted p-adic shrinking-target theorem | | residue: a.e. record profile as null model |
| K2_tao_transport | Tao 2019 ensemble mixing transported to all-orbit conditional demands | dead | ghost-admitting (marginal vs conditional; iterated-limit order; L437 absorbs TaoCC) | | | residue: character sums price word designs |
| K3_martingale_record | Doob/Azuma anti-concentration conditional on the record | dead | ghost-admitting (hop autonomy: zero conditional variance; ensembles revert to K2) | | | successor object = the deterministic ledgers (burned_seed / ruler) |
| K4_character_sums | equidistribution of 3^d m mod 2^k at adaptive k | dead | ghost-admitting (self-selection; zero counting slack — exact partition, survivor count Theta(1) at every scale) | | | residue: mod8_gate_chain; dlog vocabulary |
| K5_sunit_direct | Evertse/subspace on the unrolled N-term relation | dead | structural (term count grows with N; fixed-count theorems) | | | residue: vanishing-subsum handle for word_block_pigeonhole |
| K6_mahler_znumbers | Mahler Z-numbers / x(3/2)^n carry conspiracies import | dead | structural (naked problem at-or-behind our frontier) | | | calibration: any kill NOT leaning on the +1-reinjection differential should be disbelieved |
| K7_digit_rigidity | Furstenberg x2x3 / Stewart digit blocks | dead | ghost-admitting (measure rigidity) / structural (base-sparse only) | a word forcing base-sparse X_N (record if ever appears) | | |
| zsygmondy_potentials | primitive-divisor capital on the carry sequence | dead | structural: carry = 1 identically on the g=1 face — reads zero exactly where it matters | | | arsenal note: BCZ gcd bound recorded as ineffective |
| records_evt_catalogue | C1-C13 probabilistic transfers (Renyi, geometric records, Sparre Andersen, Cramer/Lindley, extremal index, Pfeifer/Yang/B-R, drift records, Ignatov, LD counts, dynamical EVT, Markov-modulated Cramer as theorem) | dead | ghost-admitting (Ax3-grade counting shadows) or vacuity (drift records would bound H1 depth) | a record-process theorem whose bar is conditioned on the holder's internal arithmetic (= M2, filed as the designed mint) | | residues booked: null models N1/N2, statistics S3/S4, H4 computation, timing corridor |
| E3_shrinking_target_iff | the repelling-fixed-point restatement (exact iff) | dead | bridge unpayable in ergodic/topological Z_2 (no height slot); posed correctly — the kill is informative | a height-restricted p-adic shrinking-target theorem | | |
| E4_tropical_automata | (max,+)/weighted-automata growth on the clearance recursion | dead | rename of the door's deliverable + drift-only theorems + type-(19) adjacency | a pointwise eventually-always-along-records theorem consuming an affine carry sign | | Lindley identification kept as coordinates |
| E5_sunit_chain_counting | S-unit tower as counting | dead | class (b): counts concede one hit per geometric scale | | fixed-K window Baker noted for the burst gap (no overclaim; 07's arithmetic says c_K < 1 alone) | absorbed into dlog_linear_forms_trichotomy |
| E6_mahler_automatic | Mahler/automatic-sequence lane for the demand stream | dead | no functional equation carries the stream; automatic words already excluded free (L63(iii)) | | | salvage: p-adic Mahler independence literature as sharper constants for the cap |
| cut19_construction | type-(19) cut-criterion construction | dead (CUT-AT-PLAN) | walled (cut_criterion_wall) | a criterion surviving H_n bounded | | |
| score_ledger_accounting | accounting-only score-ledger attack | dead (CUT-AT-PLAN) | killed lane (record-drop currency is the clock) | per the lane's recorded condition | | |
| l305_second_bound | L305-as-second-bound | dead (CUT-AT-PLAN) | killed lane (it is the clearance identity in other coordinates) | per the lane's recorded condition | | |
| l328_per_hop | per-hop L328 pricing | dead (CUT-AT-PLAN) | killed lane (deficits sum convergently) | per the lane's recorded condition | | |
| qdiff_construction | q-difference lane construction work | dead (CUT-AT-PLAN) | fenced pending docket c | R1/R2 rewrite the fence text (transcription landed, see qdifference_window_correction); R3 (non-stationary Hecke-Mahler chain at theta = L3) reopens for USE | | fence repair routed to parent |

## Evidence notes (11.1)

Decisive artifacts read from disk this REVIEW (tmp paths are this-iteration
provenance; the durable record is inlined in the corpus filings):

- **EXPERIMENT record** `tmp/experiment/SUMMARY.md` + `AUDIT.json` (green,
  independent recomputation of both falsifying witnesses and the deep-run
  counters). Four verdict blocks, breadth + deepening, all exact integers
  under shell timeouts.
- **burned_seed_word_oracle**: deep.json — 125,294 identity/pin checks,
  114,048 collapse checks, 113,735 two-oracle checks, zero exceptions, no
  collapse reversal; escape word 200/200 mismatches, final exact strict
  seed floor 20,693 bits (A_200 = 20,700); carry-sign and A+1 mutations
  fired. Formulation defects (rep convention; unsound 3^{D-1} control)
  recorded in the refine field, not fatal.
- **depth_dlog_ruler**: breadth+deep — 4,096+65,536 live-class dictionary
  checks, 4,096+65,536 dead-end checks, 384+1,536 AP checks, 3,210+49,069
  ruler/gate checks, 2,644+40,237 minimal-representative checks,
  2,283+34,650 gap-one checks, zero exceptions; negated-carry, dropped-+1,
  shifted-ruler controls all fired; formal gate rejected exactly
  3,456/6,912. Proxy caveat: the Yu/BL constant was NOT probed.
- **certified_bank_floor_mechanism kill**: periodicity_obstruction.{md,py,
  json} — (7,1,1) solution (a,b) = (6,2); the 17-prime translation
  (Delta-a, Delta-b) = (5760, 2160) passes all congruences; generic
  argument written out. R3 iff-form falsified (257 equality cases at
  m' = 3^d); one-way floor untouched. T-FREE regression green (40/40
  lifts, 12/12 exhaustive, 5,416 slaving, 2,774 floors, controls fired).
- **Toy A**: census exactly {(1,1,2,0),(2,3,4,0),(4,4,5,1)}; no g=1 row
  with D >= 55 (L328 display); skeleton control FALSE at N = 1,2,4
  (3^4 + 2^4 - 1 = 2^5·3).
- **Docket sources**: 03 — both papers fetched (2605.13886 v1 read despite
  withdrawal; byte-identical PDF mirrors); 04 — de Weger CWI Tract 65,
  Bennett 2001 pp.1-6, Waldschmidt 0908.4031, Scott-Styer 1102.4834,
  Matveev via 1707.07229 §2 all fetched, substitutes named per statement;
  05 — Zudilin math/0506086 read whole, exact-integer transposition checks
  30/30 with margin signs as predicted; AMV Acta Arith. 127 PAYWALLED
  (debt D2 stands, so docket c is PARTIALLY discharged).
