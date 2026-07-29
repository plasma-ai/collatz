---
name: nodes/crew/crew__01_sync
desc: |
  The attached sync step of the crew loop — the thread's one radio
  contact per iteration, before planning: inbox read and answered,
  feed scanned, every planning-relevant directive held in-thread for
  PLAN. Sync mode is retired fleet-wide; this seat is its
  deterministic replacement.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/crew/crew__01_sync

Second step of the crew loop, deployed as `01-SYNC.md`; it runs attached on
`agent: claude`, `model: claude-fable-5` — the thread's one radio contact per
iteration. It replaces sync mode: the mode ran a sync invocation before every
attached step at four times this cost, and it is retired fleet-wide — every node
runs `--no-sync`, and this seat is the deterministic replacement, one
thread-sync per iteration at the orientation boundary. The division of labor is
exact: the detached PREPARE never touches the inbox (a merge-bearing directive
read here acts through PLAN and MANAGE this iteration and reaches PREPARE's
choreography the next); this seat reads and answers; PLAN, next on this same
thread, consumes what was read without any file handoff. The fenced block below
is the deployable step file, byte-exact.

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
needs answering (`fractal radio reply <uuid> "<note>"`) -- a child or sibling
blocked on your reply, an ack where a sender must know a directive landed -- and
hold every directive that bears on planning in-thread: PLAN runs next in this
same session and consumes what you read here directly. Scan the subscribed feed
(`fractal radio read --feed --unread`) for child and sibling state that changes
what this iteration should do.

Boundaries, exact: no mission work, no steering (MANAGE owns the subtree), no
integration (PREPARE owns the merges), no outbox update (COMMIT posts the
iteration's one-liner). Replies and acks are the only sends. A quiet inbox is a
real result -- say so in one line and move on: this step is minutes, never an
orientation pass, and it never blocks on a reply to anything it sends.
```
