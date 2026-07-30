---
name: isolation
title: Isolation record (verify_g2p_pool3)
desc: ...
tags: []
sources: []
created: 2026-07-30T12:35:40Z
updated: 2026-07-30T12:35:40Z
---

# Isolation record (verify_g2p_pool3)

All entries read from command output, never recollection. This page is the
across-iteration record backing the report's Independence section.

## Iteration 1 (PREPARE, 2026-07-30T11:58Z)

1. **Committed-clean / no-merge**: `git status` shows only the untracked
   `.fractal/main.collatz.g2p.verify_g2p_pool3/` node seed (spawner-created,
   present in the pre-session snapshot — iteration-1 initial state, to be
   committed at COMMIT per the pool2 layout convention). No tracked edits.
   `git rev-parse -q --verify MERGE_HEAD` exits 1 (no merge in progress).
   `git log --merges main.collatz.g2p..HEAD` prints nothing. The two
   committed files matching `<<<<<<<` at HEAD
   (`.fractal/main.collatz.g2p.verify_g2p_pool2/memory/isolation.md`,
   `wiki/math_authoring.md`) are frozen bytes quoting conflict markers, not
   live conflicts.
2. **Merge-base (recorded iteration 1, compare literal hash every later
   iteration)**: `git merge-base HEAD main.collatz.g2p` =
   `bfee10d38d829b5326df0e757213070aea9bde8d`.
3. **Seed pins**: `git cat-file -e` resolves BOTH
   `bfee10d38d829b5326df0e757213070aea9bde8d` (mission pin, = HEAD =
   merge-base, "merge main.collatz.g2p.scout") AND
   `f372071c8d662b6387106d16d5453362d52dcf81` (the hash the PREPARE step
   template names, "reconcile L528 route shelf...", an ANCESTOR of the
   mission pin — stale template fill, predates the freeze, no blind risk).
   Artifact-of-record resolution, three independent facts: (a) mission text
   names bfee10d3 explicitly; (b) HEAD and merge-base both equal bfee10d3;
   (c) the mission's verbatim-quoted card phrases ("rung-uniform cell fire"
   in L584, "BAR-FAIL for s4 and s4b on the witnessed inventory" in L571)
   grep-match at bfee10d3 with count 1 and at f372071c with count 0. The
   four lot paths differ between the two commits (28 files, +3501/-17). All
   lot reads use `git show bfee10d38d82:<path>` / `git archive bfee10d38d82`
   — committed bytes only, never a working tree.
4. **Subscription table EMPTY**: `fractal radio subs` prints the header row
   only (zero subscriptions; nothing auto-wired to unsubscribe).

**Inbox seal**: `fractal radio messages` shows 0 unread, 0 total — no
message UUIDs to log at iteration 1. Seal holds; sole exception remains a
KILL/STOP from `main.collatz.g2p`.

## Iteration 3 (PREPARE, 2026-07-30T13:38Z)

1. **Committed-clean / no-merge**: `git status --porcelain` prints nothing
   (fully clean — the node seed is now committed per iterations 46.1/46.2).
   No `.git/MERGE_HEAD`. `git log --merges main.collatz.g2p..HEAD` prints
   nothing.
2. **Merge-base**: `git merge-base HEAD main.collatz.g2p` =
   `bfee10d38d829b5326df0e757213070aea9bde8d` — literal-hash identical to
   the iteration-1 record. Base unmoved.
3. **Seed pins**: `git cat-file -e` resolves both
   `bfee10d38d829b5326df0e757213070aea9bde8d` (mission pin, artifact of
   record) and `f372071c8d662b6387106d16d5453362d52dcf81` (stale template
   fill, ancestor — resolution recorded at iteration 1 stands). All lot
   reads continue via `git show bfee10d38d82:<path>` — committed bytes only.
4. **Subscription table EMPTY**: `fractal radio subs` prints the header row
   only.

**Inbox seal**: `fractal radio messages` shows 0 unread, 0 total — no
message UUIDs to log at iteration 3. Seal holds.

**Seed integrity**: `grep -rn '{{' steps/` prints nothing (exit 1).

## Iteration 4 (PREPARE, 2026-07-30T14:23Z)

1. **Committed-clean / no-merge**: `git status` reports working tree clean.
   No `.git/MERGE_HEAD`. `git log --merges main.collatz.g2p..HEAD` prints
   nothing.
2. **Merge-base**: `git merge-base HEAD main.collatz.g2p` =
   `bfee10d38d829b5326df0e757213070aea9bde8d` — literal-hash identical to
   the iteration-1 record. Base unmoved.
3. **Seed pins**: `git cat-file -e` resolves both
   `bfee10d38d829b5326df0e757213070aea9bde8d` (mission pin, artifact of
   record) and `f372071c8d662b6387106d16d5453362d52dcf81` (stale template
   fill, ancestor — resolution recorded at iteration 1 stands). All lot
   reads continue via `git show bfee10d38d82:<path>` — committed bytes only.
4. **Subscription table EMPTY**: `fractal radio subs` prints the header row
   only.

**Inbox seal**: `fractal radio messages` shows 0 unread, 0 total — no
message UUIDs to log at iteration 4. Seal holds.

**Seed integrity**: `grep -rn '{{' steps/` prints nothing (exit 1).
