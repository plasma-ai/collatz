---
name: status
desc: Standing state of the hunt — candidate pipeline position, filed artifacts, foundations check, known loop hazards, next-family queue.
tags: []
sources: []
created: 2026-07-31T20:05:00Z
updated: 2026-08-01T00:20:00Z
---

# status

## Where the hunt stands

TWO candidate families are FILED on the corpus, both radioed to the
commissioning parent; completion requirement 1's first disjunct is
satisfied twice over.

**Family 1 — integrality-floor sufficiency** (filed lead:
`math/spine_potential/L315_reaching_one_iff_kills/leads/integrality_floor_sufficiency/`):

- Statement K^s = KH1 ∧ KH2 (2/5 spread floor + geometric-window digit
  persistence); base K = K0 ∧ K1; certificate chain CERT-A/B/C through
  L315; load-bearing rows {L260, L315} both tier 2; tier-0
  author-recorded, status open. REVIEW audit SURVIVED.
- The §8b k2_stratum graft is FILED (pure insertion; §8b between §8a and
  §9): Lemma T (hand-walked twice), Lemmas U/U″/W (hand-walked at
  RESOLVE), extremal family w_k with ρ ≥ 15/37 and equality iff k = 3;
  census extended to p ≤ 24 (326,419 / 645,920 primitive necklaces at
  p = 23/24; 1,320,953 cumulative); unified evidence now five checks +
  18 planted mutations, self-executing fail-closed. The DEFERRED entry
  is drained — nothing of §8b remains staged.
- Sharp data on the page: 15/37 attained upper bound (infinite family
  (001101)^m, Lemma R); KH1♯ (37·spr ≥ 15Δ) the sharp candidate rung,
  open; staged floor 2/5 sits 1/185 below 15/37.

**Family 2 — anchor-coordinate sufficiency** (filed lead:
`math/spine_potential/L315_reaching_one_iff_kills/leads/anchor_coordinate_sufficiency/`):

- Statement K_anchor = K_A ∧ K_C, both clauses orbit-free: K_A = every
  infinite block word with R_j = 3^{D_j}/2^{N_j} → ∞ and Σ R_j^{-1} < ∞
  has anchor coordinate Φ_j → ∞; K_C = Δ ∤ c_w for every nontrivial
  subcritical cycle word. Certificate: CERT-D (Lemmas F/B1 riding
  L325/L683/L647-MASTER tier 1) kills L527 ∧ L528; CERT-E (riding L260
  tier 2) kills L526; pillar via L315 tier 2. Load-bearing rows: L260,
  L315 (tier 2), L325, L683, L647-MASTER (tier 1). A1/L379/L577 NOT
  load-bearing (forced package re-derived on the page §3). Tier-0
  author-recorded, candidate-proof rung. REVIEW audit SURVIVED.
- **The certificate is an EQUIVALENCE** (§10, Lemmas G/H/I): K_anchor ⟺
  CollatzConjectureC. Consequences on the page: no strict weakening of
  either clause in the restrict-the-word-class shape retains sufficiency
  (the weakening loop on this family is CLOSED — a plan-level outlook to
  the contrary was refuted); each clause's truth cell is exactly its
  original problem (K_A ⟺ divergence kill, K_C ⟺ cycle kill); the
  coordinate's sharp content is the integer cylinder-seed ladder ν_j
  (Φ_j = ν_j + Γ_j with Γ bounded, ν_j ≥ 1 unconditional).
- The plan's original H2_V-restricted K2a is recorded on the page (§5) as
  a failed certificate with the exact abstract obstruction word
  (d_j,g_j) = (j,1) — L647's equivalence carries H2_V inside the corner
  class on both sides and supplies no premise for L527's
  depths-→∞ horn. The repair (dropping H2_V) is what closes CERT-D.
- Evidence: 10 exact stdlib checks, 23 planted mutations fail-closed;
  scopes printed in evidence/output/results.json (28,602 prefixes;
  2,358 cylinder runs; 7,371 ledger words; 147 realized blocks; p ≤ 12
  cycle census — the cycle block is finite TRUTH evidence for K_C).

