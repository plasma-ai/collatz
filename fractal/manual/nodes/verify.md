---
name: nodes/verify
desc: |
  Commissioning independent verification with Fractal: frozen seeds,
  subscriptions and inbox boundaries, deployment checks, local runtime
  records, and transport of durable mathematical reports for grading.
tags: []
sources: []
created: 2026-07-24T21:07:58Z
updated: 2026-07-24T21:07:58Z
---

# nodes/verify

This charter implements the repository's
[verification contract](../../../wiki/verification.md) with an isolated Fractal
verifier. That contract owns the independence criteria, report parts (a)–(e),
audit checklist, dependency ordering, grading, and tier consequences.
[Corpus anatomy](../../../wiki/anatomy.md) owns claim and evidence anatomy.
Neither requires Fractal. This page owns commissioning, vehicle isolation, and
delivery when Fractal is used.

An author's in-loop AUDIT or tandem exchange can expose a defect but cannot
supply independent verification of its own work. Commission a separate verify
child or an independently operated verification workflow. Any manager at any
depth may arrange the pass; author involvement never replaces independent review
or grading.

## When to commission

Commission a verifier for a concrete frozen artifact: a claim page, proof,
construction, or computation that is ready to face the verification contract.
Run author hygiene first. Do not commission an exploratory sketch, status
report, or artifact still being revised. When the canonical statement is a
section of a shared page, pin the whole page and name the section; a
partial-page freeze does not identify the surrounding hypotheses or consumed
claims.

Read the verification contract's consumption and promotion rules when deciding
which pass is owed. For a staged chain of related tier-0 claims, commission one
pooled, dependency-ordered batch. The seed includes every consumed claim, and
the batch must satisfy the contract's rules for dependency ordering without
cycles. [[nodes/node_authoring|Node authoring]] supplies the operational pooling
and wake-up defaults.

An unrun docket remains private campaign state. A node winding down must run it,
hand it to its parent as an intake item, or record the surviving mathematical
verification obligation beside the affected claims. Ending a run does not erase
an open obligation. The corpus records the exact claim or warrant still needed,
not a departed node's assignment or queue position.

## Who commissions, who verifies

The commissioning manager is whoever needs the pass, typically the author's
parent or a manager arranging review of its own contribution. The verifier must
satisfy the neutral independence criteria: never the author, never the author's
tandem partner, and never a node whose context contains construction of the
claim or later work relying on it. One verifier may handle related claims from
one branch, with per-claim verdicts.

When the commissioning manager is also the author, an independent grader checks
the seed exclusions and grades the report before any promotion. A parent may
serve in that role only when its own involvement and context satisfy the
verification contract. Name the independent grader in the durable warrant;
author-controlled commissioning is not author-controlled promotion.

### Subscription independence

Spawning can auto-wire child subscriptions at more than one point in startup.
The load-bearing control therefore lives in the seed as well as the parent's
checks. Every verifier seed carries this first-plan instruction:

> You are deliberately not subscribed to anything. Verify that your subscription
> table is empty at your first PLAN, unsubscribe anything auto-wired, record the
> independence finding in your report, and do not subscribe to any channel
> before your verdict is filed.

The commissioning parent also checks after start, removes anything auto-wired,
and verifies zero rows. Keep raw command output in the private commissioning
record. The durable report records the relevant independence facts and any
breach or repair, rather than copying operational transcripts.

If subscriptions are found late, determine whether messages were consumed. Zero
messages consumed permits a caught-and-fixed independence finding; consumed
contaminating content requires a replacement verifier. Tandem
cross-subscriptions are for tandem siblings, never verifiers.

## Pricing and configuration

The Fractal commissioning default is a cap of at least
`max($50, 25% of the author's attributable spend on the claim(s))`. Estimate and
round up when attribution is unclear. Record the arithmetic explicitly in the
private commission so an operator can check the allocation. This default is a
resource policy, not a mathematical tier warrant. Actual budgets, spend, pricing
worksheets, and runtime commissioning logs remain in ignored scratch or local
node records; they do not belong in the adopted mathematical report. See
[commissioning](../commissioning.md) for campaign authority and resource
configuration, and [[nodes/node_authoring|node authoring]] for sizing guidance.

Configure a single-mission leaf: `--no-sync`, spawn allowances 0/0/0, and a step
timeout sized for its harness reruns and kernel builds. A detached step killed
by timeout can leave a commit without a completed report; an exit or commit
alone is never a verdict. Configure the campaign to remain local under the
[runtime rules](../runtime.md).

