---
name: templates
desc: |
  Maintain station sources, understand rendering and inheritance, prune
  complete workflows, and validate stopped-node changes without hidden drift.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# templates

The authoritative deployable sources live in [stations/](../stations/README.md).
A **station** is a reusable role and workflow; a **node** is its launched
instance. This guide is for maintaining or tailoring that behavior. Starting an
unchanged station needs [[commissioning]], not every detail on this page.

## Sources, rendering, and inheritance

Fractal reads a template from committed Git content at the child's fork commit.
`--template=campaign/stations/crew@REF` selects another committed source.
Editing the working tree does not change what init deploys. A template's
`config.json` marks the folder as a template; its `NODE.md`, `steps/`,
`scripts/`, `skills/`, and `agents/` define the available deployment surfaces.
Its README describes the input contract. Keep required inputs required instead
of supplying placeholder defaults that merely satisfy the renderer.

The ordinary station input is `commission`. Put reusable instructions in the
source and the actual assignment in a private values file. Literal defaults in
the source `_template.toml`'s `[values]` table are overridden by top-level
values from `--values`, then by `--set`. Each override replaces its whole
top-level value. For example,
`--set 'commission="A complete authorized assignment"'` supplies a TOML string.
Values are rendered once as literal data: a supplied string containing
`{{ braces }}` is not evaluated again.

Jinja includes read only the same committed template bundle. They cannot reach
`../` into a sibling station. Source-only fragments belong outside `steps/`,
commonly in `_partials/`. A prose copy in this guide is not a second prompt
authority.

Output selection and source availability are separate. `--include` and
`--exclude` are repeatable, mutually exclusive lists of template-relative paths,
without globs. Selecting or excluding an output does not prevent another output
from including that file's source. Excluding every output from a surface can
restore the inherited or package fallback; it does not guarantee an empty
surface. Inspect the complete deployed result.

Configuration flags take precedence over station presets, which precede allowed
inheritance and package defaults. Local operation is inherited and latched by a
local parent. Model, agent, provider, agent instruction files, and optionally
inherited surfaces have different rules; read the resolved files rather than
assuming one override changes them all. Budget, iteration, descendant, and
whole-run time allowances are per-node grants and do not inherit as amounts.
`--inherit=steps`, `scripts`, or `skills` conflicts with a template that
supplies the same surface.

The generated node `_template.toml` records the source path and commit,
selection, and all resolved values, including unused values. It is provenance,
not a live connection to the source. Editing a values file does not update an
existing node. Keep the resulting node history private under [[runtime]].

## Repository guidance and native instructions

Stations retain the installed harness's native instructions. Shared guidance
lives in root [AGENTS](../../AGENTS.md) and the
[repository wiki](../../wiki/_index.md); [Campaign AGENTS](../AGENTS.md) and
these guides own the optional workflow. Keep one canonical home for each rule
and use reading links in station sources. Do not replace the native base through
`model_instructions_file` or duplicate these documents in
`developer_instructions`. Retain the minimal station agent configs: omitting a
config can restore a parent's configuration instead.

The shared `NODE.md` charter is supplied on every step, including detached
advice. It explicitly names the required repository reading for that role;
advisory steps reaffirm that reading and retain their own action boundaries.
Nested AGENTS files are not assumed to load automatically from the worktree
root. Root `CLAUDE.md` links to `AGENTS.md`, providing the same entry point for
Claude; another harness needs an equivalent explicit reading instruction.
Independent examinations follow their frozen mathematical read set. A general
link to research or a corpus index does not enlarge it.

These stations assume the repository-root project `.`. Read guidance from that
node's own worktree, and check paths when using another project layout.
Selecting a station with `@REF` does not select the repository revision of its
reading material. Inspect and record both template and child repository
revisions privately; `node diff` checks deployed template outputs, not the
contents of every referenced guide. A compatible refresh includes any needed
repository update at the stopped boundary.

## Complete default chains and opt-outs

Each [station README](../stations/README.md) owns its exact filenames, models,
cut conditions, and complete exclusion commands. Start with its full chain.
Supported recipes require only ordinary commission/configuration values and
exclusions; the remaining prompts already own the necessary duties. A parent
should not need to paste a deleted step into its successor.

| Station    | Default work                                                                        | Common cuts                                                                                                                                           |
| ---------- | ----------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Admiral    | Prepare, plan, direct, integrate, challenge, resolve, commit.                       | Remove advice for fixed choices; keep child intake and mathematical resolution while children exist.                                                  |
| Crew       | Prepare, plan, invade, attack, integrate, challenge, resolve, commit.               | A leaf drops child intake; an established frontier can drop advice and Fable's opening attack. A tiny exact repair can also drop separate resolution. |
| Scout      | Prepare, plan, survey, probe, integrate, challenge, synthesize, commit.             | A source-only leaf keeps preparation, survey, synthesis, and delivery.                                                                                |
| Surveyor   | Prepare frozen subject, plan attacks, examine, inspect report, deliver.             | A narrow examination drops separate planning/report steps; EXAMINE and COMMIT still own their duties.                                                 |
| Shipwright | Prepare, translate, plan, formalize, integrate, challenge, revise, commit.          | A short leaf with complete supplied correspondence keeps preparation, formalization, final author/kernel checks, and delivery.                        |
| Engineer   | Prepare, specify, plan, build, integrate, exercise, run, challenge, revise, commit. | Omit building for a supplied instrument, or production RUN for tool-only work; actual consumer checks remain.                                         |

