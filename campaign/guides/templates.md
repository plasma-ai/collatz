---
name: templates
desc: |
  Maintain station sources, understand rendering, values, timeouts, and the
  one-home rule, and validate stopped-node changes without hidden drift.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# templates

***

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

The required station input is `commission`; the surveyor also requires `pin`,
filled by `--pin`. Put reusable instructions in the source and the actual
assignment in a private values file. Literal defaults in the source
`_template.toml`'s `[values]` table are overridden by top-level values from
`--values`, then by `--set`. Each override replaces its whole top-level value.
For example, `--set 'commission="A complete authorized assignment"'` supplies a
TOML string. Values are rendered once as literal data: a supplied string
containing `{{ braces }}` is not evaluated again.

The one real default is `work_timeout = "6h"`. The main step (ATTACK in crew,
surveyor and admiral, EXPLORE in scout, WORK in engineer and shipwright, EXTRACT
in librarian), INTEGRATE, RESOLVE, crew's ADVANCE, and librarian's INVENTORY
carry `timeout: {{ work_timeout }}` in their frontmatter, so
`--set 'work_timeout="4h"'` lowers those ceilings together. Other steps use the
node `step_timeout` preset of 2h or its actual `--step-timeout` override. Steps,
scripts, skills, and agent files are rendered before frontmatter validation, so
a value can drive a ceiling or a route; keep such values few, defaulted only
when the default is real, and recorded in the node's provenance.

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
[repository guidance](../../docs/_index.md); [Campaign AGENTS](../AGENTS.md) and
these guides own the optional workflow. Do not replace the native base through
`model_instructions_file` or duplicate these documents in
`developer_instructions`. Retain the minimal station agent configs: omitting a
config can restore a parent's configuration instead. The Claude settings file
carries permissions, thinking, memory, and environment and no model or effort;
the step frontmatter is the only place a Claude model is pinned, Fable on PLAN
and Opus 5.5 on ADVANCE and CHALLENGE.

The shared `NODE.md` charter is supplied on every step, including the fresh
construction CHALLENGE. Its Reading section names the pages each fresh context
reads first from the node's own worktree and the pages to open before a
particular kind of work; the construction CHALLENGE step carries its own short
list and is carved out of that rule, or the list has no effect. Root `AGENTS.md`
is loaded by both harnesses and is not re-read. Nested AGENTS files are not
assumed to load automatically from the worktree root. Independent examinations
follow their frozen mathematical read set; a general link to research or a
corpus index does not enlarge it.

These stations assume the repository-root project `.`. Read guidance from that
node's own worktree, and check paths when using another project layout.
Selecting a station with `@REF` does not select the repository revision of its
reading material. Inspect and record both template and child repository
revisions privately; `node diff` checks deployed template outputs, not the
contents of every referenced guide. For surveyor, inspect instruction and
environment revisions separately from the subject pin: the pin selects frozen
mathematical inputs, not the checkout's guidance. A compatible refresh includes
any permitted repository update at the stopped boundary.

## One home for each rule

Steps carry only their work and the boundary that changes at that step.
Agent-facing rules (authority, sessions, the checkpoint, notes, standing, homes,
children, machine and time) live once in each charter as a Rules block that is
byte-identical across admiral, scout, crew, shipwright, and engineer; surveyor
and librarian each have their own block. Operator-facing rules (failure
handling, child composition, chain flags, commit mechanics, intake) live once in
these guides: [[children]] owns child composition and [[commissioning]] the
flags. A rule restated in a second place is a defect: fix the home and link to
it. The Context block is byte-identical across the five mixed author stations
and librarian; surveyor adds its frozen subject pin. The closing trailer is
shared by all seven. Every charter reaches every step, so a step never restates
these. Admiral, scout, and crew also share byte-identical Reading and Rules
blocks and the complete PREPARE, MANAGE, INTEGRATE, CHALLENGE, RESOLVE, and
COMMIT files; the deployment gate checks that equality. Their short role
Instructions, Completion Requirements, the main step, and PLAN express different
product defaults without granting different runtime authority. Put conditional
child-commissioning reading in Reading, where the gate inspects its named
inputs.

Every consumer of a note says only that it reads `$NODE_DIR/tmp/plan.md`,
`$NODE_DIR/tmp/challenge.md`, or `$NODE_DIR/tmp/advance.md` against its header
when the producing step is retained. The header fields (iteration reference,
question, input identity, artifact paths, reading taken, status) let a reader
tell an applicable note from a stale one and an excluded producer from a missing
return, so the steps need no case analysis of their own. The reading line
records what was read and how deeply, statement, proof, section, or whole, under
[[research]] "Reading", so over-reading shows in the artifacts.

## Core steps and optional modules

