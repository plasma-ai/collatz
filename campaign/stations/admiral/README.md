# admiral

Own strategy, allocation, child intake, and the combined mathematical argument
for a research effort. The admiral reads and repairs the mathematics itself,
including after advice. Use crew for a single sustained attack. A childless
advisory admiral may reason about a route under a narrow commission without
authority to launch a fleet.

Supply one literal `commission` string through a private TOML values file. It
provides the actual target, reachable inputs, scope, resources, allowed actions,
delegation and commit authority, and deliverable. See [station inputs](../README.md),
[role selection](../../guides/stations.md), and
[commissioning](../../guides/commissioning.md). The source owns workflow duties;
supported pruning needs no replacement workflow pasted into the commission.

## Complete chain

| Ordered step file | Model and context | Ownership |
| --- | --- | --- |
| `steps/00-PREPARE.md` | Inherited Astra max, continuous | Authority, recovery, messages, inspected upstream changes, current frontier. |
| `steps/01-PLAN.md` | Explicit Claude Fable xhigh, continuous | Bounded advice in `$NODE_DIR/tmp/plan.md`. |
| `steps/02-DIRECT.md` | Inherited Astra max, continuous | Assess advice, own strategy and reasoning, delegate within authority. |
| `steps/03-INTEGRATE.md` | Inherited Astra max, continuous | Settled child intake and composition of the parent argument. |
| `steps/04-CHALLENGE.md` | Explicit Claude Fable xhigh, continuous | Bounded internal findings in `$NODE_DIR/tmp/challenge.md`. |
| `steps/05-RESOLVE.md` | Inherited Astra max, continuous | Repair the mathematics and advance useful next links. |
| `steps/06-COMMIT.md` | Inherited Astra max, continuous | Final evidence, late intake, authorized commit and continuation. |

The node preset is `codex` / `gpt-6-astra` / `max`, continuous, with `sync: false`
and zero child limits. PLAN and CHALLENGE explicitly set `agent: claude`,
`model: claude-fable-5-1`, and `effort: xhigh`; they inherit continuous context.
A node routing override affects inherited steps, not these explicit routes. Every step sets
`requires_approval: false`; the actual commission still controls authority.
Being an admiral does not grant children, spending, or publication.

PLAN and CHALLENGE share one Claude context within each iteration, separate
from Astra's. A new iteration starts fresh sessions; private notes preserve
useful continuity. Advisers first read the repository guidance listed in
`NODE.md` from their own worktree, then the current commission, current
artifacts, and relevant private continuation. CHALLENGE rereads actual artifacts
after Astra's work; its conversation is not inherited. Both phases are advisory
only: their writes are the named note and necessary private scratch. Each note
identifies `$ITER_REF`, question, relevant input bytes or revision, artifact paths, and
complete/partial status. The owner reads actual applicable advice and accepts,
repairs, or rejects material findings with reasons before working. A separate
context or model alone grants no independent verification standing.

Check configured and actually served models in preflight. Exhausted Fable failure
stops the remaining iteration tail and may force-save partial work; there is no
automatic same-iteration Astra fallback. The parent preserves partial artifacts
and repairs or prunes at a fully stopped boundary. Readers distinguish excluded,
applicable completed, and retained but stale/partial/missing advice. Removing a
stage never resolves one of its earlier objections.

## Supported deletions

Keep PREPARE and COMMIT in every recipe. DIRECT, INTEGRATE, and RESOLVE also stay
whenever children exist or are permitted, or return obligations remain. Make
cuts before launch or at a fully stopped boundary, preserving partial work. Do
not exclude `NODE.md`, configuration, hooks, or whole surfaces. Inspect the full
deployed inventory; a reseed does not delete obsolete steps. These recipes need
no downstream rewrites and do not promise arbitrary subsets are valid.

| Remove when | Exact repeatable init argument |
| --- | --- |
| The strategic choice is sufficiently fixed and planning advice adds little. | `--exclude steps/01-PLAN.md` |
| The task is childless: no children exist or are permitted and no return obligation remains. | `--exclude steps/03-INTEGRATE.md` |
| The choice and checks are established enough that another internal challenge adds little. | `--exclude steps/04-CHALLENGE.md` |

Append the indicated arguments to the normal authorized init command and its
private values. These four supported chains keep mathematical decision-making
and substantive follow-through in the owner.

**Full research fleet:** PREPARE → PLAN → DIRECT → INTEGRATE → CHALLENGE →
RESOLVE → COMMIT, with no exclusions. Actual delegation authority and resource
allowances must be supplied separately; the preset caps are zero.

**Fleet with established choices:** PREPARE → DIRECT → INTEGRATE → RESOLVE →
COMMIT. Omit planning and challenge advice when its marginal value is small,
retaining child intake and the admiral's repair of the parent argument.

```sh
--exclude steps/01-PLAN.md \
--exclude steps/04-CHALLENGE.md
```

**Childless advisory work:** PREPARE → PLAN → DIRECT → CHALLENGE → RESOLVE →
COMMIT. DIRECT owns reasoning about the actual route without launching children.

```sh
--exclude steps/03-INTEGRATE.md
```

**Childless established choice:** PREPARE → DIRECT → RESOLVE → COMMIT. Work
through the supplied strategic question and its argument, with no children or
new planning or challenge advice.

```sh
--exclude steps/01-PLAN.md \
--exclude steps/03-INTEGRATE.md \
--exclude steps/04-CHALLENGE.md
```

COMMIT invokes an authorized local `fractal commit "<summary>"` and inspects
the actual result and hook rewrites. Without project commit authority, it
delivers only allowed private output. Ordinary iterations may retain supervised
active children; late returns need actual intake or an explicit pending owner.
Finish signals descendants, and cleanup may produce more returns after the last
step. Parent/operator observation must cover those obligations. Force-saved
bytes and runtime completion are not checked, integrated mathematical completion.
