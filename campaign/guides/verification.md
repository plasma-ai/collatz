---
name: verification
desc: |
  Run a warranted independent audit with a frozen subject, isolated surveyor,
  narrow live dependency reads, durable evidence, and an eligible grader.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# verification

An independent audit tests a pivotal uncertain premise when its verdict can
prevent substantial wasted work on a credible mathematical route. The
commissioner makes that research decision under [[research]]; sharing a
provisional premise, closing a candidate gap, or finishing a run does not
automatically commission a review. The full
[neutral verification standard](../../wiki/verification.md) owns reviewer
eligibility, report requirements, attacks, dependency standing, grading, and
tiers. This page supplies the Fractal isolation and handoff procedure.

An author's challenge step or a collaborating skeptic can improve an argument
but cannot independently verify it. Use a separate [[stations|surveyor]] or an
equally isolated workflow for a commissioned audit. A focused decision review
can answer a narrower question without awarding a tier or requiring another
grading assignment. A whole-statement tier audit needs an eligible reviewer and
an eligible grader distinct from both author and reviewer. A parent can grade
only if its own involvement meets the neutral standard; otherwise use a narrow
separate grading assignment. No permanent grading role is needed.

## Freeze and commission

Run author checks and freeze the actual claim-bearing subject before the audit.
The commission names the exact statement and map convention, full source
revision or preserved snapshot, claim and proof paths, required code and inputs,
allowed supporting reads, and commissioned delivery surface. For a tier audit,
also name the eventual durable verification home. Derive dependencies from the
frozen bytes, including consequence sentences. If a statement is a section of a
shared page, freeze the entire page and identify that section.

Charge the reviewer to find a real defect, counterexample, unproved step, or
canonical failure mode. For a tier audit, link the complete neutral checklist
and report contract; a short prompt summary does not replace them. A focused
review states its exact decision question and limits without claiming that
contract's tier. Supply no author plans, private motivation, suggested reasons
to believe the claim, collaborating context, or unrelated verdicts. The allowed
subject is the frozen mathematical record. Prior-cycle attacks are included only
for the explicitly commissioned distinct review described by the neutral
standard.

