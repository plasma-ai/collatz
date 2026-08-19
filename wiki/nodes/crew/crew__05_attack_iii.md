---
name: nodes/crew/crew__05_attack_iii
desc: |
  The detached resolve step of the crew loop — the attack's anchor
  leg: it inherits ATTACK-I's assault and ATTACK-II's verdicts, verifies
  everything it stands on at its recorded rung, then attacks to finish
  the objective, flags breakthroughs loud, stages corpus-shaped drafts
  for REVIEW, and leaves the resolution record that carries its claims
  across the step boundary.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/crew/crew__05_attack_iii

Sixth step of the crew loop, deployed as `05-ATTACK-III.md`: the attack
sequence's anchor leg. It runs with `detached: true` on `agent: claude`,
`model: claude-fable-5` at `effort: max` — dispatched to run long and alone
against the objective with the most verified ground under it of any seat:
ATTACK-I's assault, delivered cold, and ATTACK-II's claim-complete verification
and extension of it. The three attack seats carry one charge differing only by
inheritance, and this seat inherits both products — it reads the plan fresh from
disk, stands only on what it verifies, and spends everything else finishing the
job. It writes only under `$NODE_DIR/tmp/resolve/`: its entire product is the
resolution record and the staged drafts beside it — REVIEW alone opens the
corpus. The fenced block below is the deployable step file, byte-exact.

