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
