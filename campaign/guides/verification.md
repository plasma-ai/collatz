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

***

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
the prepared extraction and its path, allowed supporting reads, and commissioned
delivery surface. For a tier audit, also name the eventual durable verification
home. Derive dependencies from the frozen bytes, including consequence
sentences. If a statement is a section of a shared page, freeze the entire page
and identify that section. Within the run the frozen revision fixes the subject;
the filed record names its paths and the date it was frozen, with no revision
and no per-file hashes.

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
(the parent's HEAD, or a configured `base` branch), and the commission's
extraction, built at the pinned revision to the cut the neutral standard sets
(assignment item 3), is what fixes the subject bytes. Do not pass a commit as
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

The reviewer reads the frozen extraction the commission supplies, built by the
commissioner or by a preparer distinct from the reviewer to the cut in the
[neutral standard](../../wiki/verification.md) (assignment item 3), rather than
the author's changing working tree; confirm its stated revision against the
charter's pin line and its paths against the commission. A selected-path
`git archive` of a card path is not that extraction, since a card file carries
its own standing and tier. The commission identifies every path the instrument
needs and the exact allowed supporting material. Pin the instruction and
environment sources needed for the pass too; a changing guide must not silently
change its terms.

Include the operating inputs needed to obey the commission: the rendered
surveyor charter and steps, effective node configuration, accepted effective
agent settings, installed native operating skill documents, and command help.
Record their revisions and paths in the launch packet separately from the
mathematical subject pin, so the reviewer can check operating files before
reading them. A closed mathematical read set must not accidentally exclude the
documentation needed for its required subscription check or own stop command.
Operating examples and links do not permit their execution or expand the
mathematical set. Allow only this examination's own private continuation,
scratch, and delivery; placing a file under the node directory does not
authorize access to inboxes, other sessions' memory, author material, or prior
reports.

For Codex, normally keep the node's `.codex/config.toml` outside the reviewer's
read set; the operator checks it using the
[bounded project-trust comparison](../stations/README.md#check-the-deployed-instructions)
and records the accepted effective settings in the commission. If the reviewer
must inspect it, the commission must include the accepted pre-start bytes, exact
literal project key, and that sole permitted append; all other differences
remain a boundary defect.

- **Subscriptions.** Use `--blind` and check the verifier's table both in parent
  preflight and at the reviewer's first boundary, including after startup:
  `fractal radio subs --json --path=REVIEWER_WORKTREE`. The empty table concerns
  the verifier's subscriptions; the parent may still observe its outbox. If
  unexpected wiring appears, remove it and establish whether any excluded
  content was consumed. Caught wiring without exposure can be documented;
  consumed contamination is disclosed in the report at the point it occurred,
  stating what was seen and how, and the examination continues. The grader rules
  on the exposure's materiality by the content test under the neutral standard,
  and a material exposure requires a fresh reviewer.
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

The neutral report contract requires the actual dependency standing when a
verdict is accepted. Explicitly allow that narrow read in the commission:
identify the commissioning branch, resolve its current revision, and read the
relevant claim metadata, statements, proof interfaces, and generated ledger at
that revision, for example `git show LEDGER_REV:collatz/lemmas.md`. Record the
date of that reading and the dependency finding in the mathematical report; the
revision read stays in the private continuation. The ledger is a view, not the
complete premise interface; name the exact supporting paths in the commission.
Do not use the old fork's ledger as though it were current or merge the whole
parent to obtain a few tiers.

If a necessary dependency's grade is pending, hold the verdict or record the
current and prospective readings for the grader to resolve under the neutral
contract. A prospective grade is not an existing warrant. A dependency-ordered
batch can be useful when it avoids auditing a chain against unresolved internal
premises; it still needs the contract's per-claim verdicts and, when it relies
on computation, a distinct reproduction leg. Provisional research outside the
audit can continue with its qualifications.

## Deliver, grade, and reconcile

Deliver the completed report and any independent keeper code at the commissioned
delivery surface, naming the subject paths and the examination date. Retain
exact inputs and rerun instructions for computational checks; a purely
mathematical examination retains its derivation and attacks. The default is a
private handoff that the parent files in the claim's durable verification home,
normally `evidence/verify/`; once filed, the record is maintained under
[verification](../../wiki/verification.md) (assessment kept, names removed). The
reviewer need not expand its read set to run repository-wide gates or perform
public filing. The report records the subject, independent reasoning, actual
exposure and isolation facts, attacks, dependencies, and verdict. Raw inbox
output, launches, spend, and chronological diagnostics remain private.

The completed handoff can satisfy the surveyor's assignment before corpus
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

### Preserve the native warrant

Use the whole-claim report and grading contract in
[verification](../../wiki/verification.md) without shortening it to a station
checklist. Claim IDs and source theorem labels remain distinct. A focused
source-fidelity pass records statement coverage and never discharges the
separate independent review obligation for a completed full source-proof
reconstruction.

Native Lean claims use the declarations and manifest in
[Lean authoring](../../wiki/lean_authoring.md). At tier-2 promotion, the tier
law in [anatomy](../../wiki/anatomy.md#tiers) requires the non-author
clean-checkout gate, whose command [the Lean README](../../lean/README.md)
gives, over the adopted committed tree. It complements the independently graded
whole-statement fidelity report; a successful build supplies neither that report
nor whole-statement coverage. Retain exact subjects, independent reports,
inputs, and keeper code under the corpus
[evidence contract](../../wiki/anatomy.md#evidence). A compiler-assumed proof
passes the same gate: the audit re-evaluates its compiler axioms on every run,
the card carries `assumes: compiler` under
[compiler trust](../../wiki/compiler_trust.md), and the acceptance cites the
gate's compiler-axiom report.

### File a warranted fidelity audit

Use this recipe to prepare grading inputs and file a warranted whole-statement
fidelity examination under the neutral standard.

**Grader packet.** Freeze the commission as actually launched, the allowed
inputs, the unchanged delivery, and the isolation evidence needed to judge what
the reviewer read, did, received, and delivered. Do not add collaborator
mathematical advocacy or use channel summaries in place of primary evidence.
Primary communication records needed to assess isolation belong in the private
grading packet, labeled as isolation evidence. Include prior-cycle material only
under the neutral standard's explicitly commissioned distinct-review exception.
The report's own limitation text may be quoted, labeled as the reviewer's claim,
so that the grader adjudicates it independently. A grader may reject optional
check coverage and still pass an otherwise complete examination; the ruling is
withheld or void only where a required contract or warrant remains unmet.

**Absent logs, absent source.** Raw logs stay private; their absence from the
public corpus is not a defect. A cited computation whose exact source was not
delivered has a reproducibility limitation: reconstruct the bytes with explicit
provenance when the trace allows, treating recorded writes and patches as data
rather than replaying commands, then rerun what the accepted warrant needs.
Cached output alone is never a check.

**Filing.** The grader's candidate tree is a proposal. The integrator files the
reviewer report and the graded account as pages under `evidence/verify/`, edited
for publication as the standard allows: mathematical findings and necessary
independence facts preserved, editorial changes enumerated in the page, the
submitted bytes preserved under `evidence/assets/` with only the edits
convention 9 allows and cited by their path, and the graded account controlling
the accepted weight of the report's historical claims. Preserve under
`evidence/assets/` the assessed subject and inputs needed to rerun checks
supporting the accepted warrant. The record names the assessed subject by its
paths and the examination date; it keeps no commit and no per-file hash
inventory, and only the digests convention 9 allows (gold pins and listed
computed results) stay. Retain useful failed probes with their limits explicit;
runtime inventories stay private.

**Native keepers.** Successful fidelity keepers land in the claim's
`Fidelity.lean` and supporting modules. Keep the exact submitted bytes under
assets, disclose every mechanical change to the landed copy, and name both
copies by path; a comment-only correction is one instance, permitted path or
import maintenance another. Failed source never enters the accepted module
closure. A kernel-checked lemma that began as a grader diagnostic may be
retained on its merits. Conditional theorems keep their hypotheses explicit, and
the record states the evidence for any correspondence they assume.

**Clone-relative reruns.** Instructions diff the checkout's native sources
against the submitted copies under assets, then run the clean gate on the
checkout.

**Gate and adoption.** Cite a clean-checkout gate covering the exact adopted
Lean tree, run by someone who neither authored nor substantively collaborated on
the audited statement or proof; authoring independent keeper checks does not
disqualify the executor, and running the gate confers no grading eligibility.
When new Lean artifacts land, run the gate after they land on the default
branch, so that it checks the adopted tree; when the gate already covers the
retained artifacts, no duplicate build is needed. Record the gate's date and UTC
time, the declarations it covered and its result in the verification record, and
fold the fact into standing prose rather than a roadmap item.
