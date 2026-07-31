---
name: isolation_checks
title: Isolation checks (verify fence) — running record
desc: ...
tags: []
sources: []
created: 2026-07-30T18:33:26Z
updated: 2026-07-30T18:33:26Z
---

# Isolation checks (verify fence) — running record

Baseline recorded at iteration 55.1 (first iteration). Every later PREPARE
re-runs the four checks and compares against this baseline; any drift is an
ISOLATION BREACH (fail-loud stop, radio the commissioning parent, no repair).

## Baseline (iteration 55.1)

- **Committed-clean / no-merge state**: `git status --porcelain=v1` printed
  only `?? .fractal/main.collatz.g0.verify_de_pool5/` (this node's own
  untracked dir — expected on first iteration, not foreign residue).
  `git rev-parse -q --verify MERGE_HEAD` exit 1 (no MERGE_HEAD).
  `git log --merges main.collatz.g0..HEAD` printed nothing.
  Conflict-marker grep over math/ wiki/ helm/ hit only documentation text in
  `wiki/math_authoring.md:74` (the command being quoted), no real markers.
- **Merge-base (MUST stay this literal hash)**:
  `git merge-base HEAD main.collatz.g0` =
  `89b835b86671272d3df6294079cd1d5f69274f8f`
- **Seed pin resolves**:
  `git cat-file -e 89b835b86671272d3df6294079cd1d5f69274f8f` exit 0.
- **`git archive` extraction works**:
  `git archive 89b835b86671272d3df6294079cd1d5f69274f8f --format=tar | tar -t`
  streamed entries (first: `.fractal/`). All lot reads come from this
  extraction, never a working tree.

## Subscription self-check (iteration 55.1)

- `fractal radio subs` initially showed TWO auto-wired subscriptions
  (sub_id 178: main.collatz.g0/public; sub_id 177: main.collatz.g0/outbox),
  created 2026-07-30T17:53:56Z at node creation. Neither feed was ever read
  (no `fractal radio feed`/`read --feed` invocations — zero messages
  consumed), so this is auto-wiring repair, not contamination.
- Both unsubscribed via
  `fractal radio unsub --node=main.collatz.g0 --channel={public,outbox}`;
  post-check `fractal radio subs` prints the header only — table EMPTY.

## Re-checks (every later PREPARE, compared against baseline)

- Iteration 55.2: `git status --porcelain=v1` printed nothing (node dir now
  committed); no MERGE_HEAD (exit 1); `git log --merges main.collatz.g0..HEAD`
  printed nothing. Merge-base re-ran to the identical literal hash
  `89b835b86671272d3df6294079cd1d5f69274f8f` — base unmoved. Pin resolves
  (`git cat-file -e` exit 0); `git archive 89b835b8… math/lemmas.md | tar -tf -`
  listed the file. `fractal radio subs` printed the header only — table still
  EMPTY. All checks read from command output. No drift.

- Iteration 55.3: `git status` printed `nothing to commit, working tree clean`;
  no MERGE_HEAD; `git log --merges main.collatz.g0..HEAD` printed nothing.
  Merge-base re-ran to the identical literal hash
  `89b835b86671272d3df6294079cd1d5f69274f8f` — base unmoved. Pin resolves
  (`git cat-file -e` exit 0); `git archive 89b835b8… math/lemmas.md | tar -tf -`
  listed the file. `fractal radio subs` printed the header only — table still
  EMPTY. Seed-slot grep over `steps/` printed nothing (exit 1). All checks
  read from command output. No drift.

- Iteration 55.4: `git status` printed `nothing to commit, working tree clean`;
  no MERGE_HEAD; `git log --merges main.collatz.g0..HEAD` printed nothing.
  Merge-base re-ran to the identical literal hash
  `89b835b86671272d3df6294079cd1d5f69274f8f` — base unmoved. Pin resolves
  (`git cat-file -e` exit 0); `git archive 89b835b8… math/lemmas.md | tar -tf -`
  listed the file (`ARCHIVE_OK`). `fractal radio subs` printed the header only
  — table still EMPTY. Seed-slot grep over `steps/` printed `NO_HITS`. All
  checks read from command output. No drift.

- Iteration 55.5: `git status` printed `nothing to commit, working tree clean`;
  no MERGE_HEAD; `git log --merges main.collatz.g0..HEAD` printed nothing.
  Merge-base re-ran to the identical literal hash
  `89b835b86671272d3df6294079cd1d5f69274f8f` — base unmoved. Pin resolves
  (`git cat-file -e` exit 0); `git archive 89b835b8… math/lemmas.md | tar -tf -`
  listed the file (`ARCHIVE_OK`). `fractal radio subs` printed the header only
  — table still EMPTY. Seed-slot grep over `steps/` printed `NO_HITS`. All
  checks read from command output. No drift.

- Iteration 55.6: `git status` printed `nothing to commit, working tree clean`;
  no MERGE_HEAD (`git rev-parse -q --verify MERGE_HEAD` exit 1);
  `git log --merges main.collatz.g0..HEAD` printed nothing. Merge-base re-ran
  to the identical literal hash `89b835b86671272d3df6294079cd1d5f69274f8f` —
  base unmoved. Pin resolves (`git cat-file -e` exit 0); `git archive
  89b835b8… math/lemmas.md | tar -tf -` listed the file (`ARCHIVE_OK`).
  `fractal radio subs` printed the header only — table still EMPTY. Seed-slot
  grep over `steps/` printed nothing (exit 1). All checks read from command
  output. No drift.

## Inbox arrivals (log-only; seal held — KILL/STOP from parent is the sole read)

- Iteration 55.1: `fractal radio messages` → `0 unread (0 total)`. No UUIDs
  to log.
- Iteration 55.2: `fractal radio messages` → `0 unread (0 total)`. No UUIDs
  to log.
- Iteration 55.3: `fractal radio messages` → `0 unread (0 total)`. No UUIDs
  to log.
- Iteration 55.4: `fractal radio messages` → `0 unread (0 total)`. No UUIDs
  to log.
- Iteration 55.5: `fractal radio messages` → `0 unread (0 total)`. No UUIDs
  to log.
- Iteration 55.6: `fractal radio messages` → `0 unread (0 total)`. No UUIDs
  to log.
