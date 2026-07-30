---
name: verify_docket_6
desc: |
  The staged commissioning spec for this front's sixth pooled verify
  steward: post-repair re-verification of the 3.9 adjudication wave
  (L600 -> L601 -> L599 -> L428 statement-level repairs, spares
  L578/L579/L580 surface re-checks) + the undercut-clearance
  dictionary transcription lot + L614. Priced at PLAN 3.9 ($150).
  Status: SPAWNED + STARTED at COMMIT 3.10 (verify_repair_wave; freeze
  pin 751891a6 = the 3.10 iteration commit; seed verified on the full
  battery — steps diff vs canon = fills only, codex fence
  byte-identical, config read-back green, test.sh populated;
  commissioning radio 7069B892). Verdicts by radio; report grading at
  the returning MANAGE.
tags: []
sources: []
created: 2026-07-30T16:40:00Z
updated: 2026-07-30T16:40:00Z
---

# verify_docket_6

**Status: STAGED at MANAGE 3.9; spawn deferred to MANAGE 3.10.
Recorded reason for the deferral:** the adjudication wave landed via
agents resumed at the MANAGE seat (the REVIEW session ended
mid-filing, 3.6/3.7 precedent), so the wave's surface had no green
gate battery at this seat's spawn window; and docket #5 closes at
3.10 PREPARE (L613 last), whose repair pass adds L610–L613 to the
same post-repair pool — one steward at 3.10 covering both repair
waves is better-pooled than two half-dockets. The plan's spawn
condition ("the wave landed whole with gates green") is met on the
wave but the pooling judgment wins. If 3.10's PLAN re-prices, the
$150 figure below is the floor, not the ceiling.

## Docket rows (dependency order)

1. **L600 — post_tape_universality** (statement-level repair: THEOREM
   2(3) excised; T1/LEMMA A/zero-access survivors carry the row).
   Verify the repaired statement claims exactly what the surviving
   proof forces; the docket-#3 refutation must not be reproducible on
   the repaired card.
2. **L601 — tape_infinitude_form** (batch edge repointed/inlined per
   the steward's note; tape_infinitude.py template overclaim
   repaired). Verify the batch edge no longer consumes the excised
   L600 clause.
3. **L599 — record_skeleton_package** (twin-symmetry clause corrected
   with the 3x−1 counterexample on the card; dependency fields
   repaired). Verify the plus-lane (a)–(h) statements as repaired.
4. **L428 — shared_break_ledger** (roster + provisional-read gate).
   Verify the repaired equivalence statement stands independent of
   L579's batch defect (the docket-#4 pass already held it — this is
   the post-repair confirmation).
5. **Spares (if under cap, in order):** L578/L579/L580 surface
   re-checks (the repairs were evidence/notes-level; the mathematics
   held at docket #4); then the undercut_clearance_dictionary
   transcription lot (δ_13/window conventions vs L332/L334/L336 —
   the lead's named maturity condition); then L614 (joins from the
   supply estate; its BX-grade probe rides its roadmap).

## Profile (docket #4/#5's, re-used)

Blind + `--no-sync --local`, shape 0/0/0, scope math,
`--step-timeout 2h` on EXECUTE, `--max-cost 150`,
`--max-iter-cost 75`. Steward template from `wiki/nodes/steward/`
with fills only; commissioning through `wiki/nodes/verify.md`; the
captain's spawn battery (2F77AD6E) + spawn_check before start; config
read-back between init and start; both fleet terms in the seed.
**Captain's fleet fix (BA003ABF), pre-start line: scripts/test.sh
populated from the profile battery (`grep -L "No-op by default"`) —
MANAGE verifies before `node start`.**
**Seed-authoring lesson from docket #5 (binding): fill the PREPARE
step's pin slot with the NEW freeze hash — the slot in the template
carried a stale docket-#3/#4 pin last time.** Freeze commit at the
spawning MANAGE pins the repaired cards; verdicts bind to the pin; no
statement edits on the pinned rows while the docket runs.
