# crew

Own a sustained mathematical attack and its editable proof sketch. Crew may use
source research, computation, early Lean, and authorized bounded probes to advance
the argument. Choose scout for discovery, admiral for fleet strategy and intake,
shipwright for dedicated formalization of independently examined mathematics,
and engineer for a specified computational product.

Supply one literal `commission` string through a private TOML values file. It
provides the actual target, reachable inputs, scope, resources, allowed actions,
delegation and commit authority, and deliverable. See [station inputs](../README.md),
[role selection](../../guides/stations.md), and
[commissioning](../../guides/commissioning.md). The source owns workflow duties;
pruning does not require pasting replacement instructions into the commission.

## Complete chain

| Ordered step file | Model and context | Ownership |
| --- | --- | --- |
| `steps/00-PREPARE.md` | Inherited Astra max, continuous | Authority, recovery, messages, inspected upstream changes, current frontier. |
| `steps/01-PLAN.md` | Explicit Claude Fable xhigh, detached | Bounded advice in `$NODE_DIR/tmp/plan.md`. |
| `steps/02-ATTACK.md` | Inherited Astra max, continuous | Assess applicable advice and sustain the argument. |
| `steps/03-INTEGRATE.md` | Inherited Astra max, continuous | Settled child intake and mathematical interface composition. |
| `steps/04-CHALLENGE.md` | Explicit Claude Fable xhigh, detached | Bounded internal findings in `$NODE_DIR/tmp/challenge.md`. |
| `steps/05-RESOLVE.md` | Inherited Astra max, continuous | Repair, pursue the next useful link, check changed work. |
| `steps/06-COMMIT.md` | Inherited Astra max, continuous | Final evidence, late intake, authorized commit and continuation. |

The node preset is `codex` / `gpt-6-astra` / `max`, continuous, with `sync: false`
and zero child limits. PLAN and CHALLENGE explicitly set `agent: claude`,
`model: claude-fable-5`, `effort: xhigh`, and `detached: true`. A node routing
override affects inherited steps, not those explicit routes. Every step sets
`requires_approval: false`; actual commission authority still controls actions.
The preset does not grant descendants, publication, or spending.

Detached advisers first read the repository guidance listed in `NODE.md` from
their own worktree, then the current commission, artifacts, and relevant private
continuation. Their only writes are
the named note and necessary private scratch. Each note identifies `$ITER_REF`,
question, relevant input bytes or revision, artifact paths, and complete/partial
status. The owner reads actual applicable advice and accepts, repairs, or rejects
material findings with reasons before working. Internal advice earns no tier.

Check configured and actually served models during preflight. Exhausted Fable
failure stops the remaining iteration tail and may force-save partial work; it
does not trigger an automatic same-iteration Astra fallback. Parent repair or
pruning waits for a fully stopped boundary and preserves partial artifacts.
Readers distinguish excluded, applicable completed, and retained but
stale/partial/missing advice. An excluded stage's prior objections remain live
until substantively resolved.

## Supported deletions

Keep PREPARE and COMMIT in every recipe. Cut only the named files below, before
launch or at a fully stopped boundary. Do not exclude `NODE.md`, configuration,
hooks, or whole surfaces. Inspect the complete deployed inventory; a reseed does
not delete obsolete step files. These recipes require no downstream rewrites
and make no promise about arbitrary subsets.

| Remove when | Exact repeatable init argument |
| --- | --- |
| The next attack is sufficiently specified and Fable planning adds little. | `--exclude steps/01-PLAN.md` |
| No children exist or are permitted, and no return obligation remains. | `--exclude steps/03-INTEGRATE.md` |
| A separate internal challenge adds little; ordinary author checks remain. | `--exclude steps/04-CHALLENGE.md` |
| Only the tiny leaf below: no separate advice, integration, or prior external findings need follow-through; ATTACK owns the full bounded work. | `--exclude steps/05-RESOLVE.md` |

Append the indicated arguments to the normal authorized init command and its
private values. Select the full seven-step chain with no exclusions.

**Tiny leaf:** PREPARE → ATTACK → COMMIT. Use for bounded work with no children
allowed or outstanding, no prior external findings, and no separate advice to
resolve. ATTACK and COMMIT retain author checking.

```sh
--exclude steps/01-PLAN.md \
--exclude steps/03-INTEGRATE.md \
--exclude steps/04-CHALLENGE.md \
--exclude steps/05-RESOLVE.md
```

**Established leaf:** PREPARE → ATTACK → RESOLVE → COMMIT. Continue a supplied
route and retain substantive repair and follow-through, without children or
fresh detached advice.

```sh
--exclude steps/01-PLAN.md \
--exclude steps/03-INTEGRATE.md \
--exclude steps/04-CHALLENGE.md
```

**Leaf with useful advice:** PREPARE → PLAN → ATTACK → CHALLENGE → RESOLVE →
COMMIT. Use the complete advisory cycle with no children or return duties.

```sh
--exclude steps/03-INTEGRATE.md
```

**Attack with authorized probes:** PREPARE → PLAN → ATTACK → INTEGRATE →
CHALLENGE → RESOLVE → COMMIT, with no exclusions. Actual child authority and
resource limits must be supplied separately; the default caps remain zero.

COMMIT invokes an authorized local `fractal commit "<summary>"` and inspects
its actual result and hook rewrites. Without project commit authority, it delivers
only allowed private output. Late returns require actual intake or an explicit
pending owner, including any return produced by cleanup after the last step.
Force-saved bytes and runtime completion are not checked mathematical completion.