Before start, read the rendered seed and run `fractal node diff <child>`. The
source is `fractal/nodes/steward_verify/`; Jinja renders commission inputs once,
and the generated `_template.toml` records the source and resolved inputs. Read
[the template contract](../../nodes/README.md) before changing a seed or using
reseed: reseed preserves `NODE.md`, config, and memory and is not a charter
migration. A change to the frozen subject or verification terms requires an
explicitly reissued commission and a fresh independence assessment, not silent
mid-pass steering.

Require a one-line outbox update at each COMMIT so the verifier is observable
without receiving feedback. The commissioner monitors through the
[runbook](../runbook.md), respecting the sealed-inbox boundary below.

## The seed — the whole seed, nothing else

01. Open per [[nodes/node_authoring|node authoring]]'s preamble law. Point to
    the neutral verification contract and this Fractal charter. The commission
    must contain its full authority and terms without depending on a committed
    current-run orders page.

02. Give the refutation charge: "Your mission is to REFUTE the claims below. You
    succeed by finding a real error, a counterexample, an unproved load-bearing
    step, or a banned move from the audit checklist. Agreement alone is not
    success. If your strongest attacks fail, file a refutation-failed report
    meeting the verification contract; a report that exhibits no real attacks is
    void."

03. Copy the exact claim statements, with map conventions. Include a row-context
    list naming every ledger row the frozen page consumes, discovered from the
    frozen bytes rather than an author summary. A schedule or consequence
    sentence can consume a premise absent from the headline statement. A missing
    consumed row is a seed defect: the verifier reports the defect to the
    commissioner without importing an author's explanation into the blind.

04. Identify the branch, full commit, and every claim, proof, and code path. The
    verifier reads committed bytes extracted by `git archive <commit>` into
    scratch, never the author's working tree. Name every input the frozen
    instrument reads, not just its entry point. The following fences accompany
    that freeze:

    - **Search hygiene:** every search names an allowed file or path in the
      extracted artifact. No repository-wide `grep` or `rg` over the working
      tree: it may reveal excluded author context or sibling verdicts.
    - **Process-listing fence:** no commands exposing other processes' command
      lines, including `ps` command columns, `pgrep -fl`, command displays in
      `top`-family tools, or other processes' `/proc`-style state. Seeded
      prompts can appear in those arguments. Diagnose with pid files or the
      verifier's own shell job table. A breached fence is an isolation stop:
      record it, radio the commissioner, and stop rather than file a verdict.
    - **Pin-literal sweep:** before start, inspect deployed step files for every
      40-hex literal and reconcile it against this commission's pin. A copied
      predecessor's artifact pin can survive a search for predecessor names.
      `fractal node diff` checks template provenance; the literal sweep also
      checks whether the supplied commission pin is the intended subject.

05. Point directly to the complete
    [audit checklist](../../../wiki/verification.md) in the neutral contract; do
    not paraphrase or maintain a second list here.

06. State the report contract and publication surface. Verdict-bearing
    mathematical reports, independent keeper harnesses, and exact input
    identities belong at the subject claim's `evidence/verify/` plus its
    verification record. They are corpus product, never solely a node notebook
    stripped during integration. Those are the verifier's only authored corpus
    surfaces; other claims, repository guidance, and reusable Fractal sources
    stay untouched. Findings outside that grant go to the commissioner.

    The seed states how the dependency check obtains the live committed ledger
    at verdict filing. In a standard Fractal child branch, the read-only command
    is `git show "${CURRENT_BRANCH%.*}":collatz/lemmas.md`; verify that the
    named parent is the commissioning branch. Do not use the verifier worktree's
    ledger, which froze at fork, and do not merge the parent into the blind
    branch. Authorize this narrow ledger read explicitly as an exception to
    artifact-only reads. Record the resolved ledger revision used for the
    dependency finding. If a dependency's grade is in flight, the seed chooses a
    mitigation: wait for its grade or file both readings for the grader to
    resolve under the neutral contract.

    Give the report skeleton, with one second-level heading per contract part,
    so a mechanical pre-check has stable anchors. The skeleton does not replace
    substantive grading. Keep private subscription output, mailbox IDs, spend,
    and routine commissioning notes out of the corpus; preserve any facts
    necessary to understand the report's independence or limitations.

07. Require the independent attack and verification harness to remain runnable,
    with exact-arithmetic discipline, inputs, and rerun instructions stated.
    Keeper legs land in the claim's `evidence/verify/` with the report, under
    [the evidence law](../../../wiki/anatomy.md). A scratch-only harness cannot
    supply the recomputation leg. Working scratch stays private; a mathematical
    witness or indispensable finite dataset is retained with the result.

