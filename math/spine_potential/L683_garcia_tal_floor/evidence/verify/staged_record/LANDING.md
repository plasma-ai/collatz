---
name: spine_potential/L683_garcia_tal_floor/evidence/verify/staged_record/LANDING
title: L683 kernel triple — landing record (70.6 REVIEW seat)
desc: Kernel landing record for the L683 Lean triple (REVIEW seat), kept with the fidelity audit that cross-checked it.
tags: []
sources: []
created: 2026-08-05T01:06:43Z
updated: 2026-08-05T01:06:43Z
---

# L683 kernel triple — landing record (70.6 REVIEW seat)

Landed at `lean/Collatz/SpinePotential/L683_GarciaTalFloor/` (eight modules,
digests in `LANDED_DIGESTS.sha256` beside this note — the RESOLVE-adjudicated
FIXED byte-set, whose comment-only delta from the canonical set is
machine-proven elaboration-invisible). Grant `51FAA0B7` application #2:
`lean: Collatz.L683.claim` pin applied to the page frontmatter after `tier:`
(tier cell untouched), `tools ledger` regenerated, `tools reflint` clean.

Gates on record, all at HEAD `830b9788` and all emitting the same then-current
L683 manifest row: ATTACK verification_run3, CONVERGE re-gate,
RESOLVE landing gates #1 (canonical) and #2 (fixed), and the REVIEW-seat
real-tree landing build (`lake build` 8,783 jobs + `lake exe audit --emit` +
`--check`, AUDIT PASS 4,207 constants / 128 modules / 28 claims). Statement
fidelity: three independent blind transcriptions from the row (CONVERGE's,
the attack-inherited probes, and the REVIEW seat's `ReviewProbe706.lean`,
adopted into this record beside this note with its digest appended to
`LANDED_DIGESTS.sha256` — claim inhabits the transcription and
`statement` equals it by kernel `rfl`); seven negative controls across four
seats, each failing with the printed mismatch.

Tier language: **kernel triple landed** — never "tier 2". The non-author
whole-statement fidelity audit is root-commissioned and has not run; the
auditor's entry point is `statement_correspondence.md` beside this note.
No priority claim ("first formalization of Garcia–Tal" is unverified).
SCOPE: `GarciaTalFloor`'s hypothesis (a divergent positive orbit) is
satisfied by no known `n`; nothing here bears on the conjecture itself.
