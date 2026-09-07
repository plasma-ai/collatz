# admiral

The admiral directs a commissioned research effort: it owns the strategy, the
children it commissions and their intake, and the combined mathematical
argument, and it reads and repairs the mathematics itself. Its product is
integrated progress toward the target at honest standing. Use crew for one
sustained attack and scout for a route or literature question that needs no
coordination.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)). The template's one default is
`work_timeout = "6h"`, the ceiling on the substantive steps; lower it at launch
with `--set 'work_timeout="4h"'`.

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra, node session | node | core | always | |
| `steps/01-PLAN.md` | Fable xhigh, Claude session | node | optional | the next useful move is not already clear | `--exclude=steps/01-PLAN.md` |
| `steps/02-DIRECT.md` | Astra, node session | work_timeout | core | always | |
| `steps/03-INTEGRATE.md` | Astra, node session | node | optional | children exist, are permitted, or returns are pending | `--exclude=steps/03-INTEGRATE.md` |
| `steps/04-CHALLENGE.md` | Fable xhigh, Claude session | node | optional | the commission names a pivotal inference or fidelity question to test | `--exclude=steps/04-CHALLENGE.md` |
| `steps/05-RESOLVE.md` | Astra, node session | work_timeout | optional | a retained CHALLENGE or intake must be acted on | `--exclude=steps/05-RESOLVE.md` |
| `steps/06-COMMIT.md` | Astra, node session | node | core | always | |

PREPARE, DIRECT, and COMMIT are the core. The other four are modules: answer
each keep test from the commission with the selection procedure in
[commissioning](../../guides/commissioning.md) and append the flag of every
module dropped.

## Routing

The node preset is Codex, `gpt-6-astra`, `max`, continuous, `sync: false`,
with zero child ceilings until the launch flags raise them. PLAN and CHALLENGE
pin `agent: claude`, `model: claude-fable-5-1`, and `effort: xhigh` in their
frontmatter. Never override the node agent: `--agent=claude` would run the
owner steps on Claude and merge owner and adviser into one session. A bounded
node may launch with `--effort=high`, which changes only the Astra steps; a
node `--model` override likewise leaves the pinned steps unchanged.

## Recipes

Each recipe names a commission shape and lists the exact flags appended to the
authorized `fractal node init` command.

**Fleet with an open route choice.** Children are permitted, the next useful
move is not yet clear, and the commission names a pivotal inference to test.
Every module passes its keep test, so no exclusion flag is appended.

**Fleet with a settled route.** Children exist or are permitted, the next
useful move is clear, and no pivotal inference is named. RESOLVE stays to act
on intake.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/04-CHALLENGE.md
```

**Childless strategic decision.** No children are permitted and no return is
pending; the route choice is open and the commission names an inference to
test. RESOLVE stays to act on CHALLENGE.

```sh
--exclude=steps/03-INTEGRATE.md
```

**Childless interface repair.** No children, a clear next move, and no named
inference: DIRECT repairs the argument and COMMIT delivers it.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-INTEGRATE.md \
--exclude=steps/04-CHALLENGE.md \
--exclude=steps/05-RESOLVE.md
```

## Launch notes

A fresh node worktree has no `lean/.lake`. `scripts/setup.sh` fetches the
mathlib cache when no compiled root object is present, which can take a long
time before the first step; set `clone_dirs=lean/.lake` on the root node so
children start with the cache in place. The commit hook fails fast on a cold
cache rather than compiling mathlib.
