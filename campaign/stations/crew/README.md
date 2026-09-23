# crew

Own a sustained mathematical attack and its editable proof sketch: derive,
construct, compute, and use early Lean to advance the argument, and replace the
decomposition when the mathematics warrants it within the assigned objective.
Choose scout for a supported research choice, obstruction, or source finding;
admiral for the combined argument and decisions of a coordinated program;
shipwright for dedicated formalization of independently examined mathematics;
and engineer for a specified computational product. Crew can scout and
coordinate bounded children when its actual attack needs them.

Supply one literal `commission` string through a private TOML values file (see
[station inputs](../README.md) and
[commissioning](../../guides/commissioning.md)). The template's one default is
`work_timeout = "6h"`, adjustable under the commission with, for example,
`--set 'work_timeout="4h"'`.

## Steps

| Step | Runs as | Ceiling | Module | Keep when | Exclude |
| --- | --- | --- | --- | --- | --- |
| `steps/00-PREPARE.md` | Astra, node session | node | core | always | |
| `steps/01-PLAN.md` | Fable max, Claude session | node | optional | the next useful move is not already clear | `--exclude=steps/01-PLAN.md` |
| `steps/02-ATTACK.md` | Opus 5.5 max, Claude session | work_timeout | optional | an Opus 5.5 construction or derivation could open the route | `--exclude=steps/02-ATTACK.md` |
| `steps/03-WORK.md` | Astra, node session | work_timeout | core | always | |
| `steps/04-MANAGE.md` | Astra, node session | node | optional | children exist, are permitted by the launch grant, or returns are pending | `--exclude=steps/04-MANAGE.md` |
| `steps/05-INTEGRATE.md` | Astra, node session | work_timeout | optional | children exist, are permitted, or returns are pending | `--exclude=steps/05-INTEGRATE.md` |
| `steps/06-CHALLENGE.md` | Opus 5.5 max, Claude session | node | optional | the commission names a consequential concern on a load-bearing result worth another perspective | `--exclude=steps/06-CHALLENGE.md` |
| `steps/07-RESOLVE.md` | Astra, node session | work_timeout | optional | CHALLENGE is retained for that load-bearing concern | `--exclude=steps/07-RESOLVE.md` |
| `steps/08-COMMIT.md` | Astra, node session | node | core | always | |

The core chain is PREPARE, WORK, COMMIT. Answer each optional module's test from
the commission and append its flag when the answer is no. Keep CHALLENGE and
RESOLVE together or exclude both. PLAN, ATTACK, or intake alone does not require
RESOLVE: WORK consumes advice, construction, early intake, and unresolved
findings; INTEGRATE owns its selected returns and affected checks. ATTACK may
run without PLAN or the review pair. MANAGE follows WORK at the node ceiling
and owns the children's commissions, launch, census, supervision, and
dispositions; MANAGE kept requires INTEGRATE kept, and a positive child grant
with MANAGE excluded is an error. INTEGRATE admits only returns settled and
committed at its start; later arrivals need an explicit authorized next owner.

The node ceiling is the preset `step_timeout = "2h"` or its actual
`--step-timeout` override. At the defaults the core sums to **10h** (one work
and two node ceilings) and the full superset to **34h** (four work and five
node ceilings). These are possible ceiling sums, not expected runtimes or
allowances to consume; run and iteration limits still apply. A step reaching
its ceiling ends the iteration's remaining steps; see
[operations](../../guides/operations.md).

## Routing

The node preset is Codex, `gpt-6-astra`, `max`, continuous, with `sync: false`
and zero child caps. PLAN pins `claude` / `claude-fable-5-1` / `max`, and
ATTACK and CHALLENGE pin `claude` / `claude-opus-5-5` / `max`, in step
frontmatter. The pinned Claude steps share the continuous Claude session within
an iteration: the harness passes the model on every launch and resumes the
session for continuous steps, so the model switches per step. CHALLENGE is
internal advice, including when that session constructed earlier work. Do not
override the node agent: `--agent=claude` would fold the pinned Claude steps
into the owner's session. A launch `--model` or `--effort` moves only the Astra
steps, and a bounded node may launch with `--effort=high`.

Size step and total allowances under the cost guidance in
[commissioning](../../guides/commissioning.md).

## Recipes

