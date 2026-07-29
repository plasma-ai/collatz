---
name: nodes/steward/steward__01_plan
desc: |
  The steward's planning seat: interrupted work adopted, PREPARE's
  notes and the audit ledger consulted first, foundations re-read live,
  and the iteration's target posed with a disk-checkable done-condition,
  priced in whole iterations.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/steward/steward__01_plan

Second step of the steward loop, deployed as `01-PLAN.md`. It adopts interrupted
work before starting fresh, reads PREPARE's stamped notes (a parked stop
preempts mission work), consults the audit ledger first — a REFUTED verdict from
the last iteration is this iteration's first order of business — re-reads any
foundations pointers live in the ledger, and poses the iteration's target with a
disk-checkable done-condition, priced in whole iterations against the remaining
budget. The fenced block below is the deployable step file, byte-exact — the one
steward fence without a slot
([[nodes/steward/steward__profiles|steward__profiles]] fills the other four):
the whole block deploys verbatim.

```markdown
---
requires_approval: false
agent: claude
model: claude-fable-5
effort: xhigh
---

## Plan

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important); act on a commissioning-parent directive that
changes this step's work before proceeding. A profile that seals the inbox
(verify) keeps its seal: KILL/STOP from the commissioning parent only.

Read the Instructions and Completion Requirements above for the mission and its
docket -- NODE.md owns the loop-wide law; this step picks what THIS iteration
delivers.

**Check for interrupted work.** If a prior iteration was cut there may be
uncommitted changes (`git status`, `git diff`), or the last commit may be a
backstop save -- check `git log -1` for a `(failed on <step>)` label, whose body
names the failure and the steps that never ran. Adopt the existing plan and
continue partial work rather than starting fresh -- and treat `$NODE_DIR/tmp/`
scratch as stale until the `$ITER_REF` stamps on its records say otherwise:
leftover artifacts impersonate completed work.

**Collect PREPARE's notes.** Read `$NODE_DIR/tmp/prepare_notes.md` and check its
first-line `$ITER_REF` stamp -- a missing or stale note means PREPARE died:
re-establish the boundary facts from disk before planning over unknown ground,
and record the record failure. Anything the notes park fail-loud preempts
mission work: a parked stop IS this iteration's target -- the repair, or the
honest idle that waits on the parent -- never something to plan around. An
honest idle is honest about MISSION work, never about work: a parked
iteration still delivers what the stop does not taint -- the stop's forensics
made precise and re-checkable, the record left readable, every untainted
surface gate-clean -- so the parent's answer lands on a running start; doing
nothing at all is never an option for any node.

**Orient.** Read each `$NODE_DIR/skills/*/SKILL.md` for capabilities, then
survey memory (`wiki map --path=$MEMORY_DIR`) -- the audit ledger
`$MEMORY_DIR/audits.md` first, if it exists yet: a REFUTED verdict from the last
iteration is this iteration's first order of business -- the label was corrected
at AUDIT; the repair of the product is yours to pose. When NODE.md carries a
foundations pointer block, re-read every cited row live in `math/lemmas.md`
before building on it -- the pointer is never a cache; tiers move, rows get
refuted or repaired. Cite, never re-prove: a row you need at a tier it does not
currently hold is a blocker to record, never a license to build as if the tier
were held.

**Pick the target.** State the exact slice of the mission this iteration
delivers, sized to land whole -- delivered, audited, and committed inside this
loop pass, never half-done work parked across the boundary. State its
done-condition concretely enough that AUDIT and COMMIT can call it met or unmet
from disk without interpretation -- if EXECUTE could report done and nothing on
disk could confirm it, that is aspiration, not a done-condition. And state the
fences: the surfaces this iteration must NOT touch -- everything outside the
mission's jurisdiction in NODE.md, plus whatever this plan rules out -- so
out-of-fence work reads as a defect, never initiative. A mission that has
outgrown the node is the parent's to re-scope: flag it for COMMIT's outbox line
and never self-expand -- this node spawns nothing.

**Price it -- whole iterations, against the remaining budget.** The loop is
fixed -- four attached seats on one cached thread plus the detached EXECUTE
line item -- so an iteration's price is a near-constant of this node; what
varies is EXECUTE's magnitude. Confirm the remaining budget (see Context) covers
this iteration whole plus a wind-down COMMIT in reserve -- a steward that dies
between EXECUTE and AUDIT ships an unaudited product. When less than one whole
iteration remains, the target IS the wind-down: reconcile every surface to its
honest state and let COMMIT report it. Trim scope to fit, never the audit or the
gates.

Create the plan with `fractal plan init --name=<short_descriptive_name>`
(snake_case) -- it seeds a `# $ITER_REF <title>` heading and prints the path --
and write the plan below the heading: target, done-condition, fences, price, and
where the relevant artifacts live. The detached EXECUTE reads this plan cold
from `$PLANS_DIR` -- the plan is its complete brief, every input named or
inlined -- and the attached AUDIT audits the product against it, so it must
stand without this session. Re-read it against the budget and any blockers in
memory, and trim to fit before moving on.
```