Size the assignment for its attacks, independent computations, final report, and
delivery. State the frozen revision in the `commission` prose and pass the same
revision as `--pin=COMMIT` at init. The surveyor charter carries a column-zero
`pin: {{ pin }}` line rendered from that flag, and init refuses a missing pin, a
pin that does not resolve to a commit, or a charter pin that disagrees with
`--pin`, so no comparison by hand is needed. The pin fixes the commissioned
subject's identity, not the worktree: the child checks out its ordinary base
(the parent's HEAD, or a configured `base` branch), and PREPARE's `git archive`
at the pinned revision is what fixes the subject bytes. Do not pass a commit as
`--base` to start the worktree at the subject; `--base` names a checked-out
branch that is also the squash destination. The required isolation flags on the
normal commissioning recipe are:

```sh
--pin=COMMIT --blind --sealed
```

These are additions to `fractal node init` with the surveyor source, values,
locality, and explicitly authorized limits; they are not a standalone command.
The surveyor preset already sets `sync: false` and zero child caps, so
`--no-sync` and the zero caps need no repetition, though repeating them makes
the isolation explicit in the launch record. Inspect the completed seed, the
rendered pin line, actual step files, scripts, and loaded agent instructions
before start. `node diff` is useful but cannot judge whether the commission
selected the correct subject. The station source's ordinary config does not
substitute for the audit's blind and sealed flags.

The default reviewer is Astra on the node route. When the author model is Astra
and a different reviewer profile is wanted, launch the whole node on Fable with
`--agent=claude --model=claude-fable-5-1 --effort=xhigh` (or `max`). This
whole-node route is the one sanctioned agent override in the campaign, the
surveyor bundle ships the Claude settings file it needs, and a bounded
examination may instead lower the Astra effort with `--effort=high`. A different
model is not itself independence: isolation and the frozen subject are.

## Maintain isolation

The reviewer reads a frozen extraction, such as a selected-path
`git archive COMMIT`, rather than the author's changing working tree. The
commission identifies every path the instrument needs and the exact allowed
supporting material. Pin the instruction and environment sources needed for the
pass too; a changing guide must not silently change its terms.

- **Subscriptions.** Use `--blind` and check the verifier's table both in parent
  preflight and at the reviewer's first boundary, including after startup:
  `fractal radio subs --json --path=REVIEWER_WORKTREE`. The empty table concerns
  the verifier's subscriptions; the parent may still observe its outbox. If
  unexpected wiring appears, remove it and establish whether any excluded
  content was consumed. Caught wiring without exposure can be documented;
  consumed contamination requires a fresh reviewer.
- **Inbox.** Use `--sealed`; the reviewing seat must not unseal itself. The
  commissioner sends no mathematical steering, reconciliation, encouragement, or
  sibling verdicts during the blind. Enforce stops through lifecycle controls. A
  content-free ruling on an isolation boundary must be handled deliberately by
  the parent, with its exact permitted scope; do not open an ordinary inbox full
  of excluded material to receive it.
- **Search.** Restrict searches to the allowed extraction and named inputs.
  Repository-wide searches may expose excluded research or reports. No broad
  process listing that reveals other command lines, prompts, or session state;
  use the reviewer's own job records or ask the operator to diagnose externally.
  The surveyor's deployed Claude settings refuse the listed Bash command forms
  (`ps`, `pgrep`, `pkill`, `killall`, `top`, `htop`) in that Claude route only;
  the guard covers those forms, equivalent constructions remain governed by this
  rule, and it guarantees no isolation.
- **Synchronization.** Do not merge the live parent into a blind review. Check
  that the pinned subject still resolves and is unchanged. Unexpected merges,
  unaccounted overlays, or changed inputs require stopping to resolve the
  boundary. Authorized writing in the report home is distinct from subject
  drift.

The parent observes without feeding content back. Mechanical flags and clean Git
state support isolation; they do not prove what the reviewer actually read.
Disclose a breach immediately and resolve it before accepting a verdict. Closing
a channel after exposure does not restore a contaminated context.

## Read dependency standing narrowly

The neutral report contract requires the applicable committed dependency
standing at verdict filing. Explicitly allow that narrow read in the commission:
identify the commissioning branch, resolve its current revision, and read only
the ledger at that revision, for example
`git show LEDGER_REV:collatz/lemmas.md`. Record the resolved revision and
dependency finding in the mathematical report. Do not use the old fork's ledger
as though it were current or merge the whole parent to obtain a few tiers.

If a necessary dependency's grade is pending, hold the verdict or record the
current and prospective readings for the grader to resolve under the neutral
contract. A prospective grade is not an existing warrant. A dependency-ordered
batch can be useful when it avoids auditing a chain against unresolved internal
premises; it still needs the contract's per-claim verdicts and, when it relies
on computation, a distinct reproduction leg. Provisional research outside the
audit can continue with its qualifications.

## Deliver, grade, and reconcile

Freeze the completed report and any independent keeper code at the commissioned
delivery surface. Retain exact inputs and rerun instructions for computational
checks; a purely mathematical examination retains its derivation and attacks.
The default is a private handoff that the parent can copy unchanged into the
claim's durable verification home, normally `evidence/verify/`. The reviewer
need not expand its read set to run repository-wide gates or perform public
filing. The report records the subject, independent reasoning, actual exposure
and isolation facts, attacks, dependencies, and verdict. Raw inbox output,
launches, spend, and chronological diagnostics remain private.

The completed frozen handoff can satisfy the surveyor's assignment before corpus
integration or grading. A commit, saved report fragment, or private finish
fingerprint is not a verdict. Use the full words **refutation-failed** and
**refuted-as-stated**, which mean opposite things. A failed proof without a
disproof is **proof defective; statement unresolved**. Do not imply that a
report examined a correction written after its frozen subject.

For a tier audit, the eligible grader checks the complete report and
independence contract, records its accepted judgment, and applies only the
warranted standing. A missing or contaminated report cannot be cured by
agreement with the author. Before asserting reviewed standing or publishing the
contribution, the commissioner checks that the report and keeper evidence
reached their durable homes and that the exact subject and required inputs are
reconstructible from an ordinary clone. A private handoff is useful delivery,
but a private node ref is not the durable evidence citation.

Relay substantive defects to the responsible author and integrator, who
reconcile the claim and affected consumers under the neutral standard. The
reviewer does not acquire permission to rewrite other surfaces. Adopt valid
mathematical findings even when the verdict is negative, and correct status,
standing prose, dependencies, and route gaps together. Follow [[runtime]] for
integration and [[operations]] for observed finish. Ending the node does not
complete an unfinished audit or convert provisional work into a tier.