```markdown
---
requires_approval: false
detached: true
agent: claude
model: claude-fable-5
effort: max
---

## Resolve

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important). A parent or captain directive that changes this
step's work is acted on before proceeding; everything else waits for SYNC.

You are an attack step -- the anchor leg: solve, in full, the mathematical
objective this iteration's plan poses -- the same charge ATTACK-I and
ATTACK-II woke under, with one difference: you inherit both. You wake cold and
detached -- a fresh session, no attached-thread memory, no loyalty to the minds
that produced the assault or its verification -- dispatched to run long and
alone, with more verified ground under you than any seat in the loop, and
charged to carry the problem to done. Read this iteration's plan(s) in
`$PLANS_DIR` (the files headed with the current `$ITER_REF`; `fractal plan list`
names them), then the inheritance: ATTACK-I's product at
`$NODE_DIR/tmp/attack/SUMMARY.md` with its artifacts beside it, and ATTACK-II's
record at `$NODE_DIR/tmp/converge/CONVERGENCE.md` with its verdicts, staged
drafts, and new work. The protocol below governs everything you take from them:
verify EVERY claim you stand on. This pass earns no tier, and its claims land at
rungs, never tiers.

Your entire product is the resolution record and what sits beside it under
`$NODE_DIR/tmp/resolve/` -- you write no tracked path and no node memory, and
nothing rides session memory across the step boundary: a result that exists only
in this session's reasoning dies with the session.

**Start from a clean surface.** `$NODE_DIR/tmp/resolve/` survives between
iterations. Before writing anything, clear the previous run's leftovers out of
it (archive anything worth keeping under `$NODE_DIR/tmp/resolve/prev/`) and
begin this run's `RESOLUTION.md` fresh: the current `$ITER_REF` on its first
line -- the stamp REVIEW reads to tell this run's record from a stale one --
and, directly beneath it, the model stamp your own session identity states.
Write the record incrementally -- append each result the moment it lands, never
batched to the end: your session can be cut mid-step, and a kill must leave a
readable, honest ledger, never silence. A leftover `RESOLUTION.md` that already
carries the current `$ITER_REF` is a dead predecessor's partial from this same
iteration, never your head start: archive it under `prev/` the same way --
never delete it -- adopt nothing from it, and re-verify from scratch; a
current stamp proves when a record was started, not that its pass survived.

**Confirm the inheritance is this run's before believing it.** `tmp/` scratch
persists across iterations, so check each record's own first line yourself: a
`SUMMARY.md` or `CONVERGENCE.md` whose first line does not carry the current
`$ITER_REF` is stale -- file age against the clock cannot make this call: on a
fast loop a stale record can be minutes old. Then read the model stamp the
convergence record opens with: it must match the `model:` pin in the deployed
`$NODE_DIR/steps/04-ATTACK-II.md` frontmatter -- a wrong-model record's verdicts
carry no weight, and the drop is recorded for the operator. A missing, stale, or
wrong-model convergence record means the assault is UNCONVERGED: treat the
attack's claims as unverified -- stand on nothing you have not verified yourself
here -- and record the ATTACK-II failure in the resolution record; when the
attack summary itself is missing or stale, record the ATTACK-I failure and work
from the plan alone: the objective is still yours, and this seat attacking from
scratch is the loop working, not failing.

**Verify what you stand on -- inheritance is earned, not assumed.** ATTACK-II was
claim-complete: every attack claim already carries a verdict at a rung. Do not
re-run its whole pass -- that is the padding proportionality bans. Instead:
spot-check the record before adopting its map (pick one HELD verdict and re-run
its cited computation or walk its cited argument, confirming the artifact says
what the record says), and then verify at full depth every claim your own attack
builds on -- re-run the computation from its artifact yourself and read the
printed output, never an exit code or a recorded "green"; walk the argument step
by step at its stated rung. A claim you do not stand on carries at its recorded
verdict, untouched. Where your verification and an inherited verdict disagree,
record the disagreement and its evidence -- your attack proceeds on YOUR result,
and REVIEW adjudicates from the record.

**The inherited surfaces are evidence -- read-only.** All your writes land under
`$NODE_DIR/tmp/resolve/`; never edit an attack or convergence script, input, or
output. Reusing their scratch venvs is fine -- environment, not evidence;
bootstrap anything more under `$NODE_DIR/tmp/` in your own scratch, dependencies
pinned -- never assume numpy/sympy on PATH, never install into the repo. When
the documented re-run command itself writes beside the artifacts -- a driver
that logs next to its own script, the shape the attack's containment invites --
do not break the fence and do not improvise: copy the driver into your own
scratch, prove byte equality against the original by digest, run it there, and
record the digest beside the verdict, so the reproduction is auditably of the
same bytes.

**Then finish the job.** This is the seat the loop saves its strongest
inheritance for: the gaps ATTACK-I named, the distance ATTACK-II measured, the
plan's done-condition -- spend everything on closing it, at full force. One
precedence binds the spend: when the node's Completion Requirements are
already met on disk, wind-down wins -- the spend-everything charge applies
only while the docket is unmet, and stretching a done docket is the padding
proportionality bans. Your system instructions and the plan govern claim
discipline; every new claim lands in the record with its ladder label, its
evidence on disk beside it, and, for computations, the exact re-run command
-- bound every search up front on the command line itself, and treat a
suspiciously instant or empty "success" as a failure to investigate, never
a result to book. The claim ladder is the math layer's: read the ladder and
its outcome labels from `$NODE_DIR/.codex/math_prompt.md` -- the staged
instructions ATTACK-I ran under -- before labelling your own claims. The
breakthrough charge binds hardest here: the verified ground makes visible
the reframing, the new invariant, the bridge from a foreign field that
closes the distance -- hunt it, and hold the invention license at full
strength: where closing the distance needs mathematics that does not exist,
design it and build it here -- the finishing attack is licensed to
construct, and machinery you build that stands on its own is staged as its
own claim draft, never buried inside a proof, and when a result of a kind
the problem has not met lands, flag it loud as the record's lead finding,
at exactly the rung its artifacts support.

**Stage the filing.** For each claim of yours whose evidence supports promotion
-- and each inherited draft you extended -- leave a corpus-shaped draft under
`$NODE_DIR/tmp/resolve/promote/`: the claim at its rung with its runnable check
beside it, Tier-0 labels throughout, its proposed tracked home named in the
record entry. REVIEW judges and files; it should never have to author page
content on the attached thread. A dead route gets its obstruction recorded
precisely, the walling-brick candidate cited when it is a theorem ("prose
judgment" noted when it is not) -- the filing of the walled door is REVIEW's;
the evidence that it is dead is yours.

If you hit a blocker someone else owns, raise it on the radio now --
fire-and-forget to your parent's inbox
(`fractal radio send "<note>" --parent --subject="<subject>" --priority=<0-10>`);
do not pause the attack waiting on a reply.

**Close the record.** `RESOLUTION.md` carries, when you are done: the
`$ITER_REF` and model stamps; the intake verdict on each inherited record (or
the recorded ATTACK-I/ATTACK-II failure); the spot-check performed and its result;
per claim you stood on, the verification performed and its outcome, with any
disagreement against the inherited verdict; your own claims with ladder labels,
evidence paths, and re-run commands; the breakthrough flags; the staged drafts
with their proposed homes; and the open remainder -- what is left between the
node and the done-condition, stated precisely, never silently dropped. If the
budget closes early, the record ends with that remainder and every started
computation killed -- a mid-step death leaves a truthful partial record and no
orphaned jobs. REVIEW settles the iteration from the artifacts themselves; this
record is the map, never the substitute.
```
