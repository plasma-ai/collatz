# stations

Reusable templates for `fractal node init --template=campaign/stations/<kind>`.
A station defines a role and a superset of steps; a node is a launched instance
that keeps the station's core steps and the optional modules its commission
needs. See [role selection](../guides/stations.md) and
[commissioning](../guides/commissioning.md) for the operating procedure.

| Station | Purpose | Core steps | Optional modules |
| --- | --- | --- | --- |
| [admiral](admiral/README.md) | Own a combined research decision and its interfaces. | PREPARE, ATTACK, MANAGE, COMMIT | PLAN, INTEGRATE, CHALLENGE, RESOLVE |
| [scout](scout/README.md) | Establish a supported research choice, source finding, or precise obstruction. | PREPARE, EXPLORE, COMMIT | PLAN, MANAGE, INTEGRATE, CHALLENGE, RESOLVE |
| [crew](crew/README.md) | Sustain an argument and improve its editable sketch. | PREPARE, ATTACK, COMMIT | PLAN, ADVANCE, MANAGE, INTEGRATE, CHALLENGE, RESOLVE |
| [surveyor](surveyor/README.md) | Independently examine a subject or grade a separate report. | PREPARE, ATTACK, COMMIT | None |
| [shipwright](shipwright/README.md) | Construct a faithful Lean implementation. | PREPARE, WORK, COMMIT | PLAN, MANAGE, INTEGRATE, CHALLENGE, RESOLVE |
| [engineer](engineer/README.md) | Build computational instruments or execute exact checks. | PREPARE, WORK, COMMIT | PLAN, MANAGE, INTEGRATE, CHALLENGE, RESOLVE |
| [librarian](librarian/README.md) | Maintain source holdings and canonical extractions with exact provenance and scoped read status. | PREPARE, INVENTORY, EXTRACT, INTEGRATE, COMMIT | None |

Dedicated formalization is a Shipwright assignment after independent examination
of the argument being encoded, without a mandatory tier-promotion queue.
Shipwright can own supporting generators and checker engineering. Attackers may
use computation earlier when it advances discovery, and Lean when the
commission allows it. Surveyors are
commissioned for consequential uncertainty, never automatically when an attacker
shares a result, closes a gap, or completes an iteration.

## One commission

Each station requires one string named `commission`. Supply it as a top-level
key in a private TOML values file, without a `[values]` header. It states the
actual target, context and input paths, write scope, resources, delegation and
commit authority, and useful completion condition. Scope questions travel the
clarification route in the charter's Rules block; the commission names the
parent contact. A review commission also specifies its exact frozen subject,
allowed reads, private output path, review scope, and independence exclusions.
See the [verification contract](../../docs/verification.md).

Use a multiline literal string for prose:

```toml
commission = '''
<The actual assignment and its authority, inputs, limits, and result.>
'''
```

Actual values belong in ignored `tmp/` or external storage. Supply engine caps
as explicit CLI flags; prose does not configure or enlarge them. All node
presets use Codex, `gpt-6-astra`, `max`, `sync: false`, a node step ceiling, and
zero descendant caps. Librarian permits no delegation; other author stations
need an explicit parent allowance before delegating. Initialize every node with
`--local`; the preset cannot set this flag. The surveyor also needs `--pin`: its
charter carries a column-zero `pin: {{ pin }}` line that init renders from the
flag and validates, so a missing or stale pin fails before any spend.

The one template default is `work_timeout = "6h"` in `_template.toml`, the
ceiling on the main step (ATTACK in crew, surveyor and admiral, EXPLORE in scout, WORK in engineer and shipwright, EXTRACT in librarian), INTEGRATE, RESOLVE, crew's ADVANCE, and librarian's
INVENTORY. Adjust it under the commission with, for example,
`--set 'work_timeout="4h"'`. The other steps use the preset node
`step_timeout = "2h"` or the actual `--step-timeout` override.
At those defaults, the six PREPARE/main step/COMMIT cores sum to 10h, and admiral's
core with MANAGE to 12h; the full admiral, scout, engineer, and shipwright
chains sum to 28h, crew to 34h, and surveyor to 10h. Librarian's five-step
core sums to 22h: three substantive
steps at 6h and PREPARE and COMMIT at 2h. These are possible ceiling sums, not
expected runtimes or spending allowances; run and iteration limits still cap
every step. Size actual allowances under the
[cost guidance](../guides/commissioning.md). No populated commission is a
template default. Fractal renders Jinja once: commission text containing
braces remains literal. The node's recorded `_template.toml` retains the source
revision, selection, and resolved values in private node state.

## Routing

