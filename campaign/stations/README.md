# stations

Reusable templates for `fractal node init --template=campaign/stations/<kind>`.
A station defines a role and a useful default workflow; a node is a launched
instance. See [role selection](../guides/stations.md) and
[commissioning](../guides/commissioning.md) for the operating procedure.

| Station | Purpose | Default steps |
| --- | --- | --- |
| [admiral](admiral/README.md) | Direct and integrate research. | PREPARE, PLAN, DIRECT, INTEGRATE, CHALLENGE, RESOLVE, COMMIT |
| [scout](scout/README.md) | Discover and probe routes. | PREPARE, PLAN, SURVEY, PROBE, INTEGRATE, CHALLENGE, SYNTHESIZE, COMMIT |
| [crew](crew/README.md) | Sustain an attack. | PREPARE, PLAN, INVADE, ATTACK, INTEGRATE, CHALLENGE, RESOLVE, COMMIT |
| [surveyor](surveyor/README.md) | Independently examine a subject or grade a separate report. | PREPARE, PLAN, EXAMINE, REPORT, COMMIT |
| [shipwright](shipwright/README.md) | Construct a faithful Lean implementation. | PREPARE, TRANSLATE, PLAN, FORMALIZE, INTEGRATE, CHALLENGE, REVISE, COMMIT |
| [engineer](engineer/README.md) | Build computational instruments or execute exact checks. | PREPARE, SPECIFY, PLAN, BUILD, INTEGRATE, EXERCISE, RUN, CHALLENGE, REVISE, COMMIT |

Dedicated formalization is a Shipwright assignment after independent examination
of the argument being encoded, without a mandatory tier-promotion queue.
Shipwright can own supporting generators and checker engineering. Attackers may
use Lean and computation earlier when they advance discovery.
Surveyors are commissioned for consequential uncertainty, never automatically
when an attacker shares a result, closes a gap, or completes an iteration.

## One commission

Each station requires one string named `commission`. Supply it as a top-level
key in a private TOML values file, without a `[values]` header. It states the
actual target, context and input paths, write scope, resources, delegation and
commit authority, and useful completion condition. A review commission also
specifies its exact frozen subject, allowed reads, private output path, review
scope, and independence exclusions. See the
[verification contract](../../wiki/verification.md).

Use a multiline literal string for prose:

```toml
commission = '''
<The actual assignment and its authority, inputs, limits, and result.>
'''
```

Actual values belong in ignored `tmp/` or external storage. Supply engine caps
as explicit CLI flags; prose does not configure or enlarge them. All node presets
use Codex, `gpt-6-astra`, `max`, and no descendants until the parent grants an
allowance. Initialize every node with `--local`; the preset cannot set this flag.
Sol max may replace the whole Surveyor assignment when appropriate.

Station configs explicitly set `detached: false`. Step frontmatter omits
`detached` for continuous work and uses `detached: true` for exceptions.
Ordinary research PLAN and CHALLENGE steps explicitly select Claude,
`claude-fable-5-1`, `xhigh`, and inherit continuous context. Crew also includes a
removable Fable INVADE for an actual opening attack before Astra continues.
All retained Fable steps share
one Claude session within the iteration; Astra has its own continuous session.
Shipwright and Engineer use Fable for PLAN only; their detached CHALLENGE inherits
Astra. Surveyor keeps one isolated continuous worker.
A node model override changes inherited steps, not explicit step overrides.
Inspect the complete effective routing and actual instruction sources.

Fractal renders Jinja once: commission text containing braces remains literal.
Its recorded `_template.toml` retains the source revision, selection, and
resolved values in private node state. No populated commission is a template
default.

## Adapt the supplied chain

Parents start with the complete source and apply the station README's exact
exclusion recipes before launch or while fully stopped. Supported cuts need no
rewritten successor prompts: the remaining source owns the required duties and
handles optional outputs. Keep PREPARE and COMMIT. Remove child INTEGRATE only
with no existing children, outstanding returns, or permission to create them.
Individual cuts are not a promise that every combination is meaningful.

Advice is internal collaboration and confers no independent tier.
Astra consumes its actual current artifacts, then continues substantive work in
RESOLVE, SYNTHESIZE, or REVISE. An omitted adviser, incomplete return, and old
report are different facts. Unresolved previous criticism remains relevant even
after its producing step is removed. Continuous steps share context per agent
within an iteration; private continuation carries the frontier across iterations.

Use exact paths with `--exclude`, such as crew's `steps/05-CHALLENGE.md`; these are not
globs. Do not exclude the whole steps directory: fallback steps may then seed.
Avoid live or paused sequence edits. `reseed` preserves NODE, config, and memory
and does not delete extra files. A substantially different contract should use
a fresh node. See [template maintenance](../guides/templates.md).

## Check the deployed instructions

Commit template changes before seeding. Inspect `fractal node diff <name>` and
the actual deployed file inventory, including unexpected extras. These templates
keep the harness's native instructions. Each NODE explicitly requires the shared
repository guidance from its own Collatz worktree; every detached advisory step
reaffirms that reading in its fresh context. Neither automatic discovery of a
nested AGENTS file nor an owner's earlier reading supplies that context. These
templates assume project `.`.

The shared documents live outside the individual template bundle. Selecting a
template at another revision does not select that revision's repository guidance.
Confirm the required files exist and have the intended contents at the child's
fork; record both repository and template revisions in private launch records.
`node diff` alone does not validate those files. Inspect effective provider
settings for inherited instruction overrides as well as template configuration.
When migrating from a replacement prompt, use fresh Codex sessions: a resumed
session can retain its earlier base instructions.

Codex presets disable approval prompts and memories, enable experimental context
management and multi-agent v2, and cap concurrent threads at eight per session.
This harness limit is separate from Fractal child caps and commission resources.
Codex configuration does not configure Claude. Inspect each provider's deployed
settings and full model/effort tuple. PLAN and CHALLENGE restrict their actions to
private advice and scratch; Crew INVADE permits commissioned mathematical
edits. Resuming a session does not carry a previous step's action grant into the
current step. Fable availability is a launch check,
not established by an Astra boot or successful template rendering.

An exhausted advisory failure stops the rest of that iteration; it does not
automatically fall through to Astra. Preserve partial work and have the parent
repair routing or prune at a fully stopped boundary before continuation. See
[operations](../guides/operations.md) for failure and completion handling.

Setup checks dependencies already installed in the launch environment. It does
not retarget shared editable installs. The lint hook runs `tools gate --lean`
against the node's own tools source. During an authorized Fractal commit, this
hook supplies the required mechanical battery. Regenerate affected views and run
relevant claim evidence before committing, then inspect the hook result and any
formatter rewrites. Resolve failures and rerun checks affected by subsequent
changes. Use `bash "$NODE_DIR/scripts/test.sh"` when validation is needed without
a commit; it invokes the same battery. Required claim evidence remains separate
and runs when relevant to the final mathematical changes.

The pre-commit formatter excludes this template tree to preserve deployed
prompt formatting. Parent inspection and the repository gate remain required.
