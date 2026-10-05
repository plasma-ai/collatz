---
name: stations
desc: |
  Choose a research, library, examination, Lean, or computational station by its
  promised result, then compose its chain from core steps and optional modules.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# stations

***

A **station** is a reusable definition in [stations/](../stations/README.md). A
**node** is a running instance with an actual commission and resources. The
Fractal CLI calls instances nodes. Choose by the useful result, then compose the
chain from the station's core steps and optional modules with the selection
procedure in [[commissioning]]. A small assignment can be one leaf.

| Need                                                            | Station                                        | Expected product                                                                                                 |
| --------------------------------------------------------------- | ---------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Own a combined research decision and its interfaces             | [Admiral](../stations/admiral/README.md)       | A supported program decision, answered interfaces, and combined mathematical progress.                           |
| Find or compare routes, constructions, or literature            | [Scout](../stations/scout/README.md)           | A supported research choice, source finding, or precise obstruction, with useful probes.                         |
| Attack a consequential gap or develop a proof route             | [Crew](../stations/crew/README.md)             | Sustained mathematical work and an improved editable sketch, with honest results and gaps.                       |
| Independently examine a pivotal fixed subject or grade an audit | [Surveyor](../stations/surveyor/README.md)     | The commissioned report or eligible grading judgment, preserving its exact subject and independence.             |
| Faithfully encode independently examined mathematics in Lean    | [Shipwright](../stations/shipwright/README.md) | A kernel construction, statement correspondence, author checks, and precise coverage.                            |
| Build or execute a specified computational instrument           | [Engineer](../stations/engineer/README.md)     | A usable tool, exact census, certificate/checker, or scoped execution with rerunnable evidence.                  |
| Maintain holdings and extract precise source results            | [Librarian](../stations/librarian/README.md)   | Canonical source records and results with exact provenance, scoped read status, and a frozen fidelity candidate. |

## Choose by the work

Admiral owns the combined mathematical decision, the interfaces between its
parts, and contributor obligations. It reads arguments and derives or repairs
interfaces when that best advances the program. It answers blocked collaborators
or gives their question an explicit owner. No minimum child count applies: a
program decision can need one owner without delegated work. Crew is the default
for one sustained argument, including an attack with a few authorized probes.

Scouting can precede a credible sketch. Scout develops mechanisms and tests
questions that discriminate between them; a supported research choice, source
finding, or precise obstruction can itself complete its commission. It may prove
within the assigned scope. Crew owns a sustained attempt and keeps an editable
sketch it may replace. Both can use computation or new tools immediately, and
Lean when the commission allows it, when these advance the mathematics. A
programming language never forces a station change. Ordinary bounded repairs
also fit a core-steps Crew without an invented proof sketch.

