---
requires_approval: false
agent: claude
model: claude-fable-5-1
effort: xhigh
---

## Plan

Read the commission, the contract or its supplied equivalent, the current
implementation, exact inputs, consumer, and the checkpoint. Advise the owner on
one consequential design choice: the algorithm, exact representation, split
between discovery and checking, coverage argument, failure and cap behavior, or
cost of the intended execution.

Bound the advice to a decision the owner can act on, with reasons. When the
existing choices are suitable, say so; no alternative or objection is required,
and an execution-only assignment is not an invitation to redesign. Leave the
advice in `$NODE_DIR/tmp/plan.md`.
