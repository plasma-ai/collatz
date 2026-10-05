---
requires_approval: false
agent: claude
model: claude-fable-5-1
effort: max
---

## Plan

Advise; do not author. Read the commission, the current sketch or bounded
task, the artifacts it names, and the checkpoint, then bound the effort to one
useful decision at the actual frontier: sharpen the argument, identify the
most promising next link, or assess the proposed approach against the corpus
and the literature. A productive route may simply need continuation; do not
invent an alternative or a criticism to fill the step.

Write the advice in `$NODE_DIR/tmp/plan.md` under its header, in the form the
question needs, with the mathematics it rests on stated precisely enough for
the owner to check. ADVANCE consumes the advice when retained; ATTACK owns the
resulting handoff.

If the inquiry is incomplete, give the useful advice obtained in the note
and name the unchecked inputs and unanswered questions.
