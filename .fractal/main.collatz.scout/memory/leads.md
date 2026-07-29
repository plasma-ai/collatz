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
| board_composition_path | End-to-end L528 map from the live tier-0 board; board as stated proves L529, pd vocabulary bypassed; H2-scoped prosecution cheaper | worth-a-node | per-face sign-sites: DIV ghost-answered by integrality; SAT v2(x+1) toll; DEEP coset datum (+1-carry of b) | — | 6.2: routed to g2p (root reply B0AF3D38); adoption/ranking at g2p REVIEW post-merge; L528 shelf now dual (this map + root's face_freeze_anchor_form) |
| seam_row_g0 | FLOOR + kill(CARRY) ⟹ L529 (L528/L527 vacuous); H2-scoped variant; SAT ⊆ H2 clause; the assembly exists in NO row — ten-line mint | worth-a-node | sign-free assembly (pure logic; consumes no completion data — sign lives downstream in the map) | — | 6.2: routed to ROOT's own deck (B0AF3D38) — root adjudicates the mint against its face_freeze_anchor_form filing (overlap: its F1 corollary gives FLOOR ⟹ kill(FaceDIV) free); STANDING DIRECTIVE: scout does not mint |
| pd_runway_desert | v2(x_{k+j}+1) ≤ v2(x_k+1)+(2/3)j from every pd time; DEEP∩H2 anchor gaps unbounded; H2-scopes the center-gate demand to anchor-desert windows | worth-a-node | covariant transfer identity (ammunition); kill it feeds consumes sign at the coset datum; ghost lacks residues | — | 6.2: routed to g2p (B0AF3D38); corpus entry rides board_composition_path's docket (anchor-desert windows) |
| exchange_weld | y ↦ (D_P·y−c_P)/3^{pm} bijects kernel classes onto coset classes mod d_P: kernel-pointwise object IS an offset-windowed ⟨2⟩-coset event at S-unit conductors; degenerate fibers d_P=1 = realized cycles (Catalan) | worth-a-node | +1 at three sites: label c_P carry; d_P=1 pole collapse; word grammar excises trivial minimizer | refine: E2 killed the general-pivot label-closure clause (quadratic-character witness d_P=2617) — file WITHOUT it, or restrict pivots to rung words (N5) / widen L568's label family | 6.2: routed to g2p (B0AF3D38); the refine re-entry is g2p's to exercise |
| sampling_law | Transport descent preserves mu, translates windows by twist dlogs; all rung minima sample ONE base profile along a walk (AP in e'-stable CF blocks); repulsion ⟺ walk avoids finite bad-offset list headed by pole at dlog₂(D_prev) | worth-a-node | +1 exact: pole = dlog of previous conductor; walk steps = dlogs of ladder errors e' | — | 6.2: routed to g2p (B0AF3D38) |
| g2p_omega | G2'-omega (omega-limit set avoids P_V) STRONGER than L528; forward bridge proved (pd closed, depth clopen, compactness, L29(iii) t1); converse leak = pd agreement-cap lemma, m ≲ 20.4·log2(value), margin 3^3<2^5 | worth-a-node | +1 via (x+1)-clock constants and LOCK 2^v ≤ x+1; periodic stratum repelled by NPT/T3; twin: divergence-only | — | 6.2: routed to g2p (B0AF3D38) |
| pd_seam_dictionary | depth = parity run-length functional (T(x)+1 = 3(x+1)/2); L527/L528 horns are verbatim word classes; every strip word of every width ∈ W_H2; z-lane comparator engine entropy-capped — composed G2'-Z closure reaches only the F3 corner | worth-a-node | weld carrier IS the +1's pole identity (distance to −1); obstruction X cites L320(d)/L540 at tier 0 | — | 6.2: routed to g2p (B0AF3D38) |
| saturation_defect_floor | Robust L541(d): linear joint 00-defect floor across u..81u would close CARRY G1 | dead | +1 entry was the Kummer summand — mechanism sound in design, floor FALSE | E1: Karp min-mean 0; u_N=2^N−3 zero-defect windows; 2^N−5 kills ALL local/bounded-storage repairs. Opt-in: instrument consuming the eventual top boundary (nonlocal archimedean input); standing enemy = near-Mersenne/twin-shadow skeleton (5↔7 shadow) | 6.2: E1 kill's G1 content (2^N−3/2^N−5 standing enemy) routed to g1 (B0AF3D38) |
| three_tau_floors | (7a) rate-free fixed-window divergence of 3^tau minima, two-line mint; (7b) effective off-stem floor via Bugeaud–Laurent p-adic two-log, exp(n/C(log offset)²), stem = degenerate family | worth-a-note (not-probed) | (7b) the linear form's "−1" IS the carry identity's +1 (L561(e) t1) | pays kernel program, NOT the S-unit gate (L557(c) fence) | |
| ap_recurrence_test | e'-stable AP prediction vs the 18-point windowed table; one computation = mechanism test + owed windowed_table_pass | worth-a-note (not-probed; E3 deferred on budget) | inherits sampling_law's sites | probe next EXPERIMENT | |
| g2p_rig | G2'-rig: cofinal shallow-pd recurrence ⟹ eventual periodicity — EQUIVALENT (dichotomy bridge, mintable); pole absorbed into conclusion; opens rigidity toolbox | worth-a-note | ghost-admitting until realizer arithmetic consumption explicit; then +1 = realizer constants (d,a) | upgrade: mint + length-≤24 realizer census | |
| g2p_rep_routing | Shallow horn reaches the kernel-pointwise object DIRECTLY (L146 P3 + pinch); center gate would pay BOTH horn branches | worth-a-note | +1 = class datum c·rho_w; least-POSITIVE-rep is order-coupled | routes to kernel-lane owner; joint profile mandatory (smallness alone universal) | |
| ess_rider | ESS coefficient-uniform finiteness closes the recursive family qualitatively IF the consumer seam resolves anchored (bounded (m,s)) | worth-a-note (conditional) | +1 = coset generator carry provenance + conductor relation | dies permanently if seam resolves Zone II; bridge = the seam + injectivity lemma | |
| quantifier_corollary | Fixed-V windows vs growing anchors: the scope_fence consumer corollary decides finite program vs equidistribution; named ×3 independently (01 g10, 02 §4, 05 CII) | worth-a-note | n/a (statement work) | door-owned (scope_fence_overlap) — radioed to parent, not filed by scout | 6.2: root confirms door-parked (scope_fence_overlap); owning front consumes |
| center_gate_frontier | Literature verified: NO published windowed-coset-minimum bound at S-unit conductors; counting rich but position-blind; Zudilin diagonal-only; Stewart 1980 still frontier; watch: arithmetic holonomy bounds (CDT) | worth-a-note | n/a (baseline) | grading baseline for all center-gate leads | |
| boxed_quadratic_leg | Opener (ii) reconstruction: planted-class repulsion via LOC lattice + L328 EIM + Gauss reduction — component only | worth-a-note (not-probed) | +1 = conductor relation in lattice congruence | unplanted class (35 at (19,12)) is the standing limit; full statement not on disk (reconstruction) | |
| flp_fence | Naive FLP import is creature-fodder (+1-free toral statement); legal route only through carry identities; designed-lead: FLP-analogue for the borrow machine B_D | worth-a-note (fence) | names the defect: covariance/creature kill on naive form | opt-in: window-spread theorem FOR carry dynamics | |
| zeta_lane_verdict | z-lane composed closure = F3 corner only; cannot reach L528 by comparator-shaped extension (entropy fattening h(B) ≥ (2B−L3)/L3 vs zero-entropy engine); cheapest self-advance = stratum_closure_chain link 1 (cited, not mine) | worth-a-note | lane names its +1 (c_w ports); coverage (entropy) is the kill-limiting axis | reopen: a dynamical supplier forcing H2 tails into a comparator-priceable family (strictly stronger than negating L540's refutation) | 6.2: zeta_splice obstruction routing confirmed by root |
| zlane_frontier_notes | arXiv 2607.24844 (Christoffel extremality — L363 corroborant + novelty note owed); 2603.11066 (divergence language not context-free); owed prior-art check (Sturmian conjugacy vs L346/L362) | worth-a-note | n/a | library card + attribution pass for the parent | |
| tail_event_family | Ret_V is Haar-CO-NULL: every measure-class argument (Poisson/Martin/0-1 laws) certifies the WRONG side of G2' | dead | dies on almost-all/all BY DESIGN — the family's precise gravestone | opt-in: singular instruments only (integrality); max-plus Martin boundary explicitly NOT killed | |
| density_strengthening | "Zero density/summable" forms are WEAKER than L528 (finiteness ⟹ density 0, not conversely) | dead (as separate object) | (110)^R germ-quiet family realizes positive-density shape word-level | (S-eff) effective finiteness = preferred formal target; content collapses onto z-lane's defect-tolerant-L362 object | |
| cobham_import | Cobham–Semenov / two-base Mahler rigidity | dead | premise unobtainable: no derived set recognizable in either base; −b/D ledgers rational hence vacuous | opt-in: mint a 2-automatic-and-3-structured non-rational object from the dynamics | |
| foreign_graveyard | 11 imports killed at named sites: Maynard→pressure lane; Pila–Wilkie→rename of Baker carve-out; return-times→L437 boundary (killer input = full-depth O(1) box counting); ×2×3→L66 wall (BLMV 2009 still ceiling); SGV expansion→Aff(Z[1/6]) solvable-not-perfect; Baker-at-mantissas→L544(d); subspace/Ridout→q^{−δ} vs q^{−1−ε}, short an order; thin-orbit→rename; C–Z gcd→inherited by ess_rider; Tauberian→mis-aimed; word-level combinatorics→proves too much (BL4; germ lock-in lives in Z) | dead (×11) | each names its exact obstruction site | SGV residue: "measure where the weighted operator beats its group quotient" — handed to backlog lead's owner via parent | 6.2: root confirms routing to the shallow-hover backlog owner |
| r6_kills | Equidistribution-of-shallow-returns (positive measure under critical tilt; Cesàro blind to sparse subsequences); naive Furstenberg/IP (recurrence proves the wrong direction for a null family) | dead (×2) | salvage IS g2p_omega | any equidistribution proposal must first answer the Cesàro-blindness point | |
| cut_l527_rate_law | L527 break-ledger rate law design | dead-at-plan | n/a | deferral, not obstruction: next iteration's leading candidate question | 6.2 mark: merged state sharpens it — L428 leads/record_margin_separation (H1 ⟺ clearance→∞ along pd anchors, NOT depths) + cross_horn map entry 3 (demand-rate-law GAP, owner doors/demand_rate_law) now frame the question; prime survey target |
| cut_l527_l529_maps | L527/L529 map authoring | dead-at-plan | n/a | deferral: one shell per survey; re-posable any PLAN | 6.2 mark: partly mooted — root itself filed L527 routes/anchor_clearance_reduction and L529 routes/cross_horn_live_board; remaining ground = additional genuinely distinct maps, never first maps |
| cut_backlog_mining | Dormant backlog mining (div_carry, shallow_hover) | dead-at-plan | n/a | deferral: stable ideation, minable any iteration | |
| cut_twisted_continuant | Anything under the walled twisted_continuant_invariant door | dead-at-plan | n/a | walled; opens only by captain unwalling | |
| cut_filed_reproposals | Re-proposals of filed ladder entries | dead-at-plan | n/a | permanent rule (sharpen, never duplicate) | |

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