Each station is a superset. Its README carries one table with the columns Step,
Runs as, Ceiling, Module, Keep when, and Exclude, then a Step guidance section
with one entry per step in chain order (an optional step carries the lines Buys,
Keep when, Drop when, and Price, its Keep when equal to its table cell; a core
step carries one line beginning Core), then a Routing paragraph, Recipes named
for the commission shape with exact `--exclude=` lists, and Launch notes only
where the station needs them. The vocabulary is fixed: Runs as is "Astra, node
session", "Astra high, node session", "Fable max, Claude session", "Opus 5.5
max, Claude session", or "Astra, fresh thread"; Ceiling is "node" or
"work_timeout"; Module is "core" or "optional". The selection procedure and the
module table across all seven stations live in [[commissioning]]; the postures
behind the tests live in [[stations]]. Supported recipes supply values and
literal exclusions, plus actual resource flags when they grant children; the
core owns the ordinary product duties.

Admiral, scout, crew, surveyor, shipwright, and engineer keep PREPARE, the main
step, and COMMIT. Surveyor has no optional modules. Preparation may find no
upstream change, and private report delivery may need no project commit; those
outcomes require no artificial work. The main step owns the complete ordinary
product: research and interpretation, computational contract, construction and
promised execution, kernel correspondence and final fidelity checks, or
examination and report with keeper evidence, as appropriate to its station.
Supplied specifications, correspondence, instruments, or certificates must apply
to the actual inputs. A sufficient retained certificate is checked without
repeating its discovery search.

The four stations admiral, scout, engineer, and shipwright have the consecutive
superset `00-PREPARE`, `01-PLAN`, the main step as `02-ATTACK` in admiral,
`02-EXPLORE` in scout and `02-WORK` in engineer and shipwright, `03-MANAGE`,
`04-INTEGRATE`, `05-CHALLENGE`, `06-RESOLVE`, `07-COMMIT`. Crew inserts
`02-ADVANCE`, has its main step as `03-ATTACK`, and numbers the rest through
`08-COMMIT`; surveyor has `00-PREPARE`, `01-ATTACK`, `02-COMMIT`. Librarian has
the all-core chain `00-PREPARE`, `01-INVENTORY`, `02-EXTRACT`, `03-INTEGRATE`,
`04-COMMIT`, with no exclusions or delegation. INVENTORY includes permitted
acquisition, EXTRACT owns canonical source results, and INTEGRATE reconciles
their source records and consumers and prepares the checked extraction
candidate. COMMIT freezes it after final checks and any hook rewrites. Each
basename has the `.md` extension. Keep CHALLENGE and RESOLVE together for a
named consequential concern, or exclude both. PLAN advice and intake alone do
not need RESOLVE; crew's ADVANCE may stand without either PLAN or RESOLVE.
ATTACK consumes its construction, and INTEGRATE owns the semantic composition
and affected checks of its selected returns. Bounded probes do not change a
station's product default or authorize independent review.

In the five mixed stations, MANAGE and INTEGRATE remain whenever children exist,
are permitted, or returns are pending, and admiral keeps MANAGE as core; MANAGE
owns the children's commissions, launch, census, supervision, and dispositions
at the node ceiling, and [[operations]] owns INTEGRATE's selection, composition,
and final-owner procedure. Engineer commissions distinguish a preproduction
concern, whose full authorized execution belongs to RESOLVE once warranted, from
an output-dependent concern, which WORK executes first. The station's
[recipes](../stations/engineer/README.md) and [[commissioning]] describe that
selection; accepted changes repeat affected checks and invalidated execution.