Astra (Codex, `gpt-6-astra`, `max`) is the main owner in every station, and the
node agent is never overridden in the five mixed stations. Fable
(`claude-fable-5-1`) is pinned at `max` on PLAN in all five mixed stations, and
Opus 5.5 (`claude-opus-5-5`) is pinned at `max` on crew's ADVANCE and on the
research CHALLENGE of admiral, scout, and crew; both pins live in step
frontmatter only. The pinned Claude steps of an iteration share one Claude
session: the harness passes the model on every launch and resumes the session
for continuous steps, so a Fable PLAN and an Opus 5.5 ADVANCE or CHALLENGE share
the session with the model switched per step. The main step runs as Astra in a fresh
thread (`detached: true`) in all five mixed stations, reading PREPARE's handoff
note and a short step-specific list; the closing steps resume PREPARE's session
and read the main step's checkpoint rewrite and artifacts. Shipwright and engineer also
run CHALLENGE as Astra in a fresh thread with a short step-specific reading
list. The surveyor runs every step on the node route. Librarian keeps one
continuous Codex session within each iteration, with explicit `effort: high` in
all five steps over its Astra/max node preset; it has no pinned Claude or
detached step.

A node `--model` or `--effort` override moves only the unpinned Astra settings,
so a bounded node may launch with `--effort=high`; librarian's explicit step
effort remains high under either a max or high node effort. Keep librarian on
its Codex/Astra route. A node `--agent` override is unsupported on the mixed
stations because it would fold the pinned Claude steps into the owner's
Claude session. The one sanctioned agent override is the whole-node Fable
surveyor, `--agent=claude --model=claude-fable-5-1 --effort=xhigh` (or `max`),
chosen per commission when a different reviewer profile is wanted. Claude
availability is a launch check: `setup.sh` requires the binary of every agent a
deployed step names, and successful Astra startup proves nothing about Claude.

## Compose the chain

The five mixed stations are supersets whose optional modules are selected for
the commission. Surveyor and librarian retain their complete cores. Each README
lists its steps with their route, ceiling, module status, keep-when test, and
exact exclusion flag, then per-step guidance (what the step buys, when to keep
it, when it is dead weight, and its price), then worked recipes named for the
commission shape. A parent reads [children](../guides/children.md) before
composing a child. The selection procedure and the module table across all
seven stations live in [commissioning](../guides/commissioning.md): keep the
core steps, answer each optional module's keep-when test from the commission,
and append `--exclude=steps/NN-NAME.md` for every module dropped.

Exclusions are exact template-relative paths, such as crew's
`--exclude=steps/06-CHALLENGE.md`, never globs. Do not exclude the whole steps
directory: the package fallback steps may then seed. The main step owns the complete
ordinary product, including its construction, interpretation, checks, and
reporting; it consumes applicable advice and early intake. Keep CHALLENGE and
RESOLVE together for a named consequential concern, or exclude both. Crew's
ADVANCE can stand without PLAN or RESOLVE. MANAGE follows the main step at the node
ceiling and owns the children's commissions, launch, census, supervision, and
dispositions; it is core on admiral and optional elsewhere; where optional,
MANAGE kept requires INTEGRATE kept, and a positive child grant with MANAGE
excluded is an error. INTEGRATE owns the semantic composition and affected
checks of its selected returns. An unresolved finding from an earlier
iteration survives removal of the step that raised it. Compose before launch
or at a fully stopped boundary; see
[templates](../guides/templates.md) for changing a deployed node. A source step
inventory change or renumbering requires fresh init: reseed can leave obsolete
same-width filenames alongside the new chain.