Use Librarian when the product is a maintained holding, digest, or canonical
source extraction. Scout still owns open-ended literature discovery and research
choices. Librarian inventories the assigned sources and existing records,
acquires material within the commission's authority, extracts statements with
their exact hypotheses and locations, restates them in the corpus's own words (a
short attributed quotation only where the exact wording matters, never a
transcribed proof), and integrates their corpus links and scoped read status. It
preserves source identity, version, original result labels, and one canonical
result page. Proposed Collatz applications remain distinct from the source
statements. Its all-core workflow has no delegated work; the parent owns the
separate focused fidelity handoff described in
[[commissioning#librarian-fidelity-handoff|commissioning]].

Use Shipwright when faithful formal construction is the product. Its readiness
condition is independent examination of the argument actually being encoded,
with the assessed scope and assumptions accessible. An examined conditional
argument can be encoded conditionally without a tier-1 card or a new grading
assignment. A review of one premise does not cover its surrounding argument.
Missing readiness is a specific gap to report, not an automatic commission for
another review. Crew and Scout may use exploratory Lean when their commission
allows it; a campaign run under the captain guide never allows it to them.

Shipwright also owns supporting generators, exact prechecks, and evaluator
optimization needed for its kernel product. A theorem, generated certificate,
and Lean checker can remain one assignment. Split out an Engineer only when
separable work and scale justify another owner; do not split at the Python/Lean
boundary. Follow [Lean authoring](../../wiki/lean_authoring.md), including whole
versus fragment correspondence, full build, axiom audit, and the separate
independent fidelity requirement for tier 2.

Use Engineer when the specified tool, search, finite result, or execution is the
product. It owns exact inputs and coverage, consumer behavior, arithmetic,
resource limits, witness checking, and the distinction between a quick sample
and the requested result. It may invent algorithms and representations. Ordinary
construction has no entrance audit. A sufficient retained certificate can be
checked without repeating the discovery search. WORK owns the exact contract,
construction, actual consumer checks, and promised execution; a short complete
replay needs no invented instrument or separate pilot. When the commission names
a preproduction concern, WORK produces the reviewable instrument and bounded
checks, CHALLENGE examines that concern, and RESOLVE owns the deferred full
authorized execution once warranted. For an output-dependent concern, WORK
executes first. Any accepted repair or return that invalidates production needs
the affected execution rerun or an explicit unfinished obligation.

## Scrutiny

Ordinary collaborators may share provisional results with their qualifications.
Internal challenge helps an owner improve its work and earns no independent
tier. Select Surveyor for the explicitly commissioned librarian fidelity
acceptance below, when pivotal uncertainty on a credible route threatens
substantial wasted effort, or when an independently justified tier/grade task is
explicitly commissioned. Reuse, gap closure, and completion do not trigger it. A
worker that meets the criterion notifies its parent through the commissioned
channel when the case newly arises; [[operations]] explains how the parent
handles that notice. Focused examination, a tier audit, and grading retain their
different contracts under [[verification]]. A reviewer never grades its own
report, and an author cannot supply the independent grading of their work.
Librarian's explicitly commissioned statement-fidelity acceptance checks the
extraction against its primary source; it does not turn ordinary reuse into a
review trigger or claim whole-proof verification.

## Routing

Astra (Codex, `gpt-6-astra`, `max`) is the main owner in every station. Fable
(`claude-fable-5-1`) is pinned at `max` on PLAN in all five mixed stations, and
Opus 5.5 (`claude-opus-5-5`) is pinned at `max` on crew's ADVANCE and on the
research CHALLENGE of admiral, scout, and crew; both pins live in step
frontmatter only. The pinned Claude steps of an iteration share one Claude
session, separate from Astra's Codex session: the harness passes the model on
every launch and resumes the session for continuous steps, so a Fable PLAN and
an Opus 5.5 ADVANCE or CHALLENGE share the session with the model switched per
step. The main step runs as Astra in a fresh thread in the five mixed stations,
reading PREPARE's handoff note and a short step-specific list, and hands its
result to the closing steps through the checkpoint rewrite and the artifacts.
Shipwright and engineer run CHALLENGE as Astra in a fresh thread with a short
reading list. The surveyor is Astra by default; the whole-node Fable surveyor
described in [[verification]] is the one sanctioned agent override, and no mixed
station takes a node `--agent` override. Librarian uses a continuous Codex/Astra
session with explicit `effort: high` on every step, over the same max node
preset. A bounded node may lower its unpinned Astra steps with `--effort=high`;
librarian's step pins stay high. Its separate focused Surveyor uses Astra at
max. A parent may commission Fable only for a concrete unresolved dispute in
that librarian handoff. Confirm the served route before attributing a result to
a model.

## Postures

Steps are a superset, not a spending target. Each optional module has a
keep-when test answered from the commission alone:

- **PLAN** is kept when the next useful move is not already clear and the
  commission names the question the advice must answer; a stated move drops it,
  and several candidate moves are cheaper as one exploration child each.
- **ADVANCE** is dropped unless an Opus 5.5 construction or derivation could
  open the route. A kept ADVANCE runs every iteration, may improve or replace
  the decomposition within the commission, and shows the mathematics it added in
  its handoff. It can stand without PLAN or RESOLVE; ATTACK owns adoption or
  repair.
- **CHALLENGE and RESOLVE** are kept together only when the commission names a
  consequential concern on a load-bearing result worth another perspective, or
  both are excluded. CHALLENGE tests that concern; RESOLVE adjudicates it and
  performs the affected work and checks. The pair is bought for a named
  consequential concern on a load-bearing result, one about to be built upon or
  contested, never routinely on every partial result; until then the node keeps
  its standing truthful and keeps attacking. Ordinary author checks,
  construction, fidelity, execution, interpretation, and reporting remain in the
  main step when the pair is absent.
- **MANAGE** follows the main step at the node ceiling and is kept while
  children exist, are permitted by the launch grant, or returns are pending; on
  admiral it is core and always kept. It owns the children's commissions,
  launch, census, supervision, and dispositions, in the node's own Astra
  session. [[children]] owns how the parent composes each child, form meeting
  function. Where MANAGE is optional, MANAGE kept requires INTEGRATE kept, and a
  positive child grant with MANAGE excluded is an error. To explore several
  ideas at once, the parent names one idea per child and MANAGE launches one
  child per idea for a single iteration (`--max-iters=1`), under a small cap and
  with disjoint products, accepted on a short written account of what the idea
  gives, its evidence, and the next discriminating question rather than a
  landing; such children end by design and are never re-armed, and INTEGRATE
  takes their accounts so the parent can choose the route. Stopping a running
  child is within the parent's authority but discouraged: the child's cap and
  step timeout already bound it, and a mid-flight stop returns nothing; a stop
  is recorded with its reason and the discarded spend.
- **INTEGRATE** follows MANAGE at `work_timeout` and is kept while children
  exist, are permitted, or returns are pending. It owns composition and affected
  checks of eligible returns under [[operations]]; PREPARE may take in
  already-settled committed returns under the same procedure.

Admiral, scout, crew, surveyor, shipwright, and engineer keep PREPARE, the main
step, and COMMIT; admiral also keeps MANAGE. Surveyor has only those steps:
ATTACK owns examination design, the complete commissioned report, and keeper
evidence within its frozen read set. PLAN advice and ordinary intake alone do
not require RESOLVE. Independent examination remains a separately justified
commission under [[verification]].

Librarian instead keeps PREPARE, INVENTORY, EXTRACT, INTEGRATE, and COMMIT, with
no optional modules. Its INTEGRATE owns source integration and candidate
preparation; COMMIT freezes the final checked bytes. The child-return keep-when
test above does not apply to librarian. INVENTORY includes permitted
acquisition, and all three substantive steps use `work_timeout`.

A retained module still costs an invocation even when its useful answer is
brief. The default for every optional module is out; [[children]] states the
parent's procedure. A node's scope question travels the clarification route in
its charter's Rules block; [[operations]] describes the parent's side.
[[templates]] explains the one-home rule and context handoffs; [[commissioning]]
and [[operations]] carry the assignment through actual delivery.
