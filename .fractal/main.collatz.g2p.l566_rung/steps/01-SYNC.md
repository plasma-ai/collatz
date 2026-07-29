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
