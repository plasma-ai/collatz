---
name: commissioning
desc: |
  Preparing a campaign or individual node: authority, inputs, tool
  provenance, resource envelopes, deployment checks, verification
  economy, and the operating policies a commission must satisfy.
tags: []
sources: []
created: 2026-09-05T00:38:08Z
updated: 2026-09-05T00:38:08Z
---

# commissioning

A commission supplies a problem, a reachable starting record, an owned surface,
an acceptance condition, resources, and applicable authority. A small job may
need one leaf; a fleet is a means of decomposing work, not an entry requirement.
Use [[nodes/node_authoring|node authoring]] for the detailed seed contract and
[[nodes/node_types|node types]] for the existing roles and deployment shapes.
This page supplies reusable operating policy. It commissions no work itself.

## Inputs to a run

The operator supplies and retains privately:

- The sponsor's actual instruction and its scope: the objective, permission to
  launch, spending envelope, commit authority, and any publication authority.
  Record exclusions and escalation conditions explicitly. Previously given
  instructions remain applicable to their task; a template or old campaign
  quotation is not new authority.
- The mathematical targets and starting pages, read at their current standing.
  `collatz/research/frontiers.md` provides mathematical navigation, not a list
  of lanes already funded or authorized.
- The decomposition into owned problems, with parent integration obligations,
  dependency order, independence boundaries, and completion criteria.
- The run's allocations, reserves, priced closeouts, restart accounting, and any
  contingent grants. These are private inputs, not corpus frontmatter.
- Tool installations and provenance, local runtime settings, communication
  surfaces, monitoring, and the conditions for pausing or draining.

Filled values files are private run inputs. Examples in `fractal/nodes/` are
inert examples. Read each role's actual template contract and check that every
mission input is reachable in the node's worktree or included in its commission.
Do not rely on a captain's private path that a child cannot resolve.

The sponsor's actual launch words fill the mission's `go` input where its
template requires it. Check the bytes against the applicable instruction before
spawning. Copying an earlier run's go would misstate authority even if the rest
of the mission happened to be similar.

## Build the operating environment

Rebuild from the repository and declared tool dependencies. Choose the tool
installation policy explicitly for the run: released packages or editable
checkouts. If editable wiki and Fractal installations are required, install
those first, then the corpus package, so dependency resolution does not silently
substitute a released wiki. Install the repository hooks and initialize the
harness only after the intended environment resolves correctly.

Record executable paths, package import locations, and, for editable sources,
revision and dirty state privately before the first spawn. Recheck after any
environment change and at wind-down. A version string alone cannot establish
identity. `VIRTUAL_ENV` or the template gate's explicit `COLLATZ_BIN` must point
to the intended tools; no root-level virtual environment should shadow the
operator's selected environment. Node-specific mathematical dependencies belong
in a pinned scratch environment when needed.

Run `tools gate --lean` before launch. Check each deployed node with the
template's real lint and test scripts; quick evidence is a pre-check, never a
substitute for full-mode legs required by the evidence contract. The gate must
actually exercise its claims, tools, wiki roots, and Lean obligations. A no-op
gate is a defective seed.

Configure every campaign root as local before work starts, and verify that
children inherit that setting. Fractal normally pushes node commits unless local
mode is set. A local pre-push backstop can reinforce the boundary but is not a
substitute for configuring it. Publication of reviewed `main` or a clean
contribution branch is a separate, authorized action; see [[runtime|runtime]].

## Ownership and decomposition

Split a large problem into necessary pieces when all pieces must land, or into
alternative routes when one successful route suffices. A parent may combine both
patterns, but keeps responsibility for its own mathematical problem and the
integration. No parent exists merely to pass its entire mission downward.

Give siblings disjoint authored surfaces and name the parent's reconciliation
work explicitly. Generated ledgers and index rows remain shared outputs: their
conflicts are resolved by regeneration from the merged source, not treated as
ownership violations. A commission names source files as edit sites and
generated views as verification sites.

Width preferences operate inside the descendant allowance. When the cap cannot
support one worker per item, group a coherent family while keeping each item
accounted for. A manager carries at most two completed, ungraded child intakes
before spawning again. Grading and integration are part of the cost of a wave.

One seat at a time may receive the exceptional long-lived ownership of a hard
problem across iterations, assessed against pre-registered milestones instead of
per-iteration output. The captain reviews it every iteration: continue,
redirect, or end. That charter lasts three days and may be renewed with a
recorded reason. Other seats file each cycle under their role's contract.

At a declared breakthrough path, a second team can be funded within authority
for a genuinely distinct angle. Record why its potential value merits the
duplication and keep ideas flowing between teams. Do not order two teams onto
the same angle. Deliberately cross-subscribed builder/skeptic pairs are research
collaborators, not independent verifiers; verifier isolation is structural.

If a campaign uses named doors, set each mathematical bar before pricing the
work. Give one node ownership of each door and assess it against its own bar,
not a competition between siblings. The corpus's approach vocabulary remains
optional: receiving money does not turn a research note into another class of
mathematical object. The useful question, bar, obstruction, and result can live
in the corpus; grants and assignments remain private.

## Resources and work cadence

Price each child's cap explicitly from the parent's available envelope and the
role's formula. A child's required cap does not inherit as a number. Keep
integration, closeout, and reserve headroom before spawning, and re-price a
commission when its scope grows. Prefer a generous whole-work allowance to a
series of small extensions.

Harness spend is per-run. Retain the accumulated costs relevant to the
authorized campaign in private accounting, and price a continuation from its
remaining allowance. Do not add lifetime accounting to the harness or carry
balances in committed documentation. Read the installed harness's restart and
cap semantics before configuring a continuation.

