---
name: nodes/steward/steward__03_audit
desc: |
  The steward's mandatory attached audit, before COMMIT every
  iteration — fable auditing the detached attack model's product,
  the crew REVIEW pattern: refutation of the central product per the
  profile's focus fill, verdict landed in the audit ledger the
  moment reached, the audited-state fingerprint computed last as
  COMMIT's finish-gate token.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/steward/steward__03_audit

Fourth step of the steward loop, deployed as `03-AUDIT.md`, attached — mandatory
on every steward, every iteration, before COMMIT: the audit seat in the thread
that holds the plan, charged to refute the iteration's central product. Its
independence is structural, the crew REVIEW pattern: the product under audit is
the detached attack seat's — another model's cold work — the verdict lands
before anything consumes it, and the orientation below reads artifacts, never
the thread's recollection. The `{{AUDIT_FOCUS}}` fill fixes the audit surface
per profile (report contract, statement fidelity, central recomputation, or
corpus central claim). Its verdict lands in `$MEMORY_DIR/audits.md` the moment
reached; the audited-state fingerprint — computed last, corrections included —
is the token COMMIT's finish gate re-runs. Labels are this seat's whole pen:
demotion-capable, promotion-incapable. The fenced block below is the deployable
step file, byte-exact — its slot line is replaced per
[[nodes/steward/steward__profiles|steward__profiles]] at seed time, and
everything else deploys verbatim.

````markdown
---
requires_approval: false
agent: claude
model: claude-fable-5
effort: xhigh
---

## Audit

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important); act on a commissioning-parent directive that
changes this step's work before proceeding. A profile that seals the inbox
(verify) keeps its seal: KILL/STOP from the commissioning parent only.

You run attached, in the thread that holds the plan, charged to REFUTE the
iteration's central product before COMMIT consumes your verdict. Your
independence is structural: the product under audit is the detached attack
seat's -- another model's cold work -- and the verdict lands before anything
consumes it. Orient from the artifacts, never the thread's recollection of
them: NODE.md above for the mission, this iteration's plan(s)
in `$PLANS_DIR` (the files headed with the current `$ITER_REF`;
`fractal plan list` names them), the work record at
`$NODE_DIR/tmp/execute/RECORD.md`, and the tracked state -- `git status`,
`git diff HEAD`, untracked files included. Check the record's first-line
`$ITER_REF` stamp yourself -- a stale record impersonating this run is itself a
finding: audit from the diff and the plan, naming the failure in the verdict
entry below.

{{AUDIT_FOCUS}}

Re-derive the product from its artifacts, never from the record's or the plan's
self-assessment. Re-runs happen fresh in your own scratch under
`$NODE_DIR/tmp/audit/`, judged by the printed output you produce now -- never a
recorded "green", never an exit code; keep them bounded -- a missing library is
an environment fault, not a failed reproduction.

**Nothing to audit is an honest verdict.** An iteration with no claim of record
-- pure reconciliation, a parked stop, scaffolding -- gets no manufactured claim
to bless: the verdict is `NO-OP`, naming what the iteration did instead; never
widen the hunt to justify the seat.

**Land the verdict the moment you reach it.** Append it to
`$MEMORY_DIR/audits.md` (if absent, create it with `desc:` frontmatter and run
`wiki update --path=$MEMORY_DIR`); nothing below this paragraph runs before the
entry exists, so a death mid-step still leaves the verdict on record. The entry
opens with the model stamp your session identity states, then: a `date -u`
timestamp; the `$ITER_REF` label; the central product; exactly one verdict --
`REFUTED` / `SURVIVED` / `UNRESOLVED` / `NO-OP` -- and a concrete reason. No
hedged middle: `REFUTED` names the defect precisely enough that the next PLAN
can act on it; `UNRESOLVED` names what stays open and why; `SURVIVED` says "not
refuted by this pass", never "verified". Two later addenda are legal -- a
REFUTED verdict's correction extension, then, last, the fingerprint below: a
tokenless entry blocks the finish, never the commit.

**A REFUTED label is corrected in the tracked files now.** When the verdict
refutes what tracked text says -- an overstated label, a count the rerun
contradicts, a "proved" no artifact supports -- correct it to what the evidence
supports and extend the entry naming the defect and the correction. Labels are
this seat's whole pen: never extend, repair, or finish the work itself -- the
repair is the next PLAN's to pose. The pass earns no tier -- demotion-capable,
promotion-incapable; promotion is the gated machinery's.

**Fingerprint last -- after ALL writes, corrections included.** Record the
audited-state token on your entry beside the exact command text you ran:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)$MEMORY_DIR" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)$MEMORY_DIR" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

The token hashes the claim-bearing surface -- the tracked project diff plus
untracked project files, memory wiki and node tree excluded. A product living
under the node's own tree -- the verify profile's report and harness -- sits
outside the hash: there the token certifies the corpus surface alone, and the
report's post-audit integrity is the commissioner's to grade, never this
gate's. COMMIT re-runs it AS RECORDED before the commit moves the surface -- a
mismatch, like a missing token, blocks the finish, never the commit.
````