Each recipe names a commission shape, retained steps, and exact flags appended
to the authorized `fractal node init` command. Unless a child grant is stated,
these are leaves with no children permitted or pending returns. Ceiling sums
use the 6h work and 2h node defaults; recalculate when either ceiling changes.

**Bounded repair.** A specified task with a clear next move, no Opus 5.5 turn,
and no named concern. WORK repairs and checks the argument or deliverable
without inventing a sketch for a bounded task. PREPARE, WORK, COMMIT: **10h**.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/02-ATTACK.md \
--exclude=steps/04-MANAGE.md \
--exclude=steps/05-INTEGRATE.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Open next move.** The next useful link in the attack is unclear; Astra carries
the work after Fable's advice. No Opus 5.5 construction or additional review
concern is named. PREPARE, PLAN, WORK, COMMIT: **12h**.

```sh
--exclude=steps/02-ATTACK.md \
--exclude=steps/04-MANAGE.md \
--exclude=steps/05-INTEGRATE.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Opus 5.5 construction with a clear next move.** An Opus 5.5 construction or
derivation could open the route, and the commission already specifies the useful
move. WORK adopts, repairs, or replaces the construction and checks the
resulting argument; no separate review concern is named. PREPARE, ATTACK, WORK,
COMMIT: **16h**. ATTACK requires neither PLAN nor RESOLVE.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/04-MANAGE.md \
--exclude=steps/05-INTEGRATE.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Stuck route with an open next move.** Fable advice can identify the next
useful construction, and an Opus 5.5 derivation could open the route. WORK owns
the construction's follow-through; no separate review concern is named. PREPARE,
PLAN, ATTACK, WORK, COMMIT: **18h**.

```sh
--exclude=steps/04-MANAGE.md \
--exclude=steps/05-INTEGRATE.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Attack with bounded child probes.** The next useful move is clear and the
commission explicitly grants two disjoint bounded child probes, supervision,
and intake resources. No Opus 5.5 construction or review concern is named.
WORK names the probes and composes early returns; MANAGE commissions and
supervises them; INTEGRATE handles eligible later returns. PREPARE, WORK,
MANAGE, INTEGRATE, COMMIT: **18h**. Set the child ceilings to this actual grant:

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/01-PLAN.md \
--exclude=steps/02-ATTACK.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Parallel exploration of several ideas.** The commission names several ideas
to explore at once before the attack commits to one, and explicitly grants one
leaf child per idea, with disjoint products and intake resources; the next move
is clear, and no Opus 5.5 construction or review concern is named. WORK names
one idea per child; MANAGE launches one child per idea for a single iteration,
each with `--max-iters=1` and a small `--max-cost`, and disposes each as ended
by design, account taken, never a re-arm; INTEGRATE takes the accounts and the
parent chooses the route. Each child keeps only PREPARE, WORK, and COMMIT, and
its acceptance test is a short written account of what the idea gives, its
evidence, and the next discriminating question, not a landing. PREPARE, WORK,
MANAGE, INTEGRATE, COMMIT: **18h**. For N ideas the grant is
`--max-depth=1 --max-children=N --max-descendants=N`, N within the child grant
the commission states; the flags below grant two:

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/01-PLAN.md \
--exclude=steps/02-ATTACK.md \
--exclude=steps/06-CHALLENGE.md \
--exclude=steps/07-RESOLVE.md
```

**Child probes with a named inference to challenge.** The commission explicitly
grants two disjoint bounded probes, supervision, and intake resources. The next
useful allocation is unclear, so PLAN advises. It names a consequential
inference in the combined argument, a load-bearing link the route will build
on, for internal CHALLENGE and RESOLVE; no Opus 5.5 construction is needed.
PREPARE, PLAN, WORK, MANAGE, INTEGRATE, CHALLENGE, RESOLVE, COMMIT: **28h**.

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/02-ATTACK.md
```

**Named concern in a solo attack.** The next move is clear and the commission
names a consequential inference or claimed escape from an obstruction,
load-bearing for the attack, for another perspective. WORK produces the actual
argument; CHALLENGE tests that concern and RESOLVE owns the response. PREPARE,
WORK, CHALLENGE, RESOLVE, COMMIT: **18h**.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/02-ATTACK.md \
--exclude=steps/04-MANAGE.md \
--exclude=steps/05-INTEGRATE.md
```
