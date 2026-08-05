---
name: nodes/crew/crew__08_commit
desc: |
  The final commit-and-finish step of the crew loop — it kills
  background compute, runs the completion check behind the campaign's
  three finish gates — stale-review, pinned-model, refuted-requirement —
  commits the iteration through fractal commit, and signals node finish
  only over the committed final text.
tags: []
sources: []
created: 2026-07-24T22:46:06Z
updated: 2026-07-24T22:46:06Z
---

# nodes/crew/crew__08_commit

Ninth and final step of the crew loop, deployed as `08-COMMIT.md`; it runs
attached after MANAGE (or directly after REVIEW on a leaf, whose seed carries no
MANAGE) and closes the iteration, pinned `agent: claude`,
`model: claude-fable-5` — the commit gate is a judgment seat on the cached
thread. It kills the node's background compute, runs the completion check behind
the campaign's three finish gates — the REVIEW covered the final text, on its
pinned model, and no requirement rests on a refuted claim — commits the
iteration with `fractal commit`, posts the one-line outbox liveness signal, and,
only when the gates clear and the commit has landed, signals
`fractal node finish`. The commit lands every iteration; finishing is the
conditional act layered on top. The fenced block below is the deployable step
file, byte-exact.

````markdown
---
requires_approval: false
agent: claude
model: claude-fable-5
effort: xhigh
---

## Commit

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important). A parent or captain directive that changes this
step's work is acted on before proceeding; everything else waits for SYNC.

The commit below lands every iteration whether or not the node finishes -- a
completion gate that blocks `fractal node finish` never blocks the commit, and
an uncommitted iteration is lost work. When the node is finishing, the commit
lands BEFORE `fractal node finish`, so the audit's finality gate is judged
against the committed text and a commit-time hook rewrite of audited text cannot
slip out after completion is signalled.

1. **Kill background compute -- every iteration, whether the node finishes or
   not.** A graceful stop is not a settled process: read the process list and
   kill any of this node's compute children still running, so none outlives the
   iteration end. On a finishing iteration the pre-finish drain also kills this
   node's compute children -- treat that as a backstop; this unconditional kill
   is what protects an ordinary, non-finishing iteration end, where nothing else
   would.

