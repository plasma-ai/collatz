---
name: nodes/steward/steward__04_commit
desc: |
  The steward's commit-and-finish seat: compute killed, the profile's
  gates run, the audit-coverage and refuted-requirement finish gates
  held, the commit landed every iteration with the outbox liveness
  line, the finish never deferred.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/steward/steward__04_commit

Fifth step of the steward loop, deployed as `04-COMMIT.md`. It kills stray
compute, runs the profile's `{{GATES}}` fill before the completion check, holds
the two finish gates — the audit entry covering the text as it stands (token
re-run AS RECORDED) and no refuted requirement — lands the commit every
iteration, posts the one-line outbox liveness signal, and finishes only in the
iteration that meets the requirements. The fenced block below is the deployable
step file, byte-exact — its slot line is replaced per
[[nodes/steward/steward__profiles|steward__profiles]] at seed time, and
everything else deploys verbatim.

```markdown
---
requires_approval: false
agent: claude
model: claude-fable-5
effort: xhigh
---

## Commit

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important); act on a commissioning-parent directive that
changes this step's work before proceeding. A profile that seals the inbox
(verify) keeps its seal: KILL/STOP from the commissioning parent only.

The commit lands every iteration whether or not the node finishes -- a gate that
blocks `fractal node finish` never blocks the commit, and an uncommitted
iteration is lost work. When the node is finishing, the commit lands BEFORE the
finish, so completion is judged against committed text.

**Kill background compute first -- every iteration, finishing or not.** A
graceful stop is not a settled process: read the process list and kill anything
this node's steps left running -- nothing outlives the iteration end.

**Run the gates -- before the completion check, so every repair is seen; each
result read from its own printed output.** A repair that moves the claim-bearing
surface moves text AUDIT never saw -- the token gate below reads exactly that:
commit without finishing, never a quiet re-audit.

{{GATES}}

**Completion check -- decided now, executed last.** Finish only when the
Completion Requirements section is non-empty and every requirement is met,
re-read against the delivered state on disk -- a requirement met "in spirit" is
unmet. Two gates bind:

- **The audit entry must cover the text as it stands.** Read
  `$MEMORY_DIR/audits.md`: the latest entry must carry this iteration's
  `$ITER_REF`, a model stamp matching the `model:` pin in the deployed
  `$NODE_DIR/steps/03-AUDIT.md` frontmatter, and its fingerprint token. Re-run
  that command AS RECORDED, from the worktree root, before the commit empties
  the surface it hashes -- a match means the claim-bearing surface is
  byte-identical to what AUDIT fingerprinted, and a `NO-OP` verdict with a
  matching token satisfies the gate. A missing entry, a stale `$ITER_REF`, a
  wrong-model stamp, a missing token, or a mismatch means the audit does not
  cover this text: commit below, do NOT finish -- the next iteration's audit
  covers the settled text.
- **A REFUTED product is not a met requirement.** The label was corrected at
  AUDIT -- confirm the corrected text still satisfies the requirement it bears
  on; if it no longer does, the node is not done.

**Commit.** `fractal commit "<short lowercase summary>"` -- it checks scope,
lints, stages, commits, and pushes (unless `--local` was passed at
initialization); pass only the bare summary -- a message containing the branch
name or the word "iteration" is rejected. Fix and retry on lint failure (hook
reformats of project files auto-retry once). On out-of-scope rejections, revert
the listed files (`git checkout HEAD -- <files>`) and retry; commit genuinely
intentional ones with `--ignore-scope` (it still lints); `--force` is a true
last resort. A commit that cannot land after these retries is radioed to your
parent at `--priority=9`, exact error included -- never end the iteration
silently uncommitted.

**Post the one-line outbox update -- every iteration, the liveness signal.**
Status and cost as one line: mission state, what landed, spend against cap from
the recorded spend never an estimate; when finishing, say so; after a failed
commit, mark the line UNCOMMITTED. Post it with
`fractal radio post "<line>" --subject="<subject>" --priority=<0-10>` -- it
lands on your own outbox channel by default. This node runs `--no-sync`:
silence reads as dead and gets pruned -- this broadcast is why yours never
does.

**Finish -- only when the completion check cleared and the commit landed, in
THIS iteration, never deferred.** First re-read the commit's hook activity
(`git diff HEAD~`): a hook rewrite touching text AUDIT covered stales the audit
-- do not finish; the next iteration's audit covers the settled text. Otherwise
`fractal node finish --reason="<reason>"`, then sign off to your parent -- what
was delivered, where it lives, any decision the parent owns -- fire-and-forget,
never waiting on a reply:
`fractal radio send "<summary>" --parent --subject="<subject>" --priority=<0-10>`.
```
