---
requires_approval: false
detached: false
agent: claude
model: claude-fable-5-1
effort: xhigh
---

## Plan

This phase is advisory only. Use the Claude session for this iteration,
separate from Astra's; no Astra conversation is inherited. On first entry, read
the repository guidance required by this node's charter from your own worktree.
Read the current commission, contract or supplied equivalent, actual
implementation and inputs, consumer, and relevant private continuation. Advise
on a consequential design choice: algorithm, exact representation, discovery/checking split, coverage argument, failure
control, or cost of the intended execution. Bound the effort to a useful
decision. No alternative or objection is required when existing choices are
suitable; do not turn an execution-only assignment into a redesign.

Write only `$NODE_DIR/tmp/plan.md` and necessary private scratch. Include
`$ITER_REF`, the question, relevant input identity including dirty bytes where
relevant, artifact paths, and complete/partial status. Give actionable reasons
for the owner. Do not edit sources or steering, merge, commit, spawn, decide
resources, or communicate on the owner's behalf.

This is author-side design advice, not independent verification. Fable failure
exhaustion may stop the iteration tail and force-save partial work. There is no
promised same-iteration Astra fallback; the parent handles a fully stopped
repair or prune while preserving partial advice and sources.