Scout tranches cover at least four whole priced iterations at the observed cost,
with a closeout allowance where applicable. Keep a scout funded while its parent
continues to require its work, or explicitly revise that scope; do not let it
silently disappear at its cap. The paced scouting cadence is defined in
[[nodes/scout/_index|the scout charter]].

Managers assess subtree commitments at 50% and 75% of their envelope; the
captain chooses re-pricing or wind-down at 80% of a lane's cap. Price backward
from orderly closeout. A pending sponsor funding decision is not pre-empted by
quietly re-arming that same lane. A necessary bridge for already committed work
requires existing discretion and a privately recorded justification.

Reserve and contingent grants keep their declared purpose. A reallocation,
bounty, or breakthrough surge draws only on the authority supplied for that run.
Every gated grant has an owner and a review date in the private directive
record, so neither its release condition nor its next review is forgotten.
Bounties, when authorized, are a captain-maintained operational lever: nodes may
propose targets, and an independently verified result can earn an ordinary cap
increase. No bounty board or budget ledger belongs in the public corpus.

The authoritative model and effort pins live in the tracked templates and are
explained by [[nodes/steps|steps]]. Change those pins as deliberate template
revisions between campaigns, then verify deployment; do not retune active nodes
independently. Model comparison is an incidental observation of ordinary work,
not a separately commissioned experiment charged to a research lane.

Detached attack seats are designed for long work. The crew's three ATTACK seats,
the scout's EXPERIMENT, and the steward's EXECUTE have a 30-minute floor; extend
toward roughly two hours where the node exercises good discretion. Repeated
timeouts require diagnosis, not a reflex toward tiny turns. A commission-bounded
steward still receives room for its whole task. Size non-attack seats according
to their work. The runbook's stall threshold must exceed the corresponding step
timeout.

Quiet inside a long detached seat is normal. Silence across iteration boundaries
is not: every node files the role's brief cost-and-status update at COMMIT and
reads its inbox at its communication seat. Managers should be interviewed after
REVIEW when a consequential judgment needs examination; any additional interview
resources follow the actual run's accounting policy.

## Verification economy

Mathematical tiers and admissible warrants are `wiki/anatomy.md`'s law.
[[nodes/verify|Verifier operation]] describes independent passes. No spending
policy changes what a result may claim.

Routine products that nothing else consumes receive one internal check rather
than two. Load-bearing products and results entering independent verification
retain the full pipeline; the responsible operator records that classification
for the cycle.

The campaign's verification economy reserves fleet verification spending for an
explicit candidate chain to a named breakthrough. The owning lane writes the
chain precisely and the captain certifies it in private run records before
commissioning paid verification. A narrow check of one unverified link in an
otherwise complete chain can be included explicitly as an exception within that
policy. A general-purpose verification pool is not implied by this manual.

The mathematical chain and its actual warrants belong with the research and
claims. The financial certification does not. Captain-side fresh-context reads
can help decide whether to launch, where separately authorized; they confer no
tier merely by occurring. Only a completed verification meeting the corpus law
can support promotion.

Two independent fresh-context whole-statement cycles returning refutation-failed
are the audit ceiling. A grading or countersign closes its cycle; it is not
another independent cycle. Further confirmation goes to Lean formalization and
non-author statement fidelity rather than a third repeat audit. Repairs, new
claims, and materially changed statements receive the verification their own
scope requires. Read the exact target and earlier verdicts before counting
cycles.

Load-bearing breakthrough results without an independent adversarial pass get a
pass from a different model family than their author; record the serving model
with the verdict under the warrant contract. Independence of context and charge
still matters: a different model name alone is insufficient.

An independently surviving mechanism can justify a proposal for concentration or
a parallel wave of verification, formalization, and hostile stress. Execute only
what the current mandate authorizes. Two cycles trigger a decision, not a new
budget grant. A fleet-wide redirect needs the sponsor's approval unless the
applicable mandate already delegates it, including any stated endgame exception.

Audit the grading process as well as its positive results. Where authorized,
sample "nothing found" reports and compare missed discoveries with mistaken
kills. Such process evaluation is distinct from a mathematical warrant and its
raw reports remain private. Preserve a reusable improvement to the procedure,
not a committed campaign scorecard.

## Final deployment checks

Before starting a node, verify its rendered seed against the template, the
required morale and context pointers, its actual mission authority, the
reachable inputs, the owned surfaces, caps, and the role's completion condition.
Apply [[nodes/node_authoring|the full authoring checks]], including source-only
edit lists, probe-versus-grave reconciliation, and any explicit exception to an
empty-diff requirement. The operator independently checks again when the node
becomes active, as [[runbook|the heartbeat]] describes.

Allocate claim IDs by inspecting the live generated `collatz/lemmas.md` and
coordinating concurrent reservations privately. IDs are immutable and never
reused. For a fleet, size blocks to its width, give a front at least twenty IDs,
and request the next block before four-fifths is consumed. This implements the
neutral identity law; it is not required for a contributor working without
Fractal.

Keep explicit constraints in the mission. In particular, this integration's
campaigns do not solicit outside mathematicians or buy outside review; an
external communication requires the sponsor's authorization. A paper is a
separate commission, not an automatic output of a promising run.

Arm the heartbeat before the first spawn. A campaign with no working observation
and recovery path is not ready to launch, even when its mathematical dockets are
excellent. After the one-lane proof of the environment, follow
[[runbook|the runbook]] for the wider launch, monitoring, and closeout.
