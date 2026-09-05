# stations

Reusable templates for `fractal node init --template=fractal/stations/<kind>`.
A station defines a role and a useful default workflow; a node is a launched
instance. See [role selection](../guides/stations.md) and
[commissioning](../guides/commissioning.md) for the operating procedure.

| Station | Purpose | Default steps |
| --- | --- | --- |
| `admiral` | Direct and integrate research. | ORIENT, DIRECT, INTEGRATE, CLOSE |
| `scout` | Discover and probe routes. | ORIENT, SURVEY, PROBE, CLOSE |
| `crew` | Sustain an attack. | ORIENT, ATTACK, INTEGRATE, CHALLENGE, CLOSE |
| `surveyor` | Independently examine a subject or grade a separate report. | ORIENT, EXAMINE, CLOSE |

Formalization is a separately commissioned crew assignment after mathematical
verification. Attackers may use Lean earlier when it advances discovery.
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
as explicit CLI flags; prose does not configure or enlarge them. All presets
use Codex, `gpt-6-astra`, `max`, and no descendants until the parent grants an allowance.
Initialize every node with `--local`; the template preset cannot set this flag. Sol max may be selected for an appropriate review.
Step frontmatter inherits node routing, so a node model override takes effect.

Fractal renders Jinja once: commission text containing braces remains literal.
Its recorded `_template.toml` retains the source revision, selection, and
resolved values in private node state. No populated commission is a template
default.

## Adapt the supplied chain

Parents may prune steps before launch, or revise a stopped node. For example,
omit crew integration when there are no children, remove a redundant author-side
challenge, or omit a scout's separate probe when the survey itself answers the
question. Inspect the remaining sequence and ensure it still completes the
commission. A removed step must not leave an assumed output behind.

Crew CHALLENGE runs detached in a fresh context. It is author-side scrutiny and
confers no independent tier. Other steps share context within an iteration;
Fractal starts a new context at the next iteration, so private continuation
notes carry the ongoing attack across that boundary.

Use exact paths with `--exclude`, such as `steps/03-CHALLENGE.md`; these are not
globs. Do not exclude the whole steps directory: fallback steps may then seed.
Avoid live or paused sequence edits. `reseed` preserves NODE, config, and memory
and does not delete extra files. A substantially different contract should use
a fresh node. See [template maintenance](../guides/templates.md).

## Check the deployed instructions

Commit template changes before seeding. Inspect `fractal node diff <name>` and
the actual deployed file inventory, including unexpected extras. The shared
[math prompt](../prompts/math.md) is read from the node's own Collatz checkout:
the deployed Codex configuration resolves it relative to
`<worktree>/.fractal/<branch>/.codex`. These templates assume project `.`.

The shared prompt is outside the individual template bundle. Selecting a
template at another revision does not select that revision's math prompt.
Confirm the prompt exists and has the intended contents at the child's fork;
record both repository and template revisions in private launch records.
`node diff` alone does not validate this file. The Codex setting replaces its
built-in base instructions; repository AGENTS instructions still apply.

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
