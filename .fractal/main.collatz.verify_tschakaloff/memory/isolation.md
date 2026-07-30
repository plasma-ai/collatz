---
name: isolation
desc: PREPARE blind checks, recorded per iteration -- command output, never recollection.
tags: [isolation]
sources: []
created: 2026-07-30T13:48:07Z
updated: 2026-07-30T13:48:07Z
---

# isolation

The four PREPARE blind checks, recorded from command output each iteration.
The report's Independence section is filed from these records.

***

## Iteration 1 (2026-07-30T13:48Z)

1. **Committed-clean / no-merge.** `git status`: only untracked
   `.fractal/main.collatz.verify_tschakaloff/` (this node's own scaffold);
   no uncommitted edits, no `MERGE_HEAD`, no conflict markers.
   `git log --merges main.collatz..HEAD` printed nothing.
2. **Merge-base (first-iteration record).**
   `git merge-base HEAD main.collatz` = `9aa42d28895e4c5b6217a0f5689aece0578e8624`
   -- equal to the pinned freeze commit. Every later iteration compares
   against this literal hash.
3. **Seed pin resolves.**
   `git cat-file -e 9aa42d28895e4c5b6217a0f5689aece0578e8624` exited 0.
   Artifact reads go through `git show 9aa42d28...:<path>` /
   `git archive 9aa42d28...`, never a working tree.
4. **Subscription table.** `fractal radio subs` showed two auto-wired
   subscriptions (main.collatz public + outbox, created at commissioning
   2026-07-30T13:45:08Z). No feed read ever ran; inbox listed 0 messages
   (no consumption). Both unsubscribed
   (`fractal radio unsub --node=main.collatz --channel=public|outbox`);
   table now empty.

Inbox seal: 0 unread, 0 total at PREPARE -- no arrivals to log, no
KILL/STOP. Seed integrity grep over `steps/` printed nothing (exit 1).
Budget read back from `config.json`: max_cost 150.0, max_iter_cost 60.0,
reserve_budget 15.0, step_timeout 2h -- matches the seed.
