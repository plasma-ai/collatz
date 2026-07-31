---
name: isolation
desc: PREPARE isolation-check record — merge-base, pin, blind status per iteration
tags: []
sources: []
created: 2026-07-31T04:47:54Z
updated: 2026-07-31T05:52:43Z
---

# isolation

Standing record of the four PREPARE isolation checks, per iteration. The
report's Independence section is built from these entries.

## Frozen artifact (the world this node judges)

- FREEZE COMMIT (full hash): `e6870cdc2986eeecde8f1314de3e7c2674313b85`
  ("docket #4 intake + FROZEN corrections, SPI dead-route filings ... (1.16
  REVIEW)", tip of `main.collatz` at commissioning). All pinned reads via
  `git archive e6870cdc2986eeecde8f1314de3e7c2674313b85 <path>`.
- SEED PIN DISCREPANCY (recorded 87.1, resolved): the NODE.md mission block
  pins the freeze as `e6870cdc`; the PREPARE step template's literal check
  hash is `363fde285d4b853069cfe1c820ea5d7b50278498` ("reconcile math index
  link rows after child merges (1.13 PREPARE)"), an ancestor of `e6870cdc`
  from three deck-iterations earlier. Content check settles it: the mission
  describes lot 3 "as pinned" carrying the folded demand-law flank
  (`evidence/demand_law_flank/` exists at `e6870cdc`, absent at `363fde2`)
  and lot 7 as the L583/L584 pair (both live at `e6870cdc`; L583 absent at
  `363fde2`). The `363fde2` literal is a stale slot-fill; the freeze is
  `e6870cdc2986eeecde8f1314de3e7c2674313b85`. Radioed to the commissioning
  parent at priority 8 in iteration 87.1 (outbound send only; inbox seal
  intact).

## Iteration 87.1 (PREPARE)

1. Committed-clean: `git status` — clean, no staged/modified files, only
   this node's own untracked `.fractal/main.collatz.verify_repair_regrade/`;
   no `MERGE_HEAD`; `git log --merges main.collatz..HEAD` printed nothing.
   PASS.
2. Merge-base (first-iteration baseline, compare literal hash every later
   iteration): `git merge-base HEAD main.collatz` =
   `e6870cdc2986eeecde8f1314de3e7c2674313b85` (== HEAD == `main.collatz`
   tip). PASS.
3. Seed pin intact: `git cat-file -e
   363fde285d4b853069cfe1c820ea5d7b50278498` succeeded (and the true freeze
   `e6870cdc...` resolves); `git archive
   e6870cdc2986eeecde8f1314de3e7c2674313b85 math/lemmas.md | tar -tf -`
   extracted cleanly (ARCHIVE-EXTRACT-OK). PASS (with the discrepancy note
   above).
4. Subscription table EMPTY: `fractal radio subs` printed the header row
   only, zero subscriptions. PASS.

Inbox at 87.1 PREPARE: `fractal radio messages` — 0 unread, 0 total. No
arrivals to log. Seal intact.

## Iteration 87.2 (PREPARE)

1. Committed-clean: `git status --porcelain` printed nothing (87.1 artifacts
   committed as `6f8c77d6` on this branch); `git rev-parse -q --verify
   MERGE_HEAD` exit 1; `git log --merges main.collatz..HEAD` printed nothing.
   PASS.
2. Merge-base: `git merge-base HEAD main.collatz` =
   `e6870cdc2986eeecde8f1314de3e7c2674313b85` — literal match with the 87.1
   baseline. PASS.
3. Seed pin intact: `git cat-file -e
   363fde285d4b853069cfe1c820ea5d7b50278498` succeeded; `git archive
   e6870cdc2986eeecde8f1314de3e7c2674313b85 math/lemmas.md | tar -tf -`
   extracted cleanly (ARCHIVE-EXTRACT-OK). PASS.
4. Subscription table EMPTY: `fractal radio subs` printed the header row
   only. PASS.

Inbox at 87.2 PREPARE: 0 unread, 1 total. Arrival logged by UUID, seal
intact, body NOT read (not KILL/STOP): message_id 1422, UUID `077F7D02`,
sender `main.collatz`, priority 8, subject "Re: seed pin discrepancy
(resolved: freeze=e6870cdc)", reply to this node's 87.1 outbound `6FF7A12C`,
created 2026-07-31T04:58:17Z. Subject corroborates the already-settled
freeze resolution.
