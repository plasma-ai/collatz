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
| `steps/01-PLAN.md` | Explicit Claude Fable xhigh, continuous | Bounded advice in `$NODE_DIR/tmp/plan.md`. |
| `steps/02-FIRST_PASS.md` | Explicit Claude Fable xhigh, continuous | Actual opening attack in permitted artifacts, with a private handoff for Astra. |
| `steps/03-ATTACK.md` | Inherited Astra max, continuous | Take up the actual frontier and sustain the argument. |
| `steps/04-INTEGRATE.md` | Inherited Astra max, continuous | Settled child intake and mathematical interface composition. |
| `steps/05-CHALLENGE.md` | Explicit Claude Fable xhigh, continuous | Bounded internal findings in `$NODE_DIR/tmp/challenge.md`. |
| `steps/06-RESOLVE.md` | Inherited Astra max, continuous | Repair, pursue the next useful link, check changed work. |
| `steps/07-COMMIT.md` | Inherited Astra max, continuous | Final evidence, late intake, authorized commit and continuation. |

The node preset is `codex` / `gpt-6-astra` / `max`, continuous, with `sync: false`
and zero child limits. PLAN, FIRST_PASS, and CHALLENGE explicitly set
`agent: claude`, `model: claude-fable-5-1`, `effort: xhigh`, and
`detached: false`. A node routing override affects inherited steps, not those
explicit routes. Every step sets
`requires_approval: false`; actual commission authority still controls actions.
The preset does not grant descendants, publication, or spending.

Retained Fable steps share one Claude session within an iteration; inherited
Astra steps share a separate Codex session. Each agent's first retained step
reads the repository guidance in `NODE.md` from its own worktree. Read it again
when it changes, and inspect the current commission, artifacts, and relevant
private continuation at each step. Context resets across iterations do not call
for restarting productive work. Astra sees Fable's actual artifacts and returns,
not its conversation history; Fable later inspects Astra's intervening changes.

Authority follows the current step even when its session continues. PLAN and
CHALLENGE write only their named private notes and necessary scratch. FIRST_PASS
does actual author work in the commission's permitted artifacts and writes
`$NODE_DIR/tmp/first_pass.md`; it does not merge, commit, or launch children.
CHALLENGE returns to advice-only authority even after FIRST_PASS. Each private
return identifies `$ITER_REF`, question, relevant input bytes or revision,
artifact paths, and complete/partial status. The next substantive step reads
applicable findings and accepts, repairs, or rejects them with reasons. All of
this work remains author-side; sharing a context or changing models earns no
independent tier.

FIRST_PASS opens the attack at the current frontier, preserving real progress,
useful failed attempts, and the next consequential gap for Astra. ATTACK pursues
that gap or a better route; it is not a grading seat. Reserve meaningful
resources for Astra's attack and follow-through. Both agents work sequentially
in the same worktree, so their handoff requires no merge. Keep FIRST_PASS when
another model's construction or derivation could open the route; cut it when
Astra already has a productive next move. PLAN is independently optional.

Check configured and actually served models during preflight. Exhausted Fable
failure stops the remaining iteration tail and may force-save partial work; it
does not trigger an automatic same-iteration Astra fallback. Parent repair or
pruning waits for a fully stopped boundary and preserves partial artifacts.
Readers distinguish excluded, applicable completed, and retained but
stale/partial/missing returns. An excluded stage's prior objections remain live
until substantively resolved.

## Supported deletions

Keep PREPARE, ATTACK, and COMMIT in every recipe. Cut only the named files below,
before launch or at a fully stopped boundary. Do not exclude `NODE.md`, configuration,
hooks, or whole surfaces. Inspect the complete deployed inventory; a reseed does
not delete obsolete step files. These recipes require no downstream rewrites
and make no promise about arbitrary subsets.

| Remove when | Exact repeatable init argument |
| --- | --- |
| The next attack is sufficiently specified and Fable planning adds little. | `--exclude steps/01-PLAN.md` |
| Astra should attack directly; another opening attempt would delay productive work. | `--exclude steps/02-FIRST_PASS.md` |
| No children exist or are permitted, and no return obligation remains. | `--exclude steps/04-INTEGRATE.md` |
| Internal challenge adds little; ordinary author checks remain. | `--exclude steps/05-CHALLENGE.md` |
| Only the tiny leaf below: no Fable stages, integration, or prior external findings need follow-through; ATTACK owns the full bounded work. | `--exclude steps/06-RESOLVE.md` |

Append the indicated arguments to the normal authorized init command and its
private values. Select the full eight-step chain with no exclusions. PLAN and
FIRST_PASS can each be removed while keeping the other. Keep RESOLVE whenever
Fable work, integration, or prior external findings require follow-through.

**Tiny leaf:** PREPARE → ATTACK → COMMIT. Use for bounded work with no children
allowed or outstanding, no prior external findings, and no retained Fable
stages. ATTACK and COMMIT retain author checking.

```sh
--exclude steps/01-PLAN.md \
--exclude steps/02-FIRST_PASS.md \
--exclude steps/04-INTEGRATE.md \
--exclude steps/05-CHALLENGE.md \
--exclude steps/06-RESOLVE.md
```

**Established leaf:** PREPARE → ATTACK → RESOLVE → COMMIT. Continue a supplied
route and retain substantive repair and follow-through, without children or
Fable stages.

```sh
--exclude steps/01-PLAN.md \
--exclude steps/02-FIRST_PASS.md \
--exclude steps/04-INTEGRATE.md \
--exclude steps/05-CHALLENGE.md
```

**Leaf with useful advice:** PREPARE → PLAN → ATTACK → CHALLENGE → RESOLVE →
COMMIT. Use Fable's continuous advisory cycle while Astra leads the attack,
with no children or return duties.

```sh
--exclude steps/02-FIRST_PASS.md \
--exclude steps/04-INTEGRATE.md
```

**Fable opening leaf:** PREPARE → FIRST_PASS → ATTACK → CHALLENGE → RESOLVE →
COMMIT. Fable starts directly with substantive work, then Astra carries the
attack forward. No children exist, are permitted, or await intake. To keep a
separate PLAN before the opening too, omit its exclusion.

```sh
--exclude steps/01-PLAN.md \
--exclude steps/04-INTEGRATE.md
```

**Attack with authorized probes:** PREPARE → PLAN → FIRST_PASS → ATTACK →
INTEGRATE → CHALLENGE → RESOLVE → COMMIT, with no exclusions. Actual child
authority and resource limits must be supplied separately; the default caps
remain zero.

COMMIT invokes an authorized local `fractal commit "<summary>"` and inspects
its actual result and hook rewrites. Without project commit authority, it delivers
only allowed private output. Late returns require actual intake or an explicit
pending owner, including any return produced by cleanup after the last step.
Force-saved bytes and runtime completion are not checked mathematical completion.
