---
name: isolation
desc: |
  Current isolation facts for the blind second-cycle BARRIER/STEPCL vehicle.
tags: []
sources: []
created: 2026-07-31T16:35:40Z
updated: 2026-07-31T16:35:40Z
---

# isolation

- The initial merge-base with `main.collatz.research` was the frozen pin
  `481aa091a36a0ab7c77f9bca3de595b024b3ff88`.
- The current merge-base is
  `4c69f8d4f45e328317ef40b72778a0330c900804`. The parent outward-merged this
  node at `5f2b16df`: this node's HEAD is an ancestor of the parent, the reverse
  ancestry test is false, the node has no parent-only commit in its history,
  and no upstream byte entered the worktree. This is the commission's
  pre-adjudicated outward-integration case, not contamination.
- PREPARE found the worktree committed-clean, `MERGE_HEAD` absent, and no merge
  commit on the node branch. Current uncommitted changes are confined to the
  node's plan, memory, report, and harness surfaces for the active pass.
- The frozen pin resolves as a commit. Every target artifact was extracted with
  `git archive` from that pin; no target was read from a working tree.
- The step-slot grep printed nothing. `fractal radio subs --json` printed `[]`.
- Inbox metadata printed `[]`; there are no arrival UUIDs. The seal remains
  intact: no message body was opened and no reply was sent.
- PERTIF/ALET and Lot B were not read during the Lot A pass.
