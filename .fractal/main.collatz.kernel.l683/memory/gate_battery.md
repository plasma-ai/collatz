---
name: gate_battery
desc: |
  Operational findings on this node's scripts/test.sh gate battery: the
  touched()-vs-org-main seam (85 evidence legs on this branch), the
  leg-output self-poisoning cycle observed at 75.1, the exact repair recipe,
  and what COMMIT must know before running the battery.
tags: []
sources: []
created: 2026-07-31T01:56:34Z
updated: 2026-07-31T01:56:34Z
---

# gate_battery

## The seam (observed 75.1, radioed to parent at p4)

`scripts/test.sh` computes `touched()` against `git merge-base HEAD main`
(= `7794e60b` here) — on this branch that lists **85** `math/*/evidence/main.py`
legs, so the full battery runs the corpus's legs, not the node's. Runtime is
unbounded from this seat's measurements (pre-leg gates ≈90s; legs unmeasured
beyond the first).

Legs run AFTER the wiki update/lint phases and write untracked outputs
(observed: the L573 `structural_omission_reduction` leg writes
`evidence/aggregate_output/` — CSVs, JSONs, SHA256SUMS). One battery run can
therefore go green, but the NEXT run's `wiki update --path math` indexes the
untracked outputs (12 stub indexes, 78 link rows, 1 tracked `_index.md`
modified) and `wiki lint --path math` then FAILS on dangling `SHA256SUMS`
wikilinks — the battery is self-poisoning across runs.

## Repair recipe (applied at 75.1 REVIEW; math/ verified clean after)

1. `rm -rf` the untracked leg-output dir(s) (`git status --short -- math/`
   shows them; they are generated artifacts, zero evidentiary weight).
2. `wiki update --path math` (removes the stub indexes with the dir; it does
   NOT remove the added rows on the tracked page).
3. Restore the tool-bumped tracked `_index.md` to HEAD bytes
   (`git show HEAD:<file> > <file>` — undoing this session's machine churn,
   not hand-authoring a generated view).
4. Verify: `git status --short -- math/` empty; `wiki lint --path math` green.

## State at end of 75.1 REVIEW

All pre-leg gates re-ran green individually: `tools ledger --check`,
`tools reflint` (exit 0), `tools display-gate` (exit 0 — its ROUND-DOWN lines
are informational; "offending: 0"), `wiki lint` on `math`/`wiki`/`helm`. The
85-leg loop was NOT re-run to completion at REVIEW (unbounded runtime; the
gates' failure cause was this session's own churn, repaired above).

## What COMMIT must know

- The pre-commit battery run is COMMIT's: a full green run is possible (gates
  ≈90s + 85 legs), but budget the legs; the run will re-create leg outputs
  (green in that same run, since legs run last). If re-running after that,
  apply the repair recipe first.
- If the battery cannot complete inside the envelope, completion requirement
  3 is unmet: commit the node dir, radio the parent, do NOT run
  `fractal node finish`.
