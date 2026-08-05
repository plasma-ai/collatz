---
name: nodes/scout/scout__06_commit
desc: |
  The closing step of the scout loop — kill leftover compute, prove the
  graded ledger whole, commit it, post the one-line outbox liveness
  update, and radio the parent the graded top leads with whole-tranche
  budget arithmetic.
tags: []
sources: []
created: 2026-07-24T21:07:58Z
updated: 2026-07-24T21:07:58Z
---

# nodes/scout/scout__06_commit

Seventh and final step of the scout loop, deployed as `06-COMMIT.md`; it follows
05-REVIEW's lead-grading and closes the iteration before the loop's `--sleep`
re-fires 00-PREPARE. Runs attached on the claude agent pinned to claude-fable-5
— the closing gate, its pin fixed per [[nodes/steps|steps]]. The closing radio
note is where the tranche law surfaces to the parent, and the step posts the
one-line outbox liveness signal every iteration. The fenced block below is the
deployable step file, byte-exact; everything outside it is documentation.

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

The scout produces leads, not verified claims -- Tier-0 language governs
everything this step writes or sends.

**Kill background compute first.** Nothing this iteration started may outlive it
-- check for and kill any workers or probes the SURVEY fan-out or the EXPERIMENT
step left running before doing anything else. Verify against the process table,
not the intent: a "graceful stop" that leaves orphans burns the box unmanaged
through the coming sleep.

**Prove the ledger whole before anything ships.** Read the graded ledger as it
sits on disk and the diff (`git status`, `git diff`) -- never recall what REVIEW
did -- and check, lead by lead:

- Every lead this survey surfaced carries a grade (worth a node / worth a
  note / dead), and every surviving lead carries its lens tag with its scoped
  meaning only. A version-only death is no fourth grade: its `refine:` field
  rides a surviving grade's row, and the grades-travel bullet below reads that
  field, never a fourth verdict. An ungraded lead means REVIEW was cut short --
  grade it now, under REVIEW's grading rules; never commit a half-graded
  ledger, and never let an ungraded lead ride as an implicit survivor. One
  carve-out: an ungraded not-surveyed row naming its angle and manifest
  status is ledger debt the next PREPARE reads -- never an ungraded lead to
  grade here.
- Every grade cites evidence that exists on disk at the cited in-repo path. A
  lead whose evidence is missing is a survey defect to record as such, never a
  lead to keep.
- The pinned models show on the records: the EXPERIMENT step's recorded row must
  show gpt-5.6-sol, and every SURVEY fan-out agent must show claude-opus-5 on
  the workflow's recorded per-agent runs -- the SURVEY step row shows only the
  driving session, so read the agent run records, never the plan or the
  `agent()` call text. A row that ran on the wrong model contributes nothing --
  regrade under REVIEW's grading rules from what the right-model rows support.
- Language sweep on the diff: lead language throughout the ledger and any wiki
  writes -- Tier-0 shells are leads, not foundations; no tier stated anywhere
  without citing its claim-ledger row; no lead reads stronger in prose than in
  its ledger row.

Then finish and commit:

1. You are a persistent scout: retirement is your parent's MANAGE decision --
   arriving as an explicit parent retirement directive or a satisfied Completion
   Requirement, never your own reading of lead exhaustion. Never `node finish`
   because the budget runs low: your cap is a tranche of whole priced
   iterations, and its exhaustion is the parent's MANAGE event, not your
   completion.

   If the Completion Requirements section is non-empty and every requirement is
   met, verify all children are finished or killed (`fractal node list`) -- do
   not self-complete with active children. Then signal completion:
   `fractal node finish --reason="<reason>"`. An explicit parent retirement
   directive authorizes this same finish path even when the requirements section
   is empty or unmet: run the same children check, then finish with a reason
   citing the directive. Absent such a directive, an empty requirements section
   never self-completes.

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

2. Commit: `fractal commit "<short lowercase summary>"` -- this checks scope,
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

   If the commit cannot land after these retries, the graded ledger exists only
   on this worktree's disk and the parent will merge nothing -- radio the
   failure to the parent at `--priority=9` now, with the exact error, rather
   than ending the iteration silently uncommitted. The leads note below still
   goes out, graded from the on-disk ledger and marked UNCOMMITTED, so the
   parent knows the grades stand but the cited paths are not yet mergeable.

**Post the one-line outbox update -- every iteration, the liveness signal.**
Status and cost as one line: mission state, what landed, spend against cap from
the recorded spend never an estimate; when finishing, say so; after a failed
commit, mark the line UNCOMMITTED. Post it with
`fractal radio post "<line>" --subject="<subject>" --priority=<0-10>` -- it
lands on your own outbox channel by default. Silence across iteration
boundaries reads as dead -- this broadcast is why yours never does.

**Radio the parent the top leads.** The parent walks or skips paths on this note
-- it is the survey's product, and it goes out every iteration, whether or not
anything survived. Read the committed ledger from disk (never from session
memory) and send one note:
`fractal radio send "<note>" --parent --subject="<subject>" --priority=<0-10>`
-- fire-and-forget; do not wait for a reply. The note carries:

- Worth-a-node leads first, one line each: the idea, its grade, its lens tag,
  and the in-repo path to its ledger entry and evidence so the parent can read
  the full grading after merge.
- Worth-a-note leads rolled into one aggregate line; dead grades as a count,
  never itemized.
- Grades travel exactly as graded: a "rough version failed -- refine" verdict
  says exactly that, kept distinct from "idea dead" -- never upgraded into a win
  in the retelling, never collapsed into a kill. The note must agree with the
  ledger it was read from -- same leads, same grades, same tags.
- When nothing survived, say so plainly, naming the dominant failure mode: a
  null survey steers as much as a hit, and silence is indistinguishable from a
  dead scout. The equality is the report's, never the hunt's: the next survey
  still swings for the breakthrough.
- Tranche arithmetic, from the recorded spend, never an estimate: if the
  remaining budget covers less than one more fully priced iteration (fan-out
  + weave + EXPERIMENT + REVIEW + COMMIT at the line-item price PLAN
  computed, codex soft-cap overshoot included), say so in this note at
  `--priority=9` and record the tranche-exhausted state in memory where the next
  PLAN's budget-feasibility recheck will read it -- that recheck, not this step,
  holds the fan-out and idles at minimal cost until the parent re-arms a fresh
  tranche or retires the scout. A scout found dead at its cap is a MANAGE miss
  on the parent, and this line exists to make that miss impossible while at
  least one whole iteration still remains.
````
