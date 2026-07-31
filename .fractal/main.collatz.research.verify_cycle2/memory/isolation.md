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
  node through `4c69f8d4` at `5f2b16df`; no upstream byte entered the worktree.
  The node's current HEAD `c58c8283` is its later Lot A delivery, while the
  parent tip is `c064fd44`; neither tip is now an ancestor of the other and the
  literal base remains `4c69f8d4`. This is the commission's pre-adjudicated
  outward-integration case followed by node-local work, not contamination.
- PREPARE found the worktree committed-clean, `MERGE_HEAD` absent, and no merge
  commit on the node branch. Current uncommitted changes are confined to the
  node's plan, memory, report, and harness surfaces for the active pass.
- The frozen pin resolves as a commit. Every target artifact was extracted with
  `git archive` from that pin; no target was read from a working tree. Lot A and
  Lot B used separate fresh extraction roots.
- The step-slot grep printed nothing. `fractal radio subs --json` printed `[]`.
- Inbox metadata printed `[]`; there are no arrival UUIDs. The seal remains
  intact: no message body was opened and no reply was sent.
- PERTIF and ALET were never read. Lot B was read only after Lot A's filed pass,
  from its fresh pinned archive. The referenced first-cycle STEPCL report was
  read only to enumerate off-limits algorithms, never as claim evidence.