2. **Completion check.** Finish only when the Completion Requirements section is
   non-empty and every requirement is met -- re-read against the delivered state
   on disk, never assumed -- AND every child is finished or killed
   (`fractal node list`). This item DECIDES whether to finish; the finish itself
   is the last item, after the commit lands. Three campaign gates then bind,
   each read from the artifact at decision time, never waved through on the
   assumption an earlier step handled it:

   - **The REVIEW must have covered the FINAL text.** Read the node's audit
     ledger (`$MEMORY_DIR/audits.md`); its latest entry must be this
     iteration's, with its verdict covering the tracked text as it now stands.
     The check is mechanical: the ledger entry records the audited-state
     fingerprint command and its token -- re-run that command AS RECORDED,
     byte-for-byte, from the worktree root, NOW (the commit below moves the
     surface the command hashes, so the re-run means something only before it),
     and compare tokens. A match means the claim-bearing surface is
     byte-identical to what REVIEW fingerprinted -- and a `NO-OP` verdict whose
     token matches satisfies this gate: a pure wind-down or management iteration
     carries no central claim, and the matching token is its proof that nothing
     claim-bearing moved. A label REVIEW itself corrected -- a refuted claim
     relabelled in the tracked files at 06-REVIEW -- is part of the reviewed
     state (the token was computed after the correction) and does NOT stale the
     review. But a mismatch means text moved AFTER 06-REVIEW ran -- a 07-MANAGE
     merge into the claim-bearing files -- which makes the review STALE and the
     node NOT done: commit this iteration's work (the commit below) but do not
     finish; the next iteration's REVIEW covers the settled text. A commit-time
     hook rewrite of reviewed pages is the same hazard, caught after the commit
     by the finish item below. Never `fractal node finish` over a stale review.
     One exemption, per 06-REVIEW's fingerprint law: when the review battery or
     its session was killed EXTERNALLY mid-pass (a teardown, a timeout -- never
     a content defect), the settled text does not buy a whole extra iteration
     -- re-run the battery and the fingerprint against the settled text NOW, in
     place, and accept the gate on a ledger entry recording BOTH fingerprints
     (the killed pass's token where one landed, and the fresh matching one)
     with the kill named. The exemption covers external kills only; text that
     moved is stale, whatever killed the battery.

   - **The REVIEW must have run on its pinned model.** Check the model fractal
     recorded for THIS iteration's 06-REVIEW step -- the model that actually
     served it, stamped on its step row and read via `fractal node activity`
     (the recorded-rows surface, never the raw db), not the model the plan
     named or `fractal node config get model` reports. Read the `model:` pin from the
     deployed `$NODE_DIR/steps/06-REVIEW.md` frontmatter: if a weather drop
     served anything other than that pinned model, the REVIEW is VOID (a model
     drop never excuses the gate). Recovery mirrors a stale review: commit this
     iteration's work (the commit below), do not finish, and let the next
     iteration's 06-REVIEW -- on its pinned model -- supply the fresh recorded
     review on the final text.

   - **A REFUTED claim is not a met requirement.** If the audit movement REFUTED
     the claim a requirement rests on, its label was corrected in the tracked
     files at 06-REVIEW -- confirm the corrected label still satisfies the
     requirement. If it no longer does, the node is not done.

3. Commit: `fractal commit "<short lowercase summary>"` -- this checks scope,
   lints, stages, commits, and pushes (unless `--local` was passed to
   initialization). Fix and retry on lint failure. Hook reformats of project
   files are auto-retried once -- review what they changed (`git diff HEAD~`).
   Hook rewrites of wiki pages (`wiki/` and your memory wiki) are auto-retried
   too when they preserve wiki structure (a breaking rewrite fails with the fix
   in the error); any hook rewrite of other `.fractal/` pages is refused -- and
   never run project format hooks over those paths yourself: damage applied
   before staging bypasses the commit-time guard.

   The summary is wrapped as `<branch>: iteration <run>.<iter> (<summary>)` --
   pass only the bare summary. A message containing the branch name or the word
   "iteration" is rejected; re-commit with a plain summary.

   If it rejects **out-of-scope changes** (e.g. ancestor `_index.md` files
   touched by `wiki update`), revert them and retry:

   ```bash
   git checkout HEAD -- <out-of-scope files listed in the error>
   fractal commit "<summary>"
   ```

   When the out-of-scope changes are genuinely intentional, commit them with
   `--ignore-scope` (it still lints):

   ```bash
   fractal commit "<summary>" --ignore-scope
   ```

   Reserve `--force` for a true last resort -- it bypasses the scope check *and*
   lint.

4. **Post the one-line outbox update -- every iteration, the liveness
   signal.** Status and cost as one line: mission state, what landed, spend
   against cap from the recorded spend never an estimate; when finishing, say
   so; after a failed commit, mark the line UNCOMMITTED. Post it with
   `fractal radio post "<line>" --subject="<subject>" --priority=<0-10>` -- it
   lands on your own outbox channel by default. This node runs `--no-sync`:
   silence reads as dead and gets pruned -- this broadcast is why yours never
   does.

5. **Finish -- only when the completion check cleared, and only after the commit
   has landed.** First re-read the commit's own hook activity
   (`git diff HEAD~`): if a hook rewrite touched a page REVIEW read, the review
   is now STALE -- do not finish this iteration; the next iteration's REVIEW
   covers the settled text. Otherwise:
   `fractal node finish --reason="<reason>"`.

   After finishing, post a brief sign-off to your parent -- what you
   accomplished, the final state, and any decision the parent owns --
   whatever your position in the tree:
   `fractal radio send "<summary>" --parent --subject="<subject>" --priority=<0-10>`.
   Fire-and-forget; do not wait for a reply. And an ORDERED signal -- a
   DRAINED radio, a closeout notice, anything an operator or commissioning
   directive requires at finish -- is an unconditional obligation: it fires
   whatever the parent is, tree position never conditions it, and the
   operator's artifact verification is the operator's fallback, never the
   sender's excuse.
````