Librarian's INTEGRATE is mandatory source-product work even without child
returns. Its separate Surveyor/Astra max focused fidelity pass, bounded repairs
and rechecks, and final intake belong to the parent under
[[commissioning#librarian-fidelity-handoff|the librarian handoff contract]]. Do
not add a named review step to the author loop or treat detachment as
independent review. The author remains a continuous Codex/Astra worker, and
Fable is reserved for parent escalation of a concrete unresolved dispute.

## Steps, timeouts, and sessions

Step files have consistent-width numeric prefixes and run in filename order. The
loop discovers them and loads metadata at iteration start; prompt bodies may be
read later. Editing live files can therefore combine an old sequence or model
choice with a new body. Parent control at a stopped boundary is an integration
rule even though the engine exposes stronger mutation tools. Nodes do not
rewrite their own steering files.

Frontmatter holds only the flat scalars Fractal reads, in the order
`requires_approval`, `agent`, `model`, `effort`, `detached`, `timeout`. Every
step keeps `requires_approval: false`: the line is valid in every mode and
matches the package seed. `detached: false` is omitted instead, because omission
follows the node mode and the station `config.json` already sets it. PLAN adds
`agent: claude`, `model: claude-fable-5-1`, and `effort: max`; crew ADVANCE and
the research CHALLENGE add `agent: claude`, `model: claude-opus-5-5`, and
`effort: max`; the main step in the five mixed stations and the construction
CHALLENGE add `detached: true`. Librarian adds `effort: high` to every step
without an agent, model, or detached override. The main step, INTEGRATE,
RESOLVE, crew's ADVANCE, and librarian's INVENTORY and EXTRACT add
`timeout: {{ work_timeout }}`.

A step's `timeout:` replaces the node `--step-timeout` for that step; the run
and iteration deadlines still cap it. The other steps keep the node ceiling. At
the 6h work and 2h node defaults, each PREPARE/main step/COMMIT core sums to 10h
and admiral's core with MANAGE to 12h; the full four standard chains sum to 28h,
crew to 34h, and surveyor to 10h. Librarian's three substantive steps and two
node-ceiling steps sum to 22h. These are possible ceiling sums, not expected
runtimes or resource grants; [[commissioning]] owns the cost guidance. A ceiling
bounds hangs: a step that reaches it fails; [[operations]] owns failure and
recovery.

Continuous steps share a session per agent within an iteration. Retained pinned
Claude steps share the Claude session even when Astra steps run between them
(the model is set per step), and Astra has its own Codex session; neither
receives the other's conversation, so each handoff reads the actual changed
artifacts. A `detached: true` step gets a fresh session and no extra mode text;
it does not by itself establish scientific independence. The later continuous
steps resume the session the detached step did not join, so a detached main step
hands its result forward through the checkpoint rewrite and the artifacts, and
PREPARE hands its intake to the main step through `$NODE_DIR/tmp/prepare.md`.
Sessions reset at every iteration, so sustained work rides one private
checkpoint, `$MEMORY_DIR/frontier.md`, with the same header fields as the notes:
PREPARE reads it first and the last owner step of the iteration rewrites it. Its
reading line is cumulative, each source read so far with its depth and where the
finding is recorded, so the next iteration re-reads only to go deeper. Reusable
failed approaches, a precise obstruction a fresh session would plausibly retry,
go to the corpus obstruction record; other continuation stays private. Avoid
forced reorientation or a new method merely because an iteration ended.

A dispatch brief names the question, applicable inputs and conventions, allowed
writes, expected artifact, consumer, and acceptance test. Results crossing
contexts need readable on-disk artifacts, not a claim that another session
remembers them. Sequential work shares the node's worktree and needs no merge
between authors. Authority follows the current step even when its session
continues: PLAN and CHALLENGE write only their notes and scratch, ADVANCE
authors the permitted artifacts, and merges and commits stay with the steps that
own them.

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
its allowed read and write set. Generic intake, message reads, broad gates, and
synchronization do not enlarge that set; only commissioned hooks and checks
apply. The parent preserves its report and keeper evidence in their durable
homes before corpus adoption or tier assertion.

## Change a deployed node

Use fresh init for a source step inventory change or renumbering. Reseed leaves
obsolete same-width step files, which can run beside the new chain; recorded
exclusions can also become stale when optional filenames change. Prefer a newly
commissioned node for a new role, materially different subject, or changed input
contract. Preserve its predecessor's useful results and unfinished work. For a
compatible source refresh:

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
Dropping a module from a deployed node therefore means removing its step file at
the stopped boundary; reseed will not do it.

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

Fractal's seed gate runs at every init and reseed that deploys a charter: it
refuses a `NODE.md` without the literal headings `## Instructions` and
`## Completion Requirements`, and a column-zero `pin:` line that is not a commit
hash, does not resolve, or disagrees with `--pin`. Check the rendered charter
against both before relying on a template change.

Keep movable scratch instruments rooted by explicit input paths. Check shared
Python imports against the tree under test. A result described as a check of a
commit needs that commit's clean subject, with overlays accounted for. Use
whitespace-aware searches for wrapped prose when checking that wording was
removed. Generated wiki pages still need meaningful descriptions and bodies; an
empty scaffold is not a completed artifact.

After a reusable template change, validate rendering and relevant scripts,
regenerate and lint all affected wiki roots, and run the repository gates. A
dormant rendering fixture needs no paid launch: clone the repository into
scratch, copy the edited `campaign/` tree in, commit there, run
`fractal init --agent codex` and `fractal node config set local=true`, then
track and commit the inspected setup baseline under [[runtime]] before
`fractal node init` creates one node per station with an inert
`--set 'commission="..."'` and each recipe's exclusion list (the surveyor with
`--pin`, `--blind`, and `--sealed`), and inspect the rendered charter, steps,
and `fractal node diff` without ever starting a node. Sequence these checks with
other authors sharing the checkout because formatter hooks can rewrite their
in-flight files. Launch a live canary only under an explicit task and resource
allowance; report static validation as static validation.
