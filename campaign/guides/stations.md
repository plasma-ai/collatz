---
name: stations
desc: |
  Choose a research, examination, Lean, or computational station by its
  promised result, then compose its chain from core steps and optional modules.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# stations

A **station** is a reusable definition in [stations/](../stations/README.md). A
**node** is a running instance with an actual commission and resources. The
Fractal CLI calls instances nodes. Choose by the useful result, then compose the
chain from the station's core steps and optional modules with the selection
procedure in [[commissioning]]. A small assignment can be one leaf.

| Need                                                            | Station                                        | Expected product                                                                                     |
| --------------------------------------------------------------- | ---------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Choose and sustain a coordinated research program               | [Admiral](../stations/admiral/README.md)       | Informed allocations, answered interfaces, and integrated mathematical progress.                     |
| Find or compare routes, constructions, or literature            | [Scout](../stations/scout/README.md)           | A reasoned survey, useful probes, scoped obstructions, and a concrete research choice.               |
| Attack a consequential gap or develop a proof route             | [Crew](../stations/crew/README.md)             | Sustained mathematical work and an improved editable sketch, with honest results and gaps.           |
| Independently examine a pivotal fixed subject or grade an audit | [Surveyor](../stations/surveyor/README.md)     | The commissioned report or eligible grading judgment, preserving its exact subject and independence. |
| Faithfully encode independently examined mathematics in Lean    | [Shipwright](../stations/shipwright/README.md) | A kernel construction, statement correspondence, author checks, and precise coverage.                |
| Build or execute a specified computational instrument           | [Engineer](../stations/engineer/README.md)     | A usable tool, exact census, certificate/checker, or scoped execution with rerunnable evidence.      |

## Choose by the work

Admiral owns the combined mathematical decision. It reads arguments and derives
or repairs interfaces when that best advances the program. It answers blocked
collaborators or gives their question an explicit owner; repeated delegation is
not a substitute for resolving the interface. One sustained attack usually needs
Crew directly, even when it has a few authorized probes.

Scouting can precede a credible sketch. Scout develops mechanisms and tests
questions that discriminate between them; a source finding can itself complete
its commission. Crew owns a sustained attempt and keeps an editable sketch it
may replace. Both can use Lean, computation, or new tools immediately when these
advance the mathematics. A programming language never forces a station change.
Ordinary bounded repairs also fit a core-steps Crew without an invented proof
sketch.

Use Shipwright when faithful formal construction is the product. Its readiness
condition is independent examination of the argument actually being encoded,
with the assessed scope and assumptions accessible. An examined conditional
argument can be encoded conditionally without a tier-1 card or a new grading
assignment. A review of one premise does not cover its surrounding argument.
Missing readiness is a specific gap to report, not an automatic commission for
another review. Exploratory Lean stays available to Crew and Scout.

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
checked without repeating the discovery search; removing a production RUN does
not remove actual consumer checks. A short complete replay may need no separate
pilot or production step.

## Scrutiny

Ordinary collaborators may share provisional results with their qualifications.
Internal challenge helps an owner improve its work and earns no independent
tier. Select Surveyor only when pivotal uncertainty on a credible route
threatens substantial wasted effort, or when an independently justified
tier/grade task is explicitly commissioned. Reuse, gap closure, and completion
do not trigger it. A worker that meets the criterion notifies its parent through
the commissioned channel when the case newly arises; [[operations]] explains how
the parent handles that notice. Focused examination, a tier audit, and grading
retain their different contracts under [[verification]]. A reviewer never grades
its own report, and an author cannot supply the independent grading of their
work.

## Routing

Astra (Codex, `gpt-6-astra`, `max`) owns every substantive step in every
station. Fable (`claude-fable-5-1`) is pinned in step frontmatter only: PLAN and
the research CHALLENGE of admiral, scout, and crew at `xhigh`, and crew's INVADE
at `max`. Retained Fable steps share one Claude session within an iteration,
separate from Astra's Codex session. Shipwright and engineer run CHALLENGE as
Astra in a fresh thread with a short reading list. The surveyor is Astra by
default; the whole-node Fable surveyor described in [[verification]] is the one
sanctioned agent override, and no mixed station takes a node `--agent` override.
A bounded node may lower its Astra steps with `--effort=high`. Confirm the
served route before attributing a result to a model.

## Postures

Steps are a superset, not a spending target. Each optional module has a
keep-when test answered from the commission alone:

- **PLAN** is kept unless the next useful move is already clear; that clarity is
  a sufficient reason to drop it.
- **INVADE** is dropped unless a Fable construction or derivation could open the
  route. A kept INVADE runs every iteration, may improve or replace the
  decomposition within the commission, and shows the mathematics it added in its
  handoff.
- **CHALLENGE** is dropped unless the commission names a pivotal inference or
  fidelity question to test before further work. Author checks stay in ATTACK,
  RESOLVE, REVISE, and COMMIT whether or not it runs.
- **INTEGRATE** stays after the work step and is kept while children exist, are
  permitted, or returns are pending. PREPARE may take in already-settled
  committed child returns under the same intake procedure.
- **RESOLVE**, **PROBE**, **TRANSLATE**, **SPECIFY**, **BUILD**, **RUN**, and
  the surveyor's **PLAN** and **REPORT** carry their own tests in the module
  table in [[commissioning]].

A retained module still costs an invocation even when its useful answer is
brief. [[templates]] explains the one-home rule and context handoffs;
[[commissioning]] and [[operations]] carry the assignment through actual
delivery.