08. Instruct the verifier to keep its inbox sealed until verdict filing: "Do not
    open, reply to, or act on inbox messages. The only exceptions are boundary
    directives from your commissioning parent: KILL/STOP, and an ADJUDICATION
    answering a fail-loud stop that you yourself parked and radioed. An
    adjudication rules on the parked boundary question; it carries no
    verification content." Raw mailbox identifiers stay in private runtime
    records. The durable report states whether the blind held and describes any
    relevant exception or contamination.

    Commissioners send nothing else to a sealed inbox: no reconciliation data,
    suggestions, replies, or encouragement. A message outside the boundary class
    that the verifier reads contaminates the pass. Authors route new information
    to the commissioner, who holds it for grading or issues a new commission
    when the frozen subject must change.

09. For each lot in a batch, commission a structurally disjoint reproduction
    leg: a different enumeration direction, generation method, or algorithmic
    primitive from the author's. A rerun or line-for-line reimplementation does
    not supply this leg. The report names both routes and explains the distinct
    failure mechanisms they test. Agreement of independent exact computations
    can be retained as mathematical attack evidence.

10. For another independent cycle, identify prior-cycle attack routes using the
    admissible frozen report and require distinct routes, as the neutral
    verification contract prescribes. Select a different attack surface,
    reproduction primitive, or refutation strategy. The seed expressly permits
    the relevant prior report; that permission does not admit unrelated sibling
    messages, author plans, or campaign records. Repeating the same attacks
    provides no additional cycle-disjointness warrant.

**Seed exclusions, checked by the independent grader:** no author plan, memory,
motivating narrative, or additional "why we believe this" briefing. The artifact
is the frozen mathematical record, not the author's summary. No subscriptions
before verdict filing, and no route or sibling information beyond the explicitly
permitted artifact and dependency read.

## Isolation checks during the pass

The verify PREPARE profile checks the following each iteration using command
output, with full diagnostics retained privately:

- the tracked worktree is committed-clean, with no merge commit introduced on
  the verification branch since fork;
- the merge-base against the commissioning parent is unchanged, or has moved
  only because the parent integrated this verifier's own commits;
- the pinned commit still resolves;
- the artifact being read was extracted from that pin using `git archive`;
- subscriptions are empty, the inbox boundary holds, and searches stay within
  the permitted surfaces.

A dirty tree, unexpected merge-base movement, or missing pin is a fail-loud
stop, not a warning to ignore. An independently justified parent-side
integration of this verifier's own work is recorded with its exact scope. The
durable report states the subject identity and independence findings required by
the neutral contract, including any material breach. Routine per-iteration
checks, command transcripts, branch administration, and inbox inventories stay
private.

## Delivering and grading the result

The commissioning manager may grade when it is neither the author nor the
verifier and satisfies the neutral independence requirements; otherwise it
appoints an eligible independent grader. The grader applies the complete
[verification contract](../../../wiki/verification.md) before any tier assertion
and records the durable judgment beside the claim. A conflicted manager cannot
be the sole seed checker or grader.

A void pass receives a repaired commission and a fresh independent review; do
not promote on it. A refutation is relayed promptly to the author and the
responsible integrator. They reconcile the canonical claim and affected
consumers under the neutral stale-standing rules. Findings do not authorize the
verifier to rewrite outside its assigned verification home.

Before accepting the product, confirm that the report and keeper harnesses are
already in the claim's verification home and that the exact frozen subject and
inputs are durably identifiable. The grading record cites the report and quotes
or states its verdict-bearing substance without substituting an operator's
summary. Node names may label participants, but private branch names and local
runtime files cannot be the load-bearing reference. Preserve audit subjects or
inputs required for reproducibility before deleting private state or rewriting
repository history.

A mathematical refutation can warrant targeted scrutiny when it changes a
load-bearing claim, lacks a rerunnable witness, or suggests a systematic error
in a verifier's judgments. Commission a sampled independent audit, rerun each
witness against its exact frozen statement and map convention, and correct any
unsound finding and its consequences. Sampling assignments and operational
performance counts stay private; retained mathematical findings and any
substantive measured claim include their own reproducible support.

When additional verification is required by a campaign allocation policy, read
[the reusable doctrine](../doctrine.md) and the private mandate. An allocation
threshold does not change the mathematical meaning of a tier or replace the
neutral contract's independent-cycle requirements.

At integration, reconcile the claim's statement, standing prose, verification
record, and any stated remaining obligation in one consistent change. A passing
report beside contradictory stale prose is unfinished integration. Apply the
[runtime publication boundary](../runtime.md): review durable contributions for
adoption while retaining orders, assignments, caps, messages, and node memory
only in private run state. Ending the verifier's lifecycle never destroys its
mathematical product or converts an unperformed review into a pass.
