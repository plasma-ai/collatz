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
`--template=fractal/stations/crew@REF` selects another committed source. Editing
the working tree does not change what init deploys. A template's `config.json`
marks the folder as a template; its `NODE.md`, `steps/`, `scripts/`, `skills/`,
and `agents/` define the available deployment surfaces. Its README describes the
input contract. Keep required inputs required instead of supplying placeholder
defaults that merely satisfy the renderer.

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

The stations' Codex configuration loads the shared
[math prompt](../prompts/math.md) from the node's own repository worktree. Its
relative `model_instructions_file` resolves from the deployed agent config;
check that the resolved file exists and contains the intended instructions.
These stations assume the repository-root project `.`; a different project
layout needs a validated instruction path. Selecting a station with `@REF` does
not select the repository revision of that shared file. Inspect and record both
template and child repository revisions privately; `node diff` checks the config
pointer, not the target prompt's content. A compatible source refresh therefore
includes any needed repository update at the stopped boundary.

## Complete default chains and opt-outs

Use the station's source as the exact sequence and model configuration. The
default chains cover these jobs:

| Station  | Work sequence                                                                       | Normal simplification                                                                    |
| -------- | ----------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Admiral  | Orient, direct research, integrate returns, close the iteration.                    | A one-worker task can use crew directly.                                                 |
| Scout    | Orient, survey routes, run useful probes, synthesize and close.                     | Remove the probe step for a source-only or analytic survey.                              |
| Crew     | Orient, sustain the attack, integrate child returns, take a fresh challenge, close. | Remove child integration for a leaf; remove the challenge when its added value is small. |
| Surveyor | Establish the frozen boundary, examine the commissioned subject, deliver and close. | Narrow the subject and work, retaining the audit contract when a tier is sought.         |

Parents start with these chains and prune through explicit opt-outs before
launch or while fully stopped. At init, use the station README's exact
`--exclude` paths so the trim is recorded. Before removing a step, identify
every later reader of its output and supply or remove that dependency. A leaf
still integrates its own work and checks the final artifact. Removing a fresh
challenge does not remove ordinary author checks; adding one does not create
independent verification.

Positive child allowances permit only the bounded probes in the commission. They
do not silently change crew into a manager, authorize an audit, or permit
recursive expansion. The parent retains supervision and intake obligations. An
audit, grading assignment, or dedicated formalization is a separate commission
when it is warranted, using the appropriate [[stations|station]].

## Step boundaries and sustained work

Step files have consistent-width numeric prefixes and run in filename order. The
loop discovers them and loads metadata at iteration start; prompt bodies may be
read later. Editing live files can therefore combine an old sequence or model
choice with a new body. Parent control at a stopped boundary is an integration
rule even though the engine exposes stronger mutation tools. Nodes do not
rewrite their own steering files.

Continuous steps share the main session within an iteration. A detached step
starts a separate agent invocation; it does not by itself establish scientific
independence or promise that work will survive its launcher. The main session
resets across iterations, so sustained attack requires a concise private
checkpoint of the actual frontier and its supporting artifacts. Avoid forced
reorientation or a new method merely because an iteration ended.

A dispatch brief names the question, applicable inputs and conventions, allowed
writes, expected artifact, consumer, and acceptance test. Results crossing
contexts need readable on-disk artifacts, not a claim that another session
remembers them. Check inherited assertions before extending them and retain all
qualifications. Preparation records meaningful deltas and unresolved conflicts;
the next decision-maker checks them against the actual changes.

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
or changed input contract. Preserve its predecessor's useful results and
unfinished work. For a compatible source refresh:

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
configuration. `node diff` compares recorded template outputs and can omit
unexpected extra files; inspect the inventory separately.

To follow a moved source, the supported re-point form is
`fractal node reseed NODE --template=fractal/stations/STATION@REF`. It preserves
the same surfaces and selection limitations. Do not use `--force` to bypass the
stopped-boundary policy. A subject change during independent review needs a
reissued commission and fresh independence assessment, never a silent reseed.

## Validate what will actually run

Check source syntax, all includes, required inputs, output selections, rendered
charter and step text, agent configuration and loaded instruction file, actual
model/effort overrides, scripts, and inherited mode instructions (including
CONTINUE and RESUME). Mode text must respect the same frozen subjects and read
boundaries. A required unavailable skill is a preflight failure; inspect the
installed tool before inventing an alternative interface. For maintained
outputs, exercise the real consumer format and smallest valid input as well as
the intended case. A declared gate must actually run its work and fail on
relevant bad inputs; it cannot simply parse cached success output.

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
