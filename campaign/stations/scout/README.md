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
| `steps/02-EXPLORE.md` | Astra, fresh thread | work_timeout | core | always | |
| `steps/03-MANAGE.md` | Astra, node session | node | optional | children exist, are permitted by the launch grant, or returns are pending | `--exclude=steps/03-MANAGE.md` |
| `steps/04-INTEGRATE.md` | Astra, node session | work_timeout | optional | children exist, are permitted, or returns are pending | `--exclude=steps/04-INTEGRATE.md` |
| `steps/05-CHALLENGE.md` | Opus 5.5 max, Claude session | node | optional | the commission names a consequential concern on a load-bearing result worth another perspective | `--exclude=steps/05-CHALLENGE.md` |
| `steps/06-RESOLVE.md` | Astra, node session | work_timeout | optional | CHALLENGE is kept for that concern | `--exclude=steps/06-RESOLVE.md` |
| `steps/07-COMMIT.md` | Astra, node session | node | core | always | |

The core chain is PREPARE, EXPLORE, COMMIT. Select CHALLENGE and RESOLVE together
or exclude both. EXPLORE consumes advice and early intake; MANAGE follows EXPLORE at
the node ceiling and owns the children's commissions, launch, census,
supervision, and dispositions; INTEGRATE owns its selected returns and affected
checks. MANAGE kept requires INTEGRATE kept, and a positive child grant with
MANAGE excluded is an error. PLAN or intake alone does not require RESOLVE.
Investigation, probing, interpretation, and a coherent result remain duties of
EXPLORE in every composition.

The node ceiling is the preset `step_timeout = "2h"` or its actual
`--step-timeout` override. The default core sums to 10h (one work and two node
ceilings); the full superset sums to 28h (three work and five node ceilings).
These are possible ceiling sums, not expected runtimes or allowances to consume;
run and iteration limits still apply. A step reaching its ceiling ends the
iteration's remaining steps; see [operations](../../guides/operations.md).

## Step guidance

The default for every optional step is out. Keep one only when its Keep when
is answered yes by a sentence of the commission, and copy that sentence into
the commission's Composition bullet; otherwise append its flag. Each entry
says what the step buys that no other step returns, when to keep it, the sign
that it is dead weight and who does the duty instead, and its price at the
6h work and 2h node defaults. Read `campaign/guides/children.md` first.

**`steps/00-PREPARE.md`**

Core, no flag. Price: one Astra step at the node ceiling every iteration. It
reads the checkpoint and takes early settled returns; its only lever is
`--step-timeout`.

**`steps/01-PLAN.md`**

- **Buys:** Fable's advice on which mechanism or discriminating question to
  develop when the commission cannot name it.
- **Keep when:** the next useful move is not already clear
- **Drop when:** the commission states the move; a kept PLAN restates it at one
  paid turn. Several candidate moves are cheaper as one exploration child each.
- **Price:** one Fable max step at the node ceiling every iteration.

**`steps/02-EXPLORE.md`**

Core, no flag. Price: one Astra step at the work ceiling every iteration.
Levers: `--set 'work_timeout="..."'` and `--effort=high` for a bounded child.

**`steps/03-MANAGE.md`**

- **Buys:** the children's commissions, launch, census, and dispositions outside
  EXPLORE's ceiling.
- **Keep when:** children exist, are permitted by the launch grant, or returns
  are pending
- **Drop when:** no child is granted; a kept MANAGE then censuses nothing at one
  paid step.
- **Price:** one Astra step at the node ceiling every iteration; kept only with
  INTEGRATE, and the cap reserves the children's spend.

**`steps/04-INTEGRATE.md`**

- **Buys:** composition of settled child returns with this node's argument and
  the affected checks.
- **Keep when:** children exist, are permitted, or returns are pending
- **Drop when:** no child is granted and no return pending; a kept INTEGRATE
  ends at once yet costs its start. PREPARE takes settled returns without it.
- **Price:** one Astra step at the work ceiling every iteration; paired with
  MANAGE.

**`steps/05-CHALLENGE.md`**

- **Buys:** Opus 5.5's test of a named escape claim before a route rests on it.
- **Keep when:** the commission names a consequential concern on a load-bearing
  result worth another perspective
- **Drop when:** nothing builds on the result yet; keep attacking,
  author-recorded, and buy the pair when dependence arrives.
