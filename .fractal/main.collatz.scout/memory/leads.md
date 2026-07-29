---
name: leads
desc: |
  The graded-lead ledger of the root's scout (main.collatz.scout): one
  row per lead this scout has issued. REVIEW grades into it; PREPARE
  reconciles it against merged state every iteration. Tier-0 language
  throughout — these are leads, never verified claims.
created: 2026-07-29T11:08:27Z
updated: 2026-07-29T11:08:27Z
---

# leads

The ledger of every lead this scout has issued. One row per lead; columns:

- **lead** — short name (matches the corpus `leads/<slug>/` or
  `routes/<slug>/` entry where one is filed).
- **idea** — the one-line idea.
- **grade** — worth-a-node / worth-a-note / dead (REVIEW's pen only).
- **lens** — the lens tag: which completion pair it prices, through which
  named carrying claim, and where the +1 enters (or
  falsified-by-twin-cycles / ghost-admitting, per
  `wiki/approach_vetting.md`).
- **opt-in / refine** — for a dead lead, the recorded opt-in condition that
  alone reopens it; `refine:` marks that only a crude version died and names
  the needed refinement (a licensed re-entry, distinct from dead).
- **consumed** — whether and how the parent visibly acted on it (spawn,
  citation, reply, adoption); marked by PREPARE at reconciliation.

Rules in force: a dead lead stays dead unless its opt-in condition is met; a
graded lead is never re-surveyed from scratch; ungraded rows from a prior
iteration are debt REVIEW clears before new fan-out output lands. Marks are
additive beside the original grade, never rewrites; a graded row never
silently disappears.

## Rows

| lead | idea | grade | lens | opt-in / refine | consumed |
| --- | --- | --- | --- | --- | --- |
| board_composition_path | End-to-end L528 map from the live tier-0 board; board as stated proves L529, pd vocabulary bypassed; H2-scoped prosecution cheaper | worth-a-node | per-face sign-sites: DIV ghost-answered by integrality; SAT v2(x+1) toll; DEEP coset datum (+1-carry of b) | — | 6.2: routed to g2p (root reply B0AF3D38); adoption/ranking at g2p REVIEW post-merge; L528 shelf now dual (this map + root's face_freeze_anchor_form); 6.4: root 1.3 REPAIRED the map in place to the L528 target — board reaches L528 not L529, CARRY face H2-scoped, seam held via face-freeze route, SAT ⊆ H2 kernel-checked, gap docket g1–g10 — the live frame |
| seam_row_g0 | FLOOR + kill(CARRY) ⟹ L529 (L528/L527 vacuous); H2-scoped variant; SAT ⊆ H2 clause; the assembly exists in NO row — ten-line mint | worth-a-node | sign-free assembly (pure logic; consumes no completion data — sign lives downstream in the map) | — | 6.2: routed to ROOT's own deck (B0AF3D38) — root adjudicates the mint against its face_freeze_anchor_form filing (overlap: its F1 corollary gives FLOOR ⟹ kill(FaceDIV) free); STANDING DIRECTIVE: scout does not mint; 6.4: CONSUMED whole — root 1.3 adjudicated the seam no-mint, the dead l529-weld theorem-bricked, content absorbed into the repaired board_composition_path |
| pd_runway_desert | v2(x_{k+j}+1) ≤ v2(x_k+1)+(2/3)j from every pd time; DEEP∩H2 anchor gaps unbounded; H2-scopes the center-gate demand to anchor-desert windows | worth-a-node | covariant transfer identity (ammunition); kill it feeds consumes sign at the coset datum; ghost lacks residues | — | 6.2: routed to g2p (B0AF3D38); corpus entry rides board_composition_path's docket (anchor-desert windows) |
| exchange_weld | y ↦ (D_P·y−c_P)/3^{pm} bijects kernel classes onto coset classes mod d_P: kernel-pointwise object IS an offset-windowed ⟨2⟩-coset event at S-unit conductors; degenerate fibers d_P=1 = realized cycles (Catalan) | worth-a-node | +1 at three sites: label c_P carry; d_P=1 pole collapse; word grammar excises trivial minimizer | refine: E2 killed the general-pivot label-closure clause (quadratic-character witness d_P=2617) — file WITHOUT it, or restrict pivots to rung words (N5) / widen L568's label family | 6.2: routed to g2p (B0AF3D38); the refine re-entry is g2p's to exercise |
| sampling_law | Transport descent preserves mu, translates windows by twist dlogs; all rung minima sample ONE base profile along a walk (AP in e'-stable CF blocks); repulsion ⟺ walk avoids finite bad-offset list headed by pole at dlog₂(D_prev) | worth-a-node | +1 exact: pole = dlog of previous conductor; walk steps = dlogs of ladder errors e' | — | 6.2: routed to g2p (B0AF3D38) |
| g2p_omega | G2'-omega (omega-limit set avoids P_V) STRONGER than L528; forward bridge proved (pd closed, depth clopen, compactness, L29(iii) t1); converse leak = pd agreement-cap lemma, m ≲ 20.4·log2(value), margin 3^3<2^5 | worth-a-node | +1 via (x+1)-clock constants and LOCK 2^v ≤ x+1; periodic stratum repelled by NPT/T3; twin: divergence-only | — | 6.2: routed to g2p (B0AF3D38) |
| pd_seam_dictionary | depth = parity run-length functional (T(x)+1 = 3(x+1)/2); L527/L528 horns are verbatim word classes; every strip word of every width ∈ W_H2; z-lane comparator engine entropy-capped — composed G2'-Z closure reaches only the F3 corner | worth-a-node | weld carrier IS the +1's pole identity (distance to −1); obstruction X cites L320(d)/L540 at tier 0 | — | 6.2: routed to g2p (B0AF3D38) |
| saturation_defect_floor | Robust L541(d): linear joint 00-defect floor across u..81u would close CARRY G1 | dead | +1 entry was the Kummer summand — mechanism sound in design, floor FALSE | E1: Karp min-mean 0; u_N=2^N−3 zero-defect windows; 2^N−5 kills ALL local/bounded-storage repairs. Opt-in: instrument consuming the eventual top boundary (nonlocal archimedean input); standing enemy = near-Mersenne/twin-shadow skeleton (5↔7 shadow) | 6.2: E1 kill's G1 content (2^N−3/2^N−5 standing enemy) routed to g1 (B0AF3D38) |
| three_tau_floors | (7a) rate-free fixed-window divergence of 3^tau minima, two-line mint; (7b) effective off-stem floor via Bugeaud–Laurent p-adic two-log, exp(n/C(log offset)²), stem = degenerate family | worth-a-note (not-probed) | (7b) the linear form's "−1" IS the carry identity's +1 (L561(e) t1) | pays kernel program, NOT the S-unit gate (L557(c) fence); 6.3 probe: SURVIVED — (7a) compatible-lift monotonicity green (n<12, k≤69, all ≤6-pt fixed windows; stem M_n(P_n−1)=4 exact; forced-stabilization mutation fired 532×); (7b) analytic constant untested; corpus filing = 6.4 debt | |
| ap_recurrence_test | e'-stable AP prediction vs the 18-point windowed table; one computation = mechanism test + owed windowed_table_pass | worth-a-note (not-probed; E3 deferred on budget) | inherits sampling_law's sites | probe next EXPERIMENT; 6.3 probe: BLOCKED not-probed — the 18-point windowed table is absent from disk (owning door records all 18 constants author-recorded, unverified); no probe until the table lands | 6.5: blocked-probe radio to g2p (4AD5B77A) unanswered — still blocked |
| g2p_rig | G2'-rig: cofinal shallow-pd recurrence ⟹ eventual periodicity — EQUIVALENT (dichotomy bridge, mintable); pole absorbed into conclusion; opens rigidity toolbox | worth-a-note | ghost-admitting until realizer arithmetic consumption explicit; then +1 = realizer constants (d,a) | upgrade: mint + length-≤24 realizer census; 6.3 probe: SURVIVED — equivalence audit closes both implications propositionally (converse: eventually periodic ⟹ bounded ⟹ not divergent); census not run (lead supplies no finite-word pd cylinder convention); corpus filing = 6.4 debt | |
| g2p_rep_routing | Shallow horn reaches the kernel-pointwise object DIRECTLY (L146 P3 + pinch); center gate would pay BOTH horn branches | worth-a-note | +1 = class datum c·rho_w; least-POSITIVE-rep is order-coupled | routes to kernel-lane owner; joint profile mandatory (smallness alone universal); 6.3 probe: SURVIVED — affine/class identity zero failures on 159,920 exact checks (negated-class mutation fired 157,930×; trivial-orbit pole controls confirm smallness-alone universal); discriminatory content (near-critical density + cofinal bounded-depth weld) untested; corpus filing = 6.4 debt | |
| ess_rider | ESS coefficient-uniform finiteness closes the recursive family qualitatively IF the consumer seam resolves anchored (bounded (m,s)) | worth-a-note (conditional) | +1 = coset generator carry provenance + conductor relation | dies permanently if seam resolves Zone II; bridge = the seam + injectivity lemma; 6.3 probe: SURVIVED — five-term rank-two S-unit expansion exact; audit confirms bounded m alone leaves s uncontrolled (cannot start in generic Zone II); seam, injectivity, vanishing-subsum classification stay explicit obligations; corpus filing = 6.4 debt | |
| quantifier_corollary | Fixed-V windows vs growing anchors: the scope_fence consumer corollary decides finite program vs equidistribution; named ×3 independently (01 g10, 02 §4, 05 CII) | worth-a-note | n/a (statement work) | door-owned (scope_fence_overlap) — radioed to parent, not filed by scout | 6.2: root confirms door-parked (scope_fence_overlap); owning front consumes |
| center_gate_frontier | Literature verified: NO published windowed-coset-minimum bound at S-unit conductors; counting rich but position-blind; Zudilin diagonal-only; Stewart 1980 still frontier; watch: arithmetic holonomy bounds (CDT) | worth-a-note | n/a (baseline) | grading baseline for all center-gate leads | |
| boxed_quadratic_leg | Opener (ii) reconstruction: planted-class repulsion via LOC lattice + L328 EIM + Gauss reduction — component only | worth-a-note (not-probed) | +1 = conductor relation in lattice congruence | unplanted class (35 at (19,12)) is the standing limit; full statement not on disk (reconstruction); 6.3 probe: not-probed — no exact proposition to execute (Q(i,j) unspecified: no box, shift, normalization, or claimed bound); probing a guessed form would test only a new crude instantiation; blocked until the statement lands | 6.5: blocked-probe radio to g2p (4AD5B77A) unanswered — still blocked |
| flp_fence | Naive FLP import is creature-fodder (+1-free toral statement); legal route only through carry identities; designed-lead: FLP-analogue for the borrow machine B_D | worth-a-note (fence) | names the defect: covariance/creature kill on naive form | opt-in: window-spread theorem FOR carry dynamics | |
| zeta_lane_verdict | z-lane composed closure = F3 corner only; cannot reach L528 by comparator-shaped extension (entropy fattening h(B) ≥ (2B−L3)/L3 vs zero-entropy engine); cheapest self-advance = stratum_closure_chain link 1 (cited, not mine) | worth-a-note | lane names its +1 (c_w ports); coverage (entropy) is the kill-limiting axis | reopen: a dynamical supplier forcing H2 tails into a comparator-priceable family (strictly stronger than negating L540's refutation) | 6.2: zeta_splice obstruction routing confirmed by root |
| zlane_frontier_notes | arXiv 2607.24844 (Christoffel extremality — L363 corroborant + novelty note owed); 2603.11066 (divergence language not context-free); owed prior-art check (Sturmian conjugacy vs L346/L362) | worth-a-note | n/a | library card + attribution pass for the parent | |
| tail_event_family | Ret_V is Haar-CO-NULL: every measure-class argument (Poisson/Martin/0-1 laws) certifies the WRONG side of G2' | dead | dies on almost-all/all BY DESIGN — the family's precise gravestone | opt-in: singular instruments only (integrality); max-plus Martin boundary explicitly NOT killed | |
| density_strengthening | "Zero density/summable" forms are WEAKER than L528 (finiteness ⟹ density 0, not conversely) | dead (as separate object) | (110)^R germ-quiet family realizes positive-density shape word-level | (S-eff) effective finiteness = preferred formal target; content collapses onto z-lane's defect-tolerant-L362 object | |
| cobham_import | Cobham–Semenov / two-base Mahler rigidity | dead | premise unobtainable: no derived set recognizable in either base; −b/D ledgers rational hence vacuous | opt-in: mint a 2-automatic-and-3-structured non-rational object from the dynamics | |
| foreign_graveyard | 11 imports killed at named sites: Maynard→pressure lane; Pila–Wilkie→rename of Baker carve-out; return-times→L437 boundary (killer input = full-depth O(1) box counting); ×2×3→L66 wall (BLMV 2009 still ceiling); SGV expansion→Aff(Z[1/6]) solvable-not-perfect; Baker-at-mantissas→L544(d); subspace/Ridout→q^{−δ} vs q^{−1−ε}, short an order; thin-orbit→rename; C–Z gcd→inherited by ess_rider; Tauberian→mis-aimed; word-level combinatorics→proves too much (BL4; germ lock-in lives in Z) | dead (×11) | each names its exact obstruction site | SGV residue: "measure where the weighted operator beats its group quotient" — handed to backlog lead's owner via parent | 6.2: root confirms routing to the shallow-hover backlog owner |
| r6_kills | Equidistribution-of-shallow-returns (positive measure under critical tilt; Cesàro blind to sparse subsequences); naive Furstenberg/IP (recurrence proves the wrong direction for a null family) | dead (×2) | salvage IS g2p_omega | any equidistribution proposal must first answer the Cesàro-blindness point | |
| cut_l527_rate_law | L527 break-ledger rate law design | dead-at-plan | n/a | deferral, not obstruction: next iteration's leading candidate question | 6.2 mark: merged state sharpens it — L428 leads/record_margin_separation (H1 ⟺ clearance→∞ along pd anchors, NOT depths) + cross_horn map entry 3 (demand-rate-law GAP, owner doors/demand_rate_law) now frame the question; prime survey target; 6.3 mark: the re-pose WAS exercised at 6.2 PLAN (clearance_rate_law_survey) — fan-out ran, weave landed 18 leads, the iteration died at the SURVEY step fence before grading; the woven leads enter this ledger at 6.3 REVIEW; 6.4 mark: the rate-law question is now front-owned — g1's clearance_rate_path map holds it as the rank-1 door gap, with the g1 scout at sea |
| cut_l527_l529_maps | L527/L529 map authoring | dead-at-plan | n/a | deferral: one shell per survey; re-posable any PLAN | 6.2 mark: partly mooted — root itself filed L527 routes/anchor_clearance_reduction and L529 routes/cross_horn_live_board; remaining ground = additional genuinely distinct maps, never first maps; 6.4 mark: further mooted — L527's shelf holds two maps (record_financing_map + g1's clearance_rate_path), L529 gained three_cell_partition (root) and L528 gained div_face_direct_kill (g2p) |
| cut_backlog_mining | Dormant backlog mining (div_carry, shallow_hover) | dead-at-plan | n/a | deferral: stable ideation, minable any iteration | |
| cut_twisted_continuant | Anything under the walled twisted_continuant_invariant door | dead-at-plan | n/a | walled; opens only by captain unwalling | |
| cut_filed_reproposals | Re-proposals of filed ladder entries | dead-at-plan | n/a | permanent rule (sharpen, never duplicate) | |
| record_financing_cluster | First-attainer financing: clearance is paid exactly by the FIRST later pd anchor; H1 ⟺ 2δ_k+3δ_{k+1}−2(ρ_{k+1}−ρ_k) → ∞ on CONSECUTIVE pd anchors (nearest-neighbor demand); four faces = one object ([05-A] financing thm, [03-M1] record ledger ΣQ = 5Σd_pd−3d_first−2d_last−2Δclock exact, [02-B2] P6 spike-ban localization, [04-A] dlog coordinates); 6.3 probe: P6 collapses to ONE algebraic line from the first-attainer identity, 3d_j−2g_h = Q_i+2(e_h−e_i) — P4/P5 detour dropped | worth-a-node | transfer = L379 A-dagger (t1 read live); +1 = the sign-bearing hop congruence 3^d m ≡ 1−2^g mod 2^{g+d'}, exact and not one power more (probe-checked); anchor coordinates ghost-admitting, the demand side reads the (d,m) coupling — the consumed datum | — | 6.4: no adopt-or-challenge on record_financing_map yet; g1 3.1 minted L577/L578 on overlapping ground (from the root's opening swing, independently) and filed its own map clearance_rate_path — the two-map overlap on L527's shelf is 6.4 ground; 6.5: CONSUMED — routed to g1 with its posed sub-problem, and record_financing_map flagged to g1 for adopt/rank/challenge (root 6AEE2E31; g1's wave not yet in the merge tree, so no adopt/challenge visible on disk) |
| state_dependent_delta_law | The δ-law quarry survives its crude kill: a record-decrement lower bound must read (d,m) STATE, never schedule alone; value-side floor Σδ ≥ (5−3L3)·clock − 3·log2 y_0 stands unconditional as the foothold | worth-a-note | +1 site = run law + clock g = v2(3^d m −1) (inherits the cluster's sites) | refine: uniform/schedule-only forms dead at ANY fidelity (see uniform_flat_run_law, schedule_level_insufficiency); design site = L378/L381 freshness rows (t1) read as gate constraints; rides record_financing_map entry 7 | 6.4 mark: L579 (bounded-recycling exclusion, t0) IS a state-dependent demand-law fragment — bounded gaps + bounded mantissas excluded fence-free; the quarry's frame validated by the front; the next-fragment question is prime survey ground |
| uniform_flat_run_law | "No 3 consecutive flat record decrements" and every uniform flat-run bound: FALSE | dead | n/a (killed before pricing) | opt-in: none — constructive kill (seed 908577341, three zero decrements; construction gives arbitrarily long flat runs on CONVERGENT orbits); surviving quarry = state_dependent_delta_law | |
| schedule_level_insufficiency | The demand rate law is unreachable from schedule-level data: witness W passes the ENTIRE tier-1 price board while realizing H1; financing words are dense (cascade); every finite spike staircase is genuinely realized AND completable to convergence — the ban must consume GLOBAL divergence-discriminating input; needed input isolated: residue position of L381 LOCK vs the minus-one coset at recurring absolute scales | dead (the schedule-level lane) | the lane's defect named: schedule data is +1-blind at the demand site — the (d,m) coupling carries the entire remaining content (the ghost fence made constructive) | opt-in: executable kill test — project any proposal to (d_i,g_i,s_i) and evaluate on W (deep 2k+3 / shallow 1, g ≡ 1, log2 m_0 ≥ 10); any survivor names its non-schedule input first | |
| collar_inertness | Split m = 3^a·m~: on the collar h(m~) ≤ d/(C1(log d)²) the two-log (BL96 p=2) caps the gap (no crash) and the n-log (Palojärvi–Seppälä) caps the next depth (no spike); LTE closes the stem m~=1 exactly ⟹ the 2-power skeleton can NEVER finance clearance — under H1 every spike converts already-held mantissa height | worth-a-node | consumption design at the G1 site; +1 = the −(1−2^g) carry term inside the linear form (fence-3d differentiation from dead L544(d) Baker-at-mantissas; boundary = the λ≥1 locus) | pre-registered kill test: creature/covariance at 3n+c on any divergence conclusion built on it; fence: height_darkness_fence | 6.5: CONSUMED — routed to g1 with the BL96/PS instantiation (root 6AEE2E31) |
| forced_payment_fragment | Record staircase decays linearly (certified; L521 t1 ceiling L3−1 < 2/3) ⟹ H1 owes a forced payment per induced hop — the demand door's lower-law branch | worth-a-note | rides the cluster's sites | upgrade: statement work + one adversarial pass; first consumer of the financing identity; rides record_financing_map entry 5 | 6.4 mark: L578 (financing cap) + L579 (first fragment) bear directly on the lower-law branch — read both live before filing |
| record_skeleton_package | M1.a–e + M2 bookkeeping: mandatory decrement rate 5−3L3, financing horizon, Q caps, carry tax, last-argmax-is-pd, pd-reset propagation, terminal-reset deferral-inflation identity — unconditional, elementary, twin-symmetric (honest: no discriminator) | worth-a-note | twin-symmetric by construction — bookkeeping, not a kill; consumes no sign datum | upgrade: file as recorded statements (three-line proofs each; probes green 280k+ checks + the 6.3 cluster probe); rides record_financing_map entry 6 | |
| pinning_population_nogo | 2/5-pinning law (necessary condition on record schedules) + population-instrument no-go (skeleton census at K≈100 vs 2^{0.6K}) | worth-a-note (not-probed) | ghost-admitting, twin-symmetric (recorded) — the durable half is the no-go: population instruments cannot see the pinning | the pinning law rides record_skeleton_package if filed | |
| gauss_schneider_transition | The induced pd-skeleton transition law is a twisted 2-adic Gauss–Schneider algorithm between the poles +1 and −1 (reformulation; direction: equivalent-as-coordinates) | worth-a-note (not-probed) | +1 = the pole choice — the demand target's Mersenne sign is the lane's fingerprint | bridge obligation: derive the transition law as a recorded statement; first probe = the gate computation (report 05 Finding C) | |
| same_mantissa_double_finance_cap | Elementary unconditional cap on double-financing from the same mantissa | worth-a-note (not-probed) | rides the cluster's coupling site | upgrade: cheap exact check, then price its consumer | |
| maxplus_martin_organizer | The one not-killed measure-class lane: singular max-plus Martin boundary — classification-only re-grade, corridor-cone Busemann computation, exact-tower S-unit stratum (offer to L529's cross-gap ground) | worth-a-note (not-probed) | weaker-but-informative organizer; singular instruments only — tail_event_family's recorded exception | probe: truncated Martin-kernel computation on corridor rays | 6.4: probe EXECUTED via E3 (Bellman) and SUPERSEDED — the named truncated-kernel computation is circular as posed (the exact stop kernel's AGW Green entry A*_{n,†} IS the orbit sup u*(n); e3_bellman deepening.md); the organizer's live successor is maxplus_bellman_form with upgrade condition = depth-weighted kernel + non-circular comparison theorem |
| height_darkness_fence | Why effective p-adic machinery cannot reach bulk orbit-determined mantissas: λ≥1 height linearity derived at the G1 site + term-count blowup along the telescope; two exact reopening conditions recorded | worth-a-note (fence) | names the lane defect (flp_fence precedent) | fence for all future p-adic leads at this site; full text preserved in collar_inertness evidence | |
| ostrowski_sturmian_dead | The pd boundary is RATIONAL (slope 2/3; the horn pair = two adjacent Stern–Brocot certificates) — Ostrowski/Sturmian rigidity does not attach to H1 | dead | n/a — the import's premise (log2(3)-irrational boundary) fails at this site | opt-in: an instrument reading the log2(3) direction at a site OTHER than the pd boundary; recorded so the import is never re-bought | |
| demand_door_instrument_audit | The demand door's three candidate instruments are ONE: L305 meter = recursion (C) at pd granularity; [d2] never engages under H1; only the coset-minimum instrument reads what witness W cannot fake | worth-a-note (door-routed) | n/a (door hygiene) | routed to parent by radio (scout never edits doors) | 6.3: radioed in the REVIEW digest; 6.4 mark: L527 doors/break_ledger_rate updated by g1 3.1 — likely consumed; verify the citation if L527 ground is surveyed; 6.5: CONSUMED — root relayed the door note to the door's owner (6AEE2E31) |
| angle_01_spike_supply | NOT SURVEYED — 6.2 fan-out angle FAILED (agent ran 47+ min, no report by weave close); ground partially covered by [02-B2]'s falsifier design and [03-M5]'s flat-record foothold | ungraded (not-surveyed) → 6.4: CLOSED (dead-at-plan: no redo) | n/a | redo decision belongs to 6.4 PLAN, priced; nothing to grade | 6.4 mark: the ground shifted — L577–L579 minted, L428 repaired onto the clearance, g1 scout at sea; re-read the angle's frame against the new claims before pricing any redo; 6.4 REVIEW: closed per 6.4 PLAN §0 — ground front-owned (L577/L578/L579 + the g1 scout at sea cover spike financing; the 6.3 probe record — realizability probe 03, witness W — already covers the schedule-realizability half); fleet width goes where no front scout stands |
| cuts_62_plan | 6.2 PLAN cuts C1–C6: C1 windowed coset-minimum purchases (mechanism owned by L428 leads/one_purchase_both_horns, g2p-routed); C2 seam_row_g0 mint (root do-not-mint standing); C3 measure-class rate arguments (tail_event_family + r6_kills gravestones; singular lane preserved inside angle 03); C4 naive FLP/window-spread imports (flp_fence; opt-in unchanged); C5 fresh first maps for L528/L529 (shelves stocked; only genuinely distinct maps licensed); C6 re-survey of g2p-routed rows (parent directive B0AF3D38) | dead-at-plan (×6) | n/a | each reopens only per its cited row's stated opt-in | |
| cut_63_angle01_redo | Width-1–2 redo of spike_supply (schedule realizability / anti-concentration / freshness composition) | dead-at-plan | n/a | cut by captain directive C6F089B9 (no fresh fan-out at 6.3); re-posable at 6.4 PLAN if priced | |
| f2_bare_cell_budget | F2 closes NT-free on the partition's bare cells: LOCK (L521 t1) + D3 tent (L194 t0) pay height/time readings hypothesis-free; excursion join of L45(i)+(iii)/L31/L63 (t1) forces mean entry depth liminf ≥ 1/(L3−1) = 1.7095 (the L544(c)/L402 supercritical-supply constant, orbit-forced), pointwise budget N ≤ O(L3−1) − Δlog2 n + log2 P + 2, growth-graded floor, D-cap rederiving L542(c) at D=1 and L540's pin-ceiling at D=2; fence half: no bare-cell deep-entry RECURRENCE floor possible (L45(iv), L31(v)(a), branch-uniformity) | worth-a-node | (R1) is the pole identity itself — R vs Z_2 in one inequality; +1 at the depth clock a_k; sign-blind forced structure per L45(v) — ammunition, never a kill | refine: verbatim every-cut excursion identity FALSE (E1: counterexample starter 3, K=1, over 12,800,000 prefixes); repaired boundary-aligned form PROVEN (e1 deepening.md: 9,502,025 aligned cuts zero failures, +2 slack sharp at starter 1) — the mint splits the all-cut budget (N = O − O^{t≥2}, e ≥ O+N−2) from the completion-aligned mean theorem; "sharp" only vs the abstract marginal stratum | 6.4: filed L529 routes/bare_cell_deep_entry_budget (posed sub-problem = the repaired mint); digest to parent |
| mersenne_shadow_d2 | Cell (a) first open case (D=2): divergence ⟺ 2-adic shadowing of the −5 Catalan-degenerate cycle at ≥ 0.7095 climbing-block density; dictionary EXACT with constant pinned: r climbing blocks ⟺ x ≡ −5 (mod 2^{3r+1}); exit law 2^{3L}s−5 ↦ 9^L s−5; top-boundary cap r ≤ log2(x)/3 enters via saturation_defect_floor's recorded opt-in; recharge = ⟨9⟩-coset / Pascal-mod-2^s automatic family | worth-a-note | R (0.17 bits/block growth) vs Z_2 (3 bits/block shadow agreement); transfer = hop congruence (t ≤ D instance); +1 twice: carry making −5 integral at the Catalan unit 2^3−3^2=1, and the −1 in g; ghost has no m | refine: collar weld DEAD (E2: zero proxy-collar hits in 1,048,576 climbing states; x=11 gives 64≤2, false by 62 — bounded d SHRINKS the collar); density→scale bridge MISSING with sharp enemy structure ((CCCN)^∞: climbing density 3/4 > 0.7095, drift 2187/2048 > 1, max run 3, ONE fixed recharge scale v2(x+5) cycling 10,7,4,1, realizer −3767/139, integer approximants verified M ≤ 20) — the bridge "positive divergent D=2 + high climb density ⇒ unbounded v2(x+5)" needs a mechanism consuming divergence+positivity, else finite-word statistics behind the ghost fence | 6.4: filed L529 leads/mersenne_shadow_d2 (dictionary as universal D=2 test bench; bridge as the open question) |
| maxplus_bellman_form | L529 ⟺ finiteness of the minimal solution of V = max(id, V∘T) (minimal solution = orbit sup); direction EQUIVALENT, bridge = L29(i) t1 + short lemma; turns the dormant max-plus door entry + maxplus_martin_organizer into an exact whole-L529 reformulation on the singular lane (does not factor through the measure algebra) | worth-a-note | finiteness is archimedean; +1 at records (odd-step carry), at the depth-descent superharmonic piece, at the (d,m) coupling on cell-(c) rays; ghost has V ≡ ∞ while passing Ax1–Ax3 — a candidate majorant must name its arithmetic observables | upgrade: Martin leverage CIRCULAR as posed (E3 deepening: exact stop kernel — reward 0 on n→T(n), log n on n→†— gives AGW Green entry A*_{n,†} = u*(n) itself; representation theorem supplies no nonexistence⇒calibrated-ray alternative); upgrade condition = a depth-weighted kernel + a non-circular comparison theorem to the stop kernel | 6.4: filed L529 leads/maxplus_bellman_form (equivalence + circularity obstruction inline); supersedes the organizer row's probe |
| one_gate_three_cell | Second end-to-end L529 map candidate: one divergence-conditioned windowed coset floor at 3^n conductors (L548 t1 + L561(e) t1 + L564 t0 census) pays cell (c) via the financing leg and cell (b) via the index-3 kernel-stratum weld; cell (a) bare; FLOOR/face-freeze/adoption/KS-tail deleted from the path; gap docket G-A..G-E | worth-a-note | per-cell ghost/sign audit in report 04: (c) hop congruence + coupling, (b) −b/D digit ledger + 2^e M = 1+3^n t, (a) top boundary + v2(x+1) toll; gate floors non-covariant | refine: G-A VERIFIED but termwise definitional (E4: 6,560 canonical entries + 418,000 windows zero failures, mutations fired, full-period minimum 4 = L561(c)) — an indexing weld of L548/L561, not a promotion; G-B is NOT YET A PROPOSITION: five missing quantified objects (non-finitary tail predicate, supply on every divergent orbit, exclusion of every finite itinerary, strict interior position, separated bounds at one scale); "runs bounded, density supercritical" is finitary and stays behind the walled route's contamination verdict; "divergence-conditioned" without an independent predicate is oracle-circular | 6.4: filed L529 leads/one_gate_three_cell (composition + the five G-B obligations inline; NOT a route/map until G-B is posed); 6.5 mark: L581 minted (t0 — divergent + cofinally W-tame ⟹ supercritical count escape at width W+1) lands on the tame-face ground beside G-B — read live before any further G-B pose |
| carry_divisor_churn_price | gcd(m_k, m_{k+r}) divides the compounded carry C_r, STRICTLY POSITIVE (+1's one-sided carry, L146 datum) and mantissa-free/schedule-local in size (log2 C_r = O(window budget)) ⟹ large primes cannot recur across cheap windows; extends r=1 freshness rows (L378, cofactor law) to all r; lands on L579's churn face; the unique (α)-currency object in sight; behind it (α)+ESS runs to an ineffectivity-legal cell-(c) kill | worth-a-note (not-probed by EXPERIMENT; agent inline legs green: 8,683 windows, r ≤ 8, 65 seeds incl. 908577341, zero failures, drop-one-carry-term mutation fired) | non-schedule input = mantissa prime support (passes witness W by construction); ghost consumes THEOREM U; +1 = positivity of every C_r term | bridge obligation = the spike-window budget lemma (under H1 financed spikes recur within windows whose schedule budget is o(the prime mass their mantissas carry)) — owner g1/L428 demand-rate ground; informative either way | 6.4: SHARPENED INTO existing L428 leads/cofactor_divides_carry (size reading + non-recurrence corollary folded in — no duplicate slug); flagged to g1 in digest |
| ineffectivity_quantifier_note | H1 is an infinitude, so a PER-ORBIT INEFFECTIVE finiteness statement suffices for the fleet-level L527 target even though height-darkness rightly prices it dead for the front's rate law; one opt-in — (α) — now guards Baker, subspace, AND ZP | worth-a-note (standing note) | n/a (quantifier bookkeeping) | fenced by the vanishing-quality stone: currently uninhabited; changes what a future (α)-discharge buys | |
| l17_space_boundedness | L17's tag bridge can only state the FULL conjecture; by L17(iii), "run of D from a^n has bounded configuration length ⟺ n non-divergent" — L529 IS the tag system's SPACE-boundedness, full conjecture its termination, delta exactly G0 | worth-a-note | n/a (statement sharpening; rides record_jump_termination's lens) | corpus-new one-liner, fleet-filable; rides the record_jump entry | 6.4: folded into L529 leads/record_jump_termination filing |
| record_jump_termination | L529 ⟺ termination of the record-jump map NR (cycles invisible) ⟺ (Podelski–Rybalchenko + infinite Ramsey) a FINITE family of well-founded relations covers all composed record pairs; W_depth = depth-descent identity held free; horns become COVERAGE questions on one finite family; L41/L51/L90 walls do not apply as stated (record granularity + disjunctive certificates) | worth-a-note | ghost kills size-only families (its record pairs are consecutive sizes); +1 at records, at W_depth, at the coupling on cell-(c) pairs | pre-registered kill test BEFORE any interpretation search: L51-style forcing at record granularity vs per-residue-affine W_k; upgrade: coverage audit (fraction of record pairs W_depth covers, stratified) | 6.4: filed L529 leads/record_jump_termination (with the L17 space-boundedness sharpening inline) |
| l529_eff_family | L529-eff(f): ∀n max_k T^k(n) ≤ f(n) — STRONGER, Π01 decidable matrix (pigeonhole within f(n)+1 steps); provability pricing: PA-provable L529 ⟹ provably-total excursion bound | worth-a-note | axiom-level proof of any L529-eff(f) impossible (L34(d) ghost family) — bound's proof must consume carry data | bridge (converse) is conjecture-shaped and REAL; shelf lead, never a funding target | ledger-only (filing deferred; low value density vs pen time) |
| denominator_fibration | T on Z_2 ∩ Q preserves denominators; the denominator-q fiber IS the 3n+q family — the covariance family is ONE map's fibration; L529-Q (no rational divergence) = covariance-saturated target; creature becomes DATA (bounded-storage coasting realized as a cycle in fiber q=5077565), forcing cell-(a) legs to consume the conductor/height datum | worth-a-note | +1 = the fiber label itself; coupling transports fiber-wise to g = v2(3^d m − q) | consult g2p before deeper filing (the height/denominator pinch is L568-lane ground) | ledger-only pending g2p consult (flagged in digest) |
| mahler_holonomic_pincer | The corpus holds one rigidity jaw at t1 (L172: divergent ⟹ orbit generating function irrational) beside published rationality dichotomies (vdP–Shparlinski, Bézivin, Schäfke–Singer two-base Mahler); missing jaw stated: BoundedDepth + Div ⟹ a second 3-structured functional constraint from a published-rigidity class; cell (a) right first target (regular support Σ_D, finite depth alphabet, Mersenne-offset affine weights) | worth-a-note | R vs Z_2 through radius/boundary (Szegő) vs Mahler structure; +1 = the inhomogeneous carry term of the functional equation | the 3-side structure is the named gap (where every automaticity import died); first increment = statement work; L541(d) is the corpus's own range-5 exemplar | ledger-only (statement-work lead; no cheap executable leg beyond mersenne_shadow_d2's) |
| valuation_transfer_2to3 | Per-hop 2→3 valuation transfer: v3(m_{k+1}) = min(d_k + v3(m_k), v3(2^{g_k} − 1)); LTE makes gap parity write the next mantissa's 3-adic depth — g ≡ 1 lanes manufacture 3-coprime mantissas forever; 3-divisible collar stock only from schedule-visible even gaps | worth-a-note (instrument note, routed) | couples the two finite completions at the +1's carry, no height paid | custody: g1-front ground (collar_inertness owner) — routed via digest, not filed by scout | 6.4: routed to g1 in digest |
| bt_mean_channel | Banach–Tarski / Tarski-alternative bridges to L529 SEVERED unconditionally: T-invariant finitely-additive means on Z+ vanishing on finite sets EXIST in every world (Markov–Kakutani on the w*-compact convex set; constructive backward level-lift along stopping-level sets A_j, T maps A_{j+1} onto A_j) — the object paradoxicality would forbid is always present; only mean-form equivalent is basin-anchored = oracle-circular | dead | n/a — the channel carries zero bits about L529 by construction; generalizes tail_event_family to the finitely-additive channel on Z+ | opt-in: none for the alternative-shaped bridge; the chartered BT program's L529 leg should consume this stone (existence fact classical — no novelty claimed; the obstruction FRAMING is the contribution); convergence: 05's stone S3 independently reaches the same verdict | 6.4: filed L529 leads/banach_tarski_mean_channel (status dead); flagged to parent (chartered-program relevance); 6.5 mark: BT program cells adjudicated upstream (d1–d3 dead-with-obstruction, d4 closed to one question) — the stone stands consistent, no consumption visible on disk yet |
| h1_seam_stones_64 | Four stones at the (d,m)-coupling seam: (1) VANISHING QUALITY — H1 demand events carry no positive valuation/height exponent, so ALL threshold-quality finiteness (Roth/Ridout, subspace, bounded-height ZP/BMZ, Baker carve-outs) fails at single events by every order, independent of effectivity; (2) ZP PREMISE — mantissa coordinate rank-infinite along every tail (certified by t1 freshness rows L378 + cofactor law); (3) SML/DML — conclusion subsumed by exact cyclotomy (one class per scale), premise fails (T 2-adically expanding, non-injective; interpolable stratum = eventually periodic = G0 face); (4) HOLONOMY/BOREL–DWORK — rateless H1 buys 2-adic radius exactly 1; capacity machinery consumes the rate law, cannot produce it; bounded-nonzero-deep spec inhabitants provably reduce to POSITION data = L568's family (independent re-derivation of the demand door's isolation); plus Mahler diagonal δ(d) mint attaches to no functional equation (unpriceable, recorded) | dead (×4 + 1 unpriceable) | each names its exact site (H1's quantifier; the premise; expansion/non-injectivity; radius product = 1) | opt-ins: all four coalesce onto height-darkness (α) — one opt-in now guards the whole S-unit/interpolation/holonomy corner; second-source confirmation mark added to demand_door_instrument_audit | ledger row is the record (foreign_graveyard precedent); (α)-coalescence flagged to g1 in digest |
| l529_reform_stones_64 | Three stones on the reformulation quarry: (1) escape-rate forms strictly WEAKER (ghost family realizes divergent rates dense near 0 — L34(d); rate-floor bridge is conjecture-grade); (2) smallness-based integrality forms VACUOUS (Z dense in Z_2; content only when arithmetic, where it is already the L568/financing pinch — correct filed form of the integer/rational dichotomy is the denominator fibration, never a closed-null claim); (3) tropical limitedness import killed by L114/L69 non-regularity before pricing | dead (×3) | sites named per stone | opt-ins: (1) file rate proposals weaker-but-informative; (2) none; (3) recognizable presentation of the record functional, which L114 forbids at the natural alphabet | ledger row is the record |
| cell_a_stones_64 | Cell-(a) stones: finite-modulus equidistribution exact and VACUOUS (dies at the carry-crossing — middle bits of 3-power multiples, height-dark site); pure-2-power coset repulsion PROVABLY ABSENT (Terras saturation — center gate never gets cheaper at 2-power conductors); word-level/statistical closure at D ≥ 2 TOTAL by inhabited witnesses (−5 cycle, (110)-ghost, creature); set-level Cobham import stays dead at its recorded gravestone; §6 kill list (pressure/variational, wholesale renormalized import, ×2×3 Furstenberg, counting/tower density) with sites | dead (×5 clusters) | the three-wall resistance statement: any cell-(a) kill threads (α) word-level by reading m, (β) manufactured digits by top boundary or automatic structure, (γ) null-set demand by exact pointwise ledger | opt-ins per recorded rows (E1 top-boundary opt-in; cobham opt-in; height-darkness reopening) | ledger row is the record |
| plain_lanes_map | The three-cells-as-lanes map filed plain | dead (as a separate map) | n/a | rename of the incumbent (same four payments, new labels); earns its place only as the coordinate system of a map that changes the payments | |
| joint_potential_class | One Lyapunov/potential functional over all three cells, proposed without a formula | dead-at-lens | Axiom 2: extensionally a functional of the depth-and-value stream; every concrete instance lands in an existing lane; σ-triviality (if the conjecture is true a perfect Lyapunov function exists trivially) | opt-in: a NAMED formula with its +1 site — then it routes to its lane's owner, not to a joint shelf | |
| f2_statement_recovery_note | Corpus bookkeeping: L396 asserts "(F2) the deep-entry floor" BY NAME ONLY — the source text is not on disk; the only descriptors are the name, "a three-line argument", and the door gloss | worth-a-note (bookkeeping) | n/a | surfaced to parent in digest (the fix is the f2_bare_cell_budget mint, which disposes of every reading conservatively) | 6.4: digest |
| cuts_64_plan | 6.4 PLAN cuts C1–C5: C1 L527 two-map overlap (front-owned; radio flag instead); C2 spike_supply redo (mooted by L577–L579 + g1 scout); C3 L526/L528 front-internal ground (complement rule); C4 measure-algebra rate arguments (gravestones; opt-ins unmet); C5 graveyarded imports without opt-in (permanent rule) | dead-at-plan (×5) | n/a | each reopens only per its cited row's stated opt-in | |

## Iteration 6.1 grading notes (decisive evidence per row)

Survey: 6/6 opus/max reports (23–31 min each, pins verified); weave
`tmp/survey/LEADS.md`; EXPERIMENT `tmp/experiment/SUMMARY.md` — E1, E2 run
with exact certificates, AUDIT.txt clean rerun. tmp/ paths are this-iteration
provenance only; durable evidence inlined here and in the corpus filings.

- **seam_row_g0 / board map**: the assembly's absence verified by grep of
  g2_divergence (pd vocabulary appears only in area-chapter framing and the
  L540/L566 no-go list); L565/L566 carry explicit non-assertion clauses.
  Proof sketch: divergent orbit → cofinally tame or not (excluded middle);
  tame dies on FLOOR via L393(b)/L325(c),(e); else L396's face; SAT ⊆ H2 via
  kernel pd-recurrence. Mechanical legs ran green in-survey (depth-descent
  identity to 2·10^5; pd forward cap on 7 long orbits; exact drift identity
  at k ≤ 2000, Fraction arithmetic).
- **exchange_weld**: E2 reran report-03 P1–P6 ALL GREEN (identity, degeneracy
  census — d_P=1 exactly realized-cycle words both signs, F1 boundary,
  creature at (27,17) with word (2,1)^8·3). Kill: general-pivot label
  closure — at rung (19,12), cyclic pivot (2,2,1,2,1,2,2,1,2), c_P=81725,
  d_P=2617 prime: target 2109 has 2109^1308 ≡ −1 (mod 2617) while
  (−1)^1308=2^1308=3^1308=1 — outside ⟨−1,2,3⟩ entirely (Euler criterion;
  verify_obstruction.py). Conductor-transport branch (a) structurally empty:
  3 ∤ |2^A−3^K| off K=0 (coprimality); F1 fiber = Catalan-collapsed
  realized-cycle cusp. Index-3 branch (b) priced closed (factor 4 attained;
  subset direction free).
- **sampling_law**: worked exact case read from report 02 — (27,17) minus
  minimizer 33363@t=4 descends to S=47=|2^7−3^4| at offset 1690/1705 of
  (19,12); pole census: element 1 at offset 370 = dlog₂(13) = dlog₂(D_prev).
- **saturation_defect_floor kill**: E1 certificate — 162 reachable states,
  exact Karp min mean 0 via one-state loop carries (2,2,2,2); u_N = 2^N−3
  (N ≥ 11): whole-word five-track defects (0,0,3,0,6); deepening 2^N−5:
  x_{2r} = 9^r·2^{N−3r}−5 bounded-depth growing segments, defect ≤ 10.
- **g2p_omega**: forward-bridge inputs all held (compactness, clopen depth,
  closed pd, L29(iii) tier 1 read live); agreement-cap constants
  1/(5/3−L3) = 12.239, cap 20.399 verified numerically in-survey.
- **not-probed rows** (three_tau_floors, ap_recurrence_test, g2p_rig,
  g2p_rep_routing, ess_rider, boxed_quadratic_leg): survey-derivation
  evidence only; EXPERIMENT probe deferred on budget (E3–E5) — corpus filing
  deferred with it; pick up next iteration.
- **Budget deviation for the post-mortem**: fan-out burned ~$75 vs $55 PRIOR;
  EXPERIMENT compressed $18 → ~$5 actual; REVIEW runs in the tail.

## 6.2 PREPARE reconciliation (marks are additive; grades untouched)

Parent reply B0AF3D38 (root triage of the 6.1 batch) is the consumption
record: six rows routed to g2p, seam_row_g0 to the root's own deck with a
standing do-not-mint directive, the E1 kill's G1 content to g1, door-parked
items confirmed. Filing debt: none — every worth-a-node row has a corpus
entry (pd_runway_desert rides board_composition_path's docket; seam_row_g0
is deliberately unfiled per the root's directive); no duplicate-slug
filings found in the merged targets' folders. Ungraded debt: none. The six
worth-a-note (not-probed) rows still await their E3–E5 probes — EXPERIMENT
6.2 ground, corpus filing follows what survives. Dead rows: no opt-in
condition met by the merged state; all stay dead. exchange_weld's refine
re-entry now belongs to g2p with the row. New survey frame carried to PLAN:
the L527/L529 rate-law question (see cut_l527_rate_law's 6.2 mark).

## 6.3 PREPARE reconciliation (marks are additive; grades untouched)

Iteration 6.2 died at the SURVEY step fence (3600s timeout) AFTER its weave
landed whole: 18 woven, ungraded leads on the clearance rate-law question
(plan `2026-07-29T13:20:52.705Z-6.2-clearance_rate_law_survey.md`), archived
at `tmp/archive/survey_6.2/`; angle 01 (spike_supply) failed to land its
report; EXPERIMENT/REVIEW/COMMIT never ran, so no 6.2 rows entered this
ledger and no 6.2 radio reached the parent. The debt rule binds 6.3: those
leads are graded into this ledger at 6.3 REVIEW before any new fan-out output
widens the pile. The parent merge brought only L528 shelf index regeneration
(the already-marked B0AF3D38 consumption landing) — no new consumption marks,
no tier movement, no door changes. Filing debt from prior iterations: none.
Dead rows: no opt-in met; all stay dead. The six 6.1 worth-a-note (not-probed)
rows still await their E3–E5 probes — EXPERIMENT 6.3 tail ground if the 6.2
docket finishes early.

## Iteration 6.3 grading notes (decisive evidence per row; the 6.2 debt cleared)

Graded material: the 6.2 clearance rate-law fan-out (question and lens frame
in `plans/2026-07-29T13:20:52.705Z-6.2-clearance_rate_law_survey.md`; weave +
4 reports archived at `tmp/archive/survey_6.2/`, byte-verified against
`tmp/survey/` at 6.3 SURVEY). EXPERIMENT 6.3: 11-item docket, 8 executable
probes rerun green, artifacts + SHA256SUMS under `tmp/experiment/`
(this-iteration provenance; decisive evidence inlined below and in the corpus
filings). Pin evidence for the 6.2 fan-out: best-effort from the weave's own
pin note (journal `wf_56549873-954`, 5 started rows, transcripts 0.5–0.9MB);
the session dir did not survive to 6.3, so the pin check is recorded
best-effort, per the 6.3 plan.

- **record_financing_cluster (worth-a-node)**: probe 01 — zero failures over
  423,390 anchor roles/hop congruences, 394,595 consecutive-pd-anchor pairs,
  80,820 positive ledger stretches, 294,285 terminal resets; four independent
  mutation controls fired; hop congruence 3^d m ≡ 1−2^g (mod 2^{g+d'}) exact
  and NOT modulo one extra power of two. Probe 02 — [03-M1.e] identity zero
  failures on 453,676 maximal positive-clearance stretches over all 100,003
  seeds (10^5 interval + large enemies), 5↦4 mutation failed everywhere.
  Index sets: 755,276 pd times, 460,701 of them NOT anchors — the cluster is
  a strictly coarser skeleton than L305's meter (join, not rename). Deepening
  note: P6 = one line from first-attainer (3d_j−2g_h = Q_i+2(e_h−e_i)).
  POSED SUB-PROBLEM (the verify-node): fresh-context adversarial pass on the
  first-attainer argument + horizon convention; reconcile vs L305; then
  attack the rate law one induced hop at a time. FILED:
  L527 routes/record_financing_map (the map; cluster statement = entry 3).
- **uniform_flat_run_law (dead)**: seed 908577341 reaches 1 in 258 shortcut
  steps; first four global pd anchors (ρ,d,U) = (0,1,3),(3,3,3),(9,7,3),
  (18,13,3) — three zero decrements; independent no-CRT replay agrees.
  Construction: g_i ≡ −d_i (mod 3), d_{i+1} = (5d_i+2g_i)/3 gives arbitrary
  finite constant-U anchor runs; 2 generates (Z/3^q)^× so a power-of-two tail
  completes every finite word to a positive orbit reaching 1, scheduled
  anchors global-pd by score comparison. FILED: L428 leads/uniform_flat_run_law
  (status dead) with probe + independent checker + construction note in
  evidence/.
- **schedule_level_insufficiency (dead lane)**: witness W (deep 2k+3 /
  shallow 1, g ≡ 1, log2 m_0 ≥ 10; 4000 blocks machine-checked) satisfies
  structural laws, LOCK at every arrival, depth-rate ceiling, density floors,
  dip finiteness, [d1] — while H1 holds with spikes 3d'−2g = 6k+7 → ∞. W
  carries no mantissa stream: the coupling g_i = v2(3^{d_i}m_i−1),
  d_{i+1}+g_i = v2(3^{d_i}m_i+2^{g_i}−1) is the entire remaining content.
  Probe 03 (this iteration): 544-bit positive seed realizes 20 prescribed
  growing spikes (scores 13→127) under the genuine map, all on suffix records,
  all congruences exact; global-completion note upgrades to global pd on a
  CONVERGENT completion — so no bounded-prefix constraint can carry the ban.
  FILED: L428 leads/schedule_level_insufficiency (status dead) with the
  realizability probe + completion note in evidence/.
- **collar_inertness (worth-a-node)**: probe 05 — zero failures on 199,999
  exact tube cases (m~=1, d ≤ 2·10^5: LTE gap law exact; d ≥ 32: 100g < 58d,
  d' ≤ bitlength(d)²) and 645,552 proxy-collar cases (16·bitlength(m~)·
  bitlength(d)² ≤ d; a ∈ {0..3}, 13 stems, 32 ≤ d ≤ 3·10^4); maxima g = 19
  (d = 131072), d' = 17; wrong-LTE-parity, fake-d'≤1, wrong-carry-sign
  controls all fired. Scan validates NO analytic constant — the PDF
  instantiation IS the posed sub-problem. FILED: L428 routes/collar_inertness
  (open) with probe + height-darkness fence text in evidence/.
- **Map decision (the plan's item 5): FILED** — L527 routes/record_financing_map,
  the combined 03 §8 + 05 §8 map: held prefix L315 (t2) → anchor_clearance_
  reduction (t0 route) → L379 A-dagger (t1) → L521 ceiling (t1), gap narrowed
  to one induced hop (the financing form), split lower law (forced payment) /
  upper law (the kill) with door owners named, and the two probe-derived
  constraints on any upper law: state-dependence (uniform_flat_run_law kill)
  and globality (schedule_level_insufficiency probe). L527's shelf had no
  end-to-end map before this filing.
- **Ledger-only rows** (not-probed exemption): pinning_population_nogo,
  gauss_schneider_transition, same_mantissa_double_finance_cap,
  maxplus_martin_organizer, height_darkness_fence (fence text preserved
  durably in collar_inertness evidence), demand_door_instrument_audit
  (door-routed by radio), ostrowski_sturmian_dead (import kill; slope-2/3
  computation in report 05 §4 — Stern–Brocot certificate pair; foreign_
  graveyard precedent: ledger row is the record).
- **6.1 tail probes**: three_tau_floors, g2p_rig, g2p_rep_routing, ess_rider
  SURVIVED (marks on their rows); ap_recurrence_test and boxed_quadratic_leg
  BLOCKED not-probed (missing on-disk inputs — marks name exactly what must
  land first). Corpus filing for the four survivors is 6.4 debt, priced at
  6.4 PLAN (grades-first priority under the 1h fence spent the filing pen on
  the 6.2 material this iteration).

## 6.4 PREPARE reconciliation (marks are additive; grades untouched)

The parent merge (pre-merge 83e0908, merge acfbbea) landed the root's 1.3
plus the first whole front wave (g0 2.1, g1 3.1, g2p 4.1, research 5.1,
verify_wall_roots 7.4); the full brief is `tmp/prepare_deltas.md`.
Consumption: seam_row_g0 CONSUMED whole (root adjudicated the seam no-mint,
dead l529-weld theorem-bricked, content absorbed into the repaired board
map); board_composition_path repaired in place to the L528 target — the
root's own pen on my filing. Bearing marks: L577/L578/L579 (g1's mint) land
on record_financing_cluster (two-map overlap on L527's shelf, no
adopt-or-challenge on record_financing_map yet), state_dependent_delta_law
(L579 validates the quarry's frame), forced_payment_fragment, and
cut_l527_rate_law (question now front-owned). Filing debt unchanged from
6.3: the four probe survivors (three_tau_floors, g2p_rig, g2p_rep_routing,
ess_rider) still lack corpus entries — 6.4's first-priced work. No
duplicate-slug filings found among my rows; the L527 two-map overlap is
sharpening ground, not a duplicate (distinct chains, same terminal gap).
Dead rows: no opt-in condition met; all stay dead. Ungraded debt:
angle_01_spike_supply only (redo decision at 6.4 PLAN, ground shifted per
its mark). Three front scouts at sea (g0/g1/g2p) — fleet-level width now
complements front coverage: cross-front seams, L529 (unscoutted), the
reformulation quarry, library/wall percolation.

## Iteration 6.4 grading notes (decisive evidence per row)

Survey: 5/5 reports (workflow wf_8ce3db74-d76, 34 min, 757,340 subagent
tokens; briefs' 30/35-min time budget held — reports landed T+13 to T+34).
PIN: every call requested opus/max (meta.json); ALL assistant rows served
claude-fable-5 — platform-side resolution, adjudicated by parent 6AEE2E31:
ACCEPTED for surveys (leads inform, never support); from 6.4 on fan-outs pin
fable-5 explicitly so request and service agree, and the pin check reads
served-model rows. Weave `tmp/survey/LEADS.md` (13 entries + manifest).
EXPERIMENT: 4-probe docket (E1–E4), breadth then deepening, all artifacts +
SHA256SUMS under `tmp/experiment/`, RERUN.log ends PASS; E3 subsumed the
standing maxplus_martin_organizer tail probe. E5's probe not run (docket cap);
its agent-inline legs are recorded on its row as agent evidence, not probe
evidence. tmp/ paths are this-iteration provenance; decisive evidence inlined
here and in the corpus filings.

- **f2_bare_cell_budget (worth-a-node)**: E1 breadth — literal every-cut
  identity FALSE at starter 3, K=1 (O=1, no completed excursion, 0≠1) over
  12,800,000 prefixes / 4,315,786 odd steps; corrected core (N = O − O^{t≥2},
  e ≥ O+N−2) zero failures, +2 boundary sharp (starter 1, K=1 equality; +1
  mutation fails); drop identity zero failures. E1 deepening — 9,502,025
  boundary-aligned cuts zero failures; repaired statement PROVEN in
  deepening.md; L45(iii) then yields liminf mean floor 1/(L3−1) on the
  aligned subsequence. Grade: the idea survives its crude-version kill
  exactly as doctrine expects — the mint files with the corrected
  quantification, split all-cut budget / aligned mean theorem. POSED
  SUB-PROBLEM: mint the repaired bare-cell deep-entry budget claim (evidence
  design already green); consumers: three_cell_partition residual debt → 0,
  L396 forced_structure_pass door completion, NT-free cell-(a) growth budget.
- **mersenne_shadow_d2 (worth-a-note)**: E2 breadth — dictionary exact at
  modulus 2^{3r+1} over ALL 8,388,608 odd x < 2^24, zero failures; neighbor
  constants killed (x=3 at c=0, x=11 at c=2); exit law zero failures; collar
  weld FALSE with uniform margin (zero hits/1,048,576; 64≤2 false by 62).
  E2 deepening — (CCCN)^∞ enemy: climbing density 3/4 > 0.7095 with bounded
  runs and one fixed recharge scale; realizer −3767/139; integer approximants
  M ≤ 20. The reduction's missing bridge named on the row.
- **maxplus_bellman_form (worth-a-note)**: E3 breadth — 100,000 truncated
  Bellman equations held, values = independently walked stopped-orbit maxima;
  max-head mutation fails at n=4; 5n+1 calibration exits thresholds 10^2..10^8
  (183 → 110,435,483). E3 deepening — exact stop kernel repairs the schema
  gap and exposes circularity (Green entry = u*). Equivalence survives;
  Martin leverage is a new unposed operator-comparison gap, priced on the row.
- **one_gate_three_cell (worth-a-note)**: E4 — G-A exact over 6,560 canonical
  entries + 418,000 windows (zero failures; shift-by-one and carry-sign
  mutations fired; full-period minimum 4 reproduces L561(c)) but termwise
  definitional after n=2k1, k=k2 — an indexing weld, not evidence for the
  gate; G-B priced as five missing quantified objects (e4 deepening.md +
  design_rule_audit.md), oracle-circularity named. Not filed as a map.
- **Ledger-only worth-a-note rows** (not-probed exemption): carry_divisor_
  churn_price (agent-inline legs green, 8,683 windows; EXPERIMENT docket cap),
  ineffectivity_quantifier_note, l529_eff_family, denominator_fibration,
  mahler_holonomic_pincer, valuation_transfer_2to3 (routed g1),
  f2_statement_recovery_note.
- **Dead rows**: bt_mean_channel (Markov–Kakutani + backward level-lift —
  the invariant-mean channel is unconditionally inhabited; convergent with
  05's stone S3), h1_seam_stones_64 (×4+1, all coalescing onto (α)),
  l529_reform_stones_64 (×3), cell_a_stones_64 (×5), plain_lanes_map
  (rename), joint_potential_class (Axiom 2), cuts_64_plan (C1–C5).
- **Debt cleared**: the four 6.3 probe survivors FILED into the corpus this
  iteration (three_tau_floors → L568 leads/; g2p_rig, g2p_rep_routing,
  ess_rider → L528 leads/ — see 6.4 filing list in the corpus commit).
  angle_01_spike_supply CLOSED per plan §0. Blocked probes radioed to g2p
  (owning front) per parent ruling 6AEE2E31.

## 6.5 PREPARE reconciliation (marks are additive; grades untouched)

The parent merge (pre-merge 6c5fe66, merge 743a355) landed the root's 1.4 +
PREPARE 1.5 wave (g0 2.2, g2p 4.2, research 5.2, g2p.scout 10.1–10.3, g0.scout
9.1) — full brief in `tmp/prepare_deltas.md`. My 6.4 commit is NOT yet merged
upstream (root replied to 6.3, not 6.4), so every 6.4 filing stays
filed-unconsumed; no 6.4 radio has a reply. Consumption marks from the root's
6.3 triage (6AEE2E31 + C849BF2C): record_financing_cluster and collar_inertness
CONSUMED (routed to g1 with their posed sub-problems; record_financing_map
flagged to g1 for adopt/rank/challenge — g1's wave not yet in this merge tree),
demand_door_instrument_audit CONSUMED (door note relayed to the owner),
directive C6F089B9 CLOSED. Bearing marks: L581 (t0 supercritical count escape)
on one_gate_three_cell's tame face; research's d1–d3/d4 adjudication on
bt_mean_channel. Blocked probes (ap_recurrence_test, boxed_quadratic_leg):
g2p radio 4AD5B77A unanswered — both stay blocked, and g2p.scout's tranche
exhaustion makes a fast answer unlikely. Filing-debt flags for 6.5 REVIEW
(durable observations, ledger-only, NOT awaiting probes — the not-probed
exemption does not cover them): l529_eff_family, mahler_holonomic_pincer,
ineffectivity_quantifier_note, denominator_fibration (its g2p consult is
unanswered; decide file-with-consult-note vs hold). Dead rows: no opt-in
condition met by the merged state; all stay dead. Ungraded debt: none.
Fleet-width note for PLAN: g2p.scout is tranche-exhausted (no-fan-out), so
g2p-adjacent ground is unscoutted again; g0 and g1 scouts at sea.
