---
name: leads
desc: |
  The graded-lead ledger — one row per lead this scout has issued.
  Columns: name | idea | grade (worth a node / worth a note / dead) |
  lens-tag | opt-in condition (when dead) | refine: (when only a version
  died) | consumed (how the parent acted). REVIEW grades into this file;
  PREPARE reconciles it against merged state; marks are additive, never
  rewrites; a graded row never silently disappears. Tier-0 language
  throughout: leads, never verified claims.
created: 2026-07-31T11:54:24Z
updated: 2026-07-31T11:54:24Z
---

# leads

Legend:

- **name** — the lead's slug (matches its corpus filing path when filed).
- **idea** — one line, what the lead proposes.
- **grade** — worth a node / worth a note / dead (REVIEW's pen only).
- **lens-tag** — the approach_vetting lens tag (completion-pair / twin /
  sign-site verdict).
- **opt-in** — for dead leads only: the recorded condition under which
  the lead may re-enter; absent means dead stays dead.
- **refine:** — when a crude version died but the idea did not: the
  needed refinement licensing re-entry.
- **consumed** — whether the parent visibly acted (spawn / citation /
  reply / route adoption), and what became of it.

## Infrastructure record (binds the next launch)

The phase-sensitive frontier survey (plan
`plans/2026-07-31T12:00:27.860Z-100.1-phase_sensitive_frontier_survey.md`)
was launched pinned (5 agents, opus/max, run `wf_2a95d52a-865`) and
KILLED IN FLIGHT: the SURVEY orchestrator ended its assistant turn while
the background workflow ran, and the step session's exit killed all five
agents ~1–2 minutes in. Journal evidence: 5 `started` rows, zero
completion/cost rows; `tmp/survey/` empty. EXPERIMENT then correctly
stopped at its input gate (its `SUMMARY.md`: survey output absent — no
probe run, nothing invented). Agent burn ~$0; mechanics cost ~$7. The
workflow skill's seat-holding law is VALIDATED VERBATIM: end-turn-and-wait
is a killed fan-out. The standing fix lives in `state.md` (standing
rule 5). Nothing below is a survey verdict on any mathematical idea.

## Ledger

| name | idea | grade | lens-tag | opt-in | refine | consumed |
|---|---|---|---|---|---|---|
| survey_01_phase_frontier_exp_sums | published frontier on PHASE/SIGN of exponential sums at a distinguished point (Gauss-sum sign, Stickelberger, one-sided discrepancy, positive trig sums, Turán power sums) | NOT-SURVEYED (fan-out killed in flight — infrastructure, zero report; never a verdict) | — | — | — | debt: re-pose at next SURVEY, brief text preserved in the plan. MARK: relative_phase_wall page now committed and citable — the pose's t = 0 framing cites it directly |
| survey_02_inhomogeneous_gon | inhomogeneous geometry of numbers at a distinguished target (Banaszczyk transference, flatness, deep holes, CVPP, effective Kronecker) with explicit translation-sensitivity grading duty | NOT-SURVEYED (same) | — | — | — | debt: re-pose at next SURVEY. MARK: the translation-sensitivity grading duty now cites the committed wall page, not a NODE.md directive |
| survey_03_sparse_membership_mod_n | membership of one distinguished residue in an exponentially sparse structured subset of Z/N, N of unknown factorization (subgroup sumsets, weighted Davenport/EGZ forced hits, Kneser at a point, coset covers) | NOT-SURVEYED (same) | — | — | — | debt: re-pose at next SURVEY |
| survey_04_specific_target_transcendence | transcendence/p-adic machinery at ONE integer target (Pillai/Bennett, Corvaja–Zannier gcd(2^n−1,3^n−1) effectivity over the sieve's H_d, effective S-unit, Skolem/Strassmann) | NOT-SURVEYED (same) | — | — | — | debt: re-pose at next SURVEY |
| survey_05_digital_two_base_sparsity | two-base digital sparsity at the closure sum (Senge–Straus/Stewart effective, Erdős base-3-of-2^n partials, Mauduit–Rivat phase machinery, automatic sets in residue classes) | NOT-SURVEYED (same) | — | — | — | debt: re-pose at next SURVEY |
| bilinear_gcd_strip_probe | the sieve route's named first probe: transcribe the bilinear +/- gcd identity + planted-control script into `routes/small_order_strata_sieve/evidence/`, regenerate the strip corollary from the recorded d<=20000 scan | NOT-PROBED (EXPERIMENT stopped at its input gate — survey output absent; parent charge 4 unanswered this pass) | — | — | — | debt: EXPERIMENT line 1 at next iteration, brief in the plan |
| cut_fourier_magnitude_improvements | sharper magnitude/square-root-cancellation bounds over the carry set | dead (cut at plan) | translation-invariant (pre-filter b: magnitudes provably cannot decide the hit) | none — the pre-filter is theorem-shaped at the front | — | recorded pre-kill. MARK: basis now committed (`doors/corner_window/relative_phase_wall.md` + evidence) |
| cut_homogeneous_lattice_invariants | LLL/SVP invariants, covering radii, Gaussian heuristics at the corner lattice | dead (cut at plan) | translation-invariant (pre-killed slate) | none | — | recorded pre-kill. MARK: basis now committed (same wall page) |
| cut_fixed_prime_character_sums | character/exponential sums at the named prime p = 17218217 | dead (cut at plan) | fixed-conductor wall; counting lever already priced | the wall's own stated conditions | — | recorded pre-kill |
| cut_equidistribution_expected_count | equidistribution / expected-count arguments for the carry set | dead (cut at plan) | counting-saturation wall; lens consumes no expected-count conclusion | the wall's own stated conditions | — | recorded pre-kill |
| cut_s_degree_le2_instruments | any instrument that is or collapses to an S-degree <= 2 carry form | dead (cut at plan) | carry-collapse pre-filter (a); degree-two decision closed the class whole | the stronger-gate authoring task named on the degree-two decision page | — | recorded pre-kill. MARK: the kill test is now a named lens section in `wiki/approach_vetting.md` |
| cut_tape_form_entries | tape-side reformulation filings | dead (cut at plan) | re-encoding (L684 adjudicated at the parent's deck) | the routes index's closing-prose condition | — | recorded pre-kill. MARK: the adjudication is now committed closing prose on L526's `routes/_index.md` (value = orbit-quantifier elimination / transport surface only; seeds no fifth map) |

## Graded ledger — phase-sensitive frontier survey (clears the six debt rows above; run wf_35ba9993-10f, 5/5 reports; EXPERIMENT 4 probes, verify_all status=pass probes=9)

PIN RECORD: all five fan-out calls pinned opus/max; recorded rows served claude-fable-5/max (router upgrade, a tier above — adopted, not voided; canon-revision evidence radioed to parent). Reports archived nowhere else: tmp/survey/ is this-iteration provenance only; decisive evidence inlined below or filed in-repo.

| name | idea | grade | lens-tag | opt-in | refine | consumed |
|---|---|---|---|---|---|---|
| bilinear_gcd_strip (probe; clears NOT-PROBED debt row) | the sieve route's bilinear +/- gcd identity + strip corollary | worth a node (confirms predecessor's standing grade; probe survived) | sign-blind BY ROLE: routing identity, twin (7,11) behaves identically as routing must — never a sign certificate | — | filed statement MUST carry gcd(A,K)=1 (probe found exact noncoprime counterexample (K,A,c,e)=(2,2,1,2): actual (1,1) vs proposed (1,5)) | evidence FILED: `routes/small_order_strata_sieve/evidence/bilinear_gcd_strip/` (probe.py + formulation.md + run.log), re-run from filed location exit 0; 11,628 exact equalities on six cells + 100,436 coprime grid cases, planted corrupted-H caught, |D|<=10000 strip regenerated from committed scan |
| mann_cj_dz_trichotomy_transport | Mann/Conway–Jones/Dvornicich–Zannier vanishing-sums classification as the published skeleton of the sieve route's trichotomy repair (3 independent agents converged: 01.C4+02.C4+04.C1) | worth a node | sign consumed as the half-turn -zeta^i = zeta^(i+d/2); twin not excluded by classifier alone (honest) | — | word-realizability layer + char-0 lift untested; REBUILD the route's word-level R_d harness before further spend (probe's own directive) | probe survived-probe: 106,854 supports exhausted at d in {6,18,28}, every exact rational relation space = span of contained signed prime polygons, zero exceptions; rank certified over Q (Hadamard 216 < 1000003). POSED SUB-PROBLEM for parent: rebuild R_d harness, then upgrade trichotomy repair to the CJ/DZ skeleton (citation-backed theorem shape for the small-order half of the m>=3 closure demand). Corpus filing DEBT (budget tail) |
| theta_quotient_phase_certificate | Banaszczyk/Aharonov–Regev discrete-Gaussian theta quotient evaluated AT the literal phase (2 agents converged: 02.C1+03.C2) — the one published quantitative phase-CONSUMING technology | worth a node | translation-SENSITIVE by construction (deciding quantity consumes the target coset); twin answer correct: actual twin phase returns HIT verdict Q>=3 | — | current certificate imports the exhaustive source-residue census (certifies a known finite miss in new language; does not scale yet) | probe: fully rational Q<1 certificate at the literal phase for the exact 46-dim (7,5) exemplar (largest corner-format upper bound 0.4568 at N=431,s=2; planted hits all >=1); non-enumerative version REDUCED to a named lemma. POSED SUB-PROBLEM: prove from the admissible-triple carry IFS that each of the 92 signed coordinate translates contains <= 1,730 source residues — that alone makes the certificate non-enumerative. Corpus filing DEBT (budget tail) |
| two_base_exact_evaluation | 01.C1 q-Lucas analogue for the (2,3)-deformed binomial consuming only the cell relation | worth a note (crude died, idea lives) | phase ledger IS the object (arg f, never mag); twin fibers = built-in positive controls | — | scalar + visible-affine instantiations falsified (47/100 block tests failed, both exact controls passed); re-entry must explicitly CONTROL the 3^l suffix-count channel, never erase it — the channelized law survived | probed; obstruction named exactly; report `tmp` provenance this iteration only |
| gamma_fixed_point_quantization | 03.C1: corner scan read as orbit geometry — g^d − 1 a unit mod Delta at every p, 0 the unique multiplicatively rigid phase, hit counts at 0 quantized by rotations | worth a note (not-probed) | consumes the distinguished phase 0 by construction | — | — | open question: the quantization's exact statement + toy verification (report probe docket P-rows) |
| bcz_gcd_mass_ledger | 3-agent cluster (03.C4+04.C2+05.C3): BCZ gcd(2^d−1,3^d−1) powers a factorization-free bound on the Delta-mass of small-order primes (sum_{d<=D} log2 H_d vs A−74) — route service | worth a note (not-probed) | order/mass bookkeeping, phase-neutral by role; DEAD as a prover for specific unscanned d (BCZ ineffective — 04.C2's citation-shield reading rides here) | — | — | named probe: extend corner scan to emit ledger sum D ~ 1e5 |
| riesz_dissociate_consumer | 01.C3: positive-kernel consumer on the exactly-dissociate dilation system {2^q: q<=A−75} | worth a note (contingent on any exact phase data source) | consumes phase data at t=0 (Fejér positivity = one-sided) | — | — | consumer stage; upstream source died at crude (see two_base row) |
| franklin_involution_closure_fibers | 01.C2: sign-reversing involution on enriched closure fibers → N_0 = 0 via pentagonal mechanism | worth a note (not-probed; wild-card lane) | the sign IS the instrument (signed count); twin duty: involution must fail on inhabited twin fibers — unanswered, the note's open question | — | — | — |
| small_m_exact_cvp_compressions | 02.C3: exact CVP via structured classes at small-m compressions (m=3 → dim-2 divided cells) | worth a note (agent's own grade: "mostly-dead hope with a toy-priced closed-form test") | compression preserves the coset (phase rides) | — | — | open question: the toy closed-form test |
| stewart_closure_pinch | 05.C1: Stewart's effective two-base digit theorem aimed at x·2^A = x·3^K + S (forced-sparse N = x·2^A, s_2(N) <= 74) | worth a note (not-probed) | L5 answered: divisibility enters via the closure identity itself | — | — | — |
| trailing_digit_automata_3adic | 05.C2: Saye trailing-ternary recursion + Abram–Lagarias path-set automata as exact distinguished-point deciders, bridged to the carry set's 3-adic shadow | worth a note (not-probed) | decides AT the point (cylinder membership), not on average | — | — | — |
| ostrowski_bottom_spectrum | 05.C4: Berthé–Imbert staircase + L371(ii) two-word spectrum grown into a phase-anchored ladder above the strip | worth a note (not-probed) | anchored at the strip = the phase-carrying window (L371 tier 1 read live) | — | — | — |
| global_relation_transfer | 03.C3: D'Andrea–Ostafe–Shparlinski–Sombra reduction-dichotomy — primes gaining zeros divide an explicit resultant-type integer | worth a note (not-probed) | factorization-free global constraint; phase enters via the chosen system | — | — | — |
| parity_barrier_break_blueprint | 01.C-blueprint: Friedlander–Iwaniec pattern — inject a SECOND exact factorization producing bilinear structure with evaluable phases | worth a note (design record, not a candidate) | navigation for future poses | — | — | — |
| reformulation_and_map_sketches | all five reports carry quarry sections (01§3,02§4,03§3,04§5,05§4) + map-lead sketches (01§4,02§3,03§4,04§4,05§5) with implication directions and bridge prices | worth a note (unmined; reports are tmp-provenance THIS iteration) | per-entry in reports | — | — | MINING DEBT: next REVIEW mines before any scratch reset; parent may read reports directly this window |
| amplification_at_distinguished_phase | 01.C5: amplifier concentrated at t=0 | dead (agent's own kill, gain/deficit arithmetic in report §1.4/§2.C5) | gains polynomial in amplifier length vs exponential deficit | none stated | — | booked so never re-bought |
| flatness_kl_as_decider | 02.C2: lattice width/flatness as containment decider | dead (translation-invariant — wall pre-filter (b)) | pre-killed slate | value survives only as PRICING WALL for convex avoidance certificates | — | negative brick recorded |
| frobenius_knapsack_frame | 02.C5: Frobenius/CVPP frame as prover | dead as prover (self-pricing frame) | — | — | — | frame retained for pricing only |
| few_term_effective_at_pose | 04.C3: Pillai/Bennett/two-log/Győry–Yu/Bertók–Hajdu at the block equation | dead at the pose (exact death: m=1 killed in-tree; m>=2 exits the few-term regime) | Archimedean/fewness currencies annihilated by committed fences | none | — | citations in report |
| strassmann_padic_at_named_place | 04.C4: Strassmann/p-adic Skolem at p | Delta | dead at the pose (starvation: no named place available — fixed-conductor-shaped) | L5/F1 currency absent | none | — | — |
| ff_subgroup_bounds_target1 | 04.C5: Heath-Brown–Konyagin subgroup bounds at target 1 | dead at the pose | closest published phase-sensitive relative; needs |H| polynomial in p — corner order structure opposite | none | — | — |
| four_currency_exhaustion | 04§0/§2: every published distinguished-point theorem is bought with named place / bounded order / fewness / Archimedean size — each annihilated by a committed fence; "the published shelf is EMPTY, and the emptiness is structural" | worth a note (wall-shaped negative; door-adjacent — filing is the PARENT's call, radioed) | the fences themselves | — | — | strongest single negative of the survey |
