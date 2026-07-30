---
name: isolation
desc: PREPARE isolation-check record, one block per iteration — the blind's evidence trail for the report's Independence section.
tags: []
sources: []
created: 2026-07-30T01:45:24Z
updated: 2026-07-30T01:45:24Z
---

# isolation

Four PREPARE isolation results per iteration, each read from command output.
This page is the running record; the report's `## Independence` section is
assembled from it at verdict-filing time.

## Iteration 1 (30.1)

1. **Committed-clean / no-merge.** `git status`: only untracked
   `.fractal/main.collatz.g2p.verify_g2p_pool2/` (this node's own seed
   directory, not yet committed at iteration 1); no tracked modifications, no
   `MERGE_HEAD`, no conflict markers.
   `git log --merges main.collatz.g2p..HEAD` printed nothing.
2. **Base unmoved (first-iteration record).**
   `git merge-base HEAD main.collatz.g2p` = `dc7eab8c759a9aad567565a1301e03056373abae`.
   `git rev-parse HEAD` = `dc7eab8c759a9aad567565a1301e03056373abae` (HEAD ==
   merge-base == the mission's frozen artifact commit). Later iterations
   compare against this literal hash.
3. **Seed pins resolve; artifact read from committed bytes.**
   `git cat-file -e f372071c8d662b6387106d16d5453362d52dcf81` → exit 0 (the
   Prepare step's pin). `git cat-file -e dc7eab8c759a9aad567565a1301e03056373abae`
   → exit 0 (the mission's frozen artifact).
   `git archive dc7eab8c... math/g2_divergence/L565_ks_mass_closing_composite | tar -t`
   listed the claim tree — extraction from committed bytes works; all artifact
   reads use `git archive dc7eab8c...`, never a working tree.
   Observation (no breach): the Prepare step's pin `f372071c` differs from the
   mission's frozen-artifact hash `dc7eab8c`; `f372071c`'s archive contains
   `.fractal/main.collatz.g0.scout/...`, i.e. a fleet seed-baseline commit.
   Both resolve; the mission text governs artifact reads (`dc7eab8c`).
4. **Subscription table EMPTY.** `fractal radio subs` showed two auto-wired
   subscriptions (main.collatz.g2p `public`, main.collatz.g2p `outbox`);
   both removed via `fractal radio unsub` before any message was consumed
   (inbox and feed never read). Table now prints header-only (empty).

**Inbox UUID log.** `fractal radio messages`: `0 unread (0 total)` — no
arrivals to log at iteration 1. Seal intact: nothing opened, nothing replied.

**Seed integrity.** `grep -rn '{{' <node>/steps/` printed nothing (exit 1) —
no unfilled commissioning slots.

## Iteration 2 (30.2)

1. **Committed-clean / no-merge.** `git status`: "nothing to commit, working
   tree clean" (the node seed directory is committed since 30.1's COMMIT).
   `git rev-parse -q --verify MERGE_HEAD` → exit 1 (no MERGE_HEAD).
   `git log --merges main.collatz.g2p..HEAD` printed nothing. Conflict-marker
   grep over the tree: the only `<<<<<<<` hit is the instructional line in
   `wiki/math_authoring.md:69` (documentation text, not a marker).
2. **Base unmoved.** `git merge-base HEAD main.collatz.g2p` =
   `dc7eab8c759a9aad567565a1301e03056373abae` — literal-identical to the
   iteration-1 recorded hash. No drift.
3. **Seed pins resolve.** `git cat-file -e f372071c8d662b6387106d16d5453362d52dcf81`
   → exit 0; `git cat-file -e dc7eab8c759a9aad567565a1301e03056373abae` →
   exit 0. Artifact reads continue from the 30.1 `git archive dc7eab8c...`
   extraction under `$NODE_DIR/tmp/frozen/`; any lot tree not yet extracted is
   pulled by a fresh `git archive dc7eab8c...`, never from a working tree.
4. **Subscription table EMPTY.** `fractal radio subs` printed the header row
   only — zero subscriptions.

**Inbox UUID log.** `fractal radio messages`: `0 unread (0 total)` — no
arrivals to log at iteration 2. Seal intact: nothing opened, nothing replied.

**Seed integrity.** `grep -rn '{{' <node>/steps/` printed nothing (exit 1) —
no unfilled commissioning slots.

## Iteration 3 (30.3)

1. **Committed-clean / no-merge.** `git status`: "nothing to commit, working
   tree clean". `git rev-parse -q --verify MERGE_HEAD` → exit 1 (no
   MERGE_HEAD). `git log --merges main.collatz.g2p..HEAD` printed nothing.
2. **Base unmoved.** `git merge-base HEAD main.collatz.g2p` =
   `dc7eab8c759a9aad567565a1301e03056373abae` — literal-identical to the
   iteration-1 recorded hash. No drift.
3. **Seed pins resolve.** `git cat-file -e f372071c8d662b6387106d16d5453362d52dcf81`
   → exit 0; `git cat-file -e dc7eab8c759a9aad567565a1301e03056373abae` →
   exit 0. Artifact reads continue from `git archive dc7eab8c...`
   extractions, never a working tree.
4. **Subscription table EMPTY.** `fractal radio subs` printed the header row
   only — zero subscriptions.

**Inbox UUID log.** `fractal radio messages`: `0 unread (0 total)` — no
arrivals to log at iteration 3. Seal intact: nothing opened, nothing replied.

**Seed integrity.** `grep -rn '{{' <node>/steps/` printed nothing (exit 1) —
no unfilled commissioning slots.
