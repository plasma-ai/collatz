---
name: verify_docket_7
desc: |
  The staged commissioning spec for this front's seventh pooled verify
  steward: post-repair re-verification of the docket-#5 repair wave
  (L610 -> L611 -> L612 -> L613 as repaired) plus L591's live (e)
  defect and the 3.10 weld leads as promotion candidates
  (post_tape_entry_theorem first). Status: STAGED at MANAGE 3.10;
  PLAN 3.11 prices it; spawn at the first MANAGE after docket #6
  returns (two stewards in flight on overlapping ground is a
  cross-contamination risk). Deferral never becomes cancellation.
tags: []
sources: []
created: 2026-07-30T19:40:00Z
updated: 2026-07-30T19:40:00Z
---

# verify_docket_7

**Status: SPAWNED + STARTED at COMMIT 3.11** (steward
`verify_regrade_wave`; freeze pin 73184abac139bc17170eb233fae1fc499986b086
= the 3.11 iteration commit, filled in 00-PREPARE and NODE.md; steps
byte-identical to the battery-verified docket-#6 seed except the pin
lines; codex fence byte-identical; test.sh populated; spawn_check
SEED CLEAN (steward profile); config read-back green: $150 cap,
$75 iter, 2h EXECUTE timeout, local true). Rows L591 → L610 → L611 →
L612 → L613 + spares (post_tape_entry_theorem,
clearance_conditioned_wall, Proposition Δ, collision_firing_boundary
with the conditionality discipline, undercut dictionary lot, L614).
Seed carries the moved (e)-landscape note (L577–L580 proved|1 at the
pin). Verdicts by radio; report grading at the returning MANAGE.

## Docket rows (dependency order)

1. **L591 — linear_forms_import_row**: L591 verifies FIRST. Pricing
   check executed (REVIEW 3.11, primary source = the 48.4 report): the
   live L591 card is byte-identical to its repaired state — (A.4)
   integer A_j + first-power log(eB) + corrected b/a sign, (C.2) the
   multiplicatively-independent v_2(3^d m − 1) face, (C.3) the exact
   power-of-three LTE face — so NO owner statement repair is owed. The
   docket-#5 "(e) defect" is L610's report-contract part (e) failing
   on dependency STANDING (L610 consumes tier-0 L591 as a premise);
   the cure is exactly this row's verify pass, not a card edit. The
   earlier phrasing of this row ("live tier-0 (e) defect on L591's own
   surface") was a paraphrase error — corrected here.
2. **L610 as repaired** (fixpoint-note narrowing + explicit L591
   conditionals).
3. **L611 as repaired** (the {1..r}-vs-{1..n} carrier-seam disclosure).
4. **L612 as repaired** (B_{K_epsilon} onset modulus + explicit
   L580(b)/L611 conditionals).
5. **L613 as repaired** (even-M threshold N/B1 > h^2; finite-Eulerian
   scoping; evidence-note fixes; vertical-check repair).
6. **Spares (if under cap, in order):** the three 3.10 weld leads as
   promotion candidates — post_tape_entry_theorem (Lemma S + THEOREM W
   + Corollary C instance; the strongest new object, one non-author
   audit pass already), clearance_conditioned_wall,
   whole_history_weld_escape's Proposition Δ — and, added at 3.11:
   **collision_firing_boundary** (THEOREM M(b)'s uniform complexity
   bound, THEOREM M⁺/R1 position bound, THEOREM N/T1–T2; exclusions
   conditional on height_complexity_collision, whose audit is the
   ROOT's docket — verify the word-side statements (P)/(H)/(a)–(c)/
   T1/T2 unconditionally, the exclusion clauses at their conditional
   rung; the >260-bit LIN@K=400 realizer certificate is the
   sponsor-flagged kernel-lane candidate once cycle-verified). Tschakaloff
   ramp spare DROPPED (mint HELD at 3.11; see the lead page).
   INHERITED from docket #6 (unreached there, handed up by name at its
   62.1 sign-off): the undercut_clearance_dictionary transcription lot
   (δ_13/window conventions vs L332/L334/L336) and L614's card.

## Profile

Docket #5/#6's steward profile re-used verbatim: blind +
`--no-sync --local`, shape 0/0/0, scope math, `--step-timeout 2h` on
EXECUTE, `--max-cost 150`, `--max-iter-cost 75`; steward template from
`wiki/nodes/steward/` with fills only; commissioning through
`wiki/nodes/verify.md`; captain's spawn battery + spawn_check +
config read-back; both fleet terms + SEARCH-HYGIENE + SEAT-HOLDING
fences in the seed; test.sh populated pre-start; the PREPARE pin slot
filled with the NEW freeze hash (docket-#5 lesson). Freeze commit at
the spawning MANAGE pins the repaired cards; no statement edits on
pinned rows while the docket runs.
