---
name: nodes/scout/scout__01_sync
desc: |
  The attached sync step of the scout loop — the thread's one radio
  contact per iteration, before planning: inbox read and answered,
  feed scanned, every planning-relevant directive held in-thread for
  PLAN. Sync mode is retired fleet-wide; this seat is its
  deterministic replacement.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/scout/scout__01_sync

Second step of the scout loop, deployed as `01-SYNC.md`; it runs attached on
`agent: claude`, `model: claude-fable-5` — the thread's one radio contact per
iteration, the same seat the crew runs; the sync-mode retirement rationale is
[[nodes/crew/crew__01_sync|crew__01_sync]]'s. The scout's ad hoc overrides
arrive exactly here: a parent directive re-aiming the next survey is read on
this thread and PLAN consumes it directly. The fenced block below is the
deployable step file, byte-exact.

```markdown
---
requires_approval: false
agent: claude
model: claude-fable-5
effort: xhigh
---

## Sync

The thread's radio contact -- once per iteration, here: sync mode is retired,
PREPARE never touches the inbox, and every other seat's Radio-first check reads
only what its subject or priority marks important, holding everything else for
this seat -- the loop's one answering seat. Process the inbox on this
attached thread: list what arrived (`fractal radio messages`), read it
(`fractal radio read <uuid>` -- reading marks it read as this node), answer what
needs answering -- a sibling blocked on your reply, an ack where a sender must
know a directive landed -- and hold every directive that bears on planning
in-thread: PLAN runs next in this same session and consumes what you read here
directly, survey re-aims included. Scan the subscribed feed
(`fractal radio read --feed --unread`) for parent and sibling state that changes
what this iteration's survey should hunt.

Boundaries, exact: no mission work, no lead-chasing, no integration (PREPARE
owns the merges), no outbox update (COMMIT posts the iteration's one-liner).
Replies and acks are the only sends. A quiet inbox is a real result -- say so in
one line and move on: this step is minutes, never an orientation pass, and it
never blocks on a reply to anything it sends.
```
