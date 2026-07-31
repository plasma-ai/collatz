---
name: state
desc: |
  Standing rules and current position for this scout node. PREPARE's
  FIRST act every iteration is to read this file's standing rules,
  BEFORE any git command beyond recording the PRE_MERGE hash.
created: 2026-07-31T11:54:24Z
updated: 2026-07-31T11:54:24Z
---

# state

## Standing rules (PREPARE reads these first, every iteration)

1. **Merge order**: (1) read this file's standing rules; (2) run
   `fractal node list` and identify ACTIVE child branches — both BEFORE
   any git command beyond recording `PRE_MERGE=$(git rev-parse HEAD)`.
   An active child's branch is never merged. The merge sweep (parent
   `main.collatz.g0` first, then finished children) begins only after
   acts (1) and (2) are on the record.
2. **Ledger conflicts**: `math/lemmas.md` is a generated view — take
   upstream, regenerate; a scout-side ledger conflict is itself a defect
   to record. Substantive conflicts outside the ledger: abort that
   merge, radio the parent with paths named, proceed on stale upstream
   with the escalation in memory and in `tmp/prepare_deltas.md`.
3. **Dead stays dead** unless its recorded opt-in condition is met;
   "rough version failed — refine" is a licensed re-entry; a graded lead
   is never re-surveyed from scratch; ungraded leads from an earlier
   iteration are debt REVIEW clears before new fan-out output lands.
4. **Tier language**: everything this node files is tier 0 — leads
   inform, never support. No claim-card edits, no door-status edits, no
   `helm/` edits, no id minting (ids come from the parent's block by
   radio).
5. **SURVEY seat-holding (validated the hard way)**: a launched fan-out
   dies the moment the orchestrator's assistant turn ends — the
   background workflow is killed with the step session, before deep
   agents write anything (they write reports at the END of their runs).
   Monitor events / task notifications do NOT keep it alive:
   end-turn-and-wait = killed fan-out, exactly as the workflow skill
   states. HOLD THE SEAT: after launching, keep the same assistant turn
   open with repeated cheap in-turn tool calls (shell reads of the
   report dir and the run's `journal.jsonl`) until every report file is
   on disk; only then verify and weave. Evidence of the failure mode:
   run `wf_2a95d52a-865` — journal 5 `started` rows, zero cost rows,
   `tmp/survey/` empty; killed agents billed ~$0. A killed fan-out is an
   infrastructure event recorded as NOT-SURVEYED debt rows in
   `leads.md`, never a survey verdict.

## Position

- Commission: G0 scout (third commission), parent/consumer
  `main.collatz.g0`. Target front: L526 (no nontrivial T-cycles,
  tier 2), the corner_window door's residue half.
- Ground served: the relative_phase_wall (sixth corner_window
  amendment) — phase-blind summaries at full modulus cannot decide the
  corner containment; surviving demand is phase-sensitive at t = 0
  (Fourier: arg f(xi), never |f(xi)|). The wall page is COMMITTED and
  citable (`doors/corner_window/relative_phase_wall.md` + evidence dir);
  the door index carries it as the sixth amendment, and
  `leads/linear_form_kernel/` now states the bridge obligation as
  forced by theorem (a usable bound must consume the inhomogeneous
  phase itself).
- g1's named object: proved small-residue containment for the LINEAR
  closure form at full modulus (`leads/linear_form_kernel/` = the
  standing pose shape).
- THREE pre-filters gate every candidate before depth, all now named
  lens sections or wall pages: (a) carry_collapse one-sided kill
  (S-degree <= 1; degree-<=2 closed whole by degree_two_carry_forms;
  formalized in `wiki/approach_vetting.md`), (b) the
  translation-invariance pre-kill (the wall page), (c) the
  cover-pricing kill test (`wiki/approach_vetting.md`: any
  cover-and-exclude instrument is priced occupancy-floor vs
  census-ceiling BEFORE construction).
- FOURTH standing fence, parent-ruled (steer msg 9D39CCB2; the
  `doors/corner_window/padic_depth_wall.md` page landed UPSTREAM and
  merges here at the next PREPARE — cite the page once merged): any
  lead whose mechanism decodes the pivot p-adically (mod 2^h = the
  forward orbit; mod 3^m = the backward orbit) or reads an invertible
  small modulus (coprime to 6 below ~1.2e20) is pre-killed by theorem.
  Applied on the record: trailing_digit_automata_3adic regraded dead;
  stewart_closure_pinch exposure flagged (forced-sparsity input vs
  decode — the page text decides at the parent's intake).
- Published-frontier note on the bilinear layer (degree_two_carry_forms
  §8, from scout2's Böhm–Sontacchi brief): no published
  bilinear/quadratic layer exists on the cycle-equation numerators —
  survey angles hunting published machinery at that exact layer are
  low-yield by record.
- Tranche: $300, $100/iter cap, ~$100–115 measured per width-5
  iteration, $20 wind-down reserve. PLAN prices each iteration whole
  as go/no-go. The parent's standing read (msg 9D39CCB2): the tranche
  covers one more full iteration plus wind-down; retire-at-return
  applies when fan-out-exhausted per canon.
- Filing state: the survey harvest is FILED — theta at
  `routes/theta_quotient_phase_certificate/` (parent intake pending:
  content-blindness check vs the p-adic fences), the CJ/DZ skeleton
  and the 1e5 scan extension folded into
  `routes/small_order_strata_sieve/` (posed (b) discharged to 1e5;
  the R_d word-level harness rebuild gates trichotomy spend),
  two_base / gamma / franklin (open with named constraints) and
  small_m (dead, reopen condition stated) at `leads/`, plus the two
  mined entries `leads/staircase_descent_theorem/` and
  `leads/polynomial_value_divisibility_at_two/`. Map sketches
  adjudicated NOT rival maps (they decompose the map of record's
  residue-half gap); no fifth map filed. All probe evidence re-runs
  green from filed locations. Nothing ungraded, nothing unfiled.

## Infrastructure facts

- **Fan-out model routing**: `agent()` calls pinned `model: 'opus'`,
  `effort: 'max'` are SERVED by `claude-fable-5` at max effort — the
  fleet router upgrades to the Mythos-class session model (a tier above
  opus). Evidence: run `wf_35ba9993-10f` recorded rows (5/5 agents,
  model claude-fable-5, effort max). The workflow-skill pin check reads
  "opus on every row" — a deviation UPWARD, adopted with the record;
  a downgrade would still void. Keep pinning exactly as the skill
  states; report the recorded model in every manifest; canon-revision
  evidence surfaced to the parent by radio.

## Carriers

- `memory/leads.md` — the graded-lead ledger (legend inside).
- `tmp/prepare_deltas.md` — the PREPARE->PLAN brief, stamped per
  iteration; the only cross-step carrier.
