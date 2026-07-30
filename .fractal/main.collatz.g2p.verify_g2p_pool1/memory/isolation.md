---
name: isolation
title: Isolation record (verify_g2p_pool1)
desc: |
  Frozen-branch isolation baseline, committed-byte extraction checks,
  subscription emptiness, and sealed-inbox metadata for the verifier.
tags: []
sources: []
created: 2026-07-29T22:17:25Z
updated: 2026-07-29T22:29:25Z
---

# Isolation record (verify_g2p_pool1)

Baseline merge-base, recorded iteration 1 PREPARE (2026-07-29T21:47Z), to be
re-run and compared literally every later iteration:

```
git merge-base HEAD main.collatz.g2p
f372071c8d662b6387106d16d5453362d52dcf81
```

HEAD at iteration 1 PREPARE: f372071c8d662b6387106d16d5453362d52dcf81
(identical to the frozen artifact pin — branch sits exactly at the freeze).

## Iteration 1 PREPARE check results (command output, read from disk)

1. Committed-clean / no-merge: `git status` shows only the untracked node seed
   `.fractal/main.collatz.g2p.verify_g2p_pool1/` (this node's own scaffold,
   iteration 1 — no foreign edits, no tracked modifications).
   `git rev-parse -q --verify MERGE_HEAD` exits 1 (no MERGE_HEAD).
   `git log --merges main.collatz.g2p..HEAD` prints nothing (no merge commits).
2. Base unmoved: merge-base = f372071c8d662b6387106d16d5453362d52dcf81
   (baseline above; equals the frozen pin).
3. Seed pin intact: `git cat-file -e f372071c8d662b6387106d16d5453362d52dcf81`
   exits 0 ("pin resolves"); `git archive f372071c... <five lot paths>` lists
   114 entries ("archive OK") — artifact readable from committed bytes.
   Note: lot 5's door path is
   `math/g2_divergence/L568_coset_minimum_reduction/doors/windowed_table_pass/_index.md`
   (the mission's `doors/windowed_table_pass/_index.md` is relative to the
   L568 claim directory; included in the L568 archive path).
4. Subscription table EMPTY: `fractal radio subs` prints the header row only
   (no auto-wired subscriptions; nothing to unsubscribe).

## Iteration 20.2 PREPARE check results (command output, read from disk)

1. Committed-clean / no-merge: `git status --porcelain` prints nothing (node
   seed now committed on-branch; no foreign edits, no tracked modifications);
   no `.git/MERGE_HEAD`; `git log --merges main.collatz.g2p..HEAD` prints
   nothing.
2. Base unmoved: `git merge-base HEAD main.collatz.g2p` =
   f372071c8d662b6387106d16d5453362d52dcf81 — literal match with the
   iteration 1 baseline above.
3. Seed pin intact: `git cat-file -e f372071c...` exits 0 ("pin-resolves");
   `git archive f372071c... <five lot paths> | tar -t | wc -l` = 114 entries,
   identical to iteration 1.
4. Subscription table EMPTY: `fractal radio subs` prints the header row only.

## Iteration 20.3 PREPARE check results (command output, read from disk)

1. Committed-clean / no-merge: `git status` reports "nothing to commit,
   working tree clean"; no `.git/MERGE_HEAD`;
   `git log --merges main.collatz.g2p..HEAD` prints nothing.
2. Base unmoved: `git merge-base HEAD main.collatz.g2p` =
   f372071c8d662b6387106d16d5453362d52dcf81 — literal match with the
   iteration 1 baseline above.
3. Seed pin intact: `git cat-file -e f372071c...` exits 0 ("pin-resolves:yes");
   `git archive f372071c... <five lot paths> | tar -t | wc -l` = 114 entries,
   identical to iteration 1.
4. Subscription table EMPTY: `fractal radio subs` prints the header row only.

## Iteration 20.4 PREPARE check results (command output, read from disk)

1. Committed-clean / no-merge: `git status --porcelain` prints nothing; no
   `.git/MERGE_HEAD`; `git log --merges main.collatz.g2p..HEAD` prints
   nothing.
2. Base unmoved: `git merge-base HEAD main.collatz.g2p` =
   f372071c8d662b6387106d16d5453362d52dcf81 — literal match with the
   iteration 1 baseline above.
3. Seed pin intact: `git cat-file -e f372071c...` exits 0 ("pin resolves");
   `git archive f372071c... <five lot paths> | tar -t | wc -l` = 114 entries,
   identical to iteration 1.
4. Subscription table EMPTY: `fractal radio subs` prints the header row only.

## Iteration 20.5 PREPARE check results (command output, read from disk)

1. Committed-clean / no-merge: `git status --porcelain` prints nothing; no
   `.git/MERGE_HEAD`; `git log --merges main.collatz.g2p..HEAD` prints
   nothing.
2. Base unmoved: `git merge-base HEAD main.collatz.g2p` =
   f372071c8d662b6387106d16d5453362d52dcf81 — literal match with the
   iteration 1 baseline above.
3. Seed pin intact: `git cat-file -e f372071c...` exits 0 ("PIN_OK");
   `git archive f372071c... <five lot paths> | tar -t | wc -l` = 114 entries,
   identical to iteration 1. `git diff --stat f372071c...HEAD -- math wiki
   helm lean tools` prints nothing — branch commits touch only the node seed.
4. Subscription table EMPTY: `fractal radio subs` prints the header row only.

## Inbox UUID log (sealed — metadata listing only, never read)

Iteration 1 PREPARE: `fractal radio messages` → "0 unread (0 total)".
No message UUIDs to log.

Iteration 20.2 PREPARE: `fractal radio messages` → "0 unread (0 total)".
No message UUIDs to log; no KILL/STOP.

Iteration 20.3 PREPARE: `fractal radio messages` → "0 unread (0 total)".
No message UUIDs to log; no KILL/STOP.

Iteration 20.4 PREPARE: `fractal radio messages` → "0 unread (0 total)".
No message UUIDs to log; no KILL/STOP.

Iteration 20.5 PREPARE: `fractal radio messages` → "0 unread (0 total)".
No message UUIDs to log; no KILL/STOP.

## Seed integrity

Iteration 1 PREPARE: `grep -rn '{{' steps/` printed nothing (exit 1) — no
unfilled commissioning slots.

Iteration 20.2 PREPARE: same check, same result — nothing printed (exit 1).

Iteration 20.3 PREPARE: same check, same result — nothing printed (exit 1).

Iteration 20.4 PREPARE: same check, same result — nothing printed (exit 1).

Iteration 20.5 PREPARE: same check, same result — "NO_HITS" (nothing printed).