**Chain of record for family 2:** ATTACK summary + PROOF_AUDIT
(`NODE/tmp/attack/`), CONVERGE record with the equivalence lead finding
(`NODE/tmp/converge/CONVERGENCE.md`, C1–C8 all HELD), RESOLVE record
with the fidelity walk, R6 seam repair, merged estate build, and FILE
verdicts (`NODE/tmp/resolve/RESOLUTION.md`), REVIEW audit SURVIVED
(`NODE/memory/audits.md`). Parent radioed p6 by CONVERGE (6BA7FEB1,
routing correction) and p7 at COMMIT (landed-candidate signal).

## Next-family queue (if budget permits a third)

- Orbit-free Korec–Znám/Monks-analogue in coset-density form on the L568
  dictionary substrate (residue-class sufficiency without orbit
  quantifiers) — still unexplored; note the L568 conditional-reduction
  inventory clause stays context, never warrant.
- The truth cells of both families are the PARENT's split to commission,
  not this node's pose. §10 prices family 2's cells exactly: they are
  the original divergence/cycle problems in changed vocabulary.

## Loop hazard (read this first after a crash)

The loop has repeatedly died on agent errors (six consecutive PREPARE
failures in one stretch; err files under `NODE/tmp/err/` are empty of
detail). Treat every step as possibly the last: write state to disk
early, keep this page current, prefer filing over polishing. The
completed-pipeline salvage pattern that worked: PREPARE re-verifies
staged artifacts on disk, PLAN adopts and deepens rather than re-poses,
a fallback ladder in the plan lets REVIEW file a fully-converged
predecessor product even when a detached seat dies.

## PREPARE brief calibration

One coverage miss on record: a deltas brief asserted ledger churn
correctly but never named heavy lead/route churn on L526's ladder
(carry_spectrum_order_gaps, staircase_descent_theorem,
franklin_involution_closure_fibers, theta_quotient_phase_certificate)
and L565 doors/routes — read at stat level at PLAN, confirmed not
load-bearing for this lane (beneath shells consumed as statements).
Watch the next brief for the same blind spot; recurring misses go to the
parent as canon-revision evidence.

## Foundations check (last read live from `math/lemmas.md`)

L315 tier 2; L260/L261 tier 2; L683 tier 2 (kernel triple
`Collatz.L683.claim` + non-author fidelity audit, statement unchanged);
L325 tier 1; L647 tier 1; L568 tier 0; L690/L691/L692 tier 0; L601
tier 0 (fidelity-defect re-audit merged; informs-never-supports in
force). Kill shells L526/L527/L528/L529 open, consumed as statements
only. Family 1's load-bearing set: {L260, L315}. Family 2's: {L260,
L315, L325, L683, L647-MASTER}. Family 2's filed page still cites L683
at tier 1 — a cite-at-standing touch-up (strict strengthening) is
available and pending.

## Upstream context relevant to candidate-building

Fresh L568 estate (dictionary-layer substrate): routes
`fibre_lattice_repulsion_svp`, `nonlift_congruence_cover`,
`residual_constructibility_f4`, `yah_termination_certificates`; leads
`digit_fibre_count_estimate`, `import_triviality_frontier`,
`periodic_conductor_order_import`, `r_shadow_law`,
`selection_independent_floors`. A digit-forcing program is live on the
L527 ladder. g2p adopted this lane's served pincer into L568's inventory
obligation (consumption fenced behind a pooled verify pass).
Compositions-audit caution: C4 tight-ladder certificate refuted in the
parent's partial audit — do not lean on the compositions ladder without
re-reading its standing. Cite live rows at standing; re-read
`math/lemmas.md` before consuming any.

## Promotion candidates staged (flag, never fire)

- Family 2's certificate + equivalence chain (CERT-D/E + §10 G/H/I) is
  mature for independent fresh-context adversarial verification — the
  evidence is deterministic, byte-stable, self-auditing (23 mutations),
  re-run cost ~2 s. A verify child or operator workflow would decide
  tier 1. This node is a leaf and cannot spawn it.
- Family 1's chain (CERT-A/B/C) was staged for the same gate previously;
  the parent's intake (2B376F9C) has it QUEUED for grading post-merge.
- §8b's Lemmas T/U/U″/W are now fully hand-walked (CONVERGE + RESOLVE)
  and carry the same maturity.