Keep PREPARE and COMMIT in every supported recipe. Preparation may have no
upstream change; private report delivery may have no project commit. Those
outcomes do not require artificial work. Remove child INTEGRATE only when there
are no existing children, pending intake obligations, or permitted new children.
A later child grant invalidates that recipe. Bounded probes never silently turn
a worker into an admiral or authorize independent review.

Keep the stage that does the actual job. Individually useful cuts can conflict:
removing both construction and production is appropriate only when a retained
stage performs the commissioned examination or supplied-artifact check. A
supplied specification, correspondence, or pilot must be applicable to the
actual current inputs. Removing an expensive RUN does not remove ordinary
execution of a tool or checker. Do not replay a discovery search when its
retained sufficient certificate answers the question.

Crew's INVADE is actual Fable authorship before Astra ATTACK. Retain it when
another construction or derivation could open the current route; remove it when
Astra already has a productive next move. PLAN and INVADE can be cut
independently. INVADE can start from the commission and current sketch without
PLAN; PLAN can advise Astra directly without INVADE. Preserve useful earlier
work when cutting a producer. Keep ATTACK and reserve substantive Astra work
after the handoff. INVADE advances the current frontier on each retained
iteration, without repeating an already completed opening.

For research, prune advisory planning when the next useful move is already clear
and challenge when its likely contribution is redundant. Retained advice still
costs an invocation; a brief report need not mean cheap orientation. Neither an
iteration boundary nor an unresolved target requires a fresh strategy, new
literature survey, or repeat of an already answered criticism. A rich source
gives options to remove, not a quota of work to manufacture.

Protect substantive owner work after useful criticism or composition. RESOLVE,
SYNTHESIZE, and REVISE repair the actual product and pursue the opening exposed
by the new input. A tiny exact Crew leaf with no external findings can omit a
separate RESOLVE because ATTACK already reconciles its work and COMMIT checks
its final artifact. Ordinary self-checks never disappear with CHALLENGE and
never become independent verification because that step is present.

Each consumer inspects the deployed inventory and distinguishes an excluded
producer, an applicable complete return, and a stale, partial, or missing return
from a retained producer. Do not manufacture an experiment report or treat
absent criticism as approval. Unresolved prior findings survive a later cut. The
source handles those cases; unusual changes outside documented recipes still
require checking their dependencies before deployment.

## Step boundaries and sustained work

Step files have consistent-width numeric prefixes and run in filename order. The
loop discovers them and loads metadata at iteration start; prompt bodies may be
read later. Editing live files can therefore combine an old sequence or model
choice with a new body. Parent control at a stopped boundary is an integration
rule even though the engine exposes stronger mutation tools. Nodes do not
rewrite their own steering files.

Station `config.json` files explicitly set `detached: false`. In step
frontmatter, omit `detached` for continuous work; write `detached: true` only
for a separate context. Omission follows the node mode, so retain the continuous
node setting for workflows that share context between steps.

Continuous steps share a session per agent within an iteration. A different
model on the same agent is not a new independent context. Retained Fable PLAN,
Crew INVADE, and research CHALLENGE steps share the Claude session even when
Astra steps run between them. Astra has its own Codex session. Neither session
automatically receives the other's conversation; read the actual changed
artifacts at each handoff. A detached step starts a separate agent invocation;
it does not by itself establish scientific independence or promise that work
will survive its launcher. The main session resets across iterations, so
sustained attack requires a concise private checkpoint of the actual frontier
and its supporting artifacts. Avoid forced reorientation or a new method merely
because an iteration ended.

A dispatch brief names the question, applicable inputs and conventions, allowed
writes, expected artifact, consumer, and acceptance test. Results crossing
contexts need readable on-disk artifacts, not a claim that another session
remembers them. Check inherited assertions before extending them and retain all
qualifications. Preparation records meaningful deltas and unresolved conflicts;
the next decision-maker checks them against the actual changes.

The standard advisory returns are `$NODE_DIR/tmp/plan.md` and
`$NODE_DIR/tmp/challenge.md`. They identify `$ITER_REF`, the question, relevant
input identity, artifact paths, and complete or partial status. Bind meaningful
uncommitted inputs to their actual bytes; a Git revision alone misses them.
Astra reads current advice and adjudicates material findings before proceeding.
Crew's INVADE leaves actual mathematical artifacts and a short private
`$NODE_DIR/tmp/invade.md` handoff with the same input identity and status
conventions. Astra reads both, then continues the attack, repairing or replacing
the route when useful. Sequential work shares the node's worktree and needs no
merge between authors.

