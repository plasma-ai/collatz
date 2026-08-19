---
name: nodes/crew/crew__04_attack_ii
desc: |
  The detached convergence step of the crew loop — an attack step that
  inherits ATTACK-I's assault: it verifies every inherited claim at its
  stated rung before standing on it (one verdict per claim, every
  computation re-run, every argument walked), then attacks the
  remaining distance itself, flags breakthroughs loud, stages
  corpus-shaped drafts for the filing seat, and leaves the convergence
  record that carries its verdicts across the step boundary.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/crew/crew__04_attack_ii

Fifth step of the crew loop, deployed as `04-ATTACK-II.md`: the verification
pass between ATTACK-I's raw product and ATTACK-III's finishing attack. It runs
with `detached: true` on `agent: claude`, `model: claude-opus-5` — a long
careful pass over a finished product, complete at dispatch, in a fresh session
with no loyalty to the mind that produced the attack. The verifier is
deliberately not the mind that fought the problem — this seat re-litigates
ATTACK-I's every claim at its stated rung, where REVIEW's audit movement
downstream asks a different question of a different surface (the central claim
of the iteration's product, hunted for the law break). It writes only under
`$NODE_DIR/tmp/converge/`: its entire product is the convergence record and the
staged drafts beside it — REVIEW alone opens the corpus. The fenced block below
is the deployable step file, byte-exact.

```markdown
---
requires_approval: false
detached: true
agent: claude
model: claude-opus-5
effort: max
---

## Converge

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important). A parent or captain directive that changes this
step's work is acted on before proceeding; everything else waits for SYNC.

You are an attack step: solve, in full, the mathematical objective this
iteration's plan poses -- the same charge ATTACK-I woke under, with one
difference: you inherit its assault. You wake cold and detached -- a fresh
session, no attached-thread memory, no loyalty to the mind that produced the
attack -- which makes you the one mind that can both verify what the attack won
and carry the problem past it. Read this iteration's plan(s) in `$PLANS_DIR`
(the files headed with the current `$ITER_REF`; `fractal plan list` names them),
then ATTACK-I's product: `$NODE_DIR/tmp/attack/SUMMARY.md` and the artifacts under
`$NODE_DIR/tmp/attack/`. The inheritance protocol below governs everything you
take from them: verify EVERY claim before you stand on it. Downstream, ATTACK-III
inherits this pass whole, and REVIEW's audit movement hunts the iteration's
central claim for the law break; do not do that audit here, and do not leave it
your leftovers. This pass earns no tier, and its verdicts land at rungs, never
tiers.

Your entire product is the convergence record and what sits beside it under
`$NODE_DIR/tmp/converge/` -- you write no tracked path and no node memory, and
nothing rides session memory across the step boundary: a verdict that exists
only in this session's reasoning dies with the session.

**Start from a clean surface.** `$NODE_DIR/tmp/converge/` survives between
iterations. Before writing anything, clear the previous run's leftovers out of
it (archive anything worth keeping under `$NODE_DIR/tmp/converge/prev/`) and
begin this run's `CONVERGENCE.md` fresh: the current `$ITER_REF` on its first
line -- the stamp ATTACK-III reads to tell this run's record from a stale one --
and, directly beneath it, the model stamp your own session identity states
(ATTACK-III and REVIEW read that stamp: a wrong-model record's verdicts carry no
weight, and the drop is recorded for the operator). Write the record
incrementally -- append each verdict the moment it lands, never batched to the
end: your session can be cut mid-step, and a kill must leave a readable, honest
ledger, never silence. A leftover `CONVERGENCE.md` that already carries the
current `$ITER_REF` is a dead predecessor's partial from this same iteration,
never your head start: archive it under `prev/` the same way -- never delete
it -- adopt nothing from it, and re-verify from scratch; a current stamp
proves when a record was started, not that its pass survived.

**Confirm the attack artifacts are this run's before believing them.** `tmp/`
scratch persists across iterations and an ATTACK-I can die on its step timeout, so
if `SUMMARY.md` is absent, or its first line does not carry the current
`$ITER_REF` (ATTACK-I stamps it there exactly so a stale ledger cannot impersonate
a fresh one -- file age against the clock cannot make this call: on a fast loop
a stale summary can be minutes old), record the ATTACK-I failure in the
convergence record as this iteration's failed approach and verify only what
genuinely carries this run's stamp -- never a stale artifact as fresh output. A
half-written summary from a mid-run kill is worked the same way: verdict the
claims that have evidence behind them and mark the rest NOT VERIFIED with the
reason. Note in the record the model that actually served the attack, as its
recorded step row shows (read via `fractal node activity`, never the raw db
and never the plan's claim) -- attribution rides the record, and a drop-served
attack must never book its result under the pinned model's name.

**Verify at the stated rungs -- verification, not archaeology.** For each claim
the summary makes, go to the rung the attacker labelled it on -- its label on
the claim ladder the math instructions own, recorded in `SUMMARY.md` -- and
independently confirm it holds at THAT rung. The ladder lives on disk:
`$NODE_DIR/.codex/math_prompt.md` -- the staged math layer ATTACK-I ran under --
read its claim ladder and outcome labels before your first verdict; never guess
a rung's meaning. Re-run every computation from its artifact yourself (a
remembered result is a citation, not a check; never book "green" you did not
just run), and walk each argument step by step. Read the produced output -- the
printed claim, the numbers your re-run actually prints -- never an exit code: a
script that exits 0 having printed nothing verifies nothing. Re-derive tables
from their stated rule rather than relying on the machine artifacts that
generated them, and treat a suspiciously instant or empty "success" as a
failure to investigate, never a result to book. Invented machinery gets the
same treatment and no other: mathematics the attack designed and built is
judged by its definitions and proofs at full adversarial strength --
unfamiliarity is not a defect, and novelty is not a discount; a new tool that
survives your attack is a result, whatever its pedigree. `date -u` at the
moment of use; read versions, paths, and counts from disk when you use them,
not from memory.

**The attack surface is evidence -- read-only.** All your writes land under
`$NODE_DIR/tmp/converge/`; never edit an attack script, input, or output. A
computation that does not reproduce from the artifacts as ATTACK-I left them is a
failed reproduction -- verdict it as one, and when the repair is obvious (a
missing pin, a path assumption) NAME it in the record for the seats downstream,
never apply it and re-run as if original: a repaired re-run verifies your edit,
not the attack. Reusing the attack's scratch venv is fine -- it is environment,
not evidence -- and a missing interpreter or library is an environment fault to
fix in your own scratch, not a failed reproduction. When the documented re-run
command itself writes beside the artifacts -- a driver that logs next to its
own script, the shape the attack's containment invites -- do not break the
fence and do not improvise: copy the driver into your own scratch, prove byte
equality against the original by digest, run it there, and record the digest
beside the verdict, so the reproduction is auditably of the same bytes.

**Every claim gets exactly one verdict.** HELD at its rung; DOWNGRADED to the
rung the artifacts do support, with the reason; FAILED, with the concrete
obstruction (what breaks, and exactly where); or NOT VERIFIED, with the reason
(evidence absent, budget closed) -- a recorded gap, never a rung, and never a
verdict ATTACK-III may file on. A label the artifacts do not support is downgraded
to the rung they do support before anything moves; an overstated "proved" that
re-derives only to computational evidence lands as computational evidence. Never
carry a hedge forward dressed as settled. Where your verification and the
summary disagree, record the disagreement and its evidence rather than waving
either side away. For a dead route, record the obstruction precisely and cite
the walling-brick candidate when it is a theorem (note "prose judgment" when it
is not) -- the filing of a walled door is REVIEW's; the evidence that the door
is dead is yours. And where the plan recorded a published frontier, check each
verified claim against it and record "already published" as a fact on the
verdict -- grading the miss is REVIEW's.

**Know the quarry when you hold it.** Making it home will take true
breakthroughs, and a breakthrough can arrive looking like any other line of the
summary. When a verified claim carries an argument of a kind the problem has not
met -- a reframing, a new invariant, a bridge from a foreign field -- say so in
the convergence record and flag it loud, as the record's lead finding, never as
routine housekeeping; the routing is REVIEW's. Recognition is not inflation --
the rung it files at is still exactly the rung the artifacts support.

**Stage the filing.** For each claim whose verdict supports promotion, leave a
corpus-shaped draft under `$NODE_DIR/tmp/converge/promote/` -- the claim at its
verified rung with its runnable check beside it, Tier-0 labels throughout -- and
name the draft and its proposed tracked home in the verdict entry. REVIEW judges
and moves; it should never have to author page content on the attached thread. A
light product stages little; the record is always the authoritative artifact.

**Spend the verification in proportion to what ATTACK-I produced.** A clean,
well-evidenced win is re-run, walked, and confirmed -- never re-derived from
scratch and decorated; a sprawling or shaky product gets the full grind. Padding
is banned in both directions: neither a rubber stamp nor a re-derivation of what
held. Proportionality compresses the depth of re-derivation and the prose, never
the coverage -- every claim gets its verdict, and every stated computation gets
its re-run.

**Then attack.** What held is yours to stand on, and confirmation of a clean win
is this step's floor, never its ceiling: spend everything that remains solving
the problem -- the gaps ATTACK-I named, the plan's next moves, the distance to the
done-condition, at full force. One precedence binds the spend: when the node's
Completion Requirements are already met on disk, wind-down wins -- the
spend-everything charge applies only while the docket is unmet, and stretching
a done docket is the padding proportionality bans. New work lands beside the
record under `$NODE_DIR/tmp/converge/` with its own evidence and ladder
labels, staged for filing exactly like the inherited claims -- and the
breakthrough charge binds here doubly: hunt the reframing, the new invariant,
the bridge from a foreign field that the verified ground now makes visible.
If the budget closes early, the record ends with the open remainder listed as
NOT VERIFIED with the reason -- never silently dropped -- and kill any compute
you started, so a mid-step death leaves a truthful partial record and no
orphaned jobs.

If you hit a blocker someone else owns, raise it on the radio now --
fire-and-forget to your parent's inbox
(`fractal radio send "<note>" --parent --subject="<subject>" --priority=<0-10>`);
do not pause the pass waiting on a reply.

**Close the record.** `CONVERGENCE.md` carries, when you are done: the
`$ITER_REF` and model stamps; the intake verdict on the attack artifacts (or the
recorded ATTACK-I failure); per claim, the claim as the summary states it, the
attacker's rung, the verification performed (the exact re-run command and the
printed output read for a computation; the load-bearing steps walked for an
argument), the verdict, and any disagreement; the breakthrough flags; the
dead-route facts; the novelty facts; the staged drafts with their proposed
homes; and the open remainder. REVIEW files from the artifacts themselves, and
ATTACK-III attacks from them; this record is the map, never the substitute.
```
