---
name: theory/spine_potential/L683_garcia_tal_floor/evidence/verify/staged_record/LANDING
title: L683 kernel triple — audited author record
desc: Byte identity, statement correspondence, and scope of the L683 Lean triple's author record, retained with its independent fidelity audit.
tags: []
sources: []
created: 2026-08-05T01:06:43Z
updated: 2026-09-05T00:54:50Z
---

# L683 kernel triple — audited author record

Landed at `lean/Collatz/SpinePotential/L683_GarciaTalFloor/` (eight modules,
digests in `LANDED_DIGESTS.sha256` beside this note — the RESOLVE-adjudicated
FIXED byte-set, whose comment-only delta from the canonical set is
machine-proven elaboration-invisible). The corresponding declaration is
`Collatz.L683.claim`; attaching that declaration alone warrants no tier.

The author record refers to commit `830b9788`; its checks covered both the
canonical and comment-corrected byte sets. Re-run `lake build` and
`lake exe audit --check` against the retained Lean files rather than relying
on cached gate results. Statement correspondence was examined through three
independent blind transcriptions from the row (CONVERGE's,
the attack-inherited probes, and the REVIEW seat's `ReviewProbe706.lean`,
adopted into this record beside this note with its digest appended to
`LANDED_DIGESTS.sha256` — claim inhabits the transcription and
`statement` equals it by kernel `rfl`); seven negative controls across four
seats, each failing with the printed mismatch.

This author record predates the independent whole-statement fidelity audit
and by itself warrants no tier. The mathematical correspondence is recorded in
`statement_correspondence.md` beside this note; the enclosing verification
directory retains the independent audit. Read the claim's current standing
separately from this historical author assessment.
No priority claim ("first formalization of Garcia–Tal" is unverified).
SCOPE: `GarciaTalFloor`'s hypothesis (a divergent positive orbit) is
satisfied by no known `n`; nothing here bears on the conjecture itself.