Every Fable step explicitly reads its charter's required repository guidance
from its own worktree. Inspect each agent's deployed settings and reading
instructions; a Codex setting does not configure Claude. PLAN and CHALLENGE
restrict writes and actions to their private return and scratch. INVADE
explicitly switches to authoring the permitted mathematical artifacts; CHALLENGE
switches back to advice only. A resumed session follows the current phase's
boundaries, not an earlier phase's broader or narrower grant. Merges and commits
remain with the steps that own them.

The runtime can stop an iteration tail after an exhausted advisory failure; it
does not automatically hand failed advice to the next Astra step. A partial
budget return, timeout, and paused invocation have different recovery behavior.
See [[operations]] before continuing or pruning a failed provider route.

Containment wins if an output request conflicts with an explicit write fence:
keep the work inside the allowed surface and report the conflicting path to the
parent. Do not pretend the named artifact was delivered. If checks need to
regenerate files outside the write fence, use an explicitly bounded scratch copy
of the same subject and report what was tested.

The final internal review covers the actual claim-bearing product after
synthesis and corrections. Run relevant author checks after the last writes;
this does not commission an independent audit. A private fingerprint can help
detect subsequent changes, but neither a fingerprint nor a marker proves
mathematical correctness. Surveyor may complete a frozen private handoff within
its allowed read and write set. The parent preserves its report and keeper
evidence in their durable homes before corpus adoption or tier assertion.

## Change a deployed node

Prefer a newly commissioned node for a new role, materially different subject,
or changed input contract. A major chain expansion should use a new node;
recorded exclusions can become stale when optional filenames change. Preserve
its predecessor's useful results and unfinished work. For a compatible source
refresh:

1. Stop the affected node and account for its descendants and partial work. A
   paused run retains an interrupted cursor and is not a safe structural
   migration point. Inspect status, not just a sent stop request.

2. Change and validate the tracked station source. Commit it on the branch from
   which the new source will be read, within applicable authority.

3. From the parent or operator checkout, refresh the stopped node:

   ```sh
   fractal node reseed NODE --ref=REF
   fractal node diff NODE
   ```

4. Inspect the full file inventory, charter, config, provenance, instruction
   files, scripts, and all downstream step dependencies. Run preflight again,
   then continue under the remaining authorized resources.

Reseed adds or overwrites steps, scripts, skills, and agent files. It never
deletes extra files and preserves `NODE.md`, `config.json`, and `memory/`. Bare
reseed uses recorded values. An explicit `--ref` or `--template` adds new
defaults, but every recorded value wins over a changed default. A successful
reseed can therefore leave charter drift, obsolete extra steps, or unchanged
configuration. Stale exclusions may warn without removing a renamed step.
Same-width obsolete steps can coexist with new ones even when malformed or
mixed-width inventories are rejected. `node diff` compares recorded template
outputs and can omit unexpected extra files; inspect the inventory separately.

To follow a moved source, the supported re-point form is
`fractal node reseed NODE --template=campaign/stations/STATION@REF`. It
preserves the same surfaces and selection limitations. Do not use `--force` to
bypass the stopped-boundary policy. A subject change during independent review
needs a reissued commission and fresh independence assessment, never a silent
reseed.

When changing instruction architecture, use fresh agent sessions. A resumed
Codex thread can retain its previous custom base even after the override is
removed from its config. Prefer a new node for this migration, with the useful
mathematics and a private continuation brief supplied as inputs. Inspect the
parent's effective config too: seeding can copy a relative instruction file
named by an old parent even when the child's station config no longer uses it.
At a stopped boundary, remove obsolete overrides from the parent before seeding
and inspect the new child's config and file inventory. Source deletion alone
does not migrate a deployed node or an existing session.

## Validate what will actually run

Check source syntax, all includes, required inputs, output selections, rendered
charter and step text, agent configuration and required repository reading,
actual model/effort overrides, scripts, and inherited mode instructions
(including CONTINUE and RESUME). Mode text must respect the same frozen subjects
and read boundaries. A required unavailable skill is a preflight failure;
inspect the installed tool before inventing an alternative interface. For
maintained outputs, exercise the real consumer format and smallest valid input
as well as the intended case. A declared gate must actually run its work and
fail on relevant bad inputs; it cannot simply parse cached success output.

Keep movable scratch instruments rooted by explicit input paths. Check shared
Python imports against the tree under test. A result described as a check of a
commit needs that commit's clean subject, with overlays accounted for. Use
whitespace-aware searches for wrapped prose when checking that wording was
removed. Generated wiki pages still need meaningful descriptions and bodies; an
empty scaffold is not a completed artifact.

After a reusable template change, validate rendering and relevant scripts,
regenerate and lint all affected wiki roots, and run the repository gates.
Sequence these with other authors sharing the checkout because formatter hooks
can rewrite their in-flight files. Launch a live canary only under an explicit
task and resource allowance; report static validation as static validation.
