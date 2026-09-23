# scout

Discover and test mathematics that supports a research choice, a precise
obstruction, or a source finding. Scout can follow a discovery into proof
construction within the assigned objective, maintaining an editable sketch once
the work becomes a sustained attack. As initial selection guidance, choose crew
for an established sustained attack, admiral for a coordinated research program,
surveyor for independent examination, and engineer for a specified computational
product. A developing scout investigation can continue in the same station.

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
| `steps/02-WORK.md` | Astra, node session | work_timeout | core | always | |
| `steps/03-MANAGE.md` | Astra, node session | node | optional | children exist, are permitted by the launch grant, or returns are pending | `--exclude=steps/03-MANAGE.md` |
| `steps/04-INTEGRATE.md` | Astra, node session | work_timeout | optional | children exist, are permitted, or returns are pending | `--exclude=steps/04-INTEGRATE.md` |
| `steps/05-CHALLENGE.md` | Opus 5.5 max, Claude session | node | optional | the commission names a consequential concern on a load-bearing result worth another perspective | `--exclude=steps/05-CHALLENGE.md` |
| `steps/06-RESOLVE.md` | Astra, node session | work_timeout | optional | CHALLENGE is retained for that load-bearing concern | `--exclude=steps/06-RESOLVE.md` |
| `steps/07-COMMIT.md` | Astra, node session | node | core | always | |

The core chain is PREPARE, WORK, COMMIT. Select CHALLENGE and RESOLVE together
or exclude both. WORK consumes advice and early intake; MANAGE follows WORK at
the node ceiling and owns the children's commissions, launch, census,
supervision, and dispositions; INTEGRATE owns its selected returns and affected
checks. MANAGE kept requires INTEGRATE kept, and a positive child grant with
MANAGE excluded is an error. PLAN or intake alone does not require RESOLVE.
Investigation, probing, interpretation, and a coherent result remain duties of
WORK in every composition.

The node ceiling is the preset `step_timeout = "2h"` or its actual
`--step-timeout` override. The default core sums to 10h (one work and two node
ceilings); the full superset sums to 28h (three work and five node ceilings).
These are possible ceiling sums, not expected runtimes or allowances to consume;
run and iteration limits still apply. A step reaching its ceiling ends the
iteration's remaining steps; see [operations](../../guides/operations.md).

## Routing

The node preset is Codex `gpt-6-astra` at `max`, continuous, `sync: false`,
with zero child allowances; Astra owns every substantive step. PLAN pins
`claude` / `claude-fable-5-1` / `max` and CHALLENGE pins `claude` /
`claude-opus-5-5` / `max` in their frontmatter. The pinned Claude steps share
their continuous Claude session within an iteration: the harness passes the
model on every launch and resumes the session for continuous steps, so the
model switches per step. Never override the node agent: `--agent` would fold
the pinned Claude steps into the owner's session. A launch `--model` or
`--effort` moves only the Astra steps; a bounded node may launch with
`--effort=high`.

Size step and total allowances under the cost guidance in
[commissioning](../../guides/commissioning.md).

## Recipes

Each recipe names a commission shape, the retained steps, and the exact flags to
append to the authorized `fractal node init` command. Unless a recipe grants
children explicitly, these are leaves with no children permitted or pending
returns. Their sums use the 6h work and 2h node defaults; recalculate when
either ceiling changes.

**Source investigation.** The commission asks what a paper or corpus area
actually establishes and whether it applies to a target. The next move is
clear, and no separate review concern is named. WORK inspects the sources and
supports the application or identifies its precise missing hypothesis.
PREPARE, WORK, COMMIT: 10h.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Prescribed diagnostic.** The supplied inputs and check make the next move
clear; no separate review concern is named. WORK confirms applicability, runs
the diagnostic, and interprets its result in the research question's units.
PREPARE, WORK, COMMIT: 10h.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Open route comparison.** The commission asks which candidate mechanism offers
the next useful move, and the discriminating uncertainty is not yet clear.
PLAN advises and WORK develops and tests the candidates; no separate review
concern is named. PREPARE, PLAN, WORK, COMMIT: 12h.

```sh
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Route kill.** The commission asks whether a named route escapes a recorded
obstruction, supplies a clear next move, and names that inference, load-bearing
for the route, as the consequential concern for CHALLENGE. WORK seeks the
derivation or counterexample, CHALLENGE tests the escape claim, and RESOLVE
adjudicates and repairs the argument. Either a supported escape or a precise
obstruction can answer the question. PREPARE, WORK, CHALLENGE, RESOLVE, COMMIT:
18h.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md
```

**Open discovery with delegated probes.** The commission asks for routes into an
open target, leaves the first useful move unclear, and explicitly grants up
to two child probes, depth one and two descendants, with their resources and
supervision. PLAN advises, WORK investigates and names the probes, MANAGE
commissions and supervises them, and INTEGRATE composes settled returns; no
separate review concern is named. PREPARE, PLAN, WORK, MANAGE, INTEGRATE,
COMMIT: 20h.

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Parallel exploration of several ideas.** The commission names several
candidate routes or mechanisms to explore at once and explicitly grants one
leaf child per idea, with disjoint products and intake resources; the ideas are
named, so PLAN is not needed, and no separate review concern is named. WORK
names one idea per child; MANAGE launches one child per idea for a single
iteration, each with `--max-iters=1` and a small `--max-cost`, and disposes
each as ended by design, account taken, never a re-arm; INTEGRATE takes the
accounts and the parent chooses the route. Each child keeps only PREPARE, WORK,
and COMMIT, and its acceptance test is a short written account of what the idea
gives, its evidence, and the next discriminating question, not a landing.
PREPARE, WORK, MANAGE, INTEGRATE, COMMIT: 18h. For N ideas the grant is
`--max-depth=1 --max-children=N --max-descendants=N`, N within the child grant
the commission states; the flags below grant two:

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/01-PLAN.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```