- **Price:** an Opus 5.5 max step at the node ceiling plus RESOLVE each
  iteration.

**`steps/06-RESOLVE.md`**

- **Buys:** adjudication of CHALLENGE's findings and the repair they call for.
- **Keep when:** CHALLENGE is kept for that concern
- **Drop when:** CHALLENGE is dropped; EXPLORE owns the repairs and checks. PLAN
  advice or intake alone never needs it.
- **Price:** one Astra step at the work ceiling every iteration; paired with
  CHALLENGE.

**`steps/07-COMMIT.md`**

Core, no flag. Price: one Astra step at the node ceiling every iteration. It
freezes the checked candidate and, when authorized, commits.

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
append to the authorized `fractal node init` command. Each recipe's prose names
every kept optional step and the fact that keeps it. Unless a recipe grants
children explicitly, these are leaves with no children permitted or pending
returns. Their sums use the 6h work and 2h node defaults; recalculate when
either ceiling changes.

**Exploration child.** The parent explores several ideas at once and this
child owns one. It returns a short written account of what the idea gives, its
evidence, and the next discriminating question, in one iteration, with a small
cap the parent sizes and no children. No Fable turn, no named concern. PREPARE,
EXPLORE, COMMIT: 10h ceiling sum, bounded by `--max-iters=1` and the cap.

```sh
--max-iters=1 \
--exclude=steps/01-PLAN.md \
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Source investigation.** The commission asks what a paper or corpus area
actually establishes and whether it applies to a target. The next move is
clear, and no separate review concern is named. EXPLORE inspects the sources and
supports the application or identifies its precise missing hypothesis.
PREPARE, EXPLORE, COMMIT: 10h.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Prescribed diagnostic.** The supplied inputs and check make the next move
clear; no separate review concern is named. EXPLORE confirms applicability, runs
the diagnostic, and interprets its result in the research question's units.
PREPARE, EXPLORE, COMMIT: 10h.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Open route comparison.** The commission asks which candidate mechanism offers
the next useful move, and the discriminating uncertainty is not yet clear.
PLAN advises and EXPLORE develops and tests the candidates; no separate review
concern is named. PREPARE, PLAN, EXPLORE, COMMIT: 12h.

```sh
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Route kill.** The commission asks whether a named route escapes a recorded
obstruction, supplies a clear next move, and names that inference, load-bearing
for the route, as the consequential concern for CHALLENGE. EXPLORE seeks the
derivation or counterexample, CHALLENGE tests the escape claim, and RESOLVE
adjudicates and repairs the argument. Either a supported escape or a precise
obstruction can answer the question. PREPARE, EXPLORE, CHALLENGE, RESOLVE, COMMIT:
18h.

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-MANAGE.md \
--exclude=steps/04-INTEGRATE.md
```

**Open discovery with delegated probes.** The commission asks for routes into an
open target, leaves the first useful move unclear, and explicitly grants up
to two child probes, depth one and two descendants, with their resources and
supervision. PLAN advises, EXPLORE investigates and names the probes, MANAGE
commissions and supervises them, and INTEGRATE composes settled returns; no
separate review concern is named. PREPARE, PLAN, EXPLORE, MANAGE, INTEGRATE,
COMMIT: 20h.

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```

**Parallel exploration of several ideas.** The commission names several
candidate routes or mechanisms to explore at once and explicitly grants one
leaf child per idea, with disjoint products and intake resources; the ideas are
named, so PLAN is not needed, and no separate review concern is named. EXPLORE
names one idea per child; MANAGE launches one child per idea for a single
iteration, each with `--max-iters=1` and a small `--max-cost`, and disposes
each as ended by design, account taken, never a re-arm; INTEGRATE takes the
accounts and the parent chooses the route. Each child keeps only PREPARE, the main step,
and COMMIT, and its acceptance test is a short written account of what the idea
gives, its evidence, and the next discriminating question, not a landing.
PREPARE, EXPLORE, MANAGE, INTEGRATE, COMMIT: 18h. For N ideas the grant is
`--max-depth=1 --max-children=N --max-descendants=N`, N within the child grant
the commission states; the flags below grant two:

```sh
--max-depth=1 --max-children=2 --max-descendants=2 \
--exclude=steps/01-PLAN.md \
--exclude=steps/05-CHALLENGE.md \
--exclude=steps/06-RESOLVE.md
```