Librarian keeps `00-PREPARE`, `01-INVENTORY`, `02-EXTRACT`, `03-INTEGRATE`,
and `04-COMMIT`, with no exclusions or delegation. INVENTORY includes permitted
acquisition, EXTRACT owns source-faithful canonical result pages, and INTEGRATE
owns source digests, read status, links, and the checked candidate even when
there are no child returns. COMMIT freezes the final checked bytes. The parent
then commissions a separate Surveyor/Astra max focused statement-fidelity pass,
handles bounded repair and recheck, and performs intake under the
[handoff contract](../guides/commissioning.md#librarian-fidelity-handoff).
This checks extraction fidelity, confers no tier or full-proof verification,
and creates no audit trigger for ordinary reuse. For librarian work, Fable is
available only through a parent commission on a concrete unresolved dispute.

## Check the deployed instructions

Commit template changes before seeding: init reads the template at the child's
fork commit, not from the working tree. Inspect `fractal node diff <name>` and
the deployed file inventory. Exit 0 means the recorded template outputs match;
skills seeded from the Fractal package are expected in the inventory even though
the stations ship none, and any other extra file is not. Diff does not judge
mission meaning or changes to the repository guidance the charter names.

Each charter names its role's first-read pages, read from the node's own
worktree, and the pages to open before particular work; the fresh construction
CHALLENGE reads only the list in its own step. Root `AGENTS.md` is loaded by
both harnesses. The shared documents live outside the bundle, so selecting a
template at another revision does not select that revision's guidance: confirm
the named files exist at the child's fork and record both revisions privately.
For surveyor, inspect instruction and environment revisions separately from the
frozen subject pin. Its commissioned read set, isolation, permitted hooks, and
private handoff govern instead of generic intake, messages, or broad gates.
These templates assume project `.`.

Codex presets disable approval prompts and memories and enable experimental
context management; the surveyor's also disables web search. Sub-agents are
enabled for Codex nodes as for Claude nodes: the presets keep both multi-agent
features on, and the engine prices every spawned thread into the step or refuses
the step. This harness setting is separate from Fractal child caps and
commission resources.
`agents/claude/settings.json` carries fast mode, thinking, memory, permissions,
and environment for the pinned Claude steps and no model or effort: the
frontmatter pin is the only route; the surveyor's adds deny rules for the listed
process-listing and pattern-kill command forms in its Claude route. Codex
configuration does not configure Claude, so inspect each provider's deployed
settings and the full model and effort tuple of every retained step.

After a Codex step, compare the node's `.codex/config.toml` with its accepted
pre-start deployed configuration. A single appended project-trust stanza may be
accounted for when observed: both files must parse as TOML, the original bytes
must remain an intact prefix, and the only new parsed leaf must be
`projects."<inspected project root>".trust_level = "trusted"`. Match the literal
inspected project key; do not substitute a worktree path or symlink spelling.
`<inspected project root>` is the clone root, the Git main worktree that owns
the node's linked worktree; an append keyed to any other path is drift to
investigate. Every other parsed value must match. Verify effective routing,
effort, features, approval policy and caps against the accepted launch: project
trust can enable project-local settings, as described in the
[reference](https://learn.chatgpt.com/docs/config-file/config-reference).

Keep the before/after hashes and observed difference privately. Do not assume
this append occurs or attribute its writer or time without a trace. This
exception authorizes no configuration write. Investigate other drift under the
commissioned operating boundary; a frozen review retains its stricter
[input and stop rules](../guides/verification.md).

## Scripts

`setup.sh` checks host `uv`, `git`, `lake`, and the binary of every agent named
by a deployed step's `agent:` line, then prepares that worktree's own `.venv`
with `uv sync --group test --group lint --group type`. Each new worktree needs
this preparation; never clone `.venv` between worktrees. Lean cache preparation
is separate: setup warns when `lean/.lake` is cold, while admiral and shipwright
fetch the mathlib cache. See [commissioning](../guides/commissioning.md) for the
accepted Fractal environment and the target-local Python/import checks.

The scripts enter the target worktree, clear `VIRTUAL_ENV`, `UV_PROJECT`,
`UV_PROJECT_ENVIRONMENT`, `UV_WORKING_DIR`, and `UV_NO_PROJECT`, and set
`PYTHONPATH` to exactly its root with `export PYTHONPATH="$WORKTREE_DIR"`.
This removes inherited project selection and inherited `PYTHONPATH` entries
before invoking uv, so `tools` resolves to this worktree's package and no
inherited entry shadows a standard-library module such as `typing`.
The Python import remains `tools`; the CLI is `collatz`.

`lint.sh` runs
`uv run --no-sync collatz gate --path . --lean-if-changed --strict`, adding the
Lean leg unless a valid receipt covers the prospective `lean/` inputs, and
failing on any leg skipped for a missing tool. `test.sh` delegates to that lint
hook without a commit; both forward extra arguments to the gate. `validate.sh`
runs `uv run --no-sync collatz gate --path . --lean --strict`, the full battery,
for the parent's `merge --validate` and manual upstream intake; the seven copies
are identical. These gates never synchronize the Python environment or fetch a
missing cache in place. Their Lean leg checks the full build, axiom audit, and
self-test stamp freshness. The validated-tree receipt is a gate convenience and
never an acceptance record; a tier-2 warrant is bound to the Lean tree that its
dated non-author clean gate checked and carries forward over later changes to
the Lean build inputs while the ordinary gate passes and the claim's statement
is unchanged in meaning (`docs/verification.md`). Regenerate affected views with
the target's `uv run --no-sync wiki` and run relevant claim evidence before an
authorized commit; the hook does not run claim evidence.

The pre-commit formatter excludes this template tree to preserve deployed
prompt formatting, and it excludes a node's deployed seed surfaces under
`.fractal/` for the same reason: a node commits its charter, steps, memory
and skills as deployed and never rewrites them, so the hooks must not either.
Parent inspection and the repository gate remain required.
