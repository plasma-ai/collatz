---
name: isolation
title: Isolation record (verify blind — verdict-filing state)
desc: Final blind-isolation facts, frozen-artifact provenance, subscription state, and the pre-adjudicated outward-integration base move.
tags: []
sources: []
created: 2026-07-31T18:26:39Z
updated: 2026-07-31T18:26:39Z
---

# Isolation record (verify blind — verdict-filing state)

**Standing:** the blind held through verdict filing.  No upstream history
entered, the pin resolves, all audit-subject bytes came from the pinned
archive, the subscription table is empty, and the sealed inbox has no arrival
UUIDs.

## Pre-adjudicated merge-base move

The frozen-artifact baseline is
`30cb19ae82bde6635850e2bb28df26d5979295f3`.  The re-recorded merge base with
the parent is `5133e766932454059e913dd76004bdd92559e595`.

Own command probes establish the cause.  `5133e766` is this node's own docket
commit and is an ancestor of both `HEAD` and `main.collatz.port`; the move is
therefore outward integration of this node's work by the parent.  No upstream
history entered this branch: `git log --merges main.collatz.port..HEAD` prints
nothing, there is no `MERGE_HEAD`, and the complete `30cb19ae..HEAD` list is
this node's seed, PREPARE, and docket history (`604faf75`, `e363ac43`,
`5133e766`, `e3a2dd73`) plus the operator's pause-window seed deployment
`f8f4777f`.  The standing pre-adjudication term applies: cause recorded, base
re-recorded, proceed without a hold.  The artifact pin itself did not move.

## Filing-state checks

1. **Worktree and merge state.**  The filing recheck's
   `git status --porcelain` lists only this node's report, memory, and plan
   surfaces awaiting the authorized COMMIT step, with no foreign path.
   `no MERGE_HEAD` prints, and there is no merge commit in
   `main.collatz.port..HEAD`.
2. **Pin and archive.**  `git cat-file -e 30cb19ae...` prints
   `PIN_RESOLVES`.  A fresh scoped `git archive` extraction of the two docket
   trees contains 17 files (11 L315 and 6 L568), has the same relative paths
   as the working audit copy, and has no byte mismatch.  No working-tree
   `math/` bytes were read as the audit subject.
3. **Subscriptions.**  The first check found two auto-wired parent rows
   (outbox 395 and public 396); both were removed before any feed read.  The
   filing check prints only the `fractal radio subs` header.  No subscription
   was added.
4. **Inbox seal.**  Filing metadata prints `0 unread (0 total)` and `[]`.
   There are no arrival UUIDs; no inbox body or feed was opened.

## Preserved surfaces

The frozen docket copy is under node `tmp/artifact/` and is reproducible by
scoped `git archive` at the pin.  The verdict-bearing report and runnable
harness are `report/verify_report.md` and `report/harness/` under this node.
